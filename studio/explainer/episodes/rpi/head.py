"Short names for the objects of the stage. Pictures are the ones of the STM32 course, with a Raspberry Pi board."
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
def title(n, text, size=1.2): return dict(type="title", over="RASPBERRY PI COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
def tiles(items, last=None, n0=1, h=1.6):
    return S(*[Bx(f"0.{i+n0}" if i + n0 else "+0.0", -5.6 + (i % 3) * 5.6, 3.5 - (i // 3) * (h + 0.3), 5.2, h, [n, d], c, th=0.55) for i, (n, d, c) in enumerate(items)], *([Lb(last[0], 0, last[2] if len(last) > 2 else -1.4, last[1], 0.55, "dec")] if last else []), acc="dec")
def hw(*parts, **k):
    s = wiring.hw(*parts, **k)
    for q in s["o"]:
        if q.get("t") == "STM32": q["t"] = "Pi 5"
    return s
def pi(at, x, y, k=1.0, hot=None, names=True, **kw):
    """a Raspberry Pi 5 from boxes, seen from above. hot = {part: cue}: lights up (soc, ram, rp1, pmic, pins, usb, eth, usbc, hdmi, sd, cam, pcie, wifi)"""
    hot = hot or {}; v = sorted(set(hot.values())); nx = dict(zip(v, v[1:]))  # only the part we talk about is lit
    q = lambda part, dx, dy, w, h, t, c, bc, z: Bx(at, x + dx * k, y + dy * k, w * k, h * k, t if names else "", c, bc=bc, z=z, d=0.16, th=0.34 * k, **({"mv": [[hot[part], dict(hi=1, glow=0.6), 10], *([[nx[hot[part]], dict(hi=0, glow=0), 10]] if nx.get(hot[part]) else [])]} if part in hot else {}), **kw)
    return [q("body", 0, 0, 8.4, 5.2, "", "white", "#12402c", -0.3), q("pins", -1.0, 2.25, 5.6, 0.45, "40 pins", "dec", "#3a3322", 0.05),
      q("soc", -1.2, 0.35, 1.7, 1.7, ["BCM", "2712"], "white", "#46505c", 0.1), q("ram", 0.75, 0.6, 1.4, 1.1, "RAM", "white", "#1b222c", 0.05), q("rp1", 2.05, -0.75, 1.05, 1.05, "RP1", "white", "#5a3038", 0.05), q("wifi", -3.3, 1.2, 1.0, 0.8, "Wi-Fi", "white", "#4d5763", 0.05),
      q("usb", 3.85, 1.55, 1.3, 1.2, "USB", "white", "#454f5a", 0.1), q("usb", 3.85, 0.1, 1.3, 1.2, "USB", "white", "#454f5a", 0.1), q("eth", 3.85, -1.45, 1.3, 1.3, "LAN", "white", "#454f5a", 0.1),
      q("usbc", -3.2, -2.35, 1.0, 0.6, "5 V", "white", "#4d5763", 0.05), q("hdmi", -1.75, -2.35, 1.0, 0.6, "HDMI", "white", "#4d5763", 0.05), q("hdmi", -0.55, -2.35, 1.0, 0.6, "HDMI", "white", "#4d5763", 0.05), q("cam", 0.85, -2.05, 0.75, 1.0, "CAM", "white", "#2a313b", 0.05), q("cam", 1.7, -2.05, 0.75, 1.0, "CAM", "white", "#2a313b", 0.05),
      q("pmic", -2.9, -1.2, 0.8, 0.7, "PMIC", "white", "#232a34", 0.05), q("pcie", -3.9, 0.0, 0.45, 1.1, "", "white", "#2a313b", 0.05), q("sd", -4.1, -1.2, 0.4, 1.0, "", "dec", "#51606f", -0.1)]
