"""Writes every picture of the mod except the combat rig, the select screen and the HUD: cards, relics, potions, powers, epochs.

Usage: python tools/art/assets.py [cards] [icons] [epochs]   (no argument = everything)
"""
import math
import os
import sys

from PIL import Image, ImageFilter

import props as P
from cards import AIM, ANCIENT, CARDS, CYAN, FROST, MUZZLE, READY, SHOCK, VENOM, YEL, R, barrels, bolt, burst, card, crate, desert, face, flames, hero, obj, silhouette, sparks, swirl, trail
from gunslinger import revolver
from svg import INK, circle, g, line, render, shape, star

IMG = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Gunslinger", "images"))
LANCZOS = Image.Resampling.LANCZOS


def save(im, *path):
    out = os.path.join(IMG, *path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, optimize=True)


def fit(im, size, pad):
    """Trims the empty border and centres the drawing in a square."""
    im = im.crop(im.getchannel("A").getbbox())
    k = (size - 2 * pad) / max(im.size)
    im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), LANCZOS)
    out = Image.new("RGBA", (size, size))
    out.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
    return out


def outline(im, radius):
    """White silhouette, slightly bigger than the icon: the game tints it."""
    a = im.getchannel("A").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.MaxFilter(radius * 2 + 1)).filter(ImageFilter.GaussianBlur(.6))
    out = Image.new("RGBA", im.size, (255, 255, 255, 0))
    out.putalpha(a)
    return out


# ---------------------------------------------------------------- relics
def spur():
    s = shape("M-150,-60 C-150,-130 40,-150 70,-70 L40,-50 C10,-100 -110,-90 -112,-40 C-110,20 10,40 44,-14 L74,6 C40,90 -150,60 -150,-60Z", P.SILVER[0], [("M-160,-20 L80,0 L80,90 L-160,90Z", P.SILVER[1])], w=9)
    s += shape("M50,-60 L130,-46 L130,-8 L50,-4Z", P.SILVER[0], [("M50,-28 L130,-26 L130,0 L50,0Z", P.SILVER[1])], w=9)
    return s + shape(star(170, -28, 92, 44, 8), P.GOLD[0], [("M80,-20 L270,-40 L270,80 L80,80Z", P.GOLD[1])], w=9) + circle(170, -28, 22, "#4a4552", INK, 8)


def tinderbox():
    s = shape("M-130,-20 L130,-34 L126,110 L-122,118Z", "#b0402c", [("M-140,60 L140,44 L140,130 L-140,130Z", "#6c1c20"), ("M-130,-20 L130,-34 L130,-8 L-130,8Z", "#e0704a")], w=9)
    s += shape("M-130,-20 L-150,-130 L96,-166 L130,-34Z", "#8d3024", [("M-120,-36 L-134,-116 L84,-146 L108,-48Z", "#3a1418")], w=9)
    s += "".join(shape(f"M{x},-20 L{x + 6},-92 L{x + 20},-94 L{x + 18},-22Z", "#e8c890", w=6) + circle(x + 13, -98, 15, "#d8301a", INK, 6) for x in (-86, -40, 6, 52))
    return s + circle(0, 46, 34, P.GOLD[0], INK, 8) + g(P.flame(70, 40), 0, 76) + g(P.flame(150, 80), 66, -84)


def holster():
    s = shape("M-90,-120 L70,-130 C96,-60 70,20 50,130 C40,170 -30,170 -44,136 C-60,40 -110,-20 -90,-120Z", "#8a5230", [("M-120,-130 L-40,-124 L-10,170 L-60,170Z", "#4c2a20"), ("M40,-130 L90,-130 L70,40 L46,40Z", "#b8784a")], w=9)
    s += shape("M-104,-70 L88,-84 L92,-34 L-104,-18Z", "#5c3426", [("M-110,-40 L96,-54 L96,-20 L-110,-10Z", "#37201b")], w=8) + shape("M-34,-82 L30,-86 L34,-22 L-30,-18Z", P.GOLD[0], [("M-40,-48 L40,-54 L40,-10 L-40,-10Z", P.GOLD[1])], w=8)
    return s + line("M-66,10 C-50,60 -34,100 -26,140 M60,0 C50,60 40,100 30,140", "#e0b070", 4, extra='stroke-dasharray="12 10"')


