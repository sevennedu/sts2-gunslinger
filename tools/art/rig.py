"""Renders the puppet parts and writes the Godot scenes (combat rig with AnimationPlayer, merchant, rest site)."""
import math
import os
import random

from PIL import Image

import props
from gunslinger import BODY, EMBER, EYES, MUZZLE, PARENT, PARTS, figure, joints, legs, pivot
from svg import circle, g, line, render, star

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Gunslinger"))
OUT = os.path.join(ROOT, "images", "character")
RES = "res://Gunslinger/images/character/"
PX = 2  # texture pixels per scene unit


def radial(r, stops):
    i = f"rg{r}{len(stops)}{stops[0][1][1:]}"
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<defs><radialGradient id="{i}">{s}</radialGradient></defs><circle r="{r}" fill="url(#{i})"/>'


def aura():
    rng = random.Random(3)
    rays = "".join(f'<path d="M0,0 L{math.cos(a - .05) * r:.0f},{math.sin(a - .05) * r:.0f} L{math.cos(a + .05) * r:.0f},{math.sin(a + .05) * r:.0f}Z" fill="#ffb52e" opacity=".55"/>'
                   for a, r in ((i * math.pi / 9, rng.uniform(150, 215)) for i in range(18)))
    return rays + radial(170, [(0, "#fff2b0", .9), (.45, "#ffb52e", .55), (1, "#ff6a1e", 0)])


# effect sprites: name -> (centre in part coordinates, svg around the origin, half size)
FX = {
    "fx_shadow": radial(120, [(0, "#000000", .62), (.6, "#000000", .42), (1, "#000000", 0)]),
    "fx_flash": g(props.flash(r=70), 34, 0, 0, 1, 1.35) + g(radial(60, [(0, "#fff6b0", .9), (1, "#ff8a2a", 0)]), 20, 0),
    "fx_smoke": radial(46, [(0, "#d8d0de", .75), (.55, "#a99fb8", .45), (1, "#8e84a0", 0)]),
    "fx_glow": radial(26, [(0, "#ffd24a", .95), (.4, "#ff9a1e", .45), (1, "#ff6a1e", 0)]),
    "fx_cylinder": g(props.cylinder(6, last="#ff5a1e"), s=.42),
    "fx_bullet": g(props.bullet(), s=.17),
    "fx_aura": aura(),
}


def save_textures():
    box, items, names = (-180, -365, 400, 385), [], []
    for name, (_, art) in PARTS.items():
        names.append(name)
        items.append((box[2] * PX, box[3] * PX, " ".join(map(str, box)), g(art, filt="paint")))
    for name, art in FX.items():
        names.append(name)
        items.append((440 * PX, 440 * PX, "-220 -220 440 440", art))
    for name, art in (("fx_eyes", EYES), ("fx_ember", EMBER)):
        names.append(name)
        items.append((box[2] * PX, box[3] * PX, " ".join(map(str, box)), art))
    placed = {}
    for name, im in zip(names, render(items)):
        l, t, r, b = im.getchannel("A").getbbox()
        side = CLOTH.get(name, (None,))[0]
        px, py = (2, PAD * PX) if side else (PAD * PX, 2) if side is False else (2, 2)
        l, t, r, b = max(0, l - px), max(0, t - py), min(im.width, r + px), min(im.height, b + py)
        im.crop((l, t, r, b)).save(os.path.join(OUT, name + ".png"))
        ox, oy = (box[0], box[1]) if name in PARTS or name in ("fx_eyes", "fx_ember") else (-220, -220)
        placed[name] = (ox + l / PX, oy + t / PX)  # top left corner, in part coordinates
    return placed


# ---------------------------------------------------------------- animation
# Key poses are written by hand; hat, coat, cape and scarf are simulated from the body's movement and everything is baked at 30 fps.
B, B2 = "Visuals/Rig/Back", "Visuals/Rig/Body"
PATH = {}
for _n in PARTS:
    _chain, _k = [_n], PARENT[_n]
    while _k not in ("body", "root"):
        _chain.insert(0, _k)
        _k = PARENT[_k]
    PATH[_n] = ("Visuals/Rig" if _k == "root" else B if _n in ("coat_back", "scarf_b") else B2) + "/" + "/".join(_chain)
