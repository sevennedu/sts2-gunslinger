"""Card portraits (1000x760), drawn like the game's: flat saturated backgrounds, ink shadows, one bright key light."""
import math
import random

import props as P
import painted
from gunslinger import BRASS, BRASS_D, BRASS_L, glove_on_gun, revolver
from svg import INK, circle, g, line, lit, pts, shape, star

W, H = 1000, 760
YEL, CYAN, PINK = "#ffe65c", "#7af6ff", "#ff7ad0"


def burst(dark, mid, light, cx=500, cy=380, n=18, seed=1):
    """Hand-cut light wedges from a focal point."""
    r = random.Random(seed)
    s = f'<rect x="-20" y="-20" width="1040" height="800" fill="{mid}"/>'
    a = r.uniform(0, 1)
    for i in range(n):
        a += 2 * math.pi / n
        w = r.uniform(.05, .13)
        s += f'<path d="{pts([(cx, cy), (cx + math.cos(a - w) * 1300, cy + math.sin(a - w) * 1300), (cx + math.cos(a + w) * 1300, cy + math.sin(a + w) * 1300)])}" fill="{dark}"/>'
    s += f'<path d="{star(cx, cy, 330, 210, 13, r, .18)}" fill="{light}"/>'
    return f'<g filter="url(#rough)">{s}</g>' + corners(dark)


def swirl(dark, mid, light, seed=1):
    """Smoky tongues rising across the picture."""
    r = random.Random(seed)
    s = f'<rect x="-20" y="-20" width="1040" height="800" fill="{mid}"/>'
    for layer, (c, k) in enumerate(((light, 1.0), (dark, .8))):
        for i in range(6):
            x, h, w = -60 + i * 200 + r.uniform(-60, 60), r.uniform(420, 760) * k, r.uniform(70, 130)
            s += (f'<path d="M{x},790 C{x - w},{790 - h * .3:.0f} {x + w * 1.4:.0f},{790 - h * .45:.0f} {x + w * .3:.0f},{790 - h * .7:.0f} C{x},{790 - h * .85:.0f} {x + w:.0f},{790 - h:.0f} {x + w * 1.7:.0f},{780 - h:.0f} '
                  f'C{x + w * 1.1:.0f},{790 - h * .8:.0f} {x + w * 1.9:.0f},{790 - h * .6:.0f} {x + w * 2.2:.0f},{790 - h * .35:.0f} C{x + w * 2.4:.0f},{790 - h * .2:.0f} {x + w * 1.8:.0f},790 {x + w * 1.8:.0f},790Z" fill="{c}"/>')
    return f'<g filter="url(#rough)">{s}</g>' + corners(dark)


def desert(sky, glow, far, near, sun=None, sx=500, sy=330, sr=170, seed=2):
    """Badlands: banded sky, sun, two rows of mesas, ground."""
    r = random.Random(seed)
    s = f'<rect x="-20" y="-20" width="1040" height="800" fill="{sky}"/>'
    s += f'<path d="{star(sx, sy, 620, 430, 15, r, .14)}" fill="{glow}" opacity=".55"/>' + f'<path d="{star(sx, sy, 400, 300, 13, r, .12)}" fill="{glow}"/>'
    if sun:
        s += circle(sx, sy, sr, sun)
    for c, base, hmin, hmax in ((far, 560, 90, 230), (near, 640, 40, 130)):
        x, d = -40, "M-40,800"
        while x < 1040:
            h, w = r.uniform(hmin, hmax), r.uniform(90, 190)
            d += f" L{x:.0f},{base:.0f} L{x + 24:.0f},{base - h:.0f} L{x + w - 30:.0f},{base - h + r.uniform(-14, 14):.0f} L{x + w:.0f},{base:.0f}"
            x += w + r.uniform(20, 120)
        s += f'<path d="{d} L1040,{base} L1040,800Z" fill="{c}"/>'
    return f'<g filter="url(#rough)">{s}</g>'


def corners(c):
    return f'<path d="M-10,-10 H1010 V770 H-10Z M70,30 C300,-14 700,-14 930,30 C1000,200 1000,560 930,730 C700,774 300,774 70,730 C0,560 0,200 70,30Z" fill="{c}" fill-rule="evenodd" opacity=".55"/>'


def sparks(seed, cx, cy, rad=430, n=16, colors=(YEL, "#fff6c8")):
    r, s = random.Random(seed), ""
    for _ in range(n):
        a, d, q = r.uniform(0, 6.3), r.uniform(.35, 1) * rad, r.uniform(6, 20)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * .8
        s += f'<path d="{pts([(x + math.cos(a + k) * q * m, y + math.sin(a + k) * q * m) for k, m in ((0, 1.6), (1.4, .7), (3.1, 1), (4.6, .8))])}" fill="{r.choice(colors)}"/>'
    return s


def trail(x, y, ang, length, w, colors):
    """Tapered bullet streak ending at (x, y)."""
    s = ""
    for k, c in zip((1, .62, .28), colors):
        s += f'<path d="M0,{-w * k} L{-length * (.6 + .4 * k):.0f},0 L0,{w * k}Z" fill="{c}"/>'
    return g(s, x, y, ang)


def gun(x, y, rot=0, s=2.2, flip=1, hand=True, light=YEL, fire=True, fl=1.0, metal=None, dx=-5):
    art = revolver(**({"metal": metal} if metal else {}), w=3.4) + (glove_on_gun(3.4) if hand else "")
    sleeve = shape("M24,86 L-40,60 L-190,20 L-230,150 L-60,176 L20,156Z", "#7a4a2e", [("M-240,110 L30,136 L30,190 L-240,190Z", "#42251f"), ("M-190,20 L24,86 L20,98 L-196,44Z", "#b0723f")], w=3.4) if hand else ""
    body = lit(g(sleeve + art, -150, -80), color=light, dx=dx, dy=4, shade=12)
    f = g(P.flash(random.Random(int(abs(x + y + rot)))), 172, -31, 0, fl, fl * 1.25) if fire else ""
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s},{s * flip})">{body}{f}</g>'


BIG = 1.25  # the painted stance is lower than the scenes were laid out for


def pose(name):
    """A painted pose standing on (0, 0)."""
    kx, cx, cy = painted.POSES[name]
    path = painted.cached(name)
    w, h = painted.Image.open(path).size
    k = kx * painted.UNIT * BIG
    return f'<image href="file:///{path.replace(chr(92), "/")}" x="{-cx * k:.1f}" y="{-cy * k:.1f}" width="{w * k:.1f}" height="{h * k:.1f}"/>'