GOLD_KW = {"body": P.GOLD, "tip": P.GOLD}
OBS = ("#4a3a6a", "#1e1430", "#a884e0")
RELICS = {
    "brass_peacemaker": lambda: g(revolver((*P.GOLD, "#5a3210"), w=6), 0, 0, -24),
    "golden_peacemaker": lambda: f'<path d="{star(0, 0, 185, 105, 12, R(8), .1)}" fill="#ffd23e" stroke="{INK}" stroke-width="8"/>' + g(revolver(("#ffe98a", "#e0941a", "#fffbe0", "#8a4a10"), w=6), -165, -25, -24),
    "lucky_spur": spur,
    "obsidian_cylinder": lambda: P.cylinder(6, metal=OBS, last="#c050ff", w=6),
    "wanted_poster": lambda: P.poster(g(face(0, 0, .235), 6, 20), holes=((70, 110),)),
    "tinderbox": tinderbox,
    "leather_holster": holster,
    "golden_bullet": lambda: g(P.bullet(w=6, **GOLD_KW), rot=-45),
    "relic": lambda: P.badge(),
}


# ---------------------------------------------------------------- potions
def bottle(body, liquid, dark, hi, extra="", neck=34):
    s = shape(body, "#dfeaf0", [], w=9, ol=INK)
    s += shape(body, liquid, [("M-200,40 L200,10 L200,240 L-200,240Z", dark), ("M-200,-200 L200,-200 L200,-46 L60,-34 L-60,-50 L-200,-36Z", "#e6f2f4")], w=9)
    s += line("M-74,-20 C-88,40 -78,90 -56,124", hi, 15) + circle(-46, -44, 8, hi)
    s += shape(f"M{-neck - 8},-150 L{neck + 8},-150 L{neck + 8},-124 L{-neck - 8},-124Z", "#c8dce4", w=8) + shape(f"M{-neck + 6},-196 L{neck - 6},-200 L{neck - 2},-148 L{-neck + 2},-148Z", "#b07a48", [(f"M-60,-174 L60,-176 L60,-140 L-60,-140Z", "#6e4428")], w=8)
    return s + extra


ROUND = "M-32,-130 L32,-130 L34,-86 C120,-60 140,20 116,92 C90,166 -90,166 -116,92 C-140,20 -120,-60 -34,-86Z"
SQUARE = "M-32,-130 L32,-130 L34,-92 L98,-66 L104,140 L-104,140 L-98,-66 L-34,-92Z"


def dynamite():
    s = ""
    for x, c in ((-74, "#c8281e"), (0, "#e03a24"), (74, "#c8281e")):
        s += shape(f"M{x - 38},-110 L{x + 38},-110 L{x + 38},150 L{x - 38},150Z", c, [(f"M{x - 40},-120 L{x - 14},-120 L{x - 14},160 L{x - 40},160Z", "#7a1218"), (f"M{x + 18},-120 L{x + 32},-120 L{x + 32},160 L{x + 18},160Z", "#ff7a4a")], w=9)
        s += shape(f"M{x - 38},-110 L{x + 38},-110 L{x + 38},-84 L{x - 38},-84Z", "#ffc04a", w=8)
    s += shape("M-122,-20 L122,-28 L122,34 L-122,42Z", "#e8d8a8", [("M-130,14 L130,6 L130,50 L-130,50Z", "#a08858")], w=8)
    d = "M0,-110 C0,-170 50,-150 66,-196"
    return s + line(d, INK, 20) + line(d, "#d8c090", 10) + g(P.flash(R(8)), 70, -204, s=.5)


SKULL = shape("M-36,30 C-40,-14 40,-14 36,30 L24,44 L22,62 L-22,62 L-24,44Z", "#f6eed8", w=7) + circle(-14, 28, 9, INK) + circle(14, 28, 9, INK) + line("M-7,50 L-7,62 M7,50 L7,62", INK, 5)
POTIONS = {
    "gunpowder_tonic": lambda: bottle(ROUND, "#ff8a1e", "#c23a14", "#fff0b0", g(P.flame(120, 70), 6, 118)),
    "snake_oil": lambda: bottle(SQUARE, "#6ac83a", "#2a7a2e", "#e0ffb0", shape("M-74,-20 L74,-26 L78,96 L-78,100Z", "#efe0b8", [("M-80,60 L80,56 L80,110 L-80,110Z", "#c0a878")], w=7) + line("M-44,74 C-10,90 40,80 30,54 C20,34 -34,50 -30,24 C-24,0 20,4 40,8", INK, 21) + line("M-44,74 C-10,90 40,80 30,54 C20,34 -34,50 -30,24 C-24,0 20,4 40,8", "#3f9a34", 11) + line("M44,8 L62,2 M44,8 L62,14", "#d8301a", 5)),
    "liquid_dynamite": dynamite,
    "potion": lambda: bottle(ROUND, "#4ac0d8", "#1a6a98", "#e0ffff", SKULL),
}


# ---------------------------------------------------------------- powers
def flame_bullet():
    return g(P.flame(330, 230, lean=20), 0, 150) + g(P.bullet(w=9), 0, 40, -90, 1.15)


