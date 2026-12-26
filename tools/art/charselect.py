"""Character select: animated background scene, button portraits, top bar icon."""
import math
import os
import random

from PIL import Image

import rig
from assets import IMG, LANCZOS, fit, outline, save
from portrait import DEFS, bust, layers, painted
from svg import circle, g, render, star

OUT = os.path.join(IMG, "charselect")
RES = "res://Gunslinger/images/charselect/"
AT, SIZE = (1385, 448), 1.22  # where the middle of the face goes in the 1920x1080 picture; the bust is mirrored there
VIEW = (-960, -480, 1700, 1400)
GOLD = "#dd9c1c"


def mesas(seed, base, hmin, hmax, color):
    r, x, d = random.Random(seed), -360, f"M-360,1300 L-360,{base}"
    while x < 2300:
        w, h = r.uniform(120, 340), r.uniform(hmin, hmax)
        d += f" L{x:.0f},{base + r.uniform(-8, 8):.0f} L{x + 26:.0f},{base - h * .7:.0f} L{x + 40:.0f},{base - h:.0f} L{x + w - 40:.0f},{base - h + r.uniform(-12, 12):.0f} L{x + w - 22:.0f},{base - h * .6:.0f} L{x + w:.0f},{base:.0f}"
        x += w + r.uniform(20, 240)
    return f'<path d="{d} L2300,{base} L2300,1300Z" fill="{color}"/>'


def backdrop():
    """Dusk over the badlands, dark behind the text panel and burning behind the character."""
    sx, sy = 1330, 400
    s = ('<defs><radialGradient id="sky" gradientUnits="userSpaceOnUse" cx="1330" cy="430" r="1500"><stop offset="0" stop-color="#f7b435"/><stop offset=".28" stop-color="#dc7f1f"/><stop offset=".55" stop-color="#8e3d1c"/><stop offset="1" stop-color="#2c1018"/></radialGradient></defs>'
         '<rect x="-360" y="-100" width="2660" height="1400" fill="url(#sky)"/>')
    r = random.Random(4)
    rays = "".join(f'<path d="M{sx},{sy} L{sx + math.cos(a - w) * 2200:.0f},{sy + math.sin(a - w) * 2200:.0f} L{sx + math.cos(a + w) * 2200:.0f},{sy + math.sin(a + w) * 2200:.0f}Z" fill="#ffd061" opacity="{r.uniform(.05, .13):.2f}"/>' for a, w in ((i * .42 + r.uniform(-.1, .1), r.uniform(.04, .1)) for i in range(15)))
    s += rays + f'<path d="{star(sx, sy, 520, 455, 26, r, .06)}" fill="#ffc94d" opacity=".5"/>' + circle(sx, sy, 400, "#f6bd55") + circle(sx + 18, sy + 14, 350, "#fbd27c", extra='opacity=".7" filter="url(#b18)"')
    # long dust clouds, like the smoke shapes behind the base characters
    for d, c, o in (("M-360,250 C-100,130 160,330 420,220 C640,130 760,250 900,190 C760,300 640,280 480,330 C220,410 0,300 -360,430Z", "#3a121a", .55), ("M-360,560 C-120,470 60,620 330,540 C560,470 740,600 1040,520 C820,640 620,610 420,660 C160,720 -100,640 -360,740Z", "#4c1a1c", .5),
                    ("M2300,120 C2060,60 1960,230 1700,150 C1840,260 1980,250 2100,300 C2180,330 2240,320 2300,330Z", "#7a2c18", .5), ("M2300,560 C2100,500 2000,640 1760,590 C1900,690 2060,660 2300,740Z", "#6a2418", .5)):
        s += f'<path d="{d}" fill="{c}" opacity="{o}"/>'
    s += mesas(3, 850, 60, 230, "#7c3018") + mesas(8, 960, 30, 150, "#491a18") + mesas(12, 1060, 10, 90, "#200c14")
    return painted(s)


def frame(art, dark=False):
    """The thin bevel of the game's buttons over a 528 x 780 picture."""
    return art + ('<path d="M0,0 H528 L516,12 H12 V768 L0,780Z" fill="#ffffff" opacity=".26"/><path d="M528,0 V780 H0 L12,768 H516 V12Z" fill="#000000" opacity=".3"/>')


def button(locked=False):
    figure = f'<g transform="translate(232,372) scale(1.12)">{bust(not locked)}</g>'
    if locked:
        return frame('<rect width="528" height="780" fill="#3c3c3c"/><filter id="blk"><feFlood flood-color="#000"/><feComposite in2="SourceAlpha" operator="in"/></filter>' + DEFS + f'<g filter="url(#blk)">{figure}</g>')
    return frame(f'<rect width="528" height="780" fill="{GOLD}"/>' + painted(figure))


