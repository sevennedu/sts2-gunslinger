"""The Gunslinger for the character select screen, the select button and the top bar icon, plus the painted brushes the HUD shares."""
import math

from gunslinger import EYES, PARTS, figure
from svg import g, uid

LINE = "#1f1218"
STEEL = ("#7c7885", "#4e4a58", "#2a2732", "#aeaab8", "#ece8f2")
BRASS = ("#c98f35", "#8a5722", "#54321a", "#efc05a", "#fff0b0")
DEFS = """<defs>
<filter id="pbrush" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency=".02 .06" numOctaves="3" seed="9" result="t"/><feColorMatrix in="t" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .55 0 0 0 -.24" result="s"/><feComposite in="s" in2="d" operator="in" result="si"/>
<feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="2" result="f"/><feColorMatrix in="f" values="0 0 0 0 1  0 0 0 0 .9  0 0 0 0 .75  0 .12 0 0 -.05" result="w"/><feComposite in="w" in2="d" operator="in" result="wi"/>
<feMerge><feMergeNode in="d"/><feMergeNode in="si"/><feMergeNode in="wi"/></feMerge></filter>
<filter id="b2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter><filter id="b6" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter><filter id="b18" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="18"/></filter></defs>"""


def taper(x0, y0, cx, cy, x1, y1, w):
    """Brush stroke along a quadratic curve, thin at both ends."""
    n = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / n * w, (x1 - x0) / n * w
    return f"M{x0},{y0} Q{cx + nx:.1f},{cy + ny:.1f} {x1},{y1} Q{cx - nx:.1f},{cy - ny:.1f} {x0},{y0}Z"


def st(color, *strokes, op=1.0, blur=None):
    return f'<path d="{" ".join(taper(*s) for s in strokes)}" fill="{color}" opacity="{op}"' + (f' filter="url(#{blur})"' if blur else "") + "/>"


def form(d, base, inner="", w=4.0, line=LINE):
    """A painted volume: base tone, tones and strokes clipped to it, thin line."""
    i = uid("f")
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{base}"/><g clip-path="url(#{i})">{inner}</g><path d="{d}" fill="none" stroke="{line}" stroke-width="{w}" stroke-linejoin="round"/>'


def tone(d, color, blur="b2", op=1.0):
    return f'<path d="{d}" fill="{color}" opacity="{op}" filter="url(#{blur})"/>'


def rimmed(content, color, dx, dy, op=.95):
    """Thin light along the edges that face (-dx, -dy)."""
    i = uid("r")
    return (f'<filter id="{i}" x="-10%" y="-10%" width="120%" height="120%"><feOffset in="SourceAlpha" dx="{dx}" dy="{dy}" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feGaussianBlur in="e" stdDeviation="1.3" result="eb"/>'
            f'<feComposite in="eb" in2="SourceAlpha" operator="in" result="ei"/><feFlood flood-color="{color}" flood-opacity="{op}"/><feComposite in2="ei" operator="in" result="l"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="l"/></feMerge></filter><g filter="url(#{i})">{content}</g>')


K = 2.6  # size of the puppet in the picture; (0, 0) is between the eyes
ARM = ("arm_f", "fore_f", "gun")
HEAD = ("head", "hat")
TAIL = ("scarf_a", "scarf_b")
POSE = {"arm_f": -60, "fore_f": 46, "gun": -42, "arm_b": -6, "fore_b": -6}


def layers():
    """name -> svg, back to front, in portrait coordinates."""
    at = lambda art: g(art, -28 * K, 259 * K, 0, K)
    pick = lambda names: at(figure(POSE, eyes=False, only=names))
    return {"tail": rimmed(pick(TAIL), "#ffb45e", -4, 5), "coat": rimmed(pick([n for n in PARTS if n not in ARM + HEAD + TAIL]), "#ffcf7a", -5, 5),
            "head": rimmed(pick(HEAD), "#ffcf7a", -5, 5), "eyes": at(EYES), "arm": rimmed(pick(ARM), "#ffcf7a", -5, 4)}


def bust(eyes_on=True, coat_on=True):
    """Head and shoulders, for the small pictures."""
    ls = layers()
    return "".join(ls[k] for k in (("tail", "coat") if coat_on else ()) + ("head",) + (("eyes",) if eyes_on else ()))


def painted(content):
    return DEFS + f'<g filter="url(#pbrush)">{content}</g>'
