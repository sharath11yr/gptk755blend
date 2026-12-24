"Two pictures for projects: hw = every part with every wire, trip = the way of one value, station by station."
from lesson import O, S
ICON = {"LM35": dict(k="lm35", s=0.5, on=0), "PC fan": dict(k="fan", s=0.42, v=0.15), "OLED": dict(k="oled", s=0.36, t=["28 °C"]), "USB adapter": dict(k="laptop", s=0.26, t=[]), "HC-SR04": dict(k="sonar", s=0.42, on=1), "buzzer": dict(k="buzz", s=0.36, on=1, bl=20), "keypad": dict(k="keypad", s=0.4, key=""), "servo": dict(k="servo", s=0.36, v=60),
  "coin battery": dict(k="batt", s=0.32, v=0.9), "motor drive": dict(k="motor", s=0.36, v=0.2), "battery ÷ 4": dict(k="batt", s=0.3, v=0.8), "MPU6050": dict(k="chip", w=0.55, n=5), "transistor": dict(k="chip", w=0.45, n=3), "converter": dict(k="chip", w=0.45, n=4), "relay": dict(k="chip", w=0.5, n=4)}
def _part(cue, side, y, name, col, rows, extra=()):
    "rows: (pin of the part, target, colour). A target such as A0 is a pin of the chip, one that starts with + or is GND is a supply"
    s = -1 if side == "L" else 1; n = len(rows); h = 0.55 * n + 0.75; out = [O("box", cue, s * 6.35, y - (h - 0.75) / 2 - 0.05, w=2.7, h=h, t="", c=col, z=-0.2), O("lbl", cue, s * 6.35, y + 0.02, t=name, h=0.4, c=col, z=0.15)]
    if name in ICON: ic = dict(ICON[name]); k = ic.pop("k"); out.append(O(k, cue, s * 7.2, y - (h - 0.75) / 2 - 0.25, **{"z": 0.35, **ic}))
    for i, (p, to, c) in enumerate(rows):
        yy = y - 0.5 - i * 0.55; sup = to[0] in "+G"; x0, x1 = s * 4.95, s * (3.95 if sup else 1.75)
        out += [O("lbl", cue, s * 5.75, yy, t=p.rstrip("<"), h=0.35, c="white", z=0.15), O("line", cue, pts=[[x0, yy], [x1, yy]], w=0.06, c=c, glow=0.5)]
        out += [O("box", cue, s * 3.4, yy, w=max(1.1, 0.15 * len(to) + 0.35), h=0.4, t=to.lstrip("+"), c=c, th=0.3)] if sup else [O("lbl", cue, s * (1.45 - 0.1 * len(to)), yy, t=to, h=0.38, c=c, z=0.3), O("flow", cue, pts=[[x0, yy], [x1, yy]][::1 if len(p) and p[-1] != "<" else -1], c=c, n=3, sp=60, w=0.1)]
    return out
def hw(*parts, note=None, acc="oct"):
    return S(O("box", "+0.0", 0, 1.75, w=3.3, h=5.3, t="", c="white", z=-0.25), O("lbl", "+0.0", 0, 4.05, t="STM32", h=0.45, c="white", z=0.15), *[q for p in parts for q in _part(*p)], *([O("lbl", note[0], 0, -1.65, t=note[1], h=0.46, c=note[2])] if note else []), acc=acc)
def trip(steps, acc="bin"):
    "steps: (cue, title, value, colour), up to 8, in two rows; a ball walks along"
    n = len(steps); k = (n + 1) // 2; dx = 15.0 / k; P = [(-7.5 + dx * (i + 0.5), 3.0) if i < k else (-7.5 + dx * (2 * k - 1 - i + 0.5), 0.5) for i in range(n)]; out = []
    for i, ((cue, t, v, c), (x, y)) in enumerate(zip(steps, P)):
        out.append(O("box", cue, x, y, w=dx - 0.75, h=1.5, t=[t, v], c=c, th=0.56, hi=1, mv=[[steps[i + 1][0], dict(hi=0), 8]] if i + 1 < n else []))
        if i: a, b = P[i - 1], (x, y); d = (dx - 0.75) / 2; out.append(O("arrow", cue, pts=[[a[0] + d, a[1]], [b[0] - d, b[1]]] if b[1] == a[1] and b[0] > a[0] else [[a[0], a[1] - 0.8], [b[0], b[1] + 0.8]] if b[1] != a[1] else [[a[0] - d, a[1]], [b[0] + d, b[1]]], c="white"))
    out.append(O("ball", steps[0][0], P[0][0], P[0][1] + 1.15, w=0.24, c="dec", mv=[[s[0], dict(x=p[0], y=p[1] + 1.15 if p[1] > 1 else p[1] - 1.15), 14] for s, p in zip(steps[1:], P[1:])]))
    return S(*out, acc=acc)
def clockwork(total, rows, steps, unit=" ticks", acc="dec", marks=()):
    """What works at the same time: one row for each unit, time runs to the right, a red line walks along.
    rows: (name, colour, [(from, to, text)]); steps: (cue, time): the line walks there, everything that begins before it appears."""
    X = lambda t: -4.3 + 11.9 * t / total; n = len(rows); dy = min(1.0, 4.4 / n); top = 3.15; out = []
    for i, (name, c, segs) in enumerate(rows):
        y = top - i * dy; out += [O("lbl", "+0.0", -6.3, y, t=name, h=0.4, c=c), O("line", "+0.0", pts=[[X(0), y - dy * 0.36], [X(total), y - dy * 0.36]], w=0.03, c="#33475c")]
        for a, b, t in segs:
            cue = next(q for q, s in steps if s >= a); wd = max(0.07, X(b) - X(a) - 0.05)
            out.append(O("box", cue, (X(a) + X(b)) / 2, y, w=wd, h=dy * 0.62, t=t, c="white" if t else c, bc=c if not t else None, th=0.36, glow=0.5 if not t else 0.1, d=0.2))
    b = top - n * dy + dy * 0.2
    out += [O("num", "+0.0", 0, 4.25, v=0, b=unit, h=0.6, c="red", mv=[[q, dict(v=s, lin=1), 45] for q, s in steps]), O("box", "+0.0", X(0), (top + b) / 2 + 0.1, w=0.05, h=top - b + 0.9, t="", c="red", bc="red", glow=0.9, z=0.3, mv=[[q, dict(x=X(s), lin=1), 45] for q, s in steps])]
    out += [O("lbl", "+0.0", X(t), b - 0.35, t=s, h=0.34, c="soft") for t, s in marks]
    return S(*out, acc=acc)
