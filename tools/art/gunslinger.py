"""The Gunslinger as a jointed puppet. Coordinates: origin on the ground between the feet, y grows downwards, he faces right."""
import math

from svg import INK, circle, g, line, shape, star, uid

COAT, COAT_D, COAT_L, LINING, LINING_D, LINING_L = "#7a4a2e", "#42251f", "#b0723f", "#7c1f2c", "#451021", "#a83a38"
PONCHO, PONCHO_D, PONCHO_L, CREAM = "#23606a", "#123640", "#3f8f92", "#ecd9ac"
FAR, FAR_D, FAR_L = "#593524", "#321c1c", "#7d4e30"
HAT, HAT_D, HAT_L, HAT_H = "#6a4230", "#38211f", "#95603d", "#c48a55"
SKIN, SKIN_D, SKIN_DD, SKIN_L = "#c07e56", "#8a4e3c", "#3a1c26", "#eab488"
RED, RED_D, RED_L, RED_H = "#c42c2c", "#741523", "#ea5a3e", "#ff9468"
BRASS, BRASS_D, BRASS_L = "#e0a03c", "#85501f", "#ffde84"
DARK, DARK_D, DARK_L = "#383048", "#1f1a2a", "#5a4e6c"
GLOVE, GLOVE_D, GLOVE_L = "#a4683a", "#643823", "#d89a5a"
BOOT, BOOT_D, BOOT_L = "#7e4024", "#3f1f1b", "#b5683a"
OL = "#160d14"


def part(d, fill, facets=(), extra="", w=2.8):
    """shape() plus drawings (stitches, stripes) that stay inside it."""
    i = uid("p")
    return shape(d, fill, facets, w=0) + f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{extra}</g>' + (line(d, OL, w) if w else "")


def stripe(points, width=7):
    """The woven band of the poncho: cream, with a red zigzag."""
    d = "M" + " L".join(f"{x},{y}" for x, y in points)
    return line(d, CREAM, width) + line(d, RED, width * .42, "butt", 'stroke-dasharray="4 3.4"')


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


def _spur(x):
    return line(f"M{x + 10},-20 L{x},-17", OL, 6) + line(f"M{x + 10},-20 L{x},-17", BRASS_L, 2.6) + shape(star(x - 4, -15, 9, 4, 6), BRASS, [(f"M{x - 20},-14 L{x + 10},-14 L{x + 10},0 L{x - 20},0Z", BRASS_D)], ol=OL, w=2)


def _boot(x, c, d, l):
    """Cowboy boot: shaft, pointed toe and heel. x = back of the heel."""
    return (part(f"M{x + 2},-58 C{x + 12},-53 {x + 26},-53 {x + 37},-59 L{x + 37},-26 C{x + 47},-22 {x + 62},-14 {x + 65},-3 L{x + 27},-4 L{x + 20},-9 L{x + 18},0 L{x + 1},0 C{x},-10 {x + 3},-18 {x + 3},-28Z", c,
                 [(f"M{x - 4},-60 L{x + 11},-60 L{x + 13},-20 L{x + 10},2 L{x - 4},2Z", d), (f"M{x + 25},-60 L{x + 38},-60 L{x + 38},-26 L{x + 60},-12 L{x + 40},-14 L{x + 26},-26Z", l), (f"M{x - 2},-7 L{x + 70},-9 L{x + 70},4 L{x - 2},4Z", d)],
                 line(f"M{x + 1},-51 C{x + 12},-46 {x + 26},-46 {x + 38},-52", BRASS, 2.4) + line(f"M{x + 20},-42 C{x + 11},-35 {x + 13},-25 {x + 20},-20 C{x + 27},-25 {x + 29},-35 {x + 20},-42", BRASS, 1.8)) + _spur(x))


def _leg(x0, x1, y0, y1, foot):
    return part(f"M{x0},{y0} C{x0 + 9},{y0 - 7} {x1 - 9},{y0 - 7} {x1},{y0} C{x1 + 3},{y0 + 20} {foot + 31},{y1 - 20} {foot + 30},{y1} L{foot},{y1} C{foot - 1},{y1 - 22} {x0 - 3},{y0 + 20} {x0},{y0}Z", DARK,
                [(f"M{x0 - 6},{y0 - 8} L{x0 + 9},{y0 - 8} L{foot + 9},{y1 + 2} L{foot - 6},{y1 + 2}Z", DARK_D), (f"M{x1 - 11},{y0 - 8} L{x1 + 4},{y0 - 8} L{foot + 34},{y1 + 2} L{foot + 21},{y1 + 2}Z", DARK_L)])


