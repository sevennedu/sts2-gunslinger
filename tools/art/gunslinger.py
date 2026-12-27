"""The revolver, the gloved hand and the colours the card props share."""

from svg import circle, g, line, shape, uid

BRASS, BRASS_D, BRASS_L = "#e0a03c", "#85501f", "#ffde84"
GLOVE, GLOVE_D, GLOVE_L = "#a4683a", "#643823", "#d89a5a"
OL = "#160d14"


def part(d, fill, facets=(), extra="", w=2.8):
    """shape() plus drawings (stitches, stripes) that stay inside it."""
    i = uid("p")
    return shape(d, fill, facets, w=0) + f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{extra}</g>' + (line(d, OL, w) if w else "")


def revolver(metal=("#8d8792", "#4a4552", "#c9c6cf", "#26222c"), brass=(BRASS, BRASS_D, BRASS_L), grip=("#7b3a22", "#46191a", "#a8603a"), w=3):
    """Side view, about 300 units long, muzzle to the right at (300, 49), hand at (66, 118)."""
    m, md, ml, mdd = metal
    b, bd, bl = brass
    p = []
    p.append(shape("M66,64 L96,86 C88,108 86,130 92,160 C82,176 54,172 42,160 C52,132 50,104 52,78Z", grip[0],
                   [("M40,170 L56,60 L66,70 C62,110 64,140 60,176Z", grip[1]), ("M80,80 L94,88 C86,110 84,130 88,152 L80,150 C78,126 78,104 80,80Z", grip[2])], w=w))
    p.append(circle(73, 118, 7, bl, OL, 2))
    p.append(line("M90,86 C90,122 130,124 130,84", OL, 11) + line("M90,86 C90,122 130,124 130,84", b, 5))
    p.append(line("M110,84 C112,96 106,102 102,106", OL, 9) + line("M110,84 C112,96 106,102 102,106", ml, 4))
    p.append(shape("M138,60 L268,60 L272,66 L268,74 L138,74Z", md, [("M138,60 L268,60 L268,64 L138,64Z", m)], w=w))
    p.append(shape("M136,36 L292,38 L300,41 L300,57 L292,60 L136,62Z", m, [("M130,54 L310,52 L310,64 L130,64Z", mdd), ("M130,36 L310,38 L310,43 L130,42Z", ml), ("M262,34 L278,34 L278,64 L262,64Z", md)], w=w))
    p.append(shape("M280,38 L284,26 L292,27 L294,39Z", b, w=w))
    p.append(shape("M60,46 C68,30 88,30 100,30 L152,31 L152,84 L104,90 C92,92 78,84 64,72 C56,64 56,54 60,46Z", b,
                   [("M50,70 L160,74 L160,100 L60,100Z", bd), ("M60,28 L152,28 L152,36 L74,38Z", bl)], w=w))
    p.append(shape("M88,34 L140,34 C146,34 148,40 148,47 L148,68 C148,75 146,80 140,80 L88,80 C82,80 80,74 80,67 L80,47 C80,40 82,34 88,34Z", m,
                   [("M76,64 L152,64 L152,84 L76,84Z", mdd), ("M76,34 L152,34 L152,41 L76,41Z", ml), ("M96,48 L142,46 L142,53 L96,55Z", md), ("M96,60 L142,60 L142,66 L96,66Z", md)], w=w))
    p.append(shape("M64,48 C58,38 48,34 40,20 L52,14 C58,24 66,28 78,34Z", m, [("M40,14 L54,12 L60,24 L50,26Z", ml)], w=w))
    return "".join(p)


def glove_on_gun(w=3):
    """Fingers wrapped around revolver() grip, same coordinates."""
    p = [shape("M20,92 C34,80 58,78 70,86 L78,110 L74,150 C60,162 34,160 18,150Z", GLOVE, [("M10,130 L80,140 L80,170 L10,170Z", GLOVE_D), ("M20,90 L64,82 L66,90 L24,102Z", GLOVE_L)], ol=OL, w=w)]
    for i, y in enumerate((94, 111, 128, 144)):
        x = 98 - i * 3
        p.append(shape(f"M56,{y - 8} L{x - 6},{y - 7} C{x + 4},{y - 6} {x + 4},{y + 8} {x - 6},{y + 9} L56,{y + 9}Z", GLOVE,
                       [(f"M50,{y + 3} L110,{y + 3} L110,{y + 12} L50,{y + 12}Z", GLOVE_D), (f"M60,{y - 8} L{x},{y - 8} L{x},{y - 4} L60,{y - 4}Z", GLOVE_L)], ol=OL, w=w * .85))
    return "".join(p)
