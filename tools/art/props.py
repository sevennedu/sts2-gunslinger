"""Reusable objects for cards, relics and effects."""
import math
import random

from gunslinger import BRASS, BRASS_D, BRASS_L, GLOVE, GLOVE_D, GLOVE_L, OL
from svg import INK, circle, g, line, pts, shape, star

SILVER = ("#a9c4dc", "#53708f", "#f2fbff")
GOLD = ("#f0b030", "#a8601a", "#fff0a0")


def bullet(body=(BRASS, BRASS_D, BRASS_L), tip=("#c4673a", "#6e2f22", "#f0a070"), w=4, case=True):
    """Pointing right, about 150 long and 56 tall, centred on the origin."""
    s = ""
    if case:
        s += shape("M-78,-28 L20,-28 L20,28 L-78,28Z", body[0], [("M-80,8 L22,8 L22,30 L-80,30Z", body[1]), ("M-80,-22 L22,-22 L22,-12 L-80,-12Z", body[2])], w=w)
        s += shape("M-88,-32 L-74,-32 L-74,32 L-88,32Z", body[1], [("M-90,-26 L-70,-26 L-70,-10 L-90,-10Z", body[0])], w=w)
    s += shape("M20,-26 C52,-26 76,-12 80,0 C76,12 52,26 20,26Z", tip[0], [("M10,6 L90,4 L70,30 L10,30Z", tip[1]), ("M18,-20 C44,-20 58,-14 66,-6 L20,-8Z", tip[2])], w=w)
    return s


def slug(tip=("#c4673a", "#6e2f22", "#f0a070"), w=4):
    return shape("M-40,-26 L14,-26 C48,-26 72,-12 76,0 C72,12 48,26 14,26 L-40,26Z", tip[0], [("M-50,6 L90,4 L70,30 L-50,30Z", tip[1]), ("M-40,-20 C34,-20 54,-14 62,-6 L-40,-8Z", tip[2])], w=w)


def casing(w=4):
    return shape("M-44,-22 L40,-22 L40,22 L-44,22Z", BRASS, [("M-50,6 L44,6 L44,24 L-50,24Z", BRASS_D), ("M-50,-17 L44,-17 L44,-9 L-50,-9Z", BRASS_L)], w=w) + \
        f'<ellipse cx="40" cy="0" rx="9" ry="22" fill="{INK}" stroke="{OL}" stroke-width="{w}"/>' + shape("M-54,-26 L-42,-26 L-42,26 L-54,26Z", BRASS_D, w=w)


def cylinder(loaded=6, metal=("#8d8792", "#4a4552", "#c9c6cf"), last=None, w=5, rot=0):
    """Front view, radius 100. last: colour of the last loaded round."""
    n = 6
    edge = []
    for i in range(n):
        a = math.radians(rot + i * 60)
        edge.append((a, 1))
    d = "M"
    for i in range(n):
        a0, a1 = math.radians(rot + i * 60 + 8), math.radians(rot + i * 60 + 52)
        am = math.radians(rot + i * 60 + 60)
        a2 = math.radians(rot + i * 60 + 68)
        d += f"{'L' if i else ''}{math.cos(a0) * 100:.1f},{math.sin(a0) * 100:.1f} A100,100 0 0 1 {math.cos(a1) * 100:.1f},{math.sin(a1) * 100:.1f} "
        d += f"Q{math.cos(am) * 84:.1f},{math.sin(am) * 84:.1f} {math.cos(a2) * 100:.1f},{math.sin(a2) * 100:.1f} "
    s = shape(d + "Z", metal[0], [("M-110,20 L110,-30 L110,110 L-110,110Z", metal[1]), ("M-110,-110 L60,-110 L-110,0Z", metal[2])], w=w)
    for i in range(n):
        a = math.radians(rot - 60 + i * 60)
        x, y = math.cos(a) * 60, math.sin(a) * 60
        s += circle(x, y, 23, INK, OL, w * .6)
        if i < loaded:
            hot = last if last and i == loaded - 1 else None
            s += circle(x, y, 19, hot or BRASS, OL, w * .5) + circle(x - 3, y - 4, 11, "#fff1a8" if hot else BRASS_L) + circle(x, y, 7, BRASS_D if not hot else "#ff8a2a")
    return s + circle(0, 0, 18, metal[1], OL, w * .7) + circle(-3, -3, 9, metal[2])