def _bandolier():
    s = part("M-38,-206 L-24,-214 L38,-146 L32,-130Z", COAT_D, [("M-24,-214 L38,-146 L36,-141 L-28,-211Z", COAT_L)])
    for i in range(6):
        s += g(shape("M-4,-11 C-4,-17 4,-17 4,-11 L4,9 L-4,9Z", BRASS, [("M-5,-18 L5,-18 L5,-8 L-5,-8Z", "#c86a40"), ("M1.2,-9 L3,-9 L3,10 L1.2,10Z", BRASS_L), ("M-5,-9 L-1.6,-9 L-1.6,10 L-5,10Z", BRASS_D)], ol=OL, w=1.8), -20 + i * 9.8, -198 + i * 11.4, 42)
    return s


# name -> (pivot, svg). Order is the draw order; PARENT gives the joints.
PARTS = {
    "coat_back": ((0, -196), part("M-46,-206 L46,-206 C58,-150 70,-86 92,-24 L70,-34 L50,-12 L24,-26 L-4,-10 L-30,-28 L-56,-10 L-72,-28 L-98,-14 C-76,-80 -60,-150 -46,-206Z", LINING,
                                  [("M-104,-6 L-60,-206 L-14,-206 L-34,-6Z", LINING_D), ("M22,-206 L46,-206 L96,-20 L62,-26Z", LINING_D), ("M2,-150 L14,-150 L26,-6 L2,-10Z", LINING_L)])),
    "scarf_b": ((-20, -216), part("M-14,-228 C-38,-240 -54,-218 -78,-230 C-94,-238 -108,-224 -128,-234 L-116,-218 L-132,-204 C-108,-198 -92,-210 -74,-203 C-52,-194 -36,-206 -14,-206Z", RED_D,
                                  [("M-130,-200 C-90,-214 -60,-194 -14,-212 L-14,-196 L-130,-194Z", "#470c1a")])),
    "thigh_b": ((-14, -134), _leg(-34, 3, -146, -80, -31)),
    "shin_b": ((-14, -87), _leg(-31, 0, -93, -36, -42)),
    "boot_b": ((-28, -40), _boot(-47, "#653320", "#321918", "#8c4e2e")),
    "thigh_f": ((16, -134), _leg(-4, 38, -146, -80, 12)),
    "shin_f": ((30, -87), _leg(11, 44, -93, -36, 11)),
    "boot_f": ((26, -40), _boot(7, BOOT, BOOT_D, BOOT_L)),
    "torso": ((0, -134), part("M-36,-218 C-12,-226 16,-226 36,-216 C40,-184 33,-156 36,-122 L-34,-122 C-32,-156 -42,-184 -36,-218Z", DARK,
                              [("M-44,-222 L-14,-222 L-18,-118 L-44,-118Z", DARK_D), ("M18,-222 L42,-222 L40,-118 L22,-118Z", DARK_L), ("M-10,-224 L18,-224 L6,-186Z", CREAM)], line("M5,-190 L5,-140", DARK_D, 2.4))
              + "".join(circle(10, y, 3, BRASS_L, OL, 1.4) for y in (-180, -167, -154)) + _bandolier()
              + part("M-39,-144 C-14,-138 18,-138 40,-146 L41,-127 C16,-120 -14,-120 -39,-125Z", COAT_D, [("M-42,-146 C-14,-140 18,-140 42,-148 L42,-142 C18,-135 -14,-135 -42,-139Z", COAT_L)])
              + part("M-7,-150 L22,-151 C25,-142 25,-130 22,-120 L-7,-119 C-10,-130 -10,-142 -7,-150Z", BRASS, [("M-12,-133 L28,-137 L28,-114 L-12,-114Z", BRASS_D), ("M-9,-152 L26,-152 L26,-146 L-9,-145Z", BRASS_L)])
              + shape(star(7.5, -135, 10, 4.4, 5, rot=-math.pi / 2), BRASS_L, ol=OL, w=1.8)),
    "coat_l": ((-34, -200), part("M-44,-214 C-24,-218 -16,-206 -19,-190 C-24,-150 -22,-92 -26,-30 L-46,-42 L-62,-22 L-80,-36 L-108,-22 C-80,-82 -62,-146 -44,-214Z", COAT,
                                 [("M-114,-16 L-52,-214 L-38,-214 L-80,-16Z", COAT_D), ("M-38,-206 L-14,-206 L-20,-20 L-42,-36Z", COAT_L), ("M-46,-132 L-38,-132 L-48,-20 L-62,-22Z", COAT_D)],
                                 line("M-24,-200 C-29,-150 -27,-92 -31,-30", BRASS, 2) + line("M-60,-130 C-68,-96 -78,-66 -92,-34", FAR_D, 2))),
    "coat_r": ((36, -200), part("M44,-212 C28,-216 22,-204 24,-184 C30,-142 36,-94 42,-34 L58,-46 L74,-26 L88,-40 L106,-32 C84,-90 64,-150 44,-212Z", COAT,
                                [("M18,-206 L31,-206 L56,-30 L40,-30Z", COAT_D), ("M46,-206 L58,-180 L104,-32 L86,-38Z", COAT_L), ("M50,-130 L56,-130 L74,-34 L64,-38Z", COAT_D)], line("M29,-196 C35,-146 41,-94 48,-38", BRASS, 2))),
    "arm_b": ((38, -200), part("M24,-212 C42,-218 56,-204 59,-186 C63,-172 66,-160 64,-148 C56,-140 42,-140 35,-150 C29,-170 22,-194 24,-212Z", FAR, [("M20,-214 L36,-214 L46,-138 L28,-138Z", FAR_D), ("M50,-210 L62,-190 L70,-146 L58,-144Z", FAR_L)])),
    "fore_b": ((50, -156), "".join(g(part("M-4,-3 C-4,-6 4,-6 4,-3 L4,13 C4,19 -4,19 -4,13Z", GLOVE, [("M-6,-8 L-1,-8 L-1,20 L-6,20Z", GLOVE_D)], w=2.2), x, y, a) for x, y, a in ((71, -101, 8), (78.5, -100, 0), (86, -102, -9)))
               + part("M66,-122 L85,-131 C94,-124 97,-112 93,-100 C86,-94 74,-93 67,-99 C62,-106 62,-115 66,-122Z", GLOVE, [("M58,-124 L73,-124 L74,-90 L58,-90Z", GLOVE_D), ("M84,-132 L98,-120 L95,-104 L88,-112Z", GLOVE_L)])
               + g(part("M-4,-4 C-4,-8 5,-8 5,-3 L4,12 C3,17 -4,16 -4,11Z", GLOVE_L, [("M-6,2 L6,2 L6,20 L-6,20Z", GLOVE)], w=2.2), 93, -114, -24)
               + part("M35,-164 C46,-173 61,-168 66,-156 L84,-128 L62,-113 L44,-138 C37,-146 33,-156 35,-164Z", FAR, [("M28,-160 L46,-150 L68,-110 L54,-110Z", FAR_D), ("M57,-170 L70,-156 L90,-126 L79,-122Z", FAR_L)])
               + part("M55,-121 L84,-139 L92,-126 L64,-108Z", LINING, [("M52,-118 L66,-127 L74,-114 L64,-104Z", LINING_D)], line("M59,-120 L85,-136", BRASS_L, 2.4))),
    "mantle": ((0, -214), part("M-58,-194 C-56,-226 -30,-238 0,-238 C30,-238 53,-226 58,-198 C66,-184 72,-168 76,-150 L58,-160 L46,-146 L28,-160 L10,-144 L-8,-158 L-28,-144 L-46,-158 L-74,-144 C-68,-168 -62,-184 -58,-194Z", PONCHO,
                               [("M-82,-136 L-62,-206 L-40,-234 L-22,-238 L-46,-196 L-40,-140Z", PONCHO_D), ("M24,-240 L58,-206 L80,-144 L54,-156 L42,-204Z", PONCHO_L), ("M-14,-206 L-6,-206 L12,-140 L-4,-150Z", PONCHO_D)],
                               stripe([(-80, -166), (-46, -176), (-28, -164), (-8, -178), (10, -164), (28, -180), (46, -166), (58, -180), (78, -170)]) + line("M24,-206 C30,-192 34,-180 36,-164", PONCHO_D, 2.4))),
    "scarf_a": ((-22, -218), part("M-10,-236 C-34,-250 -50,-230 -72,-244 C-92,-256 -104,-240 -124,-254 L-114,-234 L-130,-222 C-106,-212 -86,-226 -68,-215 C-48,-204 -30,-212 -8,-206Z", RED,
                                  [("M-134,-214 C-98,-228 -64,-204 -8,-218 L-8,-196 L-134,-200Z", RED_D), ("M-110,-245 C-84,-248 -62,-232 -28,-236 L-28,-230 C-62,-224 -84,-240 -110,-238Z", RED_H)])),
    "head": ((2, -226), part("M-30,-296 L44,-296 C43,-282 44,-272 45,-264 L53,-249 C54,-245 50,-243 46,-243 L47,-237 L44,-233 C46,-222 38,-212 24,-211 C4,-210 -18,-220 -26,-242Z", SKIN,
                             [("M-40,-300 L10,-300 L4,-262 L-2,-240 L6,-206 L-34,-206Z", SKIN_D), ("M14,-258 L34,-256 L30,-242 L16,-240 L8,-248Z", SKIN_L), ("M44,-262 L54,-249 L48,-246 L42,-252Z", SKIN_L), ("M-6,-236 C12,-228 30,-232 50,-234 L50,-206 L-10,-206Z", SKIN_D),
                              ("M22,-222 L40,-226 L38,-214 L26,-212Z", SKIN), ("M-40,-300 L56,-300 L56,-264 L46,-262 L38,-256 L22,-254 L4,-259 L-8,-246 L-20,-226 L-40,-226Z", SKIN_DD)],
                             "".join(line(f"M{x},{y} l1.4,3", SKIN_DD, 1.2) for x, y in ((2, -230), (8, -226), (14, -229), (20, -224), (12, -220), (27, -219), (34, -222), (40, -226), (4, -222), (22, -217), (33, -215), (-3, -236))) + line("M10,-248 L17,-236 M8,-241 L16,-245", RED_L, 1.8))
             + line("M28,-236 C34,-239 40,-239 46,-238", OL, 2.6) + line("M42,-243 L47,-243", OL, 2.2)
             + part("M-32,-288 L-4,-288 L0,-268 L-8,-252 L-7,-236 L-14,-242 L-14,-224 L-22,-234 L-28,-222 C-36,-242 -37,-268 -32,-288Z", "#241822", [("M-16,-288 L-6,-288 L-4,-268 L-12,-250Z", "#5a4450")], w=2.4)
             + line("M38,-237 L64,-231", OL, 9.5) + line("M39,-237 L62,-231.6", "#8e552e", 5.6) + line("M40,-238.6 L60,-234", "#c98a50", 1.8) + line("M46,-235.4 L49,-234.8", BRASS_L, 5.6, "butt")
             + part("M-32,-238 C-20,-218 16,-212 42,-226 C56,-214 52,-196 32,-190 C6,-180 -26,-184 -42,-198 C-50,-214 -44,-230 -32,-238Z", RED,
                    [("M-52,-206 C-14,-188 24,-192 56,-212 L56,-176 L-52,-176Z", RED_D), ("M2,-214 C18,-213 32,-218 42,-226 L49,-216 C36,-204 16,-202 0,-206Z", RED_L), ("M14,-211 C26,-211 36,-216 43,-222 L46,-218 C36,-209 24,-206 14,-207Z", RED_H), ("M-36,-228 C-24,-212 -10,-206 4,-203 L2,-198 C-16,-198 -34,-208 -42,-222Z", RED_D)],
                    line("M-34,-204 C-12,-192 14,-192 38,-203", RED_L, 2.2))),
    "hat": ((2, -288), part("M-38,-292 C-44,-322 -38,-352 -20,-353 C-8,-354 0,-344 8,-345 C18,-347 26,-357 36,-349 C48,-336 47,-314 46,-292Z", HAT,
                            [("M-50,-362 L-23,-356 L-16,-288 L-50,-288Z", HAT_D), ("M24,-358 L52,-342 L50,-288 L32,-290Z", HAT_L), ("M37,-352 L52,-340 L50,-292 L43,-292Z", HAT_H), ("M-6,-350 C2,-342 12,-342 18,-350 C16,-332 12,-322 6,-316 C0,-324 -6,-336 -6,-350Z", HAT_D)])
            + part("M-40,-311 C-12,-303 20,-303 47,-311 L47,-293 L-40,-291Z", RED, [("M-44,-312 L-14,-306 L-14,-288 L-44,-288Z", RED_D), ("M28,-310 L48,-314 L48,-304 L28,-301Z", RED_L)], w=2.4)
            + "".join(circle(x, y, 4, BRASS, OL, 1.6) + circle(x + 1, y - 1, 1.5, BRASS_L) for x, y in ((-26, -301), (-8, -298.6), (10, -298.4), (27, -300)))
            + part("M-90,-314 C-68,-291 -30,-292 4,-291 C40,-290 76,-294 108,-322 C106,-290 62,-268 8,-267 C-44,-267 -84,-282 -90,-314Z", HAT,
                   [("M-94,-320 C-72,-284 -34,-279 -10,-279 L-10,-262 L-94,-262Z", HAT_D), ("M44,-288 C72,-291 94,-304 108,-324 L108,-306 C90,-286 68,-280 46,-277Z", HAT_L), ("M70,-296 C86,-301 98,-310 107,-321 L107,-313 C96,-302 84,-296 72,-292Z", HAT_H), ("M-40,-274 C0,-268 46,-270 84,-287 L76,-260 L-40,-260Z", "#2a171b")],
                   line("M-82,-303 C-62,-284 -30,-280 6,-279 C44,-279 76,-285 100,-307", HAT_H, 1.4, "butt", 'stroke-dasharray="4 4" opacity=".7"'))),
    "arm_f": ((-26, -200), g(part("M15,-212 C30,-222 51,-212 50,-194 C50,-178 48,-164 45,-148 C38,-138 21,-138 13,-148 C8,-170 7,-196 15,-212Z", COAT, [("M4,-216 L22,-216 L25,-136 L4,-136Z", COAT_D), ("M38,-214 L54,-200 L50,-138 L38,-138Z", COAT_L)])
              + part("M8,-212 C20,-230 48,-228 56,-206 C62,-190 65,-176 66,-160 L54,-168 L43,-150 L30,-166 L16,-150 L0,-162 C0,-182 2,-198 8,-212Z", PONCHO, [("M-4,-228 L19,-226 L18,-146 L-4,-146Z", PONCHO_D), ("M39,-228 L62,-206 L70,-154 L50,-160Z", PONCHO_L)],
                     stripe([(-4, -178), (16, -170), (30, -186), (43, -171), (54, -187), (68, -180)])), -58, 0)),
    "fore_f": ((-29, -158), g(part("M13,-166 C24,-179 42,-175 50,-167 L80,-162 L78,-132 L42,-136 C22,-136 9,-150 13,-166Z", COAT, [("M6,-151 L84,-145 L84,-126 L6,-126Z", COAT_D), ("M28,-176 L82,-164 L82,-155 L34,-165Z", COAT_L)], line("M36,-166 C32,-156 34,-146 40,-138", FAR_D, 2))
               + part("M68,-168 L87,-164 L84,-128 L65,-131Z", LINING, [("M60,-147 L90,-145 L90,-124 L60,-124Z", LINING_D), ("M68,-170 L88,-166 L87,-158 L67,-162Z", LINING_L)], line("M71,-168 L67,-130", BRASS_L, 2.6)), -58, 0)),
    "gun": ((32, -147), g(revolver(w=6) + glove_on_gun(w=6), 8, -196, 0, .40)),
}
PARENT = {"coat_back": "body", "scarf_b": "body", "thigh_b": "root", "shin_b": "thigh_b", "boot_b": "shin_b", "thigh_f": "root", "shin_f": "thigh_f", "boot_f": "shin_f", "torso": "body", "coat_l": "body", "coat_r": "body",
          "arm_b": "body", "fore_b": "arm_b", "mantle": "body", "scarf_a": "body", "head": "body", "hat": "head", "arm_f": "body", "fore_f": "arm_f", "gun": "fore_f"}