MUZZLE = tuple(v * BIG for v in painted.place("fire", 1655, 664))


def hero(x, y, s=2, name="idle", light=YEL, dx=-3, flip=1, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s * flip},{s})">{lit(pose(name), color=light, dx=dx * flip, dy=2, shade=9, ink=.38)}</g>'


def silhouette(x, y, s, flip=1, name="idle", color=INK, edge=YEL, dx=-4):
    i = f"sil{x}{y}".replace(".", "_").replace("-", "m")
    f = (f'<filter id="{i}" x="-10%" y="-10%" width="120%" height="120%"><feFlood flood-color="{color}"/><feComposite in2="SourceAlpha" operator="in" result="s"/>'
         f'<feOffset in="SourceAlpha" dx="{dx}" dy="3" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feFlood flood-color="{edge}"/><feComposite in2="e" operator="in" result="l"/>'
         '<feMerge><feMergeNode in="s"/><feMergeNode in="l"/></feMerge></filter>')
    return f'{f}<g transform="translate({x},{y}) scale({s * flip},{s})"><g filter="url(#{i})">{pose(name)}</g></g>'


def face(x, y, s=1.0, light=YEL, dx=-5):
    """Close-up of the head and shoulders: the character's signature portrait. The hat is roughly 700 wide at s=1, chin at (0, 150)."""
    path = painted.cached("bust").replace(chr(92), "/")
    k = .8
    return f'<g transform="translate({x},{y}) scale({s})">{lit(f'<image href="file:///{path}" x="{-1960 * k}" y="{-560 * k}" width="{2688 * k}" height="{1512 * k}"/>', color=light, dx=dx, dy=5, shade=14, ink=.3)}</g>'


def obj(art, x, y, rot=0, s=1.0, light=YEL, dx=-6, shade=12):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{lit(art, color=light, dx=dx, dy=5, shade=shade)}</g>'


def fly(x, y, ang, s=1.0, colors=("#ff7a1e", "#ffd23e", "#fffbe0"), length=620, tip=None, light=YEL):
    """A round in flight with its streak."""
    kw = {"tip": tip} if tip else {}
    return trail(x, y, ang, length * s, 34 * s, colors) + obj(P.slug(**kw), x, y, ang, s, light=light, shade=8)


def ground(c, y=640):
    return f'<path d="M-10,{y} L180,{y - 18} L420,{y + 8} L700,{y - 14} L1010,{y + 6} L1010,780 L-10,780Z" fill="{c}" filter="url(#rough)"/>'


def swoosh(color, d, w=30, op=1):
    return f'<g opacity="{op}" filter="url(#rough)">{line(d, INK, w + 14)}{line(d, color, w)}{line(d, "#fffbe0", w * .3)}</g>'


R = random.Random
AIM, READY = "fire", "idle"
SIL = dict(zip(("body", "tip"), (P.SILVER, P.SILVER)))
GLD = dict(zip(("body", "tip"), (P.GOLD, P.GOLD)))
VENOM = {"body": ("#4aa03a", "#1e5a2a", "#a8e06a"), "tip": ("#c8f04a", "#6a9a1e", "#f4ffb0")}
FROST = {"body": ("#6ac0e8", "#2a6a9a", "#d0f4ff"), "tip": ("#d8f6ff", "#7ab8d8", "#ffffff")}
SHOCK = {"body": ("#7a5ae0", "#3a2a8a", "#c0a8ff"), "tip": ("#7af6ff", "#2a9ac0", "#ffffff")}
FIRE = {"body": ("#e8501e", "#8e1a14", "#ff9a5a"), "tip": ("#ffc23d", "#c86a1a", "#fff0a0")}


def flames(xs, y, h, w, seed=1, colors=None):
    r, kw = R(seed), {"colors": colors} if colors else {}
    return "".join(g(P.flame(h * r.uniform(.7, 1.2), w * r.uniform(.8, 1.2), lean=r.uniform(-30, 50), **kw), x, y) for x in xs)


def crate(x, y, s=1.0):
    a = shape("M-130,-110 L130,-118 L134,112 L-134,118Z", "#8d5230", [("M-140,40 L140,20 L140,130 L-140,130Z", "#512c22"), ("M-140,-120 L140,-120 L140,-88 L-140,-80Z", "#c08450")], w=8)
    a += line("M-118,-38 L122,-44 M-120,36 L124,30", INK, 6) + shape("M-126,-84 L-96,-108 L124,88 L98,110Z", "#a8683e", w=7)
    return obj(a, x, y, 0, s, light=CYAN, shade=16)


def speedloader():
    s = ""
    for i in range(6):
        a = math.radians(i * 60 - 30)
        s += circle(math.cos(a) * 95, math.sin(a) * 95, 44, BRASS, INK, 7) + circle(math.cos(a) * 95 - 5, math.sin(a) * 95 - 6, 30, BRASS_L) + circle(math.cos(a) * 95, math.sin(a) * 95, 17, "#c4673a", INK, 5)
    return circle(0, 0, 160, "#4a4552", INK, 9) + circle(-8, -8, 144, "#6a6474") + s + circle(0, 0, 40, "#b32a2c", INK, 8) + circle(-6, -8, 20, "#e0553c")


def muzzle():
    s = circle(0, 0, 250, "#4a4552", INK, 12) + shape("M-250,0 A250,250 0 0 1 120,-219 L70,-130 A148,148 0 0 0 -148,0Z", "#8d8792", w=0) + shape("M-190,-162 A250,250 0 0 1 20,-249 L16,-200 A200,200 0 0 0 -152,-130Z", "#d8d4e0", w=0)
    s += shape("M250,0 A250,250 0 0 1 -60,243 L-36,146 A150,150 0 0 0 150,0Z", "#26222c", w=0) + circle(0, 0, 150, "#0d080e", INK, 10)
    for i in range(6):
        s += g(shape("M150,-16 C120,-10 100,14 70,30 L82,44 C112,30 132,6 150,8Z", "#3a3440", w=0), rot=i * 60)
    return s + shape("M-26,-250 L-20,-330 L24,-330 L28,-250Z", BRASS, [("M4,-340 L30,-340 L30,-240 L4,-240Z", BRASS_D)], w=10)


