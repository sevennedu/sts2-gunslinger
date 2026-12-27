"""The painted Gunslinger: cuts the pictures in src/ out of their grey background and gives every pose the same scale and feet."""
import os
import tempfile

import cv2
import numpy as np
from PIL import Image

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
SOURCE = {"bust": "select"}
TALL = 272  # height of the combat stance in scene units
# pose -> (picture height relative to the stance's drawing scale, x that sits over the scene's origin, y of the ground), in source pixels
POSES = {"idle": (1, 880, 2105), "fire": (1, 880, 2105), "reload": (1, 880, 2105), "power": (1, 880, 2105), "hurt": (1, 880, 2105), "dead": (1.08, 1180, 1500), "rest": (.85, 1000, 1810)}
GUNS = {"idle": (1290, 940, 1700, 1180), "fire": (1330, 640, 1728, 900), "reload": (1165, 690, 1530, 960), "power": (1180, 450, 1480, 820), "hurt": (1240, 860, 1690, 1230), "dead": (1040, 1320, 1560, 1540)}  # boxes around the steel
UNIT = TALL / 1755  # scene units per source pixel of the stance


def cut(name):
    """RGBA picture without its background; the ground shadow goes too."""
    im = cv2.imread(os.path.join(SRC, name + ".jpg"))
    h, w = im.shape[:2]
    soft = cv2.bilateralFilter(im, 9, 24, 5)
    step = 1 if name == "rest" else 3  # its stretched leg fades into the shadow
    mask = np.zeros((h + 2, w + 2), np.uint8)
    flags = 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY
    for p in ((3, 3), (w - 4, 3), (3, h - 4), (w - 4, h - 4)):
        cv2.floodFill(soft, mask, p, 0, (step,) * 3, (step,) * 3, flags)
    back = mask[1:-1, 1:-1] > 0
    # gaps the flood cannot reach (between arm and body, inside the trigger guard): same grey, flat, not tiny
    ref = np.median(im[back], 0)
    flat = (np.abs(soft.astype(int) - ref).max(2) < 9) & ~back
    n, lab, stats, _ = cv2.connectedComponentsWithStats(flat.astype(np.uint8), connectivity=4)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] > 260:
            back |= lab == i
    fig = (~back).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fig)
    fig = np.isin(lab, [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] > 3000]).astype(np.uint8)
    fig = cv2.erode(fig, np.ones((5, 5), np.uint8))
    if name in GUNS:  # steel is almost the background's grey: compare with the grey right around it instead
        l, t, r, b = GUNS[name]
        box = cv2.medianBlur(im, 5)[t:b, l:r].astype(int)
        steel = (np.abs(box - np.median(im[t:b, l:r][back[t:b, l:r]], 0)).max(2) > 7).astype(np.uint8)
        steel = cv2.morphologyEx(steel, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        n, lab, stats, _ = cv2.connectedComponentsWithStats(steel)
        steel = np.isin(lab, [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] > 1500]).astype(np.uint8)
        fig[t:b, l:r] |= cv2.erode(steel, np.ones((3, 3), np.uint8))
    a = cv2.GaussianBlur(fig.astype(np.float32), (0, 0), 1.2)
    rgb = im[..., ::-1].astype(np.float32)
    # calmer colours, closer to the base characters
    grey = rgb @ np.float32([.299, .587, .114])
    rgb = (grey[..., None] + (rgb - grey[..., None]) * .76 - 105) * .9 + 109
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8), "RGBA")


def tail(im):
    """Weight of the loose end of the scarf: red, and to the left of the neck."""
    p = np.asarray(im).astype(int)
    red = (p[..., 3] > 60) & (p[..., 0] > p[..., 1] * 1.45) & (p[..., 0] > p[..., 2] * 1.3)
    y, x = np.mgrid[:p.shape[0], :p.shape[1]]
    return red & (x < 860) & (y < 860), x, y


