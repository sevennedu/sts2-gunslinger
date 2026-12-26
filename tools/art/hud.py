"""Combat HUD: the pocket watch that shows Energy, and the revolver cylinder that shows Ammo."""
import math
import os

from assets import IMG, LANCZOS, fit, save
from portrait import BRASS, STEEL, form, rimmed, st, tone
from svg import circle, g, render

GOLD, GOLD_D, GOLD_DD, GOLD_L, GOLD_H = "#e2a83a", "#a86a22", "#5f3818", "#f8d070", "#fff4c0"
DIAL, DIAL_D, DIAL_L = "#1f6d78", "#103c48", "#3fa6a8"
INK = "#1f1218"


def disc(r):
    return f"M{-r},0 A{r},{r} 0 1 1 {r},0 A{r},{r} 0 1 1 {-r},0Z"


def watch_case(w=5.0):
    s = f'<path d="M-24,-108 C-30,-134 30,-134 24,-108" fill="none" stroke="{INK}" stroke-width="{12 + w}"/><path d="M-24,-108 C-30,-134 30,-134 24,-108" fill="none" stroke="{GOLD}" stroke-width="9"/>'
    s += form("M-15,-112 L15,-112 L18,-92 L-18,-92Z", GOLD, tone("M-20,-114 L-5,-114 L-5,-90 L-20,-90Z", GOLD_D) + tone("M4,-112 L9,-112 L9,-92 L4,-92Z", GOLD_H), w=w)
    s += form(disc(99), GOLD, tone("M-110,-20 C-60,40 40,70 110,30 L110,110 L-110,110Z", GOLD_D, "b6") + tone("M-110,40 C-40,96 50,96 110,60 L110,110 L-110,110Z", GOLD_DD, "b6", .8) + st(GOLD_H, (-84, -34, -58, -88, 20, -92, 7)), w=w)
    return s + form(disc(80), DIAL_D, "", w=w)


def watch_dial():
    s = form(disc(77), DIAL, tone("M-90,10 C-40,50 40,50 90,0 L90,90 L-90,90Z", DIAL_D, "b6"), w=.01)
    return s + "".join(f'<path d="M0,-73 V{-56 if i % 3 == 0 else -64}" stroke="{GOLD_L}" stroke-width="{7 if i % 3 == 0 else 4}" stroke-linecap="round" transform="rotate({i * 30})"/>' for i in range(12))


def hand(length, w):
    return f'<path d="M{-w},12 L{-w * .55},{-length + 12} L0,{-length} L{w * .55},{-length + 12} L{w},12 Q0,20 {-w},12Z" fill="{GOLD_L}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'


def glass():
    return f'<circle r="26" fill="{DIAL_D}" opacity=".55" filter="url(#b6)"/>' + f'<path d="M-66,-22 C-58,-56 -24,-72 12,-68 C-20,-58 -44,-40 -52,-10Z" fill="#dffcff" opacity=".42"/>' + st("#ffffff", (30, 62, 56, 48, 64, 20, 4), op=.35)


def watch(simple=False):
    s = watch_case(9 if simple else 5) + watch_dial() + ("" if simple else g(hand(66, 7), rot=0) + g(hand(46, 8), rot=60)) + glass()
    return s if not simple else watch_case(12) + form(disc(76), DIAL, tone("M-90,10 C-40,50 40,50 90,0 L90,90 L-90,90Z", DIAL_D), w=.01) + g(hand(66, 13), rot=0) + g(hand(50, 13), rot=90)


def bullet(w=4.0):
    """One upright round, 60 x 128 around the origin."""
    tip = ("#c4673a", "#7a3626", "#f4ac7c")
    s = form("M-18,-12 C-17,-38 -8,-54 0,-58 C8,-54 17,-38 18,-12Z", tip[0], tone("M-24,-60 L-6,-60 L-9,-8 L-24,-8Z", tip[1]) + tone("M4,-46 L9,-38 L11,-10 L5,-10Z", tip[2]), w=w)
    s += form("M-20,-14 L20,-14 L20,48 L-20,48Z", BRASS[0], tone("M-22,-16 L-7,-16 L-7,50 L-22,50Z", BRASS[1]) + tone("M3,-16 L10,-16 L10,50 L3,50Z", BRASS[4]), w=w)
    return s + form("M-24,46 L24,46 L24,59 L-24,59Z", BRASS[0], tone("M-26,44 L-8,44 L-8,62 L-26,62Z", BRASS[2]) + tone("M4,44 L12,44 L12,62 L4,62Z", BRASS[4]), w=w)


def cylinder():
    """The revolver's cylinder from behind, without its chambers: AmmoDisplay places one per point of capacity."""
    s = form(disc(122), STEEL[0], tone("M-130,0 C-70,70 70,70 130,10 L130,130 L-130,130Z", STEEL[1], "b6") + st(STEEL[4], (-104, -44, -66, -108, 24, -110, 9)), w=9)
    s += f'<circle r="106" fill="none" stroke="{INK}" stroke-width="3" opacity=".55"/>'
    return s + form(disc(26), STEEL[1], tone("M-30,2 C-10,18 16,16 30,2 L30,30 L-30,30Z", STEEL[2], "b2"), w=6) + circle(0, 0, 9, INK)