def eye():
    a = shape("M-420,20 C-260,-190 160,-210 430,-10 C240,170 -220,190 -420,20Z", "#f6e2b8", [("M-430,-200 L440,-220 L440,-60 L-430,0Z", "#a86a4a")], w=14)
    a += circle(20, -14, 128, "#ff8a1e", INK, 12) + circle(20, -14, 104, "#ffc23d") + "".join(line(f"M{20 + math.cos(t) * 60:.0f},{-14 + math.sin(t) * 60:.0f} L{20 + math.cos(t) * 100:.0f},{-14 + math.sin(t) * 100:.0f}", "#e0651a", 7) for t in [i * .45 for i in range(14)])
    a += circle(20, -14, 52, INK) + circle(-14, -52, 20, "#fffbe0")
    return a + shape("M-470,40 C-300,-250 180,-280 470,-30 L480,-400 L-480,-400Z", "#1d121b", w=0) + shape("M-430,24 C-220,230 250,200 440,-8 L480,420 L-480,420Z", "#5c3436", [("M100,140 L480,-20 L480,420 L160,420Z", "#8d5a42")], w=0) + line("M-420,20 C-260,-190 160,-210 430,-10 C240,170 -220,190 -420,20Z", INK, 16)


def fuse(d, x, y):
    return line(d, INK, 22) + line(d, "#d8c090", 12) + g(P.flash(R(8)), x, y, s=.75)


def strap():
    s = shape("M-640,-90 L640,-90 L640,90 L-640,90Z", "#7a4a2c", [("M-640,30 L640,30 L640,90 L-640,90Z", "#46281e"), ("M-640,-90 L640,-90 L640,-66 L-640,-66Z", "#a8683e")], w=9)
    s += line("M-640,-76 L640,-76 M-640,76 L640,76", "#e0b070", 4, extra='stroke-dasharray="16 12"')
    for i in range(-5, 6):
        s += g(P.bullet(w=6), i * 112, -10, -90, 1.15) + shape(f"M{i * 112 - 44},4 L{i * 112 + 44},4 L{i * 112 + 44},52 L{i * 112 - 44},52Z", "#8d5630", [(f"M{i * 112 - 44},30 L{i * 112 + 44},30 L{i * 112 + 44},54 L{i * 112 - 44},54Z", "#46281e")], w=7)
    return s


def bolt(x, y, s=1.0, rot=0):
    d = "M0,0 L70,0 L20,150 L96,140 L-60,420 L-10,210 L-84,220Z"
    return g(shape(d, "#7af6ff", [("M10,0 L48,0 L-2,170 L62,164 L-40,350 L10,190 L-62,200Z", "#ffffff")], w=9), x, y, rot, s)


def barrels():
    s = shape("M-250,-90 L-90,-110 L-90,110 L-250,90Z", "#8a5a2a", [("M-260,20 L-80,20 L-80,120 L-260,110Z", "#4c2e1c")], w=9)
    for y in (-78, -39, 0, 39, 78):
        s += shape(f"M-90,{y - 19} L230,{y - 19} L230,{y + 19} L-90,{y + 19}Z", "#6a7488", [(f"M-90,{y + 3} L230,{y + 3} L230,{y + 20} L-90,{y + 20}Z", "#3a4256")], w=7) + circle(230, y, 11, "#140c10")
    for x in (-60, 150):
        s += shape(f"M{x},-112 L{x + 34},-112 L{x + 34},112 L{x},112Z", BRASS, [(f"M{x + 18},-112 L{x + 36},-112 L{x + 36},112 L{x + 18},112Z", BRASS_D)], w=8)
    return s + line("M-250,30 L-310,30 L-310,110", INK, 26) + line("M-250,30 L-310,30 L-310,110", BRASS, 13) + circle(-310, 118, 22, "#b32a2c", INK, 7)


def bigsun(x, y, r, rng, c=("#ffb52e", "#ffe98a", "#fffbe0")):
    return f'<g filter="url(#rough)"><path d="{star(x, y, r * 1.55, r * 1.12, 17, rng, .1)}" fill="{c[0]}"/>{circle(x, y, r, c[1])}{circle(x - r * .1, y - r * .1, r * .8, c[2])}</g>'