POWERS = {
    "bandolier_power": lambda: g("".join(g(P.bullet(w=8), x, y, -90, 1.0) for x, y in ((-86, 0), (0, -26), (86, -52))) + shape("M-160,30 L160,-66 L176,0 L-144,96Z", "#8a5230", [("M-160,66 L180,-36 L180,20 L-140,110Z", "#4c2a20")], w=9)),
    "bounty_mark_power": lambda: P.poster(g(P.crosshair(62, "#d8261e", 15), 6, 10), holes=()),
    "gunslinger_form_power": lambda: shape(star(0, 0, 190, 118, 12), "#ffb52e", w=9) + g(P.cylinder(6, last="#ff5a1e", w=7), s=1.05),
    "incendiary_ammo_power": flame_bullet,
    "iron_grit_power": lambda: P.badge(dent=True, w=8),
    "piercing_ammo_power": lambda: shape("M20,-190 L110,-170 L120,170 L30,190Z", "#6a7488", [("M80,-180 L130,-180 L130,190 L84,190Z", "#3a4256")], w=10) + trail(-20, 0, 0, 220, 40, ("#3a9ad8", "#9ae0ff", "#ffffff")) + shape(star(72, 0, 92, 46, 9, R(2), .2), "#fff6b0", w=8) + g(P.slug(tip=P.SILVER, w=8), 200, 0, 0, 1.35),
    "powder_burn_power": lambda: P.flame(320, 210, lean=16) + circle(-96, -8, 21, "#3a3040", INK, 8) + circle(104, -26, 17, "#3a3040", INK, 8) + circle(80, 6, 12, "#3a3040", INK, 7),
    "powder_trail_power": lambda: shape("M-210,150 C-120,70 -60,170 40,100 C100,60 130,80 200,30 L210,86 C140,110 120,110 70,150 C-40,220 -110,130 -190,200Z", "#3a3040", w=9) + g(P.flame(250, 150), -120, 150) + g(P.flame(170, 110), -10, 146) + g(P.flash(R(3)), 130, 60, s=.75),
    "desperado_power": lambda: face(0, 0, .5),
    "power": lambda: P.cylinder(6, w=7),
    "venom_ammo_power": lambda: g(P.bullet(w=8, **VENOM), 0, -30, -90, 1.7) + "".join(shape(f"M{x},{y} C{x - 34},{y + 56} {x + 34},{y + 56} {x},{y}Z", "#a8f02e", w=8) for x, y in ((-90, 60), (90, 80))),
    "cryo_ammo_power": lambda: shape(star(0, 0, 200, 52, 6, R(1), .02), "#c8f4ff", w=9) + g(P.bullet(w=8, **FROST), 0, 0, -60, 1.6),
    "storm_ammo_power": lambda: g(P.bullet(w=8, **SHOCK), -60, 10, -90, 1.6) + bolt(80, -190, .92, 6),
    "concentrated_fire_power": lambda: shape(star(0, 0, 150, 84, 12, R(4), .1), "#ff7a1e", w=9) + g(P.crosshair(150, "#fff6b0", 20), 0, 0),
    "hail_of_bullets_power": lambda: "".join(trail(x - 20, y - 40, 64, 170, 26, ("#ff7a1e", "#ffd23e", "#fffbe0")) + g(P.slug(w=9), x, y, 64, 1.0) for x, y in ((-110, 40), (30, -10), (150, 90))),
    "hot_barrel_power": lambda: g(P.flame(330, 230), 0, 150) + shape("M-30,-150 L30,-150 L36,150 L-36,150Z", "#ff7a3a", [("M4,-160 L50,-160 L50,160 L8,160Z", "#a82a1e")], w=9),
    "gold_rush_power": lambda: "".join(g(P.coin(w=9), x, y, a, 1.0) for x, y, a in ((-96, 70, -12), (96, 70, 12), (0, -70, 0))),
    "gatling_power": lambda: g(barrels(), 30, 0, -8, .75),
    "lead_frenzy_power": lambda: "".join(g(P.slug(w=8), math.cos(a) * 120, math.sin(a) * 120, math.degrees(a), 1.1) for a in (-2.36, -.78, .78, 2.36)) + shape(star(0, 0, 100, 52, 9, R(2), .2), "#ff5a7a", w=8),
    "bounty_hunter_power": lambda: g(P.poster(g(P.crosshair(62, "#d8261e", 15), 6, 10), holes=()), -40, 0, -10) + g(P.badge(w=8), 100, 90, 10, .62),
}


