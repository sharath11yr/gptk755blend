"Short names for the objects of the stage. Pictures are the ones of the STM32 course, with an ESP32 board."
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
def title(n, text, size=1.2): return dict(type="title", over="ESP32 COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
def tiles(items, last=None, n0=1, h=1.6):
    return S(*[Bx(f"0.{i+n0}" if i + n0 else "+0.0", -5.6 + (i % 3) * 5.6, 3.5 - (i // 3) * (h + 0.3), 5.2, h, [n, d], c, th=0.55) for i, (n, d, c) in enumerate(items)], *([Lb(last[0], 0, last[2] if len(last) > 2 else -1.4, last[1], 0.55, "dec")] if last else []), acc="dec")
def hw(*parts, **k):
    s = wiring.hw(*parts, **k)
    for q in s["o"]:
        if q.get("t") == "STM32": q["t"] = "ESP32"
    return s
def board(at, x, y, k=1.0, hot=None, led=None, **kw):
    """an ESP32 board from boxes: board, silver module with antenna, pins, USB, two buttons. hot = {part: cue}: lights up (module, ant, usb, btn, pins, led)"""
    hot = hot or {}; q = lambda part, dx, dy, w, h, t, c, bc, z, **m: Bx(at, x + dx * k, y + dy * k, w * k, h * k, t, c, bc=bc, z=z, d=0.16, th=0.42 * k, **m, **({"mv": [[hot[part], dict(hi=1, glow=0.6), 10]]} if part in hot else {}), **kw)
    zig = [[x + (2.05 + a) * k, y + b * k] for a, b in ((0, -0.9), (0.75, -0.9), (0.75, -0.54), (0.2, -0.54), (0.2, -0.18), (0.75, -0.18), (0.75, 0.18), (0.2, 0.18), (0.2, 0.54), (0.75, 0.54), (0.75, 0.9), (0, 0.9))]
    return [q("body", 0, 0, 7.2, 3.4, "", "white", "#14181f", -0.3), q("module", 0.75, 0, 2.5, 2.2, ["ESP32", "WROOM"], "white", "#8a939e", 0.05), q("ant", 2.45, 0, 0.95, 2.2, "", "dec", "#10261c", 0.0), O("line", at, pts=zig, w=0.07 * k, c="dec", glow=0.5, z=0.25, **kw),
      q("usb", -3.4, 0, 0.9, 1.1, "", "white", "#aab4c0", 0.05), q("btn", -2.3, 1.0, 0.5, 0.5, "", "white", "#3b4654", 0.05), q("btn", -2.3, -1.0, 0.5, 0.5, "", "white", "#3b4654", 0.05), q("chip", -1.5, 0, 0.75, 0.75, "", "white", "#232a34", 0.05),
      *[q("pins", 0, s * 1.5, 6.6, 0.2, "", "dec", "#b8923a", 0.05) for s in (1, -1)], *([O("ball", at, x - 2.4 * k, y, w=0.15 * k, c="oct", z=0.2, **kw)] if led is None else [O("ball", led, x - 2.4 * k, y, w=0.2 * k, c="oct", z=0.2, glow=1.2, **kw)])]