def chamber(kind):
    """One chamber, seen from behind: the brass base of a round, or a dark hole."""
    if kind == "empty":
        return form(disc(108), "#150d14", tone("M-110,-110 H110 V-20 C40,-70 -40,-70 -110,-20Z", "#060306", "b6") + st("#8d8794", (-70, 62, 0, 104, 70, 62, 8), op=.6), w=14)
    rim, dark, light, primer = (GOLD, GOLD_D, GOLD_H, "#c07a3a") if kind == "loaded" else ("#ff5a2a", "#a81420", "#ffd0a0", "#ffe08a")
    s = form(disc(108), rim, tone("M-120,10 C-50,80 50,80 120,10 L120,120 L-120,120Z", dark, "b6") + st(light, (-78, -40, -46, -86, 24, -84, 13)), w=14)
    return s + form(disc(42), primer, tone("M-50,6 C-16,30 20,30 50,6 L50,50 L-50,50Z", dark, "b6"), w=9)


def ammo_cost(w=6.0):
    """Card cost: a dark steel chamber with a round in it. The number is written over the middle."""
    s = form(disc(92), STEEL[0], tone("M-100,-10 C-40,50 40,50 100,10 L100,100 L-100,100Z", STEEL[1], "b6") + st(STEEL[4], (-78, -36, -50, -82, 20, -86, 8)), w=w + 3)
    return s + form(disc(70), "#2a1d26", "", w=w) + g(bullet(w=w), s=1.28)


LAYERS = {"energy_case": watch_case, "energy_dial": watch_dial, "energy_minute": lambda: hand(70, 7), "energy_hour": lambda: hand(48, 8), "energy_glass": glass}


def energy_scene():
    out = [f"[gd_scene load_steps={len(LAYERS) + 1} format=3]", *(f'[ext_resource type="Texture2D" path="res://Gunslinger/images/charui/{n}.png" id="{n}"]' for n in LAYERS)]
    full = "anchor_right = 1.0\nanchor_bottom = 1.0\ngrow_horizontal = 2\ngrow_vertical = 2\nmouse_filter = 2"
    out.append('[node name="GunslingerEnergyCounter" type="Control"]\nlayout_mode = 3\nanchors_preset = 0\noffset_right = 128.0\noffset_bottom = 128.0\npivot_offset = Vector2(64, 64)')
    out.append(f'[node name="Layers" type="Control" parent="."]\nunique_name_in_owner = true\nlayout_mode = 1\nanchors_preset = 15\n{full}')

    def layer(name, tex, parent):
        out.append(f'[node name="{name}" type="TextureRect" parent="{parent}"]\nlayout_mode = 1\nanchors_preset = 15\n{full}\npivot_offset = Vector2(64, 64)\ntexture = ExtResource("{tex}")\nexpand_mode = 1\nstretch_mode = 5')

    layer("Case", "energy_case", "Layers")
    layer("Dial", "energy_dial", "Layers")
    out.append(f'[node name="RotationLayers" type="Control" parent="Layers"]\nunique_name_in_owner = true\nlayout_mode = 1\nanchors_preset = 15\n{full}')
    layer("Hour", "energy_hour", "Layers/RotationLayers")
    layer("Minute", "energy_minute", "Layers/RotationLayers")
    layer("Glass", "energy_glass", "Layers")
    return "\n\n".join(out) + "\n"


def main():
    from portrait import DEFS
    big = (512, 512, "-140 -140 280 280")
    kinds = ("loaded", "empty", "last")
    ims = render([(*big, DEFS + f()) for f in LAYERS.values()] + [(*big, DEFS + rimmed(watch(), "#fff0b0", 3, 4)), (*big, DEFS + watch(True)), (*big, DEFS + ammo_cost()), (*big, DEFS + bullet(w=11)), (*big, DEFS + cylinder()), *((256, 256, "-120 -120 240 240", DEFS + chamber(k)) for k in kinds)])
    for name, im in zip(LAYERS, ims):
        save(im.resize((256, 256), LANCZOS), "charui", name + ".png")
    energy, energy_small, ammo, ammo_small, wheel, *chambers = ims[len(LAYERS):]
    save(fit(energy, 74, 0), "charui", "big_energy.png")
    save(fit(energy_small, 24, 0), "charui", "text_energy.png")
    save(fit(ammo, 74, 1), "charui", "ammo_icon.png")
    save(fit(ammo_small, 24, 0), "charui", "text_ammo.png")
    save(wheel.resize((192, 192), LANCZOS), "charui", "ammo_cylinder.png")
    for k, im in zip(kinds, chambers):
        save(im.resize((64, 64), LANCZOS), "charui", f"ammo_{k}.png")
    with open(os.path.join(IMG, "..", "scenes", "gunslinger_energy_counter.tscn"), "w", encoding="utf-8", newline="\n") as f:
        f.write(energy_scene())


if __name__ == "__main__":
    main()
    print("hud ok")