def keys(period, amp, phase=0.0, base=0.0, n=12):
    return [(period * i / n, base + amp * math.sin(2 * math.pi * (i / n + phase))) for i in range(n + 1)]


def scene(boxes):
    T = 6.0
    pair = lambda a, b: [(t, (x, y)) for (t, x), (_, y) in zip(a, b)]
    tracks = {
        "Figure/Body:position": pair(keys(T, 1.5), keys(T, 5, .1)), "Figure/Body:scale": pair(keys(T, .004, .1, 1), keys(T, .008, .1, 1)),
        "Figure/Head:position": pair(keys(T, 2, -.05), keys(T, 6, .02)), "Figure/Head:rotation": keys(T, .011, .2),
        "Figure/Scarf:position": pair(keys(T, 1.5), keys(T, 5.5, .07)), "Figure/Arm:position": pair(keys(T, 3, .3), keys(T, 8, -.08)), "Figure/Arm:rotation": keys(T, .012, .35),
        "Figure/Head/Eyes:modulate": [(t, (v, v, v, 1)) for t, v in keys(T, .22, 0, 1.05)], "Sun:modulate": [(t, (1, 1, 1, v)) for t, v in keys(T, .07, .4, .2)],
    }
    names = ["backdrop", *boxes, "glow", "smoke"]
    out = [f"[gd_scene load_steps={len(names) + 7} format=3]", *(f'[ext_resource type="Texture2D" path="{RES}{n}.png" id="{n}"]' for n in names)]
    out += [rig.anim_resource("Loop", T, True, tracks), '[sub_resource type="AnimationLibrary" id="lib"]\n_data = {\n&"Loop": SubResource("Loop")\n}', '[sub_resource type="CanvasItemMaterial" id="add"]\nblend_mode = 1',
            '[sub_resource type="Shader" id="cloth"]\ncode = "' + rig.CLOTH_SHADER + '"',
            f'[sub_resource type="ShaderMaterial" id="wind"]\nshader = SubResource("cloth")\nshader_parameter/sideways = true\nshader_parameter/size = {boxes["tail"][3]}.0\nshader_parameter/ripple = 34.0\nshader_parameter/speed = 1.7',
            '[sub_resource type="Gradient" id="fade"]\noffsets = PackedFloat32Array(0, 0.2, 1)\ncolors = PackedColorArray(1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0)', '[sub_resource type="Curve" id="grow"]\n_data = [Vector2(0, 0.25), 0.0, 1.0, 0, 0, Vector2(1, 1), 0.0, 0.0, 0, 0]\npoint_count = 2']
    out.append('[node name="GunslingerBg" type="Control"]\nlayout_mode = 3\nanchors_preset = 8\nanchor_left = 0.5\nanchor_top = 0.5\nanchor_right = 0.5\nanchor_bottom = 0.5\noffset_left = -960.0\noffset_top = -540.0\noffset_right = 960.0\noffset_bottom = 540.0\ngrow_horizontal = 2\ngrow_vertical = 2\nmouse_filter = 2')
    out.append('[node name="Backdrop" type="Sprite2D" parent="."]\nposition = Vector2(-340, -90)\nscale = Vector2(2, 2)\ntexture = ExtResource("backdrop")\ncentered = false')
    out.append('[node name="Sun" type="Sprite2D" parent="."]\nposition = Vector2(1330, 400)\nscale = Vector2(9, 9)\nmaterial = SubResource("add")\ntexture = ExtResource("glow")\nmodulate = Color(1, 1, 1, 0.2)')
    dust = 'type="CPUParticles2D" parent="{p}"]\nposition = Vector2({x}, {y})\namount = {n}\nlifetime = {life}\npreprocess = {life}\ntexture = ExtResource("{t}")\nemission_shape = 3\nemission_rect_extents = Vector2({ex}, {ey})\ndirection = Vector2(1, -0.6)\nspread = 25.0\ngravity = Vector2({gx}, {gy})\ninitial_velocity_min = {v0}\ninitial_velocity_max = {v1}\nscale_amount_min = {s0}\nscale_amount_max = {s1}\ncolor = {c}\ncolor_ramp = SubResource("fade")'
    out.append('[node name="Dust" ' + dust.format(p=".", x=900, y=950, n=14, life=14.0, t="smoke", ex=1100, ey=120, gx=0, gy=-2, v0=20.0, v1=60.0, s0=2.0, s1=5.0, c="Color(0.85, 0.5, 0.25, 0.22)"))
    out.append(f'[node name="Figure" type="Node2D" parent="."]\nposition = Vector2({AT[0]}, {AT[1]})\nscale = Vector2({-SIZE}, {SIZE})')

    def piece(path, name, pivot=(0, 0), extra=""):
        l, t, _, _ = boxes[name]
        parent, node = path.rsplit("/", 1)
        out.append(f'[node name="{node}" type="Node2D" parent="{parent}"]' + (f"\nposition = Vector2({pivot[0]}, {pivot[1]})" if pivot != (0, 0) else ""))
        out.append(f'[node name="Sprite" type="Sprite2D" parent="{path}"]\nposition = Vector2({l - pivot[0]}, {t - pivot[1]})\nscale = Vector2({1 / SIZE:.5f}, {1 / SIZE:.5f})\ntexture = ExtResource("{name}")\ncentered = false{extra}')

    piece("Figure/Tail", "tail", extra='\nmaterial = SubResource("wind")')
    piece("Figure/Body", "coat")
    piece("Figure/Head", "head")
    piece("Figure/Head/Eyes", "eyes")
    piece("Figure/Scarf", "scarf")
    out.append('[node name="Cigar" ' + dust.format(p="Figure/Head", x=262, y=128, n=16, life=4.5, t="smoke", ex=3, ey=3, gx=-6, gy=-26, v0=8.0, v1=22.0, s0=.5, s1=1.1, c="Color(1, 0.93, 0.85, 0.4)") + '\nscale_amount_curve = SubResource("grow")')
    piece("Figure/Arm", "arm")
    out.append('[node name="Embers" ' + dust.format(p=".", x=960, y=760, n=34, life=9.0, t="glow", ex=1100, ey=420, gx=6, gy=-14, v0=10.0, v1=46.0, s0=.05, s1=.2, c="Color(1, 0.72, 0.35, 0.95)") + '\nmaterial = SubResource("add")')
    out.append('[node name="AnimationPlayer" type="AnimationPlayer" parent="."]\nlibraries = {\n&"": SubResource("lib")\n}\nautoplay = "Loop"')
    return "\n\n".join(out) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    x, y, w, h = VIEW
    ls = layers()
    items = [(round(w * SIZE), round(h * SIZE), " ".join(map(str, VIEW)), painted(v) if k != "eyes" else DEFS + v) for k, v in ls.items()]
    items += [(1300, 670, "-340 -90 2600 1340", backdrop()), (256, 256, "-128 -128 256 256", rig.radial(128, [(0, "#fff0b8", 1), (.25, "#ffc04a", .6), (1, "#ff7a1e", 0)])), (128, 128, "-46 -46 92 92", rig.FX["fx_smoke"]),
              (528, 780, "0 0 528 780", button()), (528, 780, "0 0 528 780", button(True)), (900, 900, "-420 -420 900 900", painted(bust(coat_on=False))),
              (840, 840, "880 0 1060 1060", backdrop() + g("".join(ls.values()), *AT, 0, SIZE, -SIZE))]
    ims = render(items, workers=4)
    boxes = {}
    for name, im in zip(ls, ims):
        pad = 46 if name == "tail" else 2
        l, t, r, b = im.getchannel("A").getbbox()
        l, t, r, b = max(0, l - 2), max(0, t - pad), min(im.width, r + 2), min(im.height, b + pad)
        save(im.crop((l, t, r, b)), "charselect", name + ".png")
        boxes[name] = (round(x + l / SIZE, 1), round(y + t / SIZE, 1), round((r - l) / SIZE), round((b - t) / SIZE))
    bg, glow, smoke, sel, locked, icon, mod = ims[len(ls):]
    save(bg.convert("RGB"), "charselect", "backdrop.png")
    save(glow, "charselect", "glow.png")
    save(smoke, "charselect", "smoke.png")
    save(sel.convert("RGB").resize((132, 195), LANCZOS), "charui", "char_select_gunslinger.png")
    save(locked.convert("RGB").resize((132, 195), LANCZOS), "charui", "char_select_gunslinger_locked.png")
    mod.convert("RGB").resize((420, 420), LANCZOS).save(os.path.join(IMG, "..", "mod_image.png"), optimize=True)
    icon = fit(icon, 128, 6)
    for name in ("character_icon_gunslinger", "map_marker_gunslinger"):
        save(icon, "charui", name + ".png")
    save(outline(icon, 3), "charui", "character_icon_gunslinger_outline.png")
    with open(os.path.join(IMG, "..", "scenes", "gunslinger_select_bg.tscn"), "w", encoding="utf-8", newline="\n") as f:
        f.write(scene(boxes))


if __name__ == "__main__":
    main()
    print("select ok")
