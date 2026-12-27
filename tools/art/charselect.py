"""Character select: the painted background, the button pictures, the top bar icon and the map marker."""
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import painted
from assets import IMG, LANCZOS, fit, outline, save

HEAD = (1420, 110, 2380, 1110)  # hat, face and scarf in the painting
GOLD = (196, 134, 44)


def frame(im):
    """A 2112 x 1188 picture around the 1920 x 1080 screen, its edges stretched to 2600 x 1340 for unusual screens."""
    edge = lambda part, size: cv2.GaussianBlur(cv2.resize(part, size, interpolation=cv2.INTER_LINEAR), (0, 0), 6)
    im = np.hstack([edge(im[:, :24], (160, 1188)), im, edge(im[:, -16:], (328, 1188))])
    return np.vstack([edge(im[:8], (2600, 70)), im, edge(im[-6:], (2600, 82))])


def background():
    """The whole painting."""
    im = np.asarray(Image.open(os.path.join(painted.SRC, "select.jpg")).resize((2112, 1188), LANCZOS)).astype(np.float32)
    x = np.linspace(0, 1, 2112, dtype=np.float32)[None, :, None]
    grey = im.mean(2, keepdims=True)
    im = (grey + (im - grey) * 1.12) * (.46 + .44 * np.clip(x / .6, 0, 1)) * np.float32([1, .93, .86])  # deeper colour, darker behind the menu text
    return Image.fromarray(frame(np.clip(im, 0, 255).astype(np.uint8)))


# outlines in the pixels of background()
HAT = [(1311, 291), (1322, 281), (1400, 278), (1470, 282), (1517, 288), (1550, 206), (1563, 193), (1600, 186), (1650, 189), (1700, 199), (1750, 215), (1792, 235), (1805, 249), (1807, 340), (1850, 353), (1900, 371), (1950, 394), (1986, 415), (2003, 434), (2003, 445), (1985, 457), (1950, 470), (1900, 481), (1850, 484), (1790, 478), (1750, 469), (1700, 456), (1650, 441), (1600, 425), (1550, 409), (1496, 397), (1450, 375), (1400, 352), (1350, 327)]
HEAD_TOP = [(1494, 380), (1560, 350), (1740, 380), (1795, 440), (1795, 482), (1494, 482)]  # what the hat hides of the head
ARM = [(1935, 984), (1914, 962), (1870, 993), (1852, 967), (1849, 1018), (1807, 1059), (1804, 1119), (1860, 1170), (1940, 1250), (2110, 1250), (2400, 800), (2400, 60), (1900, 60), (1900, 760), (1985, 906), (1990, 925), (1970, 975), (1951, 995)]
SHOULDER = [(1800, 930), (1935, 930), (1960, 1000), (1840, 1120), (1780, 1120), (1780, 1000)]  # the sleeve goes on under the cape
BARREL = [(1998, 396), (2030, 396), (2020, 470), (1984, 470)]
SKY = [(1896, 760), (1896, 862), (1926, 909), (1954, 947), (1936, 985), (1951, 995), (1970, 975), (1990, 925), (1985, 906), (2010, 860), (1960, 760)]
SCARF = [(1326, 480), (1326, 584), (1300, 589), (1250, 603), (1200, 620), (1165, 631), (1150, 649), (1115, 692), (540, 720), (540, 340), (700, 330), (840, 330)]
CAPE = [(1000, 740), (1000, 948), (994, 950), (945, 1040), (896, 1114), (896, 1200), (500, 1200), (500, 780)]


def area(points, soft=1.0):
    big = np.zeros((1340, 2600), np.uint8)
    cv2.fillPoly(big, [np.array(points, np.int32)], 255, cv2.LINE_AA)
    return cv2.GaussianBlur(big, (0, 0), soft).astype(np.float32) / 255


def grown(mask, by):
    """The mask, by pixels wider."""
    return cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * by + 1,) * 2))


def fill(rgb, hole, near):
    """rgb with the hole painted from the colours around it that belong to near."""
    known = ((hole < .5) & (near > .95)).astype(np.float32)
    out, seen = np.zeros_like(rgb), np.zeros_like(known)
    for s in (2, 5, 12, 30, 80, 200):  # the closest colours that exist, then farther ones
        small = cv2.resize(np.dstack([rgb * known[..., None], known]), None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA)
        far = cv2.resize(cv2.GaussianBlur(small, (0, 0), 1.6), (2600, 1340), interpolation=cv2.INTER_LINEAR)
        w = np.clip(far[..., 3] * 6, 0, 1) * (1 - seen)
        out += far[..., :3] / np.maximum(far[..., 3:], 1e-4) * w[..., None]
        seen += w
    k = np.clip(hole, 0, 1)[..., None]
    return rgb * (1 - k) + out / np.maximum(seen, 1e-4)[..., None] * k


