"""Small SVG toolkit: builds drawings as strings and renders them with a headless browser."""
import math
import os
import random
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

INK = "#120b12"
_uid = 0


def uid(prefix="i"):
    global _uid
    _uid += 1
    return f"{prefix}{_uid}"


def pts(points):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points) + "Z"


def shape(d, fill, facets=(), ol=INK, w=2.4):
    """A flat shape with colour facets clipped inside it and an outline on top."""
    c = uid("c")
    inner = "".join(f'<path d="{fd}" fill="{ff}"/>' for fd, ff in facets)
    clip = f'<clipPath id="{c}"><path d="{d}"/></clipPath>' if facets else ""
    body = f'<g clip-path="url(#{c})">{inner}</g>' if facets else ""
    line = f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="{w}" stroke-linejoin="round"/>' if w else ""
    return f'{clip}<path d="{d}" fill="{fill}"/>{body}{line}'


def line(d, color, w, cap="round", extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round" {extra}/>'


def circle(x, y, r, fill, ol=None, w=0, extra=""):
    stroke = f' stroke="{ol}" stroke-width="{w}"' if ol else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"{stroke} {extra}/>'


def g(content, x=0, y=0, rot=0, s=1, sx=None, filt=None, op=None, extra=""):
    sx = s if sx is None else sx
    a = f' filter="url(#{filt})"' if filt else ""
    o = f' opacity="{op}"' if op is not None else ""
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sx},{s})"{a}{o} {extra}>{content}</g>'


def star(cx, cy, r1, r2, n, rng=None, jitter=0.0, rot=0.0):
    out = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        if rng:
            r *= 1 + rng.uniform(-jitter, jitter)
        a = rot + i * math.pi / n
        out.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts(out)


# rough: hand-cut brush edges. grain: dry-brush streaks. rim: yellow key light plus ink on the far side, the game's card look.
DEFS = """
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="4"/>
 <feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="paint" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="9" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency=".02 .16" numOctaves="3" seed="3"/>
 <feColorMatrix values="0 0 0 0 .05  0 0 0 0 .02  0 0 0 0 .06  1.35 0 0 0 -.7" result="k"/>
 <feComposite in="k" in2="s" operator="in" result="kk"/>
 <feMerge><feMergeNode in="s"/><feMergeNode in="kk"/></feMerge></filter>
<filter id="blur4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="blur12" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="blur30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
"""


def rim(color="#ffe65c", dx=-7, dy=6, ink=.8, shade=16):
    """Filter markup + id for a key light coming from the upper right (negative dx) or left (positive dx)."""
    i = uid("rim")
    s = -shade if dx > 0 else shade
    return i, (f'<filter id="{i}" x="-10%" y="-10%" width="120%" height="120%">'
               f'<feOffset in="SourceAlpha" dx="{s}" dy="{-shade // 2}" result="a"/><feComposite in="SourceAlpha" in2="a" operator="out" result="b"/>'
               f'<feFlood flood-color="{INK}" flood-opacity="{ink}"/><feComposite in2="b" operator="in" result="sh"/>'
               f'<feOffset in="SourceAlpha" dx="{dx}" dy="{dy}" result="c"/><feComposite in="SourceAlpha" in2="c" operator="out" result="d"/>'
               f'<feFlood flood-color="{color}"/><feComposite in2="d" operator="in" result="li"/>'
               '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="sh"/><feMergeNode in="li"/></feMerge></filter>')


def lit(content, **kw):
    i, f = rim(**kw)
    return f'{f}<g filter="url(#{i})">{content}</g>'


def _browser():
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome or Edge is needed to render the art")


def render(items, workers=3):
    """items: [(width, height, view_box, svg)] -> list of RGBA images, transparent where nothing is drawn."""
    pages, page, x, y, row = [], [], 0, 0, 0
    for idx, (w, h, vb, body) in enumerate(items):
        if x + w > 3000:
            x, y, row = 0, y + row, 0
        if y + h > 2400 and page:
            pages.append(page)
            page, x, y, row = [], 0, 0, 0
        page.append((idx, x, y, w, h, vb, body))
        x, row = x + w, max(row, h)
    pages.append(page)
    out = [None] * len(items)
    exe, tmp = _browser(), tempfile.mkdtemp(prefix="gunslinger_art_")

    def shoot(n):
        pw = max(p[1] + p[3] for p in pages[n])
        ph = max(p[2] + p[4] for p in pages[n])
        html = "".join(f'<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:{px}px;top:{py}px;overflow:hidden" '
                       f'width="{w}" height="{h}" viewBox="{vb}">{body}</svg>' for _, px, py, w, h, vb, body in pages[n])
        src, png = os.path.join(tmp, f"{n}.html"), os.path.join(tmp, f"{n}.png")
        with open(src, "w", encoding="utf-8") as f:
            f.write(f'<!DOCTYPE html><body style="margin:0;background:transparent"><svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>{html}')
        subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--default-background-color=00000000",
                        f"--user-data-dir={os.path.join(tmp, f'p{n}')}", f"--window-size={pw},{ph + 200}", f"--screenshot={png}", "file:///" + src.replace("\\", "/")],
                       check=True, capture_output=True, timeout=100)
        sheet = Image.open(png).convert("RGBA")
        for i, px, py, w, h, _, _ in pages[n]:
            out[i] = sheet.crop((px, py, px + w, py + h))

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(shoot, range(len(pages))))
    shutil.rmtree(tmp, ignore_errors=True)
    return out
