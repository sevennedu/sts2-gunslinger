"""Turns the painted poses into the Godot scene of the combat character, plus the merchant and rest site pictures."""
import math
import os

import cv2
import numpy as np
from PIL import Image

import painted
from svg import render, star

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Gunslinger"))
OUT = os.path.join(ROOT, "images", "character")
RES = "res://Gunslinger/images/character/"
PX = 2  # texture pixels per scene unit
PAD = 22  # empty border, in scene units, that lets the picture move without being cut
FPS = 30


def radial(r, stops):
    i = f"rg{r}{len(stops)}{stops[0][1][1:]}"
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<defs><radialGradient id="{i}">{s}</radialGradient></defs><circle r="{r}" fill="url(#{i})"/>'


FX = {  # drawn around the origin, 440 x 440 units
    "fx_flash": radial(74, [(0, "#ffe9a0", .95), (.4, "#ff9a2e", .5), (1, "#ff6a1e", 0)]) + f'<path d="{star(26, 0, 58, 20, 7, rot=.0)}" fill="#ff9a35"/><path d="{star(24, 0, 38, 14, 7, rot=.0)}" fill="#ffe08a"/><path d="M-6,0 L30,-13 L112,0 L30,13Z" fill="#ffd070"/><path d="M-6,0 L26,-7 L74,0 L26,7Z" fill="#fffbe6"/>',
    "fx_smoke": radial(46, [(0, "#d9cfc4", .75), (.55, "#a89c92", .45), (1, "#8e847c", 0)]),
    "fx_aura": radial(200, [(0, "#ffd98a", .8), (.35, "#f0a040", .42), (1, "#c8641e", 0)]),
}

# name -> (elbow side of the moving arm: x where it starts to follow, x where it follows fully, top, bottom; pivot), in source pixels
ARMS = {"idle": ((1000, 1150, 820, 1225), (1030, 990)), "fire": ((1090, 1220, 540, 940), (1060, 780)), "reload": ((900, 1090, 640, 1190), (900, 960)), "power": ((1070, 1190, 400, 1080), (1060, 960)), "hurt": ((1010, 1150, 760, 1240), (1000, 860))}


def weights(name):
    """How much each spot follows the wind and the arm. Red: loose scarf. Green: coat tails. Blue: gun arm."""
    im = Image.open(painted.cached(name))
    p = np.asarray(im).astype(int)
    loose, x, y = painted.tail(im)
    r, g, b, a = (p[..., i] for i in range(4))
    zero = np.zeros(a.shape, np.float32)
    scarf, coat, arm = zero, zero, zero
    if name != "dead":
        if name == "hurt":
            loose = (a > 60) & (r > g * 1.45) & (r > b * 1.3) & (x > 1060) & (y < 1000)
            scarf = loose * np.clip((x - 1060) / 260, 0, 1)
        else:
            scarf = loose * np.clip((860 - x) / 420, 0, 1)
        holster = (x > 520) & (x < 760) & (y < 1500)
        coat = ((a > 60) & (r > g * 1.18) & (g > b * 1.22) & (y > 1150) & (y < 1780) & ~holster) * np.clip((y - 1150) / 520, 0, 1)
        l, full, top, bottom = ARMS[name][0]
        arm = np.clip((x - l) / (full - l), 0, 1) * (y > top) * (y < bottom)
    grow = lambda w, n, s: cv2.GaussianBlur(cv2.dilate(w.astype(np.float32), np.ones((n, n))), (0, 0), s)
    return np.dstack([grow(scarf, 41, 22), grow(coat, 31, 20), cv2.GaussianBlur(arm.astype(np.float32), (0, 0), 14)])


def shadow():
    """Soft patch on the ground with the dry-brush edge of the base game's characters."""
    rng = np.random.default_rng(4)
    w, h = 260 * PX, 56 * PX
    y, x = np.mgrid[:h, :w]
    noise = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.6) * .3
    d = np.hypot((x - w / 2) / (w * .43), (y - h / 2) / (h * .38)) + noise
    a = cv2.GaussianBlur((np.clip((1.05 - d) * 3.4, 0, 1) * 88).astype(np.float32), (0, 0), 1)
    return Image.fromarray(np.dstack([np.zeros((h, w, 3), np.uint8), a.astype(np.uint8)]), "RGBA")


