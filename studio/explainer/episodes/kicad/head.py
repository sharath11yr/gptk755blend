"Short names for the objects of the stage. Pictures are the ones of the STM32 course, plus real KiCad windows (public/kicad)."
import sys, pathlib; sys.path.append(str(pathlib.Path(__file__).parents[1] / "stm32"))
from lesson import Lesson, O, S
import wiring; from wiring import trip, clockwork
Lb = lambda at, x, y, t, h=0.5, c="white", **k: O("lbl", at, x, y, t=t, h=h, c=c, **k)
Bx = lambda at, x, y, w, h, t, c="white", **k: O("box", at, x, y, w=w, h=h, t=t, c=c, **k)
Ln = lambda pts, at="+0.0", w=0.1, c="#3a5068", **k: O("line", at, pts=pts, w=w, c=c, **{"glow": 0.2, **k})
Ar = lambda at, pts, c="dec", **k: O("arrow", at, pts=pts, c=c, **k)
Cd = lambda at, x, y, w, lines, **k: O("code", at, x, y, w=w, lines=lines, **{"lh": 0.6, "hl": -1, **k})
Tb = lambda acc, hd, cds, ws, body, steps, ink=1, **k: dict(type="stab", acc=acc, hd=hd, cds=cds, ws=ws, ink=ink, body=body, steps=steps, **k)
PARTS = 10
def title(n, text, size=1.2): return dict(type="title", over="KICAD COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
def tiles(items, last=None, n0=1, h=1.6):
    return S(*[Bx(f"0.{i+n0}" if i + n0 else "+0.0", -5.6 + (i % 3) * 5.6, 3.5 - (i // 3) * (h + 0.3), 5.2, h, [n, d], c, th=0.55) for i, (n, d, c) in enumerate(items)], *([Lb(last[0], 0, last[2] if len(last) > 2 else -1.4, last[1], 0.55, "dec")] if last else []), acc="dec")
def Im(src, at="+0.0", z=(), marks=(), mouse=(), x=0, y=1.6, w=14.3, **k):
    """a real KiCad window. z = [[cue, middle x, middle y, zoom], ...] in pixels of the 1920 x 1080 picture; marks = [[cue, till, x, y, w, h, colour, text]]; mouse = [[cue, x, y, click]]"""
    z = [list(q) for q in z]; first = z.pop(0) if z and z[0][0] == "+0.0" else ["+0.0", 960, 540, 1]
    return O("img", at, x, y, src=f"kicad/{src}.jpg", w=w, zx=first[1], zy=first[2], zs=first[3], mv=[[c, dict(zx=a, zy=b, zs=s), 24] for c, a, b, s in z], marks=[list(m) for m in marks], mouse=[list(m) for m in mouse], len=8, **k)
def P(*pts, x=0, y=1.6, w=14.3): return [[round(x + (a - 960) / 1920 * w, 2), round(y - (b - 540) / 1920 * w, 2)] for a, b in pts]
def Cur(at, *pts, c="dec", till=None, **k):
    "current as moving dots over a whole (not zoomed) window, points in pixels"
    return O("flow", at, pts=P(*pts), c=c, n=9, sp=90, **{**({"till": till} if till else {}), **k})
def _q(x, y): return (x - 100) / 0.75, (y - 130) / 0.75  # stm32 schematic: page (1600 wide) -> 1920 x 1080 window
def Sx(at="+0.0", z=(), marks=(), **k):
    "the STM32 schematic. z = [[cue, x, y, zoom]], marks = [[cue, till, x0, y0, x1, y1, colour, text, where]] on the 1600 page"
    f = lambda m: [m[0], m[1], *_q(m[2], m[3]), (m[4] - m[2]) / 0.75, (m[5] - m[3]) / 0.75, *m[6:]]
    return Im("sx", at, z=[[c, *_q(x, y), s] for c, x, y, s in z], marks=[f(m) for m in marks], **k)