MZ = MUZZLE
EPOCHS = {
    2: lambda: burst("#5a0e14", "#a82420", "#f0662a", 430, 330, 20, seed=62) + face(410, 390, .95) + sparks(62, 560, 320, 520, 26),
    3: lambda: desert("#17305a", "#3a78a8", "#122248", "#0a1430", "#e8f4ff", 740, 210, 80, seed=63) + "".join(shape(f"M{x},{y} l{w},-6 l{w * .2:.0f},14 l{-w * .7:.0f},10 l{-w * .5:.0f},-8Z", "#0a1430", w=0) for x, y, w in ((520, 690, 60), (600, 660, 50), (670, 634, 42), (730, 612, 34), (780, 594, 28))) + hero(300, 690, 1.65, READY, light=CYAN) + sparks(63, 560, 240, 480, 26, ("#ffffff", CYAN)),
    4: lambda: swirl("#123a1e", "#2a7a34", "#7ac83a", 64) + crate(500, 640, 1.7) + obj(POTIONS["snake_oil"](), 500, 330, -6, 1.35, light="#f4ffb0") + obj(POTIONS["gunpowder_tonic"](), 240, 400, -16, .95) + obj(dynamite(), 770, 400, 14, .95) + sparks(64, 500, 300, 480, 22, ("#e0ffb0", YEL)),
    5: lambda: burst("#3a0a0c", "#8e1e14", "#ff6a1e", 520, 380, 22, seed=65) + flames(range(20, 1000, 120), 730, 430, 190, 7) + g(P.flash(R(13), n=13), 600, 320, s=1.9) + obj(P.keg(), 590, 430, 12, 1.35, shade=18) + silhouette(240, 720, 1.5, name=READY, edge="#ffd23e") + flames((60, 330, 520, 760, 930), 760, 230, 150, 9),
    6: lambda: burst("#4a2a08", "#b87a1a", "#ffe690", 500, 360, 30, seed=66) + obj(P.cylinder(5, w=5, rot=0), 500, 360, 0, 2.5, shade=16) + obj(P.bullet(w=4, **GOLD_KW), 520, 330, -38, 2.5, light="#ffffff", shade=8) + sparks(66, 520, 340, 500, 30),
    7: lambda: desert("#b83a18", "#ff9a2e", "#6e2018", "#260a12", "#fff0a0", 500, 330, 170, seed=67) + hero(190, 700, 1.6, AIM) + silhouette(830, 700, 1.6, flip=-1, name=AIM, dx=5, edge="#ff5a3a") + g(P.flash(R(5)), 190 + 1.6 * MZ[0], 700 + 1.6 * MZ[1], s=.42) + g(P.flash(R(6), ("#8e0c14", "#ff3a2a", "#ffd0a0")), 830 - 1.6 * MZ[0], 700 + 1.6 * MZ[1], s=.42) + sparks(67, 500, 330, 380, 20),
}


# ---------------------------------------------------------------- interface
def cards():
    ims = render([card(n) for n in CARDS])
    for name, im in zip(CARDS, ims):
        im = im.convert("RGB")
        save(im, "card_portraits", "big", name + ".png")
        save(im.resize((250, 190), LANCZOS), "card_portraits", name + ".png")
    for name, im in zip(ANCIENT, render([card(n) for n in ANCIENT])):
        save(im.convert("RGB"), "card_portraits", "big", name + ".png")
        save(im.convert("RGB"), "card_portraits", name + ".png")
    default = ims[list(CARDS).index("bandolier_card")].convert("RGB")
    save(default, "card_portraits", "big", "card.png")
    save(default.resize((250, 190), LANCZOS), "card_portraits", "card.png")


def icons():
    box = (1000, 1000, "-300 -300 600 600")
    groups = [(RELICS, "relics"), (POTIONS, "potions"), (POWERS, "powers")]
    ims = iter(render([(*box, f()) for group, _ in groups for f in group.values()]))
    for group, folder in groups:
        for name in group:
            im = next(ims)
            if folder == "relics":
                small = fit(im, 94, 8)
                save(small, folder, name + ".png")
                save(outline(small, 2), folder, name + "_outline.png")
                save(fit(im, 256, 14), folder, "big", name + ".png")
            elif folder == "potions":
                small = fit(im, 256, 22)
                save(small, folder, name + ".png")
                save(outline(small, 5), folder, "outline", name + ".png")
            else:
                save(fit(im, 64, 2), folder, name + ".png")
                save(fit(im, 256, 12), folder, "big", name + ".png")


def epochs():
    for n, im in zip(EPOCHS, render([(833, 533, "0 70 1000 640", f()) for f in EPOCHS.values()])):
        save(im.convert("RGB"), "timeline", f"gunslinger{n}_epoch.png")


if __name__ == "__main__":
    for job in sys.argv[1:] or ("cards", "icons", "epochs"):
        {"cards": cards, "icons": icons, "epochs": epochs}[job]()
        print(job, "ok")