def save_textures():
    """Writes every texture; pose -> (left, top, width, height, pivot of the arm), in scene units."""
    placed = {}
    for name in POSES:
        im, x, y, box = painted.picture(name, PX, PAD)
        im.save(os.path.join(OUT, f"pose_{name}.png"), optimize=True)
        w = Image.fromarray((np.clip(weights(name), 0, 1) * 255).astype(np.uint8)).crop(box)
        w.resize((im.width // 4, im.height // 4), Image.Resampling.BOX).save(os.path.join(OUT, f"move_{name}.png"), optimize=True)
        placed[name] = (x, y, im.width / PX, im.height / PX, painted.place(name, *ARMS[name][1]) if name in ARMS else (0, 0))
    for name, im in zip(FX, render([(440, 440, "-220 -220 440 440", art) for art in FX.values()])):
        im.save(os.path.join(OUT, name + ".png"), optimize=True)
    shadow().save(os.path.join(OUT, "fx_shadow.png"), optimize=True)
    return placed


# ---------------------------------------------------------------- animation
POSES = ("idle", "reload", "power", "hurt", "dead", "fire")  # back to front
MUZZLE = painted.place("fire", 1655, 664)
CLEAR, SHOWN = (1, 1, 1, 0), (1, 1, 1, 1)
FX_REST = {  # property -> resting value, set by every animation so none leaves something switched on
    "Visuals/Flash:modulate": CLEAR, "Visuals/Flash:scale": (1, 1), "Visuals/Smoke:modulate": CLEAR, "Visuals/Smoke:position": MUZZLE, "Visuals/Smoke:scale": (.3, .3),
    "Visuals/Aura:modulate": CLEAR, "Visuals/Aura:scale": (.6, .6), "Visuals/Dust:modulate": CLEAR, "Visuals/Dust:scale": (1, .3), "Visuals/Shadow:scale": (1, 1), "Visuals/Shadow:position": (0, -11),
    "Visuals/Rig:rotation": 0, "Visuals/Rig:position": (0, 0), "Visuals/Rig:modulate": SHOWN,
}


def curve(keys):
    """Monotone cubic through the keys: smooth, never overshoots a pose."""
    if len(keys) < 2:
        return lambda t: keys[0][1]
    ts, vs = zip(*keys)
    d = [(b - a) / (u - t) for a, b, t, u in zip(vs, vs[1:], ts, ts[1:])]
    m = [0.0, *(0.0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(d, d[1:])), 0.0]

    def at(t):
        if t <= ts[0]:
            return vs[0]
        if t >= ts[-1]:
            return vs[-1]
        i = max(k for k in range(len(ts) - 1) if ts[k] <= t)
        h = ts[i + 1] - ts[i]
        u = (t - ts[i]) / h
        return (2 * u ** 3 - 3 * u * u + 1) * vs[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (3 * u * u - 2 * u ** 3) * vs[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
    return at


def bake(length, show, x=0, y=0, arm=None, gust=0, loop=False, fx=None):
    """show: [(pose, fade in, faded in, fade out, faded out)] over the stance. x, y: lean of the whole body, measured at the hat, feet planted.

    arm: pose -> turn of its gun arm in degrees. gust: wind in the coat and scarf. Each is a number, a function of time or keys [(time, value)].
    """
    n = round(length * FPS)
    ts = [length * i / n for i in range(n + 1)]
    at = lambda v: [curve(v)(t) if isinstance(v, list) else v(t) if callable(v) else v for t in ts]
    lean, wind = list(zip(ts, zip(at(x), at(y)))), list(zip(ts, at(gust)))
    tracks = {}
    # a pose fades in over the one behind it, which only then disappears: nothing ever turns see-through
    alpha = {p: [(0, CLEAR)] for p in POSES}
    alpha["idle"] = [(0, SHOWN)]
    back = "idle"
    for pose, a, b, c, d in show:
        alpha[pose] += [(a, CLEAR), (b, SHOWN)] + ([(c, SHOWN), (d, CLEAR)] if c else [])
        alpha[back] += [(b, SHOWN), (b + .001, CLEAR)] + ([(c - .001, CLEAR), (c, SHOWN)] if c else [])
        back = pose if not c else back
    for p in POSES:
        node = f"Visuals/Rig/{p.title()}"
        tracks[node + ":modulate"] = alpha[p]
        tracks[node + ":material:shader_parameter/lean"] = lean
        tracks[node + ":material:shader_parameter/gust"] = wind
        tracks[node + ":material:shader_parameter/arm"] = [(t, math.radians(v)) for t, v in zip(ts, at((arm or {}).get(p, 0)))]
    assert not set(fx or {}) - set(FX_REST), set(fx or {}) - set(FX_REST)
    for path, rest in FX_REST.items():
        tracks[path] = (fx or {}).get(path, [(0, rest)])
    return length, loop, tracks


def idle():
    T = 4.0
    wave = lambda amp, phase=0.0, cycles=1: lambda t: amp * math.sin(2 * math.pi * (cycles * t / T + phase))
    return bake(T, [], x=wave(1.6), y=wave(2.0, .1, 2), arm={"idle": wave(1.8, -.08, 2)}, loop=True)


def attack():
    hot = .15
    return bake(.8, [("fire", .09, .125, .52, .60)], x=[(0, 0), (.06, -5), (hot, 9), (.21, -13), (.36, -7), (.62, 2), (.8, 0)], y=[(0, 0), (.06, 5), (hot, 1), (.21, 4), (.4, 1), (.8, 0)],
                arm={"idle": [(0, 0), (.05, 7), (.125, -32), (.5, -26), (.74, 0)], "fire": [(0, 24), (.09, 18), (.14, 0), (hot, 0), (.20, -23), (.34, -4), (.44, 0), (.52, 4), (.6, 14)]}, gust=[(0, 0), (hot, -4), (.24, 13), (.5, 4), (.8, 0)],
                fx={"Visuals/Flash:modulate": [(0, CLEAR), (hot, CLEAR), (hot + .005, (1.25, 1.25, 1.25, 1)), (.19, SHOWN), (.235, CLEAR)], "Visuals/Flash:scale": [(0, (.4, .4)), (hot, (.45, .45)), (.18, (.85, .75)), (.235, (.6, .3))],
                    "Visuals/Smoke:modulate": [(0, CLEAR), (.18, CLEAR), (.21, (1, 1, 1, .8)), (.62, CLEAR)], "Visuals/Smoke:position": [(0, MUZZLE), (.18, MUZZLE), (.62, (MUZZLE[0] + 20, MUZZLE[1] - 34))], "Visuals/Smoke:scale": [(0, (.25, .25)), (.18, (.35, .35)), (.62, (1.1, 1.1))]})


def reload():
    push = [(0, 0), (.14, 0), (.22, 4), (.29, -2), (.42, 4), (.49, -2), (.62, 4), (.69, -2), (.78, 0), (.85, -11), (.94, 0)]  # three rounds, then the cylinder snaps shut
    return bake(1.08, [("reload", .05, .11, .92, 1.0)], x=[(0, 0), (.14, -4), (.78, -3), (.85, 5), (1.08, 0)], y=[(0, 0), (.14, 4), (.22, 6), (.29, 3), (.42, 6), (.49, 3), (.62, 6), (.69, 3), (.85, 0), (1.08, 0)],
                arm={"idle": [(0, 0), (.11, -14), (.92, -14), (1.05, 0)], "reload": push}, gust=[(0, 0), (.14, 3), (.6, 1), (.88, -5), (1.08, 0)])


def power_up():
    return bake(1.2, [("power", .14, .17, 1.02, 1.05)], x=[(0, 0), (.16, -5), (.34, 3), (.95, 2), (1.2, 0)], y=[(0, 0), (.16, 13), (.34, -5), (.46, -1), (.95, 0), (1.05, 4), (1.2, 0)],
                arm={"idle": [(0, 0), (.2, -22), (.98, -22), (1.15, 0)], "power": [(0, 16), (.13, 16), (.32, -5), (.44, 0), (.95, 0), (1.08, 12)]}, gust=[(0, 0), (.2, 0), (.42, 16), (.6, 9), (.78, 15), (1.2, 0)],
                fx={"Visuals/Aura:modulate": [(0, CLEAR), (.18, (1, 1, 1, .1)), (.36, (1, 1, 1, .6)), (.85, (1, 1, 1, .4)), (1.2, CLEAR)], "Visuals/Aura:scale": [(0, (.4, .4)), (.36, (.86, .86)), (.85, (.8, .8)), (1.2, (1, 1))],
                    "Visuals/Dust:modulate": [(0, CLEAR), (.3, CLEAR), (.36, (1, .9, .78, .7)), (.85, CLEAR)], "Visuals/Dust:scale": [(0, (1, .2)), (.34, (1.6, .3)), (.85, (4, .6))], "Visuals/Rig:modulate": [(0, SHOWN), (.34, (1.22, 1.14, 1, 1)), (.85, (1.08, 1.04, 1, 1)), (1.2, SHOWN)]})


HIT = [(0, SHOWN), (.02, (2.1, 1.35, 1.2, 1)), (.09, (1.6, .8, .72, 1)), (.36, SHOWN)]


def hurt():
    return bake(.56, [("hurt", 0, .012, .40, .43)], x=[(0, 0), (.08, -16), (.22, -9), (.42, 1), (.56, 0)], y=[(0, 0), (.08, 2), (.2, 7), (.56, 0)], arm={"hurt": [(0, 0), (.08, 10), (.22, -4), (.4, 0)]}, gust=[(0, 0), (.09, 12), (.3, -4), (.56, 0)],
                fx={"Visuals/Rig:modulate": HIT, "Visuals/Rig:position": [(0, (0, 0)), (.07, (-16, 0)), (.22, (-13, 0)), (.5, (0, 0)), (.56, (0, 0))]})


def dead():
    rad, end = math.radians, 1.5
    return bake(end, [("hurt", 0, .012, None, None), ("dead", .55, .57, None, None)], x=[(0, 0), (.08, -14), (.3, -8), (.5, -26), (.57, 0)], y=[(0, 0), (.08, 2), (.3, 16), (.5, 8), (.57, 0), (.63, 5), (.72, 0)], arm={"hurt": [(0, 0), (.08, 10), (.3, 4), (.5, -24)]}, gust=[(0, 0), (.09, 12), (.3, -6), (.5, 14), (.57, 0)],
                fx={"Visuals/Rig:modulate": [*HIT[:-1], (.32, SHOWN), (.8, SHOWN), (end, (.8, .78, .84, 1))], "Visuals/Rig:rotation": [(0, 0), (.28, 0), (.36, rad(-8)), (.44, rad(-26)), (.52, rad(-52)), (.565, rad(-58)), (.57, 0), (end, 0)], "Visuals/Rig:position": [(0, (0, 0)), (.08, (-10, 0)), (.3, (-6, 0)), (.44, (14, -22)), (.565, (20, -46)), (.57, (0, 0)), (end, (0, 0))],
                    "Visuals/Shadow:scale": [(0, (1, 1)), (.36, (1, 1)), (.57, (1.25, 1.15)), (end, (1.25, 1.15))], "Visuals/Shadow:position": [(0, (0, -11)), (.36, (0, -11)), (.57, (0, -26)), (end, (0, -26))],
                    "Visuals/Dust:modulate": [(0, CLEAR), (.54, CLEAR), (.58, (1, .92, .84, .85)), (1.2, CLEAR)], "Visuals/Dust:scale": [(0, (1, .3)), (.54, (2.2, .4)), (1.2, (5, 1))]})


ANIMS = {"Idle": (idle, ("idle", "idle_loop", "relaxed_loop")), "Attack": (attack, ("attack",)), "Cast": (reload, ("cast",)), "PowerUp": (power_up, ("powerup",)), "Hurt": (hurt, ("hurt", "Hit", "hit")), "Dead": (dead, ("dead", "Die", "die"))}


def godot(v):
    if isinstance(v, tuple):
        return ("Vector2" if len(v) == 2 else "Color") + "(" + ", ".join(f"{x:.4g}" for x in v) + ")"
    return f"{v:.5g}" if "." in f"{v:.5g}" or "e" in f"{v:.5g}" else f"{v:.1f}"


def anim_resource(name, length, loop, tracks):
    out = [f'[sub_resource type="Animation" id="{name}"]', f'resource_name = "{name}"', f"length = {length}", *(["loop_mode = 1"] if loop else []), "step = 0.02"]
    for i, (path, keys) in enumerate(tracks.items()):
        keys = [(min(t, length), v) for t, v in keys]
        out += [f'tracks/{i}/type = "value"', f"tracks/{i}/imported = false", f"tracks/{i}/enabled = true", f'tracks/{i}/path = NodePath("{path}")', f"tracks/{i}/interp = 1", f"tracks/{i}/loop_wrap = true",
                f"tracks/{i}/keys = {{", '"times": PackedFloat32Array(' + ", ".join(f"{t:.4g}" for t, _ in keys) + "),", '"transitions": PackedFloat32Array(' + ", ".join("1" for _ in keys) + "),", '"update": 0,', '"values": [' + ", ".join(godot(v) for _, v in keys) + "]", "}"]
    return "\n".join(out)


# Moves a whole painting: the body leans over its planted feet, the gun arm turns at the elbow, coat and scarf follow the wind.
SHADER = """shader_type canvas_item;
uniform sampler2D follow : filter_linear;
uniform vec2 origin;
uniform vec2 size;
uniform vec2 pivot;
uniform vec2 lean = vec2(0.0);
uniform float arm = 0.0;
uniform float gust = 0.0;
varying vec4 tint;
void vertex() { tint = COLOR; }
void fragment() {
	vec2 p = origin + UV * size;
	float up = clamp(-p.y / 272.0, 0.0, 1.2);
	p -= vec2(lean.x * pow(up, 1.4), lean.y * up);
	float w = texture(follow, (p - origin) / size).b * arm;
	p = pivot + mat2(vec2(cos(w), -sin(w)), vec2(sin(w), cos(w))) * (p - pivot);
	vec3 f = texture(follow, (p - origin) / size).rgb;
	p.y -= f.r * (6.0 * sin(TIME * 3.4 + p.x * 0.055) + 1.5 * sin(TIME * 5.3 + p.x * 0.09) - gust * 0.5);
	p.x += f.r * gust * 0.5;
	p.x -= f.g * (2.6 * sin(TIME * 2.0 - p.y * 0.035) - gust);
	p.y -= f.g * 1.4 * sin(TIME * 2.4 + p.x * 0.05);
	vec2 uv = (p - origin) / size;
	COLOR = (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) ? vec4(0.0) : texture(TEXTURE, uv) * tint;
}
"""


def rig_scene(placed):
    vec = lambda x, y: f"Vector2({x:.4g}, {y:.4g})"
    tex = [f"{k}_{p}" for p in POSES for k in ("pose", "move")] + [*FX, "fx_shadow"]
    ext = "\n".join(f'[ext_resource type="Texture2D" path="{RES}{n}.png" id="{n}"]' for n in tex)
    subs, lib = [], []
    for name, (make, aliases) in ANIMS.items():
        subs.append(anim_resource(name, *make()))
        lib += [f'&"{a}": SubResource("{name}")' for a in (name, *aliases)]
    subs.append('[sub_resource type="Shader" id="body"]\ncode = "' + SHADER + '"')
    for p in POSES:
        x, y, w, h, arm = placed[p]
        subs.append(f'[sub_resource type="ShaderMaterial" id="m_{p}"]\nresource_local_to_scene = true\nshader = SubResource("body")\nshader_parameter/follow = ExtResource("move_{p}")\nshader_parameter/origin = {vec(x, y)}\nshader_parameter/size = {vec(w, h)}\n'
                    f'shader_parameter/pivot = {vec(*arm)}\nshader_parameter/lean = Vector2(0, 0)\nshader_parameter/arm = 0.0\nshader_parameter/gust = 0.0')
    subs.append('[sub_resource type="CanvasItemMaterial" id="add"]\nblend_mode = 1')
    subs.append('[sub_resource type="AnimationLibrary" id="lib"]\n_data = {\n' + ",\n".join(lib) + "\n}")
    nodes = ['[node name="GunslingerVisuals" type="Node2D"]',
             '[node name="Bounds" type="Control" parent="."]\nunique_name_in_owner = true\noffset_left = -110.0\noffset_top = -285.0\noffset_right = 110.0\noffset_bottom = 0.0',
             '[node name="Visuals" type="Node2D" parent="."]\nunique_name_in_owner = true']

    def effect(name, t, x, y, px=1, alpha=0, add=False):
        nodes.append(f'[node name="{name}" type="Node2D" parent="Visuals"]\nposition = {vec(x, y)}\nmodulate = Color(1, 1, 1, {alpha})')
        nodes.append(f'[node name="Sprite" type="Sprite2D" parent="Visuals/{name}"]\nscale = {vec(1 / px, 1 / px)}\ntexture = ExtResource("{t}")' + ('\nmaterial = SubResource("add")' if add else ""))

    effect("Shadow", "fx_shadow", 0, -11, PX, 1)
    effect("Aura", "fx_aura", 8, -150, add=True)
    nodes.append('[node name="Rig" type="Node2D" parent="Visuals"]')
    for p in POSES:
        x, y, _, _, _ = placed[p]
        nodes.append(f'[node name="{p.title()}" type="Sprite2D" parent="Visuals/Rig"]\nmodulate = Color(1, 1, 1, {int(p == "idle")})\nmaterial = SubResource("m_{p}")\nposition = {vec(x, y)}\nscale = {vec(1 / PX, 1 / PX)}\ntexture = ExtResource("pose_{p}")\ncentered = false')
    effect("Dust", "fx_smoke", 0, -6)
    effect("Smoke", "fx_smoke", *MUZZLE)
    effect("Flash", "fx_flash", *MUZZLE)
    after = "\n".join(f'next/{a} = &"Idle"' for name, (_, al) in ANIMS.items() if name not in ("Idle", "Dead") for a in (name, *al))
    nodes.append('[node name="AnimationPlayer" type="AnimationPlayer" parent="."]\nlibraries = {\n&"": SubResource("lib")\n}\nautoplay = "Idle"\n' + after)
    return f"[gd_scene load_steps={len(tex) + len(subs) + 1} format=3]\n\n{ext}\n\n" + "\n\n".join(subs + nodes) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    placed = save_textures()
    with open(os.path.join(ROOT, "scenes", "gunslinger_visuals.tscn"), "w", encoding="utf-8", newline="\n") as f:
        f.write(rig_scene(placed))
    ground = shadow().resize((260, 56), Image.Resampling.LANCZOS)
    for name, pose, x in (("gunslinger_merchant", "idle", 0), ("gunslinger_rest", "rest", 10)):  # 400 x 387 units, ground at 372
        im, l, t, _ = painted.picture(pose, 1)
        out = Image.new("RGBA", (400, 387))
        out.alpha_composite(ground, (70, 333))
        out.alpha_composite(im, (round(200 + l + x), round(372 + t)))
        out.save(os.path.join(OUT, name + ".png"), optimize=True)


if __name__ == "__main__":
    main()
    print("rig ok")