CARDS = {
    "gun_strike": lambda: burst("#7a1420", "#c8321e", "#ff7a2a", 640, 330, seed=1) + sparks(1, 760, 300) + gun(430, 430, -9, 2.05),
    "take_cover": lambda: swirl("#10264a", "#1f4d86", "#3a86c4", 2) + ground("#0c1b36", 620) + hero(430, 720, 1.75, READY, CYAN) + crate(600, 590, 1.25) + crate(330, 640, .95) + fly(810, 300, 200, .8, length=400) + g(P.flash(R(3)), 730, 470, s=.7),
    "fan_shot": lambda: burst("#3a1460", "#6d2aa0", "#b04ae0", 300, 520, seed=3) + gun(270, 560, -28, 1.75, fl=1.2) + fly(800, 215, -28, 1.25, length=560) + sparks(3, 640, 300, 360),
    "quick_reload": lambda: burst("#0c4a50", "#138a86", "#4ad0b0", 560, 400, seed=4) + obj(P.cylinder(4), 590, 420, 0, 2.3) + obj(P.bullet(), 190, 170, 38, 1.35) + obj(P.bullet(), 160, 420, 6, 1.35) + obj(P.bullet(), 250, 640, -32, 1.35) + swoosh(YEL, "M690,130 A300,300 0 0 1 880,360", 22),
    "hair_trigger": lambda: burst("#4a1a80", "#7a2ad0", "#c070ff", 520, 420, seed=5) + gun(520, 340, 0, 3.1, fire=False, light=CYAN) + swoosh(CYAN, "M560,520 L640,600 L600,630 L720,730", 16) + swoosh(CYAN, "M430,560 L380,650 L430,670 L360,750", 14) + sparks(5, 540, 520, 380, colors=(CYAN, "#ffffff")),
    "double_tap": lambda: swirl("#6a1212", "#b8281e", "#e8562a", 6) + fly(760, 250, -6, 1.75, length=520) + fly(610, 500, -6, 1.75, length=520) + g(P.flash(R(2)), 60, 330, s=1.2) + g(P.flash(R(7)), 30, 570, s=1.2),
    "warning_shot": lambda: desert("#141c4a", "#27408a", "#0e1636", "#080c22", "#dfe8ff", 700, 230, 90, seed=7) + gun(400, 560, -74, 1.8, fl=1.1, light="#bcd4ff") + sparks(7, 480, 150, 260),
    "spin_cylinder": lambda: burst("#17481c", "#2f8a2a", "#8cd02e", 500, 380, seed=8) + obj(P.cylinder(6, last="#ff5a1e", rot=17), 500, 380, 0, 2.55) + swoosh("#f4ff9a", "M160,250 A370,350 0 0 1 480,40", 26) + swoosh("#f4ff9a", "M840,510 A370,350 0 0 1 520,720", 26),
    "combat_roll": lambda: burst("#123a5c", "#1f78a8", "#58c8e8", 480, 400, seed=9) + swoosh(CYAN, "M130,520 C120,180 420,30 700,120", 34, .9) + hero(470, 670, 1.6, "hurt", rot=-24, light="#fff6b0") + swoosh(CYAN, "M880,250 C930,500 760,690 480,700", 34, .9),
    "ricochet_shot": lambda: swirl("#4a3208", "#8a6410", "#c89a1e", 10) + shape("M-20,560 L420,600 L560,780 L-20,780Z", "#4a4552", [("M-20,560 L420,600 L440,626 L-20,590Z", "#a9a4b4")], w=9) + shape("M560,-20 L1020,-20 L1020,170 L700,110Z", "#4a4552", [("M600,60 L1020,150 L1020,180 L690,120Z", "#a9a4b4")], w=9)
        + trail(330, 580, 52, 720, 24, ("#ff7a1e", "#ffd23e", "#fffbe0")) + trail(740, 120, -48, 620, 28, ("#ff7a1e", "#ffd23e", "#fffbe0")) + g(P.flash(R(4)), 330, 580, s=1.1) + g(P.flash(R(6)), 740, 122, s=1.0) + fly(880, 420, 65, 1.35, length=330),
    "deadeye_mark": lambda: burst("#4a0a14", "#8e1420", "#d8302a", seed=11) + f'<g transform="translate(490,390)">{eye()}</g>' + g(P.crosshair(200, "#ff4a3a", 16), 510, 376),
    "buckshot": lambda: burst("#7a2a08", "#d0581a", "#ffa03a", 60, 420, seed=12) + "".join(fly(560 + k * 60 + (i % 2) * 130, 400 + (i - 3) * 104, (i - 3) * 9, .62, length=720) for i, k in enumerate((0, 2, 4, 3, 4, 2, 0))) + g(P.flash(R(9)), 40, 410, s=2.0),
    "speedloader": lambda: burst("#5c2a08", "#a8601a", "#f0a83a", 500, 380, seed=13) + obj(speedloader(), 500, 385, 12, 1.6) + swoosh(YEL, "M150,130 L300,230", 18) + swoosh(YEL, "M850,130 L700,230", 18) + sparks(13, 500, 380),
    "pistol_whip": lambda: burst("#2a1650", "#50308e", "#8a5ad0", 690, 300, seed=14) + swoosh("#e0c8ff", "M120,120 C330,40 560,80 660,250", 46, .8) + f'<g transform="translate(400,440) rotate(208) scale(1.9,-1.9)">{lit(g(revolver(w=3.6), -150, -80), dx=5, dy=-4, shade=12)}</g>' + g(P.flash(R(12), ("#ff3a5a", "#ffb0d0", "#ffffff")), 720, 300, s=1.6),
    "silver_bullets": lambda: swirl("#14204a", "#28508e", "#5a9ad0", 15) + "".join(obj(P.bullet(w=5, **SIL), 260 + i * 240, 420 - (i % 2) * 70, -90, 2.0, light="#ffffff") for i in range(3)) + sparks(15, 500, 330, 440, 18, ("#ffffff", CYAN)),
    "dragons_breath": lambda: burst("#5a0a08", "#a81a10", "#e84a1a", 700, 330, seed=16) + "".join(g(P.flame(620 * k, 250 * k, lean=-40), 360, 356 + o, 84 + a) for k, o, a in ((1.05, 20, 8), (1, -10, -9), (.8, 0, 0))) + gun(210, 430, -4, 1.7, fire=False) + sparks(16, 720, 300, 340),
    "showdown": lambda: desert("#c84a1a", "#ff9a2e", "#7a2418", "#2a0c14", "#fff0a0", 500, 360, 150, seed=17) + silhouette(215, 730, 1.55, name=READY) + silhouette(800, 700, 1.15, flip=-1, name=READY, dx=5),
    "smoke_bomb": lambda: swirl("#1c1a30", "#38365a", "#5a5884", 18) + hero(520, 730, 1.7, AIM, light="#c8d0ff") + "".join(obj(P.puff(R(i), 105), x, y, i * 40, z, light="#ffffff", shade=6) for i, (x, y, z) in enumerate(((150, 640, 1.5), (330, 700, 1.3), (800, 660, 1.6), (640, 740, 1.2), (940, 500, 1.2), (70, 420, 1.1), (180, 210, .8), (870, 250, .8)))),
    "quick_draw": lambda: burst("#6a4a08", "#c8921a", "#ffd84a", 520, 300, seed=19) + shape("M60,790 L120,520 C200,470 330,480 380,540 L350,790Z", "#5a3222", [("M40,800 L120,500 L190,500 L150,800Z", "#2f1916"), ("M320,500 L390,540 L350,800 L300,800Z", "#96603a")], w=9) + swoosh("#fff6c8", "M250,560 C260,330 380,220 560,190", 40, .85) + swoosh("#fff6c8", "M330,640 C400,460 480,380 600,350", 24, .85) + gun(640, 330, -14, 1.85, fire=False),
    "bandolier_card": lambda: swirl("#3a1a10", "#6e3418", "#a85a26", 20) + obj(strap(), 500, 370, 24, 1.12) + obj(strap(), 500, 390, -24, 1.12),
    "iron_grit_card": lambda: burst("#142a4a", "#2a5a8e", "#5aa0d8", seed=21) + obj(P.badge(dent=True), 500, 390, -8, 2.35, shade=16) + sparks(21, 520, 390, 460),
    "trick_shot": lambda: burst("#3a0e58", "#7a1ea0", "#d04ad8", 560, 330, seed=22) + trail(910, 190, -22, 1060, 26, ("#ff4ab0", "#ffb0e0", "#ffffff")) + obj(P.coin(hole=True), 540, 330, -14, 2.3) + obj(P.slug(), 890, 196, -22, 1.2) + sparks(22, 590, 310, 420, 18, (YEL, PINK)),
    "fan_the_hammer": lambda: burst("#6a0a14", "#b81a1a", "#ff5a1e", 640, 300, 24, seed=23) + g(P.flash(R(4)), 820, 180, s=1.2) + g(P.flash(R(5)), 850, 480, s=1.0) + fly(930, 90, -22, .9, length=380) + fly(950, 330, -4, .9, length=380) + fly(910, 610, 18, .9, length=380) + gun(400, 440, -6, 1.95, fl=1.2) + swoosh(YEL, "M60,300 C70,190 150,130 250,140", 22) + swoosh(YEL, "M110,350 C120,250 170,200 250,200", 14),
    "high_noon": lambda: desert("#e0701a", "#ffb52e", "#a83a1a", "#3a1014", None, 500, 270, seed=24) + bigsun(500, 270, 225, R(24)) + line("M500,270 L500,90", INK, 18) + line("M500,270 L500,150", INK, 30) + "".join(line(f"M{500 + math.sin(math.radians(a)) * 190:.0f},{270 - math.cos(math.radians(a)) * 190:.0f} L{500 + math.sin(math.radians(a)) * 212:.0f},{270 - math.cos(math.radians(a)) * 212:.0f}", INK, 11) for a in range(30, 360, 30)) + silhouette(500, 750, 1.35, name=READY, edge="#ff9a2e"),
    "russian_roulette": lambda: swirl("#1c060e", "#4a0c1c", "#7e1424", 25) + obj(P.cylinder(1, metal=("#6a5a66", "#2e2230", "#b8a8b4"), last="#ff2a1e"), 500, 385, -60, 2.9, light="#ff4a3a", dx=-5) + circle(412, 231, 120, "#ff2a1e", extra='filter="url(#blur30)" opacity=".5"'),
    "gunslinger_form": lambda: burst("#8a3a08", "#e0861a", "#ffd23e", 500, 340, 26, seed=26) + g(P.cylinder(6, metal=("#ffd23e", "#f0a020", "#fff6b0"), last="#ff5a1e"), 500, 330, 10, 3.1, op=.75) + hero(490, 745, 2.0, "power", light="#fffbe0"),
    "point_blank": lambda: burst("#5a1020", "#b02a2a", "#ff6a3a", 500, 420, 22, seed=27) + obj(muzzle(), 500, 430, 0, 1.12, light=YEL, dx=-9, shade=20) + circle(500, 430, 80, "#ff8a1e", extra='filter="url(#blur30)"') + circle(500, 430, 34, "#fff6b0", extra='filter="url(#blur12)"'),
    "tracer_round": lambda: swirl("#0c3a2a", "#157a50", "#3ac070", 28) + swoosh("#7aff9a", "M-20,690 C260,640 430,470 690,300", 40) + fly(740, 268, -33, 1.75, ("#28e070", "#a8ffb0", "#ffffff"), 420) + g(P.crosshair(120, "#c8ffb0", 12), 790, 232),
    "powder_keg": lambda: burst("#5a1a08", "#a83a14", "#ff8a2a", 560, 250, seed=29) + ground("#2a0e14", 660) + obj(P.keg(), 460, 460, -4, 1.75, shade=18) + fuse("M470,250 C480,150 560,200 620,150 C660,120 640,90 690,80", 700, 84),
    "dry_fire": lambda: swirl("#14303a", "#28606a", "#4a9a9a", 30) + gun(470, 330, 4, 2.0, fire=False, light="#d8fff4") + g(P.puff(R(3), 50), 842, 300, op=.9) + "".join(obj(P.casing(), x, y, r, 1.15, light="#fff6c8", shade=8) for x, y, r in ((250, 620, 24), (480, 680, -40), (700, 610, 68), (860, 700, 10))),
    "triple_burst": lambda: burst("#6a2408", "#c4501a", "#ffa02e", 60, 380, seed=31) + fly(560, 190, 0, 1.6, length=520) + fly(860, 385, 0, 1.6, length=760) + fly(620, 580, 0, 1.6, length=560) + sparks(31, 620, 380),
    "dead_or_alive": lambda: swirl("#3a1418", "#7a2a1e", "#b8562a", 32) + obj(P.poster(g(face(0, 0, .235), 6, 20), holes=((-94, -30), (70, 110))), 470, 385, -6, 1.68, light="#fff6c8", shade=10) + obj(P.badge(), 850, 610, 14, 1.0),
    "explosive_shell": lambda: burst("#6a0c08", "#c8301a", "#ff7a1e", 520, 360, 24, seed=33) + f'<path d="{star(520, 360, 430, 250, 15, R(3), .2)}" fill="{INK}"/>' + g(P.flash(R(13), n=13), 520, 360, s=2.7) + "".join(shape(star(520 + math.cos(a) * 370, 360 + math.sin(a) * 290, 44, 22, 4, R(i), .3), "#4a4552", w=7) for i, a in enumerate((.4, 1.3, 2.4, 3.5, 4.4, 5.6))),
    "covering_fire": lambda: burst("#0e2e5a", "#1c5aa8", "#4aa0f0", 320, 420, seed=34) + "".join(fly(930, y, a, .7, length=560) for y, a in ((150, -14), (330, -4), (520, 6))) + hero(300, 740, 1.95, AIM, light=CYAN) + g(P.flash(R(6)), 300 + 1.95 * MUZZLE[0], 740 + 1.95 * MUZZLE[1], s=.9) + ground("#0a1c3a", 715),
    "scavenge": lambda: swirl("#2e2410", "#5a481c", "#8e7830", 35) + ground("#1c140e", 600) + "".join(obj(P.casing(), x, y, r, 1.3, light="#fff6c8", shade=8) for x, y, r in ((140, 660, 12), (620, 690, -18), (810, 650, 40), (360, 700, -60))) + obj(P.bullet(), 400, 560, -20, 1.55) + obj(P.glove_open(), 560, 430, 0, 2.0, light="#ffe0a0"),
    "powder_trail": lambda: burst("#2a0e3c", "#5c1e5e", "#a83a5a", 760, 400, seed=36) + ground("#170a20", 590) + f'<path d="M-20,690 C200,640 260,740 460,690 C600,655 640,640 760,650 L780,690 C640,690 600,712 480,740 C300,790 180,700 -20,760Z" fill="{INK}"/>' + obj(P.keg(), 800, 440, 6, 1.5, shade=18)
        + flames((20, 110, 200, 300, 390), 740, 400, 150, 4) + flames((60, 250, 440, 500), 750, 210, 90, 6) + g(P.flash(R(4)), 540, 690, s=.9) + sparks(36, 420, 420, 420, 20, ("#ff8a2a", YEL)),
    "twin_pistols": lambda: burst("#5a0e3a", "#a81e5a", "#ff5a7a", 500, 330, seed=37) + f'<g transform="translate(1000,0) scale(-1,1)">{gun(395, 470, -34, 1.75, dx=5, hand=False, fl=.9)}</g>' + gun(395, 470, -34, 1.75, hand=False, fl=.9) + sparks(37, 500, 250, 420),
    "dead_mans_hand": lambda: swirl("#0e2a1c", "#17583a", "#2e8a54", 38) + "".join(obj(P.playing_card(k, u), 500 + math.sin(math.radians(a)) * 560, 940 - math.cos(math.radians(a)) * 560, a, 1.55, light="#fffbe0", shade=9) for k, u, a in (("8", "club", -27), ("8", "spade", -10), ("A", "club", 7), ("A", "spade", 24))) + obj(P.bullet(), 500, 640, -18, 1.8),
    "desperado": lambda: burst("#2a060e", "#7e1020", "#d8262a", 520, 330, 20, seed=39) + face(480, 400, 1.02, light="#ff8a3a"),
    "hellfire": lambda: burst("#3a0608", "#8e140e", "#e8401a", 500, 360, seed=40) + flames(range(40, 1000, 130), 780, 620, 210, 5, ("#8e0c14", "#d8301a", "#ff7a1e", "#ffb52e")) + silhouette(500, 740, 1.75, name=AIM, edge="#ffd23e") + flames((60, 230, 420, 610, 800, 950), 800, 300, 170, 9),
    "final_verdict": lambda: burst("#4a2a08", "#a8701a", "#ffe08a", 520, 380, 28, seed=41) + trail(660, 300, -30, 900, 80, ("#ff8a1e", "#ffd23e", "#fffbe0")) + obj(P.bullet(w=4, **GLD), 610, 330, -30, 3.0, light="#ffffff", shade=8) + sparks(41, 600, 330, 460, 22),
    "venom_rounds": lambda: swirl("#10301a", "#1e6a2a", "#6ac02e", 42) + "".join(obj(P.bullet(w=5, **VENOM), 270 + i * 230, 400 - (i % 2) * 60, -90, 1.95, light="#f4ffb0") for i in range(3)) + "".join(shape(f"M{x},{y} C{x - r},{y + r * 1.6} {x + r},{y + r * 1.6} {x},{y}Z", "#a8f02e", w=7) for x, y, r in ((270, 600, 34), (505, 560, 26), (730, 610, 38), (610, 660, 20))) + sparks(42, 500, 360, 440, 16, ("#d8ff7a", "#8ae02e")),
    "cryo_rounds": lambda: burst("#123a6a", "#2a80b8", "#a0e8ff", 500, 380, 24, seed=43) + "".join(shape(star(x, y, r, r * .24, 6, R(i), .02), "#e8fbff", w=6) for i, (x, y, r) in enumerate(((160, 170, 92), (850, 200, 110), (840, 620, 80), (190, 620, 70)))) + obj(P.bullet(w=4, **FROST), 500, 400, -62, 2.9, light="#ffffff", shade=8) + "".join(shape(f"M{x},{y} l{w},0 l{-w / 2},{h}Z", "#c8f4ff", w=6) for x, y, w, h in ((400, 600, 44, 110), (450, 620, 34, 76), (350, 570, 34, 70))) + sparks(43, 500, 380, 460, 18, ("#ffffff", CYAN)),
    "storm_rounds": lambda: swirl("#161238", "#342a78", "#6a58c8", 44) + bolt(520, -20, 1.5) + bolt(180, 20, .9, 14) + bolt(850, 0, 1.0, -12) + gun(420, 590, -58, 1.6, fire=False, light=CYAN) + g(P.flash(R(11), (CYAN, "#d8fcff", "#ffffff")), 600, 300, s=1.1) + sparks(44, 600, 300, 360, 18, (CYAN, "#ffffff")),
    "quick_fingers": lambda: burst("#0e4a44", "#1e9a80", "#7af0b8", 520, 400, 22, seed=45) + "".join(f'<g opacity="{o}">{obj(P.glove_open(), x, y, a, 1.7, light="#fff6b0")}</g>' for x, y, a, o in ((250, 460, -34, .35), (360, 430, -18, .6))) + obj(P.glove_open(), 520, 420, 0, 2.05, light="#fff6b0") + "".join(obj(P.bullet(), x, y, a, .95) for x, y, a in ((800, 180, 30), (860, 370, 80), (800, 560, 130), (640, 130, -10))) + swoosh(YEL, "M610,150 C760,100 900,240 890,420", 16),
    "concentrated_fire": lambda: burst("#5a0a0a", "#c02a14", "#ffb02e", 800, 380, 30, seed=46) + "".join(trail(790, 380 + o * .12, a, 980, 30, ("#ff5a1e", "#ffd23e", "#fffbe0")) for o, a in ((-90, 24), (-40, 12), (0, 0), (40, -12), (90, -24))) + g(P.crosshair(150, "#fffbe0", 15), 800, 380) + g(P.flash(R(14)), 800, 380, s=1.5),
    "hail_of_bullets": lambda: swirl("#20283a", "#485878", "#8898b8", 47) + "".join(fly(x, y, 64, z, length=330) for x, y, z in ((150, 330, .75), (330, 560, .95), (400, 220, .7), (560, 470, 1.05), (640, 180, .7), (760, 640, 1.0), (840, 350, .85), (950, 540, .75), (120, 660, .7))),
    "sweeping_fire": lambda: desert("#a83018", "#ff8a2e", "#5a1a1c", "#22080e", None, 560, 420, seed=48) + swoosh("#ffd23e", "M330,470 C520,250 800,240 1010,330", 54, .9) + "".join(fly(x, y, a, .62, length=460) for x, y, a in ((640, 190, -28), (820, 260, -16), (900, 400, -4), (840, 540, 10))) + hero(240, 740, 1.75, AIM) + g(P.flash(R(6)), 240 + 1.75 * MUZZLE[0], 740 + 1.75 * MUZZLE[1], s=.9),
    "heavy_caliber": lambda: burst("#3a1a08", "#8a4a14", "#f0a02e", 500, 400, 20, seed=49) + ground("#24100a", 640) + obj(P.bullet(w=3.4), 500, 370, -90, 3.6, shade=10) + "".join(obj(P.bullet(), x, 610, -90, .8, shade=8) for x in (190, 280, 730, 820)) + sparks(49, 500, 300, 460, 20),
    "kneecap": lambda: burst("#3a0e2a", "#8a1e4a", "#f05a6a", 640, 520, 20, seed=50) + silhouette(650, 730, 1.95, flip=-1, name="hurt", edge="#ffb0c0", dx=5) + fly(560, 600, 6, 1.2, length=560) + g(P.flash(R(8), ("#ff2a4a", "#ffb03a", "#ffffff")), 640, 610, s=.95) + sparks(50, 640, 560, 330, 14, ("#ffd0a0", YEL)),
    "four_of_a_kind": lambda: burst("#0e3a2a", "#1e7a4a", "#6ad08a", 500, 380, seed=51) + "".join(obj(P.playing_card("A", u), 500 + math.sin(math.radians(a)) * 600, 960 - math.cos(math.radians(a)) * 600, a, 1.5, light="#fffbe0", shade=9) + circle(500 + math.sin(math.radians(a)) * 640, 960 - math.cos(math.radians(a)) * 640, 24, "#140c10") for u, a in (("club", -30), ("spade", -10), ("club", 10), ("spade", 30))) + "".join(fly(300 + i * 160, 650, -8, .5, length=260) for i in range(4)),
    "hand_cannon": lambda: burst("#4a0a08", "#b8280e", "#ffc02e", 760, 330, 26, seed=52) + g(P.flash(R(13), n=13), 840, 285, s=2.6) + gun(330, 440, -8, 2.7, fire=False) + sparks(52, 780, 300, 420, 26),
    "lead_storm": lambda: swirl("#2a0a10", "#6e1a1a", "#c8481e", 53) + "".join(fly(500 + math.cos(a) * d, 390 + math.sin(a) * d * .8, math.degrees(a), .72, length=260) for a, d in [(i * math.pi / 6 + .15, 330 + (i % 2) * 90) for i in range(12)]) + hero(490, 690, 1.5, AIM, light="#ffd23e") + g(P.flash(R(5)), 490 + 1.5 * MUZZLE[0], 690 + 1.5 * MUZZLE[1], s=.75),
    "wall_of_lead": lambda: burst("#142238", "#34507a", "#8ab0d8", 500, 340, seed=54) + "".join(obj(P.bullet(w=5, **SIL), 110 + i * 130 - (r % 2) * 60, 640 - r * 190, -90, 1.15, light="#ffffff", shade=8) for r in range(3) for i in range(8)) + fly(250, 200, 24, .8, length=300) + g(P.flash(R(9)), 300, 226, s=.8),
    "spent_brass": lambda: burst("#4a3008", "#a8781a", "#ffe07a", 500, 300, 22, seed=55) + "".join(obj(P.casing(), x, y, r, z, light="#fffbe0", shade=8) for x, y, r, z in ((170, 640, 20, 1.5), (390, 670, -34, 1.6), (620, 650, 60, 1.6), (840, 660, 8, 1.5), (290, 560, 80, 1.4), (510, 550, -12, 1.5), (730, 560, 36, 1.4), (400, 440, 50, 1.3), (620, 430, -40, 1.3), (510, 310, 10, 1.3))) + obj(P.badge(), 510, 330, 6, 1.15) + sparks(55, 500, 260, 420, 18),
    "eject_shells": lambda: burst("#2a1a4a", "#5a3a9a", "#b08af0", 420, 500, seed=56) + gun(380, 540, -40, 1.7, fire=False, hand=True) + "".join(obj(P.casing(), x, y, r, 1.35, light="#fff6c8", shade=8) for x, y, r in ((330, 210, -60), (520, 130, 20), (180, 330, 40), (720, 170, 70))) + swoosh("#fff6c8", "M330,420 C340,250 470,110 700,90", 16, .8),
    "gatling": lambda: burst("#38140a", "#8a3a14", "#f08a2a", 640, 350, 24, seed=57) + obj(barrels(), 470, 390, -6, 1.75, shade=16) + g(P.flash(R(4)), 850, 240, s=1.0) + g(P.flash(R(5)), 880, 350, s=1.25) + g(P.flash(R(7)), 850, 460, s=.9) + "".join(obj(P.casing(), x, y, r, .9, shade=7) for x, y, r in ((330, 660, 20), (460, 690, -40), (580, 650, 66))),
    "lead_frenzy": lambda: burst("#4a0e4a", "#a81e6a", "#ff7a5a", 500, 380, 26, seed=58) + face(500, 400, .92, light="#ff9ad0") + "".join(fly(x, y, a, .7, length=380) for x, y, a in ((250, 130, -150), (770, 140, -30), (180, 620, 150), (840, 610, 30))),
    "ammo_crate": lambda: swirl("#1c2a14", "#3e5a24", "#7a9a3a", 59) + ground("#121a0c", 620) + "".join(obj(P.bullet(), 260 + i * 80, 330 - (i * 37 % 60), -90 + (i % 3 - 1) * 9, 1.25) for i in range(7)) + crate(500, 540, 2.3) + obj(P.bullet(), 500, 560, 0, .95, shade=8),
    "hold_the_line": lambda: desert("#1e3a6a", "#4a90c8", "#14264a", "#0a142c", "#e8f8ff", 700, 230, 80, seed=60) + hero(470, 700, 1.8, AIM, light=CYAN) + "".join(crate(x, y, z) for x, y, z in ((210, 660, 1.0), (440, 690, .95), (680, 670, 1.05), (890, 700, .9))),
    "count_the_rounds": lambda: burst("#123a4a", "#1e7a90", "#6ad8e0", 500, 380, seed=61) + obj(P.glove_open(), 500, 570, 0, 1.9, light="#fff6b0") + "".join(obj(P.bullet(), 170 + i * 132, 190 + abs(i - 2.5) * 26, -90, 1.0) for i in range(6)) + sparks(61, 500, 230, 440, 14),
    "light_the_fuse": lambda: burst("#2a0a08", "#8a2a0e", "#ff9a2e", 660, 300, 22, seed=62) + "".join(obj(shape("M-44,-150 L44,-150 L44,150 L-44,150Z", "#d8301e", [("M4,-160 L60,-160 L60,160 L4,160Z", "#8e141a"), ("M-50,-60 L50,-60 L50,-20 L-50,-20Z", "#f0d8a0"), ("M-50,60 L50,60 L50,90 L-50,90Z", "#f0d8a0")], w=8), 330 + i * 100, 500 - (i % 2) * 24, -8 + i * 6, 1.3) for i in range(3)) + fuse("M460,310 C470,200 560,250 620,190 C660,150 690,170 730,140", 740, 140) + sparks(62, 740, 140, 260, 18),
    "bounty_hunter": lambda: desert("#6a1a2a", "#e05a3a", "#3a0e20", "#1a060e", "#ffe0a0", 740, 260, 120, seed=63) + "".join(obj(P.poster(g(face(0, 0, .235), 6, 20), holes=h), x, y, a, 1.0, light="#fff6c8", shade=9) for x, y, a, h in ((640, 300, 8, ((40, 60),)), (840, 450, -7, ()))) + silhouette(290, 750, 1.95, name=READY, edge="#ffb03a"),
    "alchemist_belt": lambda: swirl("#26123e", "#5a2a7a", "#a85ab8", 64) + obj(strap(), 500, 560, -5, 1.05) + "".join(obj(P.bullet(w=5, **kw), 150 + i * 175, 300 + abs(i - 2) * 26, -90, 1.55, light="#ffffff", shade=8) for i, kw in enumerate((SIL, FIRE, VENOM, FROST, SHOCK))) + sparks(64, 500, 260, 460, 22, (YEL, CYAN, PINK)),
    "black_coffee": lambda: desert("#141c3e", "#2e3a72", "#1a1430", "#0c0a18", "#fff4c8", 800, 150, 60, seed=67) + flames((130, 230, 330), 760, 330, 130, 5) + obj(P.mug(), 590, 470, -4, 1.9, light="#ffb03a", shade=14) + "".join(swoosh("#e8e4f4", f"M{x},250 C{x - 60},190 {x + 60},130 {x},50", 20, .7) for x in (490, 570, 650)) + sparks(67, 300, 420, 260, 14, ("#ff8a2a", YEL)),
    "burn_powder": lambda: burst("#2a0e08", "#a8380e", "#ffc02e", 500, 330, 24, seed=68) + ground("#1c0a08", 650) + flames((330, 430, 520, 610, 690), 640, 430, 190, 6) + obj(P.bullet(), 300, 640, -160, 1.7) + obj(P.casing(), 720, 660, 24, 1.8, light="#fff6c8", shade=8) + "".join(circle(x, y, r, INK) for x, y, r in ((420, 660, 26), (500, 680, 32), (590, 664, 24), (460, 700, 20), (560, 706, 22))) + sparks(68, 510, 260, 420, 24, (YEL, "#ff8a2a", "#fff6c8")),
    "hot_barrel": lambda: swirl("#2a0a14", "#6a1a1e", "#c8481e", 69) + g(P.flash(R(6), ("#c82a0e", "#ff7a1e", "#ffd23e")), 640, 330, s=2.2, op=.8) + gun(400, 500, -20, 2.5, fire=False, light="#ff7a1e", metal=("#d8481e", "#7a1a1e", "#ffc05a", "#4a0e16")) + "".join(swoosh("#ffe8d0", f"M{x},{y} C{x - 50},{y - 60} {x + 50},{y - 110} {x},{y - 180}", 18, .6) for x, y in ((560, 260), (680, 220), (790, 190))) + sparks(69, 700, 250, 340, 20, ("#ff8a2a", YEL)),
    "gold_rush": lambda: burst("#4a2408", "#b8721a", "#ffe07a", 500, 330, 26, seed=70) + ground("#2a1408", 650) + "".join(obj(P.coin(), x, y, a, z, light="#fffbe0", shade=8) for x, y, a, z in ((200, 680, 10, 1.0), (350, 640, -20, 1.1), (520, 690, 14, 1.15), (690, 640, -8, 1.1), (830, 690, 24, 1.0), (430, 540, 8, 1.0), (610, 530, -16, 1.0))) + obj(P.badge(), 520, 330, -6, 1.7, light="#fffbe0", shade=14) + sparks(70, 510, 330, 440, 28, (YEL, "#fffbe0", "#ff9a2e")),
    "collect_bounty": lambda: burst("#1a3a12", "#4a8a1e", "#d8e04a", 500, 400, 24, seed=65) + obj(P.poster(g(face(0, 0, .235), 6, 20), holes=((-20, -10), (50, 60), (-70, 80))), 370, 360, -10, 1.45, light="#fff6c8", shade=10) + "".join(obj(P.coin(), x, y, a, z, light="#fffbe0", shade=8) for x, y, a, z in ((700, 560, 10, 1.15), (850, 430, -20, .8), (610, 680, 30, .8), (840, 660, 0, .95), (720, 260, 16, .6))) + sparks(65, 720, 480, 340, 16),
    "overturned_table": lambda: swirl("#2a160e", "#5e3420", "#a8683a", 66) + ground("#180c0a", 650) + hero(500, 690, 1.6, AIM, light=YEL) + obj(shape("M-300,-150 L280,-170 L310,130 L-290,150Z", "#8d5230", [("M-300,60 L320,30 L320,160 L-300,170Z", "#512c22"), ("M-310,-160 L300,-180 L300,-140 L-300,-116Z", "#c08450")], w=9) + line("M-290,-50 L300,-68 M-294,50 L304,30", INK, 6) + circle(-130, -20, 20, "#1a0d10") + circle(90, 70, 17, "#1a0d10") + circle(170, -80, 18, "#1a0d10"), 520, 560, -4, 1.1, shade=16) + "".join(obj(P.playing_card(k, u), x, y, a, .55, shade=6) for k, u, x, y, a in (("8", "club", 160, 220, -30), ("A", "spade", 830, 200, 24), ("A", "club", 890, 440, 60))),
}