def flash(rng=None, colors=("#ff5a1e", "#ffb52e", "#fff6b0"), r=150, n=9):
    """Muzzle flash or impact star centred on the origin."""
    rng = rng or random.Random(5)
    rot = rng.uniform(0, 1)
    return "".join(f'<path d="{star(0, 0, r * k, r * k * .42, n, rng, .22, rot)}" fill="{c}"/>' for k, c in zip((1, .72, .42), colors))


def puff(rng, r=70, colors=("#cfc7d6", "#8e84a0", "#4d4460")):
    """A cel-shaded smoke ball."""
    out = ["", "", ""]
    for i in range(8):
        a = i * math.pi / 4 + rng.uniform(-.2, .2)
        x, y, q = math.cos(a) * r * .55, math.sin(a) * r * .5, r * rng.uniform(.42, .6)
        out[0] += circle(x, y, q + 5, INK)
        out[1] += circle(x, y, q, colors[1])
        out[2] += circle(x - q * .18 + r * .06, y - q * .25, q * .72, colors[0])
    return out[0] + out[1] + circle(0, 0, r * .6, colors[1]) + out[2] + circle(-r * .05, -r * .15, r * .5, colors[0]) + line(f"M{-r * .3},{r * .25} Q0,{r * .45} {r * .35},{r * .15}", colors[2], r * .07)


def flame(h=200, w=110, colors=("#c21d1d", "#ff6a1e", "#ffc22e", "#fff6b0"), lean=0):
    """A flame tongue standing on the origin."""
    def tongue(k):
        a, b = w * k / 2, h * k
        return (f"M{-a},0 C{-a * 1.5},{-b * .35} {-a * .3},{-b * .42} {-a * .5 + lean * k * .4},{-b * .72} C{-a * .1},{-b * .62} {a * .1 + lean * k * .5},{-b * .7} {lean * k + a * .1},{-b} "
                f"C{a * .5 + lean * k * .6},{-b * .7} {a * .4},{-b * .55} {a * .75},{-b * .6} C{a * .7},{-b * .4} {a * 1.5},{-b * .3} {a},0 Q0,{h * .08 * k} {-a},0Z")
    return "".join(f'<path d="{tongue(k)}" fill="{c}"/>' for k, c in zip((1, .78, .55, .32), colors))


def coin(colors=GOLD, w=5, hole=False):
    s = shape("M-80,0 A80,80 0 1 1 80,0 A80,80 0 1 1 -80,0Z", colors[0], [("M-90,20 L90,-30 L90,90 L-90,90Z", colors[1])], w=w)
    s += circle(-3, -3, 58, colors[0], colors[1], 6) + f'<path d="{star(-3, -3, 44, 19, 5, rot=-math.pi / 2)}" fill="{colors[2]}" stroke="{colors[1]}" stroke-width="4"/>'
    if hole:
        s += f'<path d="{star(6, 4, 34, 20, 8, random.Random(2), .3)}" fill="{INK}"/>'
    return s


def badge(w=6, colors=GOLD, dent=False):
    """Sheriff star, radius 130."""
    p = [(math.cos(-math.pi / 2 + i * math.pi / 5) * (130 if i % 2 == 0 else 58), math.sin(-math.pi / 2 + i * math.pi / 5) * (130 if i % 2 == 0 else 58)) for i in range(10)]
    facets = [(pts([(0, 0), p[i], p[(i + 1) % 10]]), colors[1] if i % 2 == 0 else colors[2] if i in (9, 7) else colors[0]) for i in range(10)]
    s = shape(pts(p), colors[0], facets, w=w) + "".join(circle(*p[i], 15, colors[0], OL, w) + circle(p[i][0] - 3, p[i][1] - 4, 5, colors[2]) for i in range(0, 10, 2))
    s += circle(0, 0, 40, colors[0], OL, w * .7) + circle(0, 0, 28, colors[1]) + circle(-4, -5, 17, colors[2])
    if dent:
        s += f'<path d="{star(10, 6, 34, 17, 9, random.Random(4), .35)}" fill="{INK}"/>' + circle(10, 6, 12, "#8d8792", OL, 3)
        s += line("M34,24 L64,48 L58,66 M-14,24 L-32,58", INK, 5)
    return s