BODY = (0, -134)
EYES = "".join(shape(d, c, w=0) for d, c in (("M10,-265 L30,-260 L29,-254 L17,-255Z", "#ff9a26"), ("M36,-260 L46,-265 L45,-257 L38,-254Z", "#ff9a26"), ("M14,-262.6 L28,-258.6 L26,-256 L18,-257Z", "#fff0a0"), ("M38.6,-259.4 L44.4,-262 L43.6,-258 L39.6,-256.4Z", "#fff0a0")))
EMBER = circle(64, -231, 4.6, "#ff6a1e") + circle(64.6, -231.6, 2.2, "#ffd070")
MUZZLE = (8 + 300 * .40, -196 + 49 * .40)


def pivot(name):
    return {"root": (0, 0), "body": BODY}.get(name) or PARTS[name][0]


def legs(dx=0.0, dy=0.0, step_b=(0, 0), step_f=(0, 0)):
    """Two-bone IK: joint angles that keep the boots on the ground while the hips move by (dx, dy). step_*: foot offsets."""
    out = {}
    for side, step in (("b", step_b), ("f", step_f)):
        hip, knee, ankle = (pivot(f"{n}_{side}") for n in ("thigh", "shin", "boot"))
        a, b = math.dist(hip, knee), math.dist(knee, ankle)
        tx, ty = ankle[0] + step[0] - hip[0] - dx, ankle[1] + step[1] - hip[1] - dy
        d = min(max(math.hypot(tx, ty), abs(a - b) + 1), a + b - .05)
        thigh = math.atan2(ty, tx) - math.acos((a * a + d * d - b * b) / (2 * a * d))  # knees bend towards the enemy
        shin = thigh + math.pi - math.acos((a * a + b * b - d * d) / (2 * a * b))
        t = math.degrees(thigh - math.atan2(knee[1] - hip[1], knee[0] - hip[0]))
        k = math.degrees(shin - math.atan2(ankle[1] - knee[1], ankle[0] - knee[0]))
        out[f"thigh_{side}"], out[f"shin_{side}"], out[f"boot_{side}"] = t, k - t, -k
    return out