def layers():
    """The painting in pieces that can move: {name: (picture, left, top)}, back to front."""
    rgb = np.asarray(background()).astype(np.float32)
    fig = np.asarray(Image.open(painted.cached("bust")).getchannel("A").resize((2112, 1188), LANCZOS))
    fig = grown(frame(np.repeat(fig[..., None], 3, 2))[..., 0], 2).astype(np.float32) / 255  # with the thin rim of light
    y, x = np.mgrid[:1340, :2600]
    # the torn hem of the cape is darker than the cut can tell from the desert
    hem = ((rgb[..., 1] > rgb[..., 0] * .93) & (x > 520) & (x < 1000) & (y > 790) & (y < 1200)).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(hem, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)))
    hem = grown((lab == 1 + np.argmax(stats[1:, 4])).astype(np.uint8), 1)
    fig = np.maximum(fig, cv2.GaussianBlur(hem.astype(np.float32), (0, 0), 1)) * (1 - area(SKY))

    hat = area(HAT)
    scarf, cape, arm = (fig * area(p) for p in (SCARF, CAPE, ARM))
    arm_all = np.maximum(arm * (1 - hat), np.maximum(area(SHOULDER) * (1 - area(SKY)), area(BARREL)))
    body = np.clip(fig - area(SCARF) - area(CAPE) - area(ARM), 0, 1) * (1 - hat)
    body *= (y > 482) | (y > 380) & (x > 1455) & (x < 1796)  # crumbs around the hat
    body_all = np.maximum(body, area(HEAD_TOP))
    under = lambda part, by: np.maximum(part, grown(part, by) * fig)  # goes on a little behind the body
    scarf_all, cape_all = under(scarf, 24), under(cape, 24)

    everything = np.maximum(fig, hat)
    pieces = {"scarf": (fill(rgb, scarf_all - scarf, scarf), scarf_all), "cape": (fill(rgb, cape_all - cape, cape), cape_all),
              "arm": (fill(rgb, np.clip(arm_all - arm * (1 - hat), 0, 1), arm * (1 - hat)), arm_all),
              "body": (fill(rgb, np.clip(body_all - body, 0, 1) * area(HEAD_TOP), body * (y < 520) * (y > 400) * (x > 1494)), body_all), "hat": (rgb, hat)}
    out = {"backdrop": (Image.fromarray(np.clip(fill(rgb, grown(everything, 12), 1 - everything), 0, 255).astype(np.uint8)), 0, 0)}
    for name, (color, a) in pieces.items():
        _, lab, stats, _ = cv2.connectedComponentsWithStats((a > .02).astype(np.uint8))
        a = a * (lab == 1 + np.argmax(stats[1:, 4]))  # without loose crumbs
        im = Image.fromarray(np.dstack([np.clip(color, 0, 255), a * 255]).astype(np.uint8), "RGBA")
        l, t, r, b = im.getchannel("A").point(lambda v: 255 if v > 2 else 0).getbbox()
        box = (l - 2, max(t - 50, 0), r + 2, min(b + 50, 1340))  # room for the cloth to wave
        out[name] = im.crop(box), box[0], box[1]
    return out


def button(locked=False):
    """528 x 780 portrait with the thin bevel of the game's buttons."""
    fig = Image.open(painted.cached("bust")).crop((1290, 130, 2330, 1512))
    fig = fig.resize((round(fig.width * .62), round(fig.height * .62)), LANCZOS)
    art = Image.new("RGBA", (528, 780), (60, 60, 60, 255) if locked else (*GOLD, 255))
    if locked:
        fig = Image.composite(Image.new("RGBA", fig.size, (0, 0, 0, 255)), Image.new("RGBA", fig.size), fig.getchannel("A"))
    art.alpha_composite(fig.crop((60, 0, 588, 780 - 10)), (0, 10))
    bevel = Image.new("RGBA", art.size)
    d = ImageDraw.Draw(bevel)
    d.polygon([(0, 0), (528, 0), (516, 12), (12, 12), (12, 768), (0, 780)], (255, 255, 255, 66))
    d.polygon([(528, 0), (528, 780), (0, 780), (12, 768), (516, 768), (516, 12)], (0, 0, 0, 76))
    return Image.alpha_composite(art, bevel).convert("RGB")


def icon():
    """Hat, face and neckerchief, without the shoulders."""
    im = Image.open(painted.cached("bust")).crop(HEAD)
    keep = Image.new("L", im.size)
    ImageDraw.Draw(keep).polygon([(0, 0), (960, 0), (960, 520), (660, 560), (650, 800), (520, 930), (380, 860), (60, 540), (0, 480)], 255)
    im.putalpha(Image.composite(im.getchannel("A"), Image.new("L", im.size), keep.filter(ImageFilter.GaussianBlur(2))))
    return fit(im, 128, 4)


def main():
    os.makedirs(os.path.join(IMG, "charselect"), exist_ok=True)
    for name, (im, x, y) in layers().items():
        im.save(os.path.join(IMG, "charselect", name + (".jpg" if name == "backdrop" else ".png")), **({"quality": 94} if name == "backdrop" else {"optimize": True}))
        print(name, im.size, (x, y))
    save(button().resize((132, 195), LANCZOS), "charui", "char_select_gunslinger.png")
    save(button(True).resize((132, 195), LANCZOS), "charui", "char_select_gunslinger_locked.png")
    small = icon()
    for name in ("character_icon_gunslinger", "map_marker_gunslinger"):
        save(small, "charui", name + ".png")
    save(outline(small, 3), "charui", "character_icon_gunslinger_outline.png")
    Image.open(os.path.join(painted.SRC, "select.jpg")).crop((1080, 60, 2532, 1512)).resize((420, 420), LANCZOS).save(os.path.join(IMG, "..", "mod_image.png"), optimize=True)


if __name__ == "__main__":
    main()
    print("select ok")