def keg(w=6):
    """Powder keg, about 220 wide and 280 tall, centred."""
    s = shape("M-86,-130 C-124,-50 -124,50 -86,130 L86,130 C124,50 124,-50 86,-130Z", "#a3562c",
              [("M-130,-140 L-60,-140 C-92,-50 -92,50 -60,140 L-130,140Z", "#58261c"), ("M50,-140 L84,-140 C112,-50 112,50 84,140 L50,140 C74,50 74,-50 50,-140Z", "#d98444"),
               ("M-30,-140 L-24,-140 C-34,-50 -34,50 -24,140 L-30,140 C-42,50 -42,-50 -30,-140Z", "#58261c"), ("M22,-140 L28,-140 C38,-50 38,50 28,140 L22,140 C32,50 32,-50 22,-140Z", "#58261c")], w=w)
    for y, k in ((-88, 101), (88, 101)):
        s += shape(f"M{-k},{y - 13} Q0,{y + 12} {k},{y - 13} L{k + 4},{y + 13} Q0,{y + 38} {-k - 4},{y + 13}Z", "#4a4552", [(f"M30,{y - 30} L{k},{y - 30} L{k},{y + 40} L40,{y + 40}Z", "#8d8792")], w=w)
    s += f'<ellipse cx="0" cy="-130" rx="86" ry="22" fill="#6d3320" stroke="{OL}" stroke-width="{w}"/>'
    return s + shape("M-34,-34 L34,-34 L34,40 L-34,40Z", "#e8c27a", [("M-40,10 L40,20 L40,44 L-40,44Z", "#b07c40")], w=w * .7) + line("M-16,-14 L16,22 M16,-14 L-16,22", "#8e1c1c", 9)


def poster(face, w=6, holes=()):
    """Wanted poster 300 x 400, centred. face: svg drawn around (0, 0) of the picture box."""
    s = shape("M-146,-196 L-60,-202 L40,-194 L148,-200 L144,-60 L150,60 L142,200 L40,192 L-50,202 L-150,194 L-142,40 L-150,-70Z", "#e2bf80",
              [("M-160,-210 L-110,-210 L-124,210 L-160,210Z", "#b0814a"), ("M-160,150 L160,110 L160,210 L-160,210Z", "#c79a5c"), ("M96,-210 L160,-210 L160,-130Z", "#f6dfa8")], w=w)
    s += shape("M-104,-118 L104,-118 L104,86 L-104,86Z", "#8f4a2a", w=w) + f'<svg x="-101" y="-115" width="202" height="198" viewBox="-101 -99 202 198">{face}</svg>'
    s += "".join(line(d, "#5a2a1c", 13, "butt") for d in ("M-100,-158 L-24,-158", "M-8,-158 L32,-158", "M48,-158 L100,-158", "M-80,120 L80,120", "M-52,152 L52,152"))
    for x, y in holes:
        s += f'<path d="{star(x, y, 24, 14, 8, random.Random(int(x) + 99), .35)}" fill="{INK}" stroke="#f6dfa8" stroke-width="3"/>'
    return s