# Ancient cards show a tall picture whose lower half sits behind the text.
ANCIENT = {
    "legendary_draw": lambda: burst("#4a1004", "#c8501a", "#ffd84a", 500, 260, 26, seed=71) + fly(612, 92, -52, .95, length=210) + gun(395, 440, -52, 1.45, fire=False, light="#fffbe0", metal=(*P.GOLD, "#5a3210")) + sparks(71, 540, 230, 300, 30, (YEL, "#fffbe0", "#ff9a2e")),
    "seventh_bullet": lambda: burst("#140a2e", "#3a1a6a", "#8a4ae0", 500, 230, 24, seed=77) + "".join(obj(P.bullet(w=5, body=P.GOLD, tip=P.GOLD), 500 + math.sin(math.radians(a)) * 205, 300 - math.cos(math.radians(a)) * 215, a, .62, light="#fffbe0", shade=6) for a in (-100, -62, -28, 28, 62, 100)) + g(P.flash(R(77), ("#8a2ae0", "#e07aff", "#fff0ff")), 500, 245, s=1.15) + obj(P.bullet(w=5, body=("#d8b0ff", "#7a3ac8", "#fff6ff"), tip=("#ff5a8a", "#a01a4a", "#ffd0e0")), 500, 245, 0, 1.75, light="#ffffff", shade=10) + sparks(77, 500, 250, 330, 30, (PINK, "#ffffff", "#c08aff")),
}


def card(name):
    if name in ANCIENT:
        return 606, 852, "230 0 540 760", ANCIENT[name]()
    return W, H, f"0 0 {W} {H}", CARDS[name]()
