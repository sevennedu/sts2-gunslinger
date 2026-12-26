"""The Gunslinger as a jointed puppet. Coordinates: origin on the ground between the feet, y grows downwards, he faces right."""
import math

from svg import INK, circle, g, line, shape

COAT, COAT_D, COAT_L, LINING = "#6b4632", "#3c2622", "#94694a", "#4a1a22"
CAPE, CAPE_L, FAR, FAR_D, FAR_L = "#7c5239", "#a87a54", "#4c3029", "#2c1b1e", "#6a4637"
HAT, HAT_D, HAT_L = "#4d3431", "#2a1a1e", "#74503f"
RED, RED_D, RED_L = "#b32a2c", "#6c1420", "#e0553c"
BRASS, BRASS_D, BRASS_L = "#d99a3a", "#7d4a1e", "#ffd678"
DARK, DARK_L = "#2b2028", "#453440"
GLOVE, GLOVE_D, GLOVE_L = "#4b2f27", "#2a1a1a", "#7a5240"
OL = "#1c1116"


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


def _bandolier():
    s = shape("M-36,-206 L-22,-212 L36,-142 L30,-128Z", "#7a4a2c", [("M-36,-200 L30,-122 L20,-126 L-40,-196Z", "#4a2a20")], ol=OL)
    for i in range(6):
        x, y = -21 + i * 9.4, -196 + i * 11.4
        s += g(shape("M-3.6,-10 C-3.6,-14 3.6,-14 3.6,-10 L3.6,8 L-3.6,8Z", BRASS, [("M-4,-15 L4,-15 L4,-7 L-4,-7Z", "#b8653a"), ("M1,-8 L4,-8 L4,9 L1,9Z", BRASS_L)], ol=OL, w=1.6), x, y, 40)
    return s