def playing_card(rank, suit, red=False, w=5):
    """160 x 230, centred."""
    c = "#b3262c" if red else "#241822"
    pip = {"spade": "M0,-44 C10,-20 44,-6 40,16 C36,32 14,30 6,18 L14,42 L-14,42 L-6,18 C-14,30 -36,32 -40,16 C-44,-6 -10,-20 0,-44Z",
           "club": "M-10,42 L-5,14 C-14,30 -42,26 -42,4 C-42,-14 -24,-20 -14,-14 C-26,-26 -18,-46 0,-46 C18,-46 26,-26 14,-14 C24,-20 42,-14 42,4 C42,26 14,30 5,14 L10,42Z"}[suit]
    s = shape("M-72,-115 L72,-115 Q80,-115 80,-107 L80,107 Q80,115 72,115 L-72,115 Q-80,115 -80,107 L-80,-107 Q-80,-115 -72,-115Z", "#f4e6c4", [("M-90,60 L90,20 L90,120 L-90,120Z", "#cdb088"), ("M-90,-120 L-62,-120 L-62,120 L-90,120Z", "#e0c79c")], w=w)
    glyph = {"A": "M-14,18 L0,-20 L14,18 M-8,6 L8,6", "8": "M0,-2 C-16,-6 -12,-22 0,-22 C12,-22 16,-6 0,-2 C-18,2 -14,20 0,20 C14,20 18,2 0,-2Z"}[rank]
    return s + g(line(glyph, c, 6), -52, -82) + g(f'<path d="{pip}" fill="{c}"/>', 0, 6, 0, 1.1) + g(line(glyph, c, 6), 52, 84, 180)


def mug(w=7):
    """Enamel camp mug, about 200 wide."""
    s = f'<path d="M70,-50 C150,-60 150,60 66,50" fill="none" stroke="{OL}" stroke-width="{30 + w}"/><path d="M70,-50 C150,-60 150,60 66,50" fill="none" stroke="#2a6a78" stroke-width="{30 - w}"/>'
    s += shape("M-84,-90 L84,-90 L76,96 C40,112 -40,112 -76,96Z", "#2e7a88", [("M20,-100 L100,-100 L100,120 L6,120Z", "#1c4c5c"), ("M-90,-100 L-52,-100 L-46,120 L-90,120Z", "#5ab0b8")], w=w)
    return s + f'<ellipse cx="0" cy="-90" rx="84" ry="24" fill="#f0e8d8" stroke="{OL}" stroke-width="{w}"/><ellipse cx="0" cy="-88" rx="64" ry="15" fill="#3a1c10"/>'


def glove_open(w=5):
    """Gloved hand reaching down-left, about 220 across, wrist at the upper right."""
    s = shape("M150,-120 L60,-60 C20,-40 -10,-10 -20,20 L20,70 C60,60 100,40 130,0 L190,-60Z", GLOVE, [("M20,80 L10,30 L170,-90 L200,-60 L130,10Z", GLOVE_D), ("M150,-120 L60,-60 L20,-30 L40,-26 L160,-104Z", GLOVE_L)], w=w)
    for x, y, r in ((-16, 14, 26), (0, 36, 10), (16, 56, -8)):
        s += g(shape("M10,-16 L-60,-14 C-78,-12 -78,12 -60,14 L10,16Z", GLOVE, [("M-80,2 L14,2 L14,20 L-80,20Z", GLOVE_D), ("M-64,-14 L10,-14 L10,-7 L-64,-7Z", GLOVE_L)], w=w), x, y, -r - 20)
    return s + g(shape("M10,-14 L-50,-12 C-66,-10 -66,12 -50,14 L10,16Z", GLOVE, [("M-70,2 L14,2 L14,20 L-70,20Z", GLOVE_D)], w=w), 44, -44, 8) + \
        shape("M136,-140 L210,-66 L240,-90 L166,-168Z", "#8f633f", [("M190,-60 L250,-110 L250,-60Z", "#3c2622")], w=w)


def crosshair(r=170, color="#ffef7a", w=12):
    s = circle(0, 0, r, "none", INK, w + 10) + circle(0, 0, r, "none", color, w)
    for a in range(0, 360, 90):
        s += g(line(f"M{r * .55},0 L{r * 1.28},0", INK, w + 10) + line(f"M{r * .55},0 L{r * 1.28},0", color, w), rot=a)
    return s + circle(0, 0, w * .8, color, INK, 4)