def bust():
    """The figure of the select screen without the desert behind it."""
    full = cv2.imread(os.path.join(SRC, "select.jpg"))
    im = cv2.resize(full, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA)
    h, w = im.shape[:2]
    hue, sat, _ = cv2.split(cv2.cvtColor(im, cv2.COLOR_BGR2HSV))
    x = np.mgrid[:h, :w][1] / w

    def area(points):
        out = np.zeros((h, w), np.uint8)
        cv2.fillPoly(out, [(np.array(points) * [w, h]).astype(np.int32)], 1)
        return out > 0

    maybe = area([(.55, .10), (.68, .08), (.80, .12), (.88, .25), (.89, .05), (.93, .04), (.98, .55), (.96, .8), (.88, .99), (.42, .99), (.35, .95), (.35, .75), (.17, .72), (.40, .5), (.2, .28), (.28, .22), (.42, .33), (.54, .33), (.56, .22)])
    hat = area([(.556, .194), (.60, .198), (.645, .215), (.668, .112), (.695, .102), (.752, .104), (.774, .124), (.777, .165), (.777, .235), (.82, .265), (.86, .307), (.806, .33), (.72, .30), (.60, .232)])
    cloth = (hue > 70) & (hue < 110) & (sat > 40) | ((hue < 7) | (hue > 172)) & (sat > 110) & (x < .78)
    m = np.full((h, w), cv2.GC_BGD, np.uint8)
    m[cv2.dilate(maybe.astype(np.uint8), np.ones((40, 40))) > 0] = cv2.GC_PR_BGD
    m[maybe] = cv2.GC_PR_FGD
    m[cloth | hat] = cv2.GC_FGD
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    fig = cv2.morphologyEx(np.isin(m, (1, 3)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3)))
    _, lab, stats, _ = cv2.connectedComponentsWithStats(fig)
    fig = (lab == 1 + np.argmax(stats[1:, 4])).astype(np.uint8)
    fig = cv2.morphologyEx(fig, cv2.MORPH_CLOSE, np.ones((9, 9)))
    a = cv2.GaussianBlur(cv2.resize(fig.astype(np.float32), (full.shape[1], full.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 3)
    a = np.clip((a - .5) * 3, 0, 1)  # smooth, one or two pixels inside the edge
    return Image.fromarray(np.dstack([full[..., ::-1], a * 255]).astype(np.uint8), "RGBA")


def cached(name):
    """Path of the cut picture, made once per change of its source."""
    out = os.path.join(tempfile.gettempdir(), f"gunslinger_cut_{name}_{int(max(os.path.getmtime(p) for p in (os.path.join(SRC, SOURCE.get(name, name) + '.jpg'), __file__)))}.png")
    if not os.path.exists(out):
        im = bust() if name == "bust" else cut(name)
        if name == "reload":  # this pose was painted without the loose end of the scarf: borrow the stance's
            idle = np.asarray(Image.open(cached("idle"))).copy()
            idle[..., 3] = np.minimum(idle[..., 3], cv2.GaussianBlur(tail(idle)[0].astype(np.float32) * 255, (0, 0), 1).astype(np.uint8))
            im = Image.alpha_composite(Image.fromarray(idle), im)
        im.save(out)
    return out


def place(name, x, y):
    """Source pixel -> scene units, with (0, 0) on the ground between the feet."""
    k, cx, cy = POSES[name]
    return (x - cx) * k * UNIT, (y - cy) * k * UNIT


def picture(name, px, pad=0):
    """(image at px pixels per scene unit, its left, its top), trimmed to the figure plus a border of pad units."""
    im = Image.open(cached(name))
    k = POSES[name][0] * UNIT * px
    l, t, r, b = im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
    m = pad / (POSES[name][0] * UNIT)
    box = tuple(round(v) for v in (l - m, t - m, r + m, b + m))
    x, y = place(name, *box[:2])
    im = im.crop(box)
    return im.convert("RGBa").resize((round(im.width * k), round(im.height * k)), Image.Resampling.LANCZOS).convert("RGBA"), x, y, box