def full_pose(pose):
    """Adds the leg angles that follow from the hip position; explicit leg angles win."""
    pose = dict(pose or {})
    b = pose.get("body", 0)
    dx, dy = b[1:] if isinstance(b, tuple) else (0, 0)
    for part, angle in legs(dx, dy, pose.pop("step_b", (0, 0)), pose.pop("step_f", (0, 0))).items():
        pose.setdefault(part, (angle, dx, dy) if part.startswith("thigh") else angle)
    return pose


def joints(pose, point, node="gun"):
    """Where a point drawn on `node` ends up once the pose is applied."""
    pose, (x, y) = full_pose(pose), point
    while node != "root":
        r = pose.get(node, 0)
        r, dx, dy = r if isinstance(r, tuple) else (r, 0, 0)
        (px, py), a = pivot(node), math.radians(r)
        x, y = px + (x - px) * math.cos(a) - (y - py) * math.sin(a) + dx, py + (x - px) * math.sin(a) + (y - py) * math.cos(a) + dy
        node = "root" if node == "body" else PARENT[node]
    return x, y


def figure(pose=None, eyes=True, only=PARTS):
    """Whole character in one drawing; pose maps part -> degrees (or (degrees, dx, dy))."""
    pose = full_pose(pose)
    out = ""
    for name, (_, art) in PARTS.items():
        if name not in only:
            continue
        if name == "head" and eyes:
            art += EYES + EMBER
        node = name
        while node != "root":
            r = pose.get(node, 0)
            r, dx, dy = r if isinstance(r, tuple) else (r, 0, 0)
            if r or dx or dy:
                x, y = pivot(node)
                art = f'<g transform="translate({dx},{dy}) rotate({r} {x} {y})">{art}</g>'
            node = "root" if node == "body" else PARENT[node]
        out += art
    return out