# name -> (pivot, svg). Order is the draw order; PARENT gives the joints.
PARTS = {
    "coat_back": ((0, -196), shape("M-46,-206 L46,-206 C58,-150 66,-86 88,-26 L66,-36 L48,-14 L20,-30 L-6,-12 L-30,-30 L-54,-12 L-68,-30 L-96,-18 C-74,-80 -60,-150 -46,-206Z", LINING,
                                  [("M-100,-10 L-60,-206 L-20,-206 L-44,-10Z", "#2c1018"), ("M20,-206 L46,-206 L92,-20 L60,-30Z", "#351219"), ("M-20,-150 L-8,-150 L-2,-10 L-22,-10Z", "#6a2a2e")], ol=OL)),
    "scarf_b": ((-20, -216), shape("M-14,-226 C-38,-236 -54,-216 -76,-226 C-92,-234 -106,-222 -124,-230 L-114,-216 L-128,-204 C-106,-200 -92,-210 -74,-204 C-52,-196 -36,-208 -14,-208Z", RED_D,
                                   [("M-130,-200 C-90,-214 -60,-196 -14,-214 L-14,-200 L-130,-196Z", "#470c18")], ol=OL)),
    "thigh_b": ((-14, -134), shape("M-34,-146 L4,-146 C6,-120 2,-100 -1,-82 L-30,-82 C-36,-104 -38,-126 -34,-146Z", DARK, [("M-10,-146 L6,-146 L0,-80 L-10,-80Z", DARK_L), ("M-40,-146 L-30,-146 L-26,-80 L-38,-80Z", "#1a1219")], ol=OL)),
    "shin_b": ((-14, -87), shape("M-30,-94 C-22,-100 -8,-100 0,-92 C2,-74 -8,-56 -12,-34 L-42,-34 C-42,-58 -34,-76 -30,-94Z", DARK, [("M-10,-98 L2,-92 L-12,-34 L-20,-34Z", DARK_L)], ol=OL)),
    "boot_b": ((-28, -40), shape("M-46,-54 L-10,-54 L-10,-22 C0,-18 10,-12 10,0 L-46,0 C-49,-16 -48,-32 -46,-54Z", "#5a3222", [("M-52,-14 L12,-10 L12,2 L-52,2Z", "#2f1916"), ("M-24,-54 L-10,-54 L-10,-20 L4,-14 L-14,-14Z", "#80502f"), ("M-50,-54 L-6,-54 L-6,-47 L-50,-47Z", "#3b211b")], ol=OL)
               + shape("M-46,-14 L-56,-18 L-58,-11 L-64,-9 L-57,-6 L-55,1 L-47,-6Z", BRASS, ol=OL, w=1.8)),
    "thigh_f": ((16, -134), shape("M-4,-146 L36,-146 C42,-124 44,-102 42,-82 L12,-82 C6,-102 -2,-124 -4,-146Z", DARK, [("M24,-146 L40,-146 L46,-80 L32,-80Z", DARK_L), ("M-4,-146 L6,-146 L18,-80 L8,-80Z", "#1a1219")], ol=OL)),
    "shin_f": ((30, -87), shape("M12,-94 C20,-101 36,-100 43,-92 C46,-74 43,-56 42,-34 L11,-34 C10,-58 8,-76 12,-94Z", DARK, [("M32,-98 L46,-92 L44,-34 L32,-34Z", DARK_L)], ol=OL)),
    "boot_f": ((26, -40), shape("M8,-56 L44,-56 L44,-22 C54,-18 66,-12 66,0 L8,0 C5,-16 6,-34 8,-56Z", "#6a3c28", [("M2,-14 L68,-10 L68,2 L2,2Z", "#38201a"), ("M30,-56 L44,-56 L44,-20 L58,-13 L38,-14Z", "#96603a"), ("M4,-56 L48,-56 L48,-49 L4,-49Z", "#452620")], ol=OL)
               + shape("M8,-14 L-2,-18 L-4,-11 L-10,-9 L-3,-6 L-1,1 L7,-6Z", BRASS, ol=OL, w=1.8)),
    "torso": ((0, -134), shape("M-36,-218 C-12,-226 16,-226 36,-216 C40,-184 36,-154 36,-122 L-34,-122 C-36,-154 -42,-184 -36,-218Z", "#3d3140",
                               [("M-44,-220 L-14,-220 L-20,-118 L-44,-118Z", "#251b28"), ("M14,-220 L34,-220 L30,-118 L18,-118Z", "#574658"), ("M-8,-222 L14,-222 L6,-190Z", "#cdb798")], ol=OL)
              + "".join(circle(5, y, 2.6, BRASS_L, OL, 1.2) for y in (-182, -168, -154)) + _bandolier()
              + shape("M-38,-142 L38,-144 L39,-126 L-38,-123Z", "#7a4a2c", [("M-40,-132 L40,-134 L40,-120 L-40,-120Z", "#4a2a20")], ol=OL)
              + shape("M-4,-147 L20,-148 L21,-122 L-4,-121Z", BRASS, [("M-6,-134 L24,-136 L24,-118 L-6,-118Z", BRASS_D), ("M-4,-147 L20,-148 L20,-143 L-4,-142Z", BRASS_L)], ol=OL) + shape("M4,-140 L13,-140 L13,-129 L4,-129Z", "#2a1a1a", w=0)),
    "coat_l": ((-34, -200), shape("M-44,-214 C-24,-218 -16,-206 -19,-190 C-22,-150 -24,-92 -28,-36 L-46,-46 L-62,-26 L-78,-40 L-104,-28 C-78,-84 -62,-146 -44,-214Z", COAT,
                                  [("M-110,-20 L-50,-214 L-40,-214 L-74,-20Z", COAT_D), ("M-34,-206 L-22,-200 L-26,-30 L-40,-44Z", COAT_L), ("M-56,-120 L-48,-120 L-58,-20 L-70,-30Z", COAT_D)], ol=OL)),
    "coat_r": ((36, -200), shape("M44,-212 C28,-216 22,-204 24,-184 C28,-142 36,-94 42,-40 L58,-50 L72,-32 L84,-44 L100,-38 C82,-92 64,-150 44,-212Z", COAT,
                                 [("M22,-206 L30,-206 L52,-36 L40,-36Z", COAT_D), ("M44,-206 L56,-180 L96,-40 L82,-44Z", COAT_L), ("M46,-130 L52,-130 L66,-40 L58,-46Z", COAT_D)], ol=OL)),
    "arm_b": ((38, -200), shape("M24,-212 C42,-218 56,-204 58,-186 C62,-172 64,-160 62,-148 C54,-142 42,-142 36,-150 C30,-170 22,-194 24,-212Z", FAR, [("M20,-214 L36,-214 L46,-144 L30,-144Z", FAR_D), ("M50,-206 L60,-190 L66,-150 L58,-148Z", FAR_L)], ol=OL)),
    "fore_b": ((50, -156), shape("M66,-116 L80,-122 C88,-116 92,-106 92,-96 L88,-84 L82,-88 L76,-82 L71,-88 L65,-86 C60,-96 60,-108 66,-116Z", GLOVE, [("M56,-120 L72,-120 L74,-80 L56,-80Z", GLOVE_D), ("M80,-122 L92,-106 L90,-92 L84,-104Z", GLOVE_L)], ol=OL)
               + shape("M80,-116 C90,-118 98,-110 100,-100 L96,-94 L90,-98 L84,-104Z", GLOVE_L, [("M80,-108 L98,-96 L90,-90Z", GLOVE)], ol=OL)
               + shape("M36,-164 C46,-172 60,-168 65,-156 L84,-126 L62,-112 L44,-138 C38,-146 34,-156 36,-164Z", FAR, [("M30,-160 L46,-150 L68,-112 L56,-112Z", FAR_D), ("M58,-168 L68,-156 L86,-126 L78,-122Z", FAR_L)], ol=OL)
               + shape("M58,-120 L82,-134 L88,-124 L64,-110Z", "#6d4a32", [("M56,-116 L66,-122 L72,-112 L64,-108Z", FAR_D)], ol=OL)),
    "mantle": ((0, -214), shape("M-56,-198 C-54,-224 -30,-236 0,-236 C30,-236 52,-224 56,-200 C62,-188 66,-176 68,-164 L46,-174 L30,-160 L8,-172 L-16,-160 L-38,-174 L-68,-158 C-62,-176 -60,-188 -56,-198Z", CAPE,
                                [("M-72,-150 L-60,-206 L-40,-230 L-24,-234 L-44,-196 L-38,-156Z", COAT_D), ("M26,-236 L56,-206 L70,-160 L48,-172 L40,-204Z", CAPE_L), ("M-10,-200 L-4,-200 L10,-160 L0,-166Z", COAT_D), ("M22,-196 L26,-196 L34,-160 L26,-162Z", COAT_D)], ol=OL)),
    "scarf_a": ((-22, -218), shape("M-12,-230 C-34,-244 -50,-228 -70,-240 C-88,-250 -100,-238 -116,-250 L-108,-232 L-122,-222 C-100,-214 -84,-226 -68,-216 C-48,-206 -30,-214 -10,-208Z", RED,
                                   [("M-126,-216 C-96,-226 -64,-206 -10,-218 L-10,-200 L-126,-206Z", RED_D), ("M-100,-240 C-80,-242 -60,-230 -30,-234 L-30,-230 C-60,-226 -80,-236 -100,-236Z", RED_L)], ol=OL)),
    "head": ((2, -226), shape("M-22,-276 L28,-276 C28,-268 33,-262 36,-255 C36,-251 31,-250 31,-247 C32,-238 27,-228 14,-224 C-2,-222 -16,-232 -20,-248Z", "#8d5a42",
                              [("M-30,-280 L40,-280 L40,-246 L22,-245 L10,-242 L-4,-246 L-8,-230 L-30,-222Z", "#1d121b"), ("M-10,-252 L4,-250 L2,-222 L-16,-224Z", "#54303a"), ("M22,-240 L32,-242 L26,-226 L12,-222Z", "#5c3630")], ol=OL)
             + line("M22,-240 L30,-241", OL, 2) + line("M27,-240 L46,-236", OL, 7) + line("M28,-240 L45,-236.4", "#8a5a38", 3.6)
             + shape("M-28,-242 C-14,-226 18,-222 34,-238 C44,-226 38,-212 22,-206 C4,-198 -20,-200 -32,-210 C-40,-222 -36,-236 -28,-242Z", RED,
                     [("M-40,-216 C-10,-202 20,-206 40,-222 L40,-196 L-40,-196Z", RED_D), ("M0,-226 C14,-224 28,-230 34,-238 L38,-230 C28,-220 12,-216 0,-220Z", RED_L), ("M-30,-232 C-20,-220 -8,-216 2,-214 L0,-210 C-14,-210 -28,-218 -34,-228Z", RED_D)], ol=OL)),
    "hat": ((2, -276), g(shape("M-32,-274 C-36,-298 -30,-320 -15,-318 C-5,-317 0,-309 7,-310 C16,-312 23,-320 31,-311 C39,-300 38,-286 38,-272Z", HAT,
                             [("M-40,-326 L-18,-322 L-14,-270 L-40,-270Z", HAT_D), ("M20,-320 L40,-306 L40,-270 L28,-272Z", HAT_L), ("M-6,-316 L4,-308 L6,-292 L-4,-298Z", HAT_D)], ol=OL)
            + shape("M-33,-284 C-10,-278 16,-278 38,-283 L39,-271 L-33,-270Z", RED, [("M-34,-285 L-12,-280 L-12,-268 L-34,-268Z", RED_D)], ol=OL, w=1.8)
            + "".join(circle(x, -276.5, 2.6, BRASS_L, OL, 1.2) for x in (-20, -4, 12, 28))
            + shape("M-76,-292 C-54,-274 -24,-276 4,-275 C34,-274 62,-276 90,-298 C86,-272 48,-254 6,-254 C-36,-254 -68,-266 -76,-292Z", HAT,
                    [("M-80,-296 C-60,-266 -30,-262 -10,-262 L-10,-250 L-80,-250Z", HAT_D), ("M40,-272 C62,-274 80,-284 90,-298 L90,-288 C76,-272 56,-266 40,-264Z", HAT_L), ("M-30,-262 C0,-256 40,-258 70,-272 L60,-250 L-30,-250Z", "#2c1a1a")], ol=OL), 0, -7)),
    "arm_f": ((-26, -200), g(shape("M16,-212 C30,-222 50,-212 49,-194 C49,-178 46,-164 43,-148 C36,-140 22,-140 15,-148 C10,-170 8,-196 16,-212Z", COAT, [("M6,-216 L22,-216 L24,-138 L6,-138Z", COAT_D), ("M38,-214 L52,-200 L46,-140 L37,-140Z", COAT_L)], ol=OL)
              + shape("M10,-214 C22,-228 46,-226 53,-206 C56,-194 57,-184 56,-174 L46,-182 L38,-168 L28,-180 L16,-168 L6,-178 C5,-192 5,-204 10,-214Z", CAPE, [("M0,-226 L20,-224 L20,-160 L0,-160Z", COAT_D), ("M38,-226 L60,-204 L60,-166 L44,-178Z", CAPE_L)], ol=OL), -58, 0)),
    "fore_f": ((-29, -158), g(shape("M14,-166 C24,-178 42,-174 50,-166 L82,-160 L80,-134 L42,-138 C22,-138 10,-150 14,-166Z", COAT, [("M8,-150 L84,-144 L84,-130 L8,-130Z", COAT_D), ("M30,-172 L82,-160 L82,-154 L34,-164Z", COAT_L)], ol=OL)
               + shape("M72,-164 L86,-162 L84,-131 L70,-133Z", "#8f633f", [("M68,-146 L88,-144 L88,-128 L68,-130Z", COAT_D)], ol=OL), -58, 0)),
    "gun": ((32, -147), g(revolver(w=6) + glove_on_gun(w=6), 8, -196, 0, .40)),
}
PARENT = {"coat_back": "body", "scarf_b": "body", "thigh_b": "root", "shin_b": "thigh_b", "boot_b": "shin_b", "thigh_f": "root", "shin_f": "thigh_f", "boot_f": "shin_f", "torso": "body", "coat_l": "body", "coat_r": "body",
          "arm_b": "body", "fore_b": "arm_b", "mantle": "body", "scarf_a": "body", "head": "body", "hat": "head", "arm_f": "body", "fore_f": "arm_f", "gun": "fore_f"}
BODY = (0, -134)
EYES = shape("M6,-251 L19,-252 L20,-247 L12,-246.5Z", "#ffc23d", w=0) + shape("M24.5,-252 L33,-253.5 L32,-248 L26,-247Z", "#ffc23d", w=0)
EMBER = circle(47, -235.6, 3.4, "#ff6a1e")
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


def figure(pose=None, eyes=True):
    """Whole character in one drawing; pose maps part -> degrees (or (degrees, dx, dy))."""
    pose = full_pose(pose)
    out = ""
    for name, (_, art) in PARTS.items():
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
