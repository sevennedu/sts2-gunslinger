"""Character select: the painted background, the button pictures, the top bar icon and the map marker."""
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import painted
from assets import IMG, LANCZOS, fit, outline, save

HEAD = (1420, 110, 2380, 1110)  # hat, face and scarf in the painting
GOLD = (196, 134, 44)


def background():
    """The painting at 2112 x 1188 around the 1920 x 1080 screen, its edges stretched to 2600 x 1340 for unusual screens."""
    im = np.asarray(Image.open(os.path.join(painted.SRC, "select.jpg")).resize((2112, 1188), LANCZOS)).astype(np.float32)
    x = np.linspace(0, 1, 2112, dtype=np.float32)[None, :, None]
    grey = im.mean(2, keepdims=True)
    im = (grey + (im - grey) * 1.12) * (.46 + .44 * np.clip(x / .6, 0, 1)) * np.float32([1, .93, .86])  # deeper colour, darker behind the menu text
    im = np.clip(im, 0, 255).astype(np.uint8)
    edge = lambda part, size: cv2.GaussianBlur(cv2.resize(part, size, interpolation=cv2.INTER_LINEAR), (0, 0), 6)
    im = np.hstack([edge(im[:, :24], (160, 1188)), im, edge(im[:, -16:], (328, 1188))])
    return Image.fromarray(np.vstack([edge(im[:8], (2600, 70)), im, edge(im[-6:], (2600, 82))]))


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
    background().save(os.path.join(IMG, "charselect", "backdrop.jpg"), quality=94)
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
