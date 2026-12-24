"Short names for the objects of the stage, used by the parts 8 to 12."
from lesson import Lesson, O, S
from wiring import hw, trip, clockwork
Lb = lambda at, x, y, t, h=0.5, c="white", **k: O("lbl", at, x, y, t=t, h=h, c=c, **k)
Bx = lambda at, x, y, w, h, t, c="white", **k: O("box", at, x, y, w=w, h=h, t=t, c=c, **k)
Ln = lambda pts, at="+0.0", w=0.1, c="#3a5068", **k: O("line", at, pts=pts, w=w, c=c, **{"glow": 0.2, **k})
Ar = lambda at, pts, c="dec", **k: O("arrow", at, pts=pts, c=c, **k)
Cd = lambda at, x, y, w, lines, **k: O("code", at, x, y, w=w, lines=lines, **{"lh": 0.6, "hl": -1, **k})
Tb = lambda acc, hd, cds, ws, body, steps, ink=1, **k: dict(type="stab", acc=acc, hd=hd, cds=cds, ws=ws, ink=ink, body=body, steps=steps, **k)
def title(n, text, size=1.2): return dict(type="title", over="STM32 COMPLETE COURSE", sub=f"Part {n} of 13", text=text, size=size)
def tiles(items, last=None, n0=1, h=1.6):
    "recap: boxes in rows of 3; items (name, short text, colour)"
    return S(*[Bx(f"0.{i+n0}" if i + n0 else "+0.0", -5.6 + (i % 3) * 5.6, 3.5 - (i // 3) * (h + 0.3), 5.2, h, [n, d], c, th=0.55) for i, (n, d, c) in enumerate(items)], *([Lb(last[0], 0, last[2] if len(last) > 2 else -1.4, last[1], 0.55, "dec")] if last else []), acc="dec")