HOME = {n: tuple(a - b for a, b in zip(pivot(n), pivot(PARENT[n]))) for n in PARTS}
GUN, HEAD, HAND = PATH["gun"], PATH["head"], PATH["fore_b"]
# cloth: part -> (hangs sideways, idle ripple in scene units, ripple speed, phase)
CLOTH = {"coat_back": (False, 3.0, 2.0, 0.0), "coat_l": (False, 3.4, 2.0, 1.2), "coat_r": (False, 3.0, 2.0, 2.4), "mantle": (False, 1.2, 2.0, .8), "scarf_a": (True, 7.0, 3.4, 0.0), "scarf_b": (True, 8.0, 3.1, 1.7)}
PAD = 34  # empty border that lets the cloth swing without being cut
FPS = 30
HAND_REST, HAND_TIP = (74, -100), (80, -98)
CYL = (8 + 114 * .4, -196 + 57 * .4)
SMOKE = (MUZZLE[0] - pivot("gun")[0], MUZZLE[1] - pivot("gun")[1])
CLEAR, SHOWN = (1, 1, 1, 0), (1, 1, 1, 1)
FX_REST = {  # property -> resting value, set by every animation so none leaves something switched on
    f"{GUN}/Flash:modulate": CLEAR, f"{GUN}/Flash:scale": (1, 1), f"{GUN}/Smoke:modulate": CLEAR, f"{GUN}/Smoke:position": SMOKE, f"{GUN}/Smoke:scale": (.4, .4), f"{HAND}/Round:modulate": CLEAR,
    f"{HEAD}/Eyes:modulate": SHOWN, f"{HEAD}/Eyes:scale": (1, 1), f"{HEAD}/Glow:modulate": (1, 1, 1, .45), f"{HEAD}/Ember:modulate": SHOWN, f"{HEAD}/Wisp:modulate": CLEAR, f"{HEAD}/Wisp:position": (46, -14),
    "Visuals/Aura:modulate": CLEAR, "Visuals/Aura:scale": (.3, .3), "Visuals/Aura:rotation": 0, "Visuals/Cylinder:modulate": CLEAR, "Visuals/Cylinder:scale": (.4, .4), "Visuals/Cylinder:rotation": 0,
    "Visuals/Rig:rotation": 0, "Visuals/Rig:position": (0, 0), "Visuals/Rig:modulate": SHOWN, "Visuals/Shadow:scale": (1, .2), "Visuals/Shadow:position": (0, -2), "Visuals/Dust:modulate": CLEAR, "Visuals/Dust:scale": (1, .3),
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


def arm_to(target):
    """Far arm angles (arm_b, fore_b) that put its hand on a point given in body space."""
    s, e = pivot("arm_b"), pivot("fore_b")
    a, b = math.dist(s, e), math.dist(e, HAND_TIP)
    tx, ty = target[0] - s[0], target[1] - s[1]
    d = min(max(math.hypot(tx, ty), b - a + 1), a + b - .1)
    up = math.atan2(ty, tx) + math.acos((a * a + d * d - b * b) / (2 * a * d))  # elbow stays low
    fore = up - math.pi + math.acos((a * a + b * b - d * d) / (2 * a * b))
    r1 = math.degrees(up - math.atan2(e[1] - s[1], e[0] - s[0]))
    r2 = math.degrees(fore - math.atan2(HAND_TIP[1] - e[1], HAND_TIP[0] - e[0]))
    return r1, r2 - r1


def spring(drive, freq, damp, dt, warm=0):
    """Damped pendulum pushed by a list of accelerations; returns its angle per sample."""
    w, x, v, out, sub = 2 * math.pi * freq, 0.0, 0.0, [], 6
    for k in range(warm + len(drive)):
        out.append(x)
        for _ in range(sub):
            v += (-w * w * x - 2 * damp * w * v + drive[(k - warm) % len(drive)]) * dt / sub
            x += v * dt / sub
    return out[warm:]


def accel(vals, dt, loop):
    n = len(vals)
    get = (lambda i: vals[i % (n - 1)]) if loop else (lambda i: vals[min(max(i, 0), n - 1)])
    return [(get(i + 1) - 2 * get(i) + get(i - 1)) / dt / dt for i in range(n)]


def bake(length, keys, loop=False, fx=None, spin_from=None, hand=None):
    """keys: channel -> [(time, value)]. Channels: x, y, rot (hips and chest), any part name, hat_x, hat_y, breath, hx, hy (far hand target).

    spin_from: the gun does one full turn after this time. hand: function(pose, t) -> far hand target.
    """
    n = round(length * FPS)
    dt = length / n
    ts = [i * dt for i in range(n + 1)]
    ch = {k: [curve(v)(t) if isinstance(v, list) else v(t) for t in ts] for k, v in keys.items()}
    zero = [0.0] * (n + 1)
    get = lambda k: ch.get(k, zero)
    chest = [x + 80 * math.sin(math.radians(r)) for x, r in zip(get("x"), get("rot"))]
    push, tilt = accel(chest, dt, loop), accel([a + b for a, b in zip(get("head"), get("rot"))], dt, loop)
    lift = accel(get("y"), dt, loop)
    warm = 4 * n if loop else 0
    lim = lambda v, m: m * math.tanh(v / m)
    cloth = [lim(v, 34) for v in spring([-.55 * a for a in push], 1.7, .32, dt, warm)]
    scarf = [lim(v, 40) for v in spring([.45 * a - .7 * b for a, b in zip(push, lift)], 1.5, .28, dt, warm)]
    hat = [lim(v, 14) for v in spring([-.55 * a for a in tilt], 3.4, .3, dt, warm)]
    fade = [1.0 if loop else min(1.0, (length - t) / .22) for t in ts]  # settle before Idle takes over
    if keys.get("limp"):
        fade = [1.0] * (n + 1)
    tracks = {}
    rot = lambda part, vals: tracks.__setitem__(PATH[part] + ":rotation", list(zip(ts, (math.radians(v) for v in vals))))
    for base in (B, B2):
        tracks[base + ":rotation"] = list(zip(ts, (math.radians(v) for v in get("rot"))))
        tracks[base + ":position"] = [(t, (BODY[0] + x, BODY[1] + y)) for t, x, y in zip(ts, get("x"), get("y"))]
    steps = [legs(x, y, (a, b), (c, d)) for x, y, a, b, c, d in zip(get("x"), get("y"), get("bx"), get("by"), get("fx"), get("fy"))]
    for part in steps[0]:
        rot(part, [q[part] + e for q, e in zip(steps, get(part))])
        if part.startswith("thigh"):
            tracks[PATH[part] + ":position"] = [(t, (HOME[part][0] + x, HOME[part][1] + y)) for t, x, y in zip(ts, get("x"), get("y"))]
    for part in ("arm_f", "fore_f", "head"):
        rot(part, get(part))
    rot("hat", [a + b * f for a, b, f in zip(get("hat"), hat, fade)])
    tracks[PATH["hat"] + ":position"] = [(t, (HOME["hat"][0] + x, HOME["hat"][1] + y - .35 * abs(h * f))) for t, x, y, h, f in zip(ts, get("hat_x"), get("hat_y"), hat, fade)]
    if hand:
        far = []
        for i, t in enumerate(ts):
            a, b = arm_to(hand({k: get(k)[i] for k in ("arm_f", "fore_f", "gun")}, t))
            far.append((a, b))
        rest = arm_to(HAND_REST)
        rot("arm_b", [a - rest[0] for a, _ in far])
        rot("fore_b", [b - rest[1] for _, b in far])
    else:
        rot("arm_b", get("arm_b"))
        rot("fore_b", get("fore_b"))
    g_ = list(zip(ts, (math.radians(v) for v in get("gun"))))
    if spin_from is not None:  # -6 and -366 degrees look the same, so the extra turn starts with an invisible jump
        k = next(i for i, t in enumerate(ts) if t >= spin_from)
        g_ = g_[:k + 1] + [(ts[k] + .0005, g_[k][1] - 2 * math.pi)] + [(t, v - 2 * math.pi) for t, v in g_[k + 1:]]
    tracks[GUN + ":rotation"] = g_
    for part, k, turn in (("coat_back", .8, .10), ("coat_l", 1.0, .16), ("coat_r", .9, .13), ("mantle", .16, .03), ("scarf_a", 1.0, .30), ("scarf_b", 1.25, .36)):
        src = scarf if part.startswith("scarf") else cloth
        rot(part, [a + v * turn * f for a, v, f in zip(get(part), src, fade)])
        tracks[f"{PATH[part]}/Sprite:material:shader_parameter/bend"] = [(t, v * k * f + e) for t, v, f, e in zip(ts, src, fade, get(part + "_bend"))]
    tracks[PATH["mantle"] + ":scale"] = [(t, (1 + .010 * v, 1 + .016 * v)) for t, v in zip(ts, get("breath"))]
    assert not set(fx or {}) - set(FX_REST), set(fx or {}) - set(FX_REST)
    for path, rest in FX_REST.items():
        tracks[path] = (fx or {}).get(path, [(0, rest)])
    return length, loop, tracks


def rest_hand(keys, t0, t1, reach):
    """Hand path: starts and ends hanging at rest, visits `reach` [(time, function(pose) -> point)] in between."""
    def at(pose, t):
        stops = [(0, HAND_REST), *((u, p(pose)) for u, p in reach), (t1, HAND_REST)]
        return curve([(u, p[0]) for u, p in stops])(t), curve([(u, p[1]) for u, p in stops])(t)
    return at


def idle():
    T = 4.0
    wave = lambda amp, phase=0.0, cycles=1, base=0.0: lambda t: base + amp * math.sin(2 * math.pi * (cycles * t / T + phase))
    return bake(T, {"x": wave(2.0), "y": wave(1.5, .1, 2, 2.2), "rot": wave(.8, -.06), "breath": wave(1, .1, 2), "head": wave(1.6, -.18), "arm_f": wave(2.0, .02, 2), "fore_f": wave(2.4, -.1, 2), "gun": wave(1.8, -.2, 2),
                    "arm_b": wave(2.2, -.05, 2), "fore_b": wave(3.2, -.18, 2), "coat_l": wave(.8, -.1), "coat_r": wave(-.7, -.1)}, loop=True,
                fx={f"{HEAD}/Glow:modulate": [(T * i / 16, (1, 1, 1, .42 + .16 * math.sin(math.pi * i / 4))) for i in range(17)], f"{HEAD}/Eyes:scale": [(0, (1, 1)), (2.7, (1, 1)), (2.76, (1, .08)), (2.84, (1, 1)), (T, (1, 1))],
                    f"{HEAD}/Ember:modulate": [(0, (1, .9, .9, 1)), (1.4, (1.6, 1.2, 1, 1)), (2.2, (1.5, 1.1, 1, 1)), (T, (1, .9, .9, 1))],
                    f"{HEAD}/Wisp:modulate": [(0, CLEAR), (.9, (1, 1, 1, .34)), (3.0, (1, 1, 1, .1)), (T, CLEAR)], f"{HEAD}/Wisp:position": [(0, (46, -14)), (1.3, (41, -36)), (2.6, (49, -60)), (T, (42, -84))]})


def attack():
    hot = .15
    return bake(.86, {"x": [(0, 0), (.07, -6), (hot, 12), (.18, 11), (.25, -14), (.40, -9), (.66, 1), (.86, 0)], "y": [(0, 0), (.07, 10), (hot, 5), (.25, 11), (.42, 6), (.86, 0)], "rot": [(0, 0), (.07, -4), (hot, 5), (.18, 5), (.25, -10), (.40, -6), (.66, 1.5), (.86, 0)],
                      "arm_f": [(0, 0), (.07, 14), (hot, -74), (.18, -74), (.25, -98), (.38, -82), (.66, -14), (.86, 0)], "fore_f": [(0, 0), (.07, -16), (hot, 66), (.18, 66), (.25, 44), (.38, 62), (.66, 8), (.86, 0)], "gun": [(0, 0), (.07, -10), (hot, 3), (.18, 3), (.25, -36), (.36, -8), (.42, -6), (.74, 350), (.86, 360)],
                      "arm_b": [(0, 0), (hot, 18), (.25, -26), (.45, -12), (.86, 0)], "fore_b": [(0, 0), (hot, 8), (.27, -38), (.5, -14), (.86, 0)], "head": [(0, 0), (.07, 4), (hot, -3), (.26, -8), (.45, 3), (.86, 0)], "fx": [(0, 0), (.06, 0), (hot, 9), (.62, 9), (.80, 0), (.86, 0)], "fy": [(0, 0), (.06, 0), (.11, -7), (hot, 0), (.62, 0), (.71, -5), (.80, 0)]}, spin_from=.42,
                fx={f"{GUN}/Flash:modulate": [(0, CLEAR), (hot, CLEAR), (hot + .01, (1.4, 1.4, 1.4, 1)), (.20, (1, 1, 1, 1)), (.25, CLEAR)], f"{GUN}/Flash:scale": [(0, (.5, .5)), (hot, (.6, .6)), (.19, (1.35, 1.15)), (.25, (.7, .3))],
                    f"{GUN}/Smoke:modulate": [(0, CLEAR), (.19, CLEAR), (.22, (1, 1, 1, .8)), (.44, CLEAR)], f"{GUN}/Smoke:position": [(0, SMOKE), (.2, SMOKE), (.44, (SMOKE[0] + 16, SMOKE[1] - 26))], f"{GUN}/Smoke:scale": [(0, (.3, .3)), (.2, (.45, .45)), (.44, (1.1, 1.1))],
                    f"{HEAD}/Glow:modulate": [(0, (1, 1, 1, .45)), (hot, (1.4, 1.4, 1.4, 1)), (.5, (1, 1, 1, .8)), (.86, (1, 1, 1, .45))]})


def reload():
    pouch = lambda pose: (30, -138)
    gate = lambda pose: joints(pose, CYL)
    trips = [(.12, pouch), (.24, gate), (.35, pouch), (.46, gate), (.57, pouch), (.68, gate), (.74, gate)]
    shown = []
    for a, b in ((.12, .24), (.35, .46), (.57, .68)):
        shown += [(a, CLEAR), (a + .02, SHOWN), (b, SHOWN), (b + .02, CLEAR)]
    return bake(1.08, {"x": [(0, 0), (.14, -4), (.72, -3), (.82, 5), (1.08, 0)], "y": [(0, 0), (.14, 7), (.24, 5), (.35, 7), (.46, 5), (.57, 7), (.68, 4), (.82, 9), (1.08, 0)], "rot": [(0, 0), (.14, -3), (.72, -2), (.82, 4), (1.08, 0)],
                       "arm_f": [(0, 0), (.14, -34), (.72, -36), (.80, -20), (.9, -34), (1.08, 0)], "fore_f": [(0, 0), (.14, 6), (.72, 8), (.80, 24), (1.08, 0)], "gun": [(0, 0), (.14, -22), (.24, -18), (.35, -23), (.46, -18), (.57, -23), (.70, -20), (.76, -34), (.83, 18), (.92, -6), (1.08, 0)],
                       "head": [(0, 0), (.16, 9), (.70, 8), (.84, -5), (1.08, 0)]}, hand=rest_hand(None, 0, 1.0, trips),
                fx={f"{HAND}/Round:modulate": [(0, CLEAR), *shown], "Visuals/Cylinder:modulate": [(0, CLEAR), (.10, CLEAR), (.20, SHOWN), (.80, SHOWN), (.92, CLEAR)], "Visuals/Cylinder:scale": [(0, (.3, .3)), (.10, (.4, .4)), (.22, (1.18, 1.18)), (.30, (1, 1)), (.78, (1, 1)), (.84, (1.2, 1.2)), (.92, (.6, .6))],
                    "Visuals/Cylinder:rotation": [(0, 0), (.24, 0), (.32, math.radians(60)), (.46, math.radians(60)), (.54, math.radians(120)), (.68, math.radians(120)), (.92, math.radians(900))], f"{HEAD}/Glow:modulate": [(0, (1, 1, 1, .45)), (.8, (1, 1, 1, .5)), (.86, (1.4, 1.4, 1.4, 1)), (1.08, (1, 1, 1, .45))]})


def power_up():
    return bake(1.2, {"x": [(0, 0), (.16, -5), (.34, 4), (.85, 3), (1.2, 0)], "y": [(0, 0), (.18, 18), (.34, 0), (.42, 3), (.85, 2), (1.0, 6), (1.2, 0)], "rot": [(0, 0), (.18, 7), (.34, -7), (.5, -4), (.85, -4), (1.2, 0)], "breath": [(0, 0), (.18, -1), (.36, 2.5), (.85, 2), (1.2, 0)],
                      "arm_f": [(0, 0), (.18, 26), (.34, -116), (.42, -104), (.85, -106), (1.2, 0)], "fore_f": [(0, 0), (.18, 20), (.34, 44), (.42, 52), (.85, 50), (1.2, 0)], "gun": [(0, 0), (.18, 22), (.34, -40), (.42, -28), (.85, -30), (1.2, 0)],
                      "arm_b": [(0, 0), (.18, 22), (.34, -34), (.85, -26), (1.2, 0)], "fore_b": [(0, 0), (.18, 12), (.34, -26), (.85, -20), (1.2, 0)], "head": [(0, 0), (.18, 10), (.34, -7), (.85, -5), (1.2, 0)],
                      "coat_l": [(0, 0), (.18, -3), (.42, 15), (.6, 10), (.75, 14), (.95, 8), (1.2, 0)], "coat_r": [(0, 0), (.18, 3), (.42, -13), (.6, -8), (.75, -12), (.95, -7), (1.2, 0)], "coat_l_bend": [(0, 0), (.4, -14), (.6, -7), (.78, -13), (1.2, 0)], "coat_r_bend": [(0, 0), (.4, 14), (.6, 7), (.78, 13), (1.2, 0)],
                      "scarf_a": [(0, 0), (.4, 20), (.62, 11), (.82, 18), (1.2, 0)], "scarf_b": [(0, 0), (.42, 26), (.64, 14), (.84, 22), (1.2, 0)]},
                fx={"Visuals/Aura:modulate": [(0, CLEAR), (.2, (1, 1, 1, .15)), (.34, (1.2, 1.2, 1.2, 1)), (.85, (1, 1, 1, .75)), (1.2, CLEAR)], "Visuals/Aura:scale": [(0, (.2, .2)), (.2, (.3, .3)), (.36, (1.15, 1.15)), (.46, (1, 1)), (.85, (1.05, 1.05)), (1.2, (1.35, 1.35))], "Visuals/Aura:rotation": [(0, 0), (1.2, .8)],
                    "Visuals/Dust:modulate": [(0, CLEAR), (.3, CLEAR), (.36, (1, .85, .7, .6)), (.8, CLEAR)], "Visuals/Dust:scale": [(0, (.6, .2)), (.34, (1.2, .3)), (.8, (3.4, .6))],
                    f"{HEAD}/Glow:modulate": [(0, (1, 1, 1, .45)), (.34, (1.8, 1.8, 1.8, 1)), (.85, (1.4, 1.4, 1.4, 1)), (1.2, (1, 1, 1, .45))], "Visuals/Rig:modulate": [(0, SHOWN), (.34, (1.35, 1.2, .95, 1)), (.85, (1.15, 1.08, 1, 1)), (1.2, SHOWN)]})


def hurt():
    return bake(.52, {"x": [(0, 0), (.07, -19), (.2, -13), (.52, 0)], "y": [(0, 0), (.08, 6), (.18, 12), (.52, 0)], "rot": [(0, 0), (.07, -14), (.2, -8), (.36, 2), (.52, 0)], "head": [(0, 0), (.06, -15), (.19, 9), (.34, -3), (.52, 0)],
                      "arm_f": [(0, 0), (.08, 26), (.24, 10), (.52, 0)], "fore_f": [(0, 0), (.09, 30), (.26, 6), (.52, 0)], "gun": [(0, 0), (.1, 24), (.28, -6), (.52, 0)], "arm_b": [(0, 0), (.08, -34), (.24, -12), (.52, 0)], "fore_b": [(0, 0), (.09, -44), (.26, -10), (.52, 0)],
                      "hat_x": [(0, 0), (.09, -4), (.22, 0)], "hat_y": [(0, 0), (.09, -13), (.22, 0)], "bx": [(0, 0), (.03, 0), (.1, -12), (.3, -12), (.44, 0)], "by": [(0, 0), (.03, 0), (.065, -6), (.1, 0), (.3, 0), (.37, -4), (.44, 0)]},
                fx={"Visuals/Rig:modulate": [(0, SHOWN), (.02, (2.4, 1.3, 1.1, 1)), (.09, (1.8, .7, .6, 1)), (.4, SHOWN)]})


def dead():
    rad, end = math.radians, 1.5
    return bake(end, {"limp": [(0, 1)], "x": [(0, 0), (.08, -14), (.34, -4), (.8, 0)], "y": [(0, 0), (.08, 6), (.38, 40), (.62, 20), (.8, 8), (end, 8)], "rot": [(0, 0), (.08, -13), (.34, 9), (.6, -6), (.74, 0), (.84, -3), (end, -1)], "head": [(0, 0), (.08, -16), (.34, 18), (.58, 8), (.70, -14), (.82, 8), (.95, 0), (end, 2)],
                      "arm_f": [(0, 0), (.08, 30), (.34, 12), (.58, -40), (.74, 16), (.86, 2), (end, 4)], "fore_f": [(0, 0), (.08, 26), (.34, 48), (.58, 20), (.76, 82), (.88, 68), (end, 72)], "gun": [(0, 0), (.34, 26), (.6, -10), (.78, 24), (.9, 8), (end, 12)],
                      "arm_b": [(0, 0), (.08, -30), (.34, 6), (.58, -46), (.76, 6), (.88, -8), (end, -6)], "fore_b": [(0, 0), (.08, -40), (.34, 0), (.6, -40), (.8, 10), (end, 4)], "hat": [(0, 0), (.4, 0), (.66, -34), (.9, -62), (end, -54)], "hat_x": [(0, 0), (.42, 0), (.64, 30), (.84, 2), (end, -10)], "hat_y": [(0, 0), (.42, 0), (.64, -34), (.84, -62), (end, -66)],
                      "scarf_a": [(0, 0), (.42, 20), (.72, 70), (.9, 90), (end, 84)], "scarf_b": [(0, 0), (.42, 24), (.72, 76), (.92, 98), (end, 92)], "coat_back": [(0, 0), (.5, 6), (.8, -10), (end, -12)], "coat_l": [(0, 0), (.5, 10), (.8, -18), (end, -16)], "coat_r": [(0, 0), (.55, 14), (.8, 0), (end, 0)]},
                fx={"Visuals/Rig:rotation": [(0, 0), (.36, 0), (.44, rad(-9)), (.52, rad(-28)), (.60, rad(-56)), (.68, rad(-90)), (.76, rad(-84)), (.84, rad(-89)), (end, rad(-88))], "Visuals/Rig:position": [(0, (0, 0)), (.36, (0, 0)), (.52, (46, -20)), (.68, (118, -72)), (.76, (120, -82)), (.84, (120, -72)), (end, (120, -72))],
                    "Visuals/Rig:modulate": [(0, SHOWN), (.02, (2.4, 1.3, 1.1, 1)), (.09, (1.8, .7, .6, 1)), (.35, SHOWN), (.8, SHOWN), (end, (.74, .72, .8, 1))], "Visuals/Shadow:scale": [(0, (1, .2)), (.42, (1, .2)), (.68, (1.6, .2)), (end, (1.6, .2))], "Visuals/Shadow:position": [(0, (0, -2)), (.42, (0, -2)), (.68, (-30, 0)), (end, (-30, 0))],
                    "Visuals/Dust:modulate": [(0, CLEAR), (.66, CLEAR), (.70, (1, .9, .8, .75)), (1.25, CLEAR)], "Visuals/Dust:scale": [(0, (1, .3)), (.66, (1.6, .3)), (1.25, (4.6, .9))],
                    f"{HEAD}/Eyes:modulate": [(0, SHOWN), (.8, SHOWN), (1.15, CLEAR)], f"{HEAD}/Glow:modulate": [(0, (1, 1, 1, .5)), (.8, (1, 1, 1, .4)), (1.15, CLEAR)], f"{HEAD}/Ember:modulate": [(0, SHOWN), (1.1, SHOWN), (end, (.35, .35, .35, 1))]})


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


# Bends a sprite more the further it is from where it is sewn on, plus a slow travelling ripple.
CLOTH_SHADER = """shader_type canvas_item;
uniform bool sideways = false;
uniform float size = 100.0;
uniform float bend = 0.0;
uniform float ripple = 3.0;
uniform float speed = 2.0;
uniform float phase = 0.0;
varying vec4 tint;
void vertex() { tint = COLOR; }
void fragment() {
	vec2 uv = UV;
	float k = sideways ? 1.0 - uv.x : uv.y;
	float o = (bend * k * k + ripple * k * sin(TIME * speed - k * 4.5 + phase)) / size;
	if (sideways) { uv.y -= o; } else { uv.x -= o; }
	COLOR = (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) ? vec4(0.0) : texture(TEXTURE, uv) * tint;
}
"""


def rig_scene(placed):
    tex = list(placed)
    ext = "\n".join(f'[ext_resource type="Texture2D" path="{RES}{n}.png" id="{n}"]' for n in tex)
    subs, lib = [], []
    for name, (make, aliases) in ANIMS.items():
        subs.append(anim_resource(name, *make()))
        lib += [f'&"{a}": SubResource("{name}")' for a in (name, *aliases)]
    subs.append('[sub_resource type="Shader" id="cloth"]\ncode = "' + CLOTH_SHADER + '"')
    for n, (side, amp, speed, phase) in CLOTH.items():
        size = Image.open(os.path.join(OUT, n + ".png")).size[1 if side else 0] / PX
        subs.append(f'[sub_resource type="ShaderMaterial" id="m_{n}"]\nresource_local_to_scene = true\nshader = SubResource("cloth")\nshader_parameter/sideways = {str(side).lower()}\nshader_parameter/size = {size:.1f}\n'
                    f'shader_parameter/bend = 0.0\nshader_parameter/ripple = {amp}\nshader_parameter/speed = {speed}\nshader_parameter/phase = {phase}')
    subs.append('[sub_resource type="CanvasItemMaterial" id="add"]\nblend_mode = 1')
    subs.append('[sub_resource type="AnimationLibrary" id="lib"]\n_data = {\n' + ",\n".join(lib) + "\n}")
    nodes = ['[node name="GunslingerVisuals" type="Node2D"]',
             '[node name="Bounds" type="Control" parent="."]\nunique_name_in_owner = true\noffset_left = -120.0\noffset_top = -325.0\noffset_right = 120.0\noffset_bottom = 0.0',
             '[node name="Visuals" type="Node2D" parent="."]\nunique_name_in_owner = true']

    def vec(x, y):
        return f"Vector2({x:.4g}, {y:.4g})"

    def node(path, x=0.0, y=0.0):
        parent, name = path.rsplit("/", 1)
        nodes.append(f'[node name="{name}" type="Node2D" parent="{parent}"]\nposition = {vec(x, y)}')

    def sprite(parent, name, t, x=0.0, y=0.0, about=(0, 0), scale=(1, 1), alpha=None, add=False):
        """A holder at (x, y) that animations move, with the half-size texture inside it."""
        nodes.append(f'[node name="{name}" type="Node2D" parent="{parent}"]\nposition = {vec(x, y)}\nscale = {vec(*scale)}' + (f"\nmodulate = Color(1, 1, 1, {alpha})" if alpha is not None else ""))
        left, top = placed[t]
        nodes.append(f'[node name="Sprite" type="Sprite2D" parent="{parent}/{name}"]\nposition = {vec(left - about[0], top - about[1])}\nscale = {vec(1 / PX, 1 / PX)}\ntexture = ExtResource("{t}")\ncentered = false' + ('\nmaterial = SubResource("add")' if add else ""))

    sprite("Visuals", "Shadow", "fx_shadow", 0, -2, scale=(1, .2))
    sprite("Visuals", "Dust", "fx_smoke", 0, -6, alpha=0, scale=(1, .3))
    sprite("Visuals", "Aura", "fx_aura", 0, -170, alpha=0, scale=(.3, .3), add=True)
    node("Visuals/Rig")
    node(B, *BODY)
    done_body = False
    for n in PARTS:
        if n == "torso" and not done_body:
            node(B2, *BODY)
            done_body = True
        node(PATH[n], *HOME[n])
        left, top = placed[n]
        px, py = pivot(n)
        nodes.append(f'[node name="Sprite" type="Sprite2D" parent="{PATH[n]}"]\nposition = {vec(left - px, top - py)}\nscale = {vec(1 / PX, 1 / PX)}\ntexture = ExtResource("{n}")\ncentered = false' + (f'\nmaterial = SubResource("m_{n}")' if n in CLOTH else ""))
        if n == "head":
            p = pivot("head")
            sprite(HEAD, "Glow", "fx_glow", 21 - p[0], -250 - p[1], alpha=.45, add=True)
            sprite(HEAD, "Eyes", "fx_eyes", 18 - p[0], -250 - p[1], about=(18, -250))
            sprite(HEAD, "Ember", "fx_ember", 0, 0, about=p)
            sprite(HEAD, "Wisp", "fx_smoke", 46, -14, alpha=0, scale=(.32, .4))
        if n == "fore_b":
            p = pivot(n)
            sprite(HAND, "Round", "fx_bullet", 90 - p[0], -88 - p[1], alpha=0)
        if n == "gun":
            p = pivot("gun")
            sprite(GUN, "Smoke", "fx_smoke", MUZZLE[0] - p[0], MUZZLE[1] - p[1], alpha=0, scale=(.4, .4))
            sprite(GUN, "Flash", "fx_flash", MUZZLE[0] - p[0], MUZZLE[1] - p[1], alpha=0)
    sprite("Visuals", "Cylinder", "fx_cylinder", 122, -262, alpha=0, scale=(.4, .4))
    after = "\n".join(f'next/{a} = &"Idle"' for name, (_, al) in ANIMS.items() if name not in ("Idle", "Dead") for a in (name, *al))
    nodes.append('[node name="AnimationPlayer" type="AnimationPlayer" parent="."]\nlibraries = {\n&"": SubResource("lib")\n}\nautoplay = "Idle"\nplayback_default_blend_time = 0.07\n' + after)
    return f"[gd_scene load_steps={len(tex) + len(subs) + 1} format=3]\n\n{ext}\n\n" + "\n\n".join(subs + nodes) + "\n"


CALM = {"arm_f": 16, "fore_f": 34, "gun": 22, "head": 4, "scarf_a": 6, "scarf_b": 10}
SIT = {"body": (7, 4, 24), "head": 10, "arm_f": 14, "fore_f": 34, "gun": 26, "arm_b": -8, "scarf_a": 6, "scarf_b": 10, "coat_l": 6, "coat_r": -8}


def main():
    os.makedirs(OUT, exist_ok=True)
    placed = save_textures()
    with open(os.path.join(ROOT, "scenes", "gunslinger_visuals.tscn"), "w", encoding="utf-8", newline="\n") as f:
        f.write(rig_scene(placed))
    box = (400, 360, "-185 -345 400 360")
    for name, im in zip(("gunslinger_merchant", "gunslinger_rest"), render([(*box, g(figure(p), filt="paint")) for p in (CALM, SIT)])):
        im.save(os.path.join(OUT, name + ".png"))


if __name__ == "__main__":
    main()
    print("rig ok")
