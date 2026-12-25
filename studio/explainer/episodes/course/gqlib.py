"""GATE questions on the whiteboard (src/course/boardkit.tsx). Stage: x -7.6..7.6, y -1.9..4.9. Cues as in the lessons: "beat.cue".
G.board checks every cue, that no text leaves the picture, and that no two things lie on top of each other at the same time."""
import json, pathlib, re, sys
from lesson import Lesson, _refs
CUE = re.compile(r"\d+\.\d+$"); INF = (99, 0)
def val(s, b):
    """the value of a number text in base b, as a fraction"""
    from fractions import Fraction as Fr
    a, _, c = s.partition("."); return sum(int(d, 36) * Fr(b) ** i for i, d in enumerate(reversed(a))) + sum(int(d, 36) * Fr(1, b) ** (i + 1) for i, d in enumerate(c))
_F = json.loads((pathlib.Path(__file__).parents[2] / "src/course/inter600.typeface.json").read_text())
def wid(t, h): return (sum(_F["glyphs"].get(c, _F["glyphs"]["?"])["ha"] for c in t) / _F["resolution"] * 96 * 1.04) / 136 * h
V = {"v": 1, "over": 1, "under": 1, "parts": 1, "out": 1, "yes": 1, "hi": 1, "st": 1, "marks": 3, "zone": 3}
def cues(b):
    for k, v in b.items():
        if k == "set": yield from (r for r in _refs(v) if "." in str(r))
        elif k in V and isinstance(v, list):
            for q in v:
                if isinstance(q, dict): yield q["at"]
                elif q and isinstance(q, (list, tuple)) and len(q) > V[k] and isinstance(q[V[k]], str): yield q[V[k]]
        elif k == "items": 
            for q in v: yield from cues(q)
        elif k in ("lit", "ptr"): yield from (x for x in v if x)
        elif isinstance(v, str) and (k in ("at", "off", "rat", "noise", "on", "till", "hot", "cool", "fin", "ho", "go", "border") or k.endswith("At") or k == "ptrOff"): yield v
T = lambda c: (0, 0) if c in (None, "0") or str(c)[0] == "+" else tuple(map(int, c.split(".")))
def boxes(b):
    """(x0, y0, x1, y1, from, to, name) of the things that carry text"""
    k, x, y, end = b["k"], b.get("x", 0), b.get("y", 0), T(b["off"]) if b.get("off") else INF
    box = lambda cx, cy, w, h, a, z, n: (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, a, z, n)
    if k in ("txt", "expr"):
        v = b.get("v") or [[b.get("t", b.get("e")), b.get("at")]]; h = b.get("h", 0.72 if k == "txt" else 0.8)
        for i, q in enumerate(v):
            if q[0]: w = wid(q[0].replace("'", "") if k == "expr" else q[0], h); yield box(x + (w / 2 if b.get("left") or b.get("al") == "l" else 0), y, w, h * 0.72, T(q[1]), min(end, T(v[i + 1][1]) if i + 1 < len(v) else INF), q[0])
    elif k == "rows":
        for i, r in enumerate(b["items"]): h = b.get("h", 0.82); yield box(b.get("x", -1.1 if r.get("r") else 0), y - i * b.get("gap", 1.25), wid(r["t"], h), h * 0.72, T(r["at"]), end, r["t"])
    elif k == "tiles":
        n = len(b["t"]); w = b.get("w") or min(1.25, 7.9 / (n * 1.13)); yield box(x, y, n * w * 1.13 + (w * 0.42 * ((n - 1) // b["group"]) if b.get("group") else 0), w * 1.22, T(b["at"]), end, "tiles " + "".join(b["t"]))
    elif k == "bits":
        w = b.get("w", 0.8); n = max(len(q[0]) for q in b["v"]); W = n * w * 1.12 + (((n - 1) // b["g"]) * w * 0.45 if b.get("g") else 0); up, dn = 0.55 if b.get("over") else 0, 0.55 if b.get("under") else 0
        yield (x - W / 2, y - w * 0.61 - dn, x + W / 2, y + w * 0.61 + up, T(b["v"][0][1]), end, "bits " + b["v"][0][0])
    elif k == "opts":
        w, dy, n, h = b.get("w", 5.2), b.get("dy", 1.12), len(b["t"]), b.get("h", 0.52); X, Y = b.get("x", 4.6), b.get("y", 3.9)
        yield box(X, Y - (n - 1) * dy / 2, w, n * dy, T(b["at"]), end, "options")
        for t in b["t"]: assert wid(t, h) < w - 1.3, f"option too long: {t} {wid(t, h):.1f} > {w - 1.3:.1f}"
    elif k == "num":
        for i, q in enumerate(b["v"]):
            if q[0]: s = min(b.get("size", 1.9), 7.3 / (0.8 * len(q[0]))); yield box(x, y, wid(q[0], s * 1.45), s * 0.8, T(q[1]), min(end, T(b["v"][i + 1][1]) if i + 1 < len(b["v"]) else INF), q[0])
    elif k == "circle": R = b.get("r", 2.55); yield box(x, b.get("y", 1.75), 2 * R + 1.9, 2 * R + 1.3, T(b["at"]), end, "circle")
    elif k == "shift": G = b.get("w", .7) * 1.12; m = b["n"] * G; yield box(x - m / 2, y, len(b["t"]) * G + abs(m), G * 1.1, T(b["at"]), end, "shift " + b["t"])
    elif k == "block" and b.get("t"): yield box(x, y + b.get("ty", 0), wid(b["t"], b.get("th", 0.5)), b.get("th", 0.5) * 0.7, T(b["at"]), end, b["t"])
    elif k == "regroup":
        import math; d = b.get("r", 0.17) * 2.3; W = b.get("W", 9)
        for i, q in enumerate(b["st"]):
            X = 0; rows = [0]; hs = [0]; assert not b["st"][0]["g"] or sum(q["g"]) == sum(b["st"][0]["g"]), "balls lost"
            for n in q["g"]:
                c = (min(n, q["cols"]) if q.get("cols") else math.ceil(math.sqrt(n))); w = c * d + .22
                if X and X + w > W: rows.append(0); hs.append(0); X = 0
                X += w + .25; rows[-1] = X - .25; hs[-1] = max(hs[-1], math.ceil(n / c) * d + .22)
            g = 0.72 if any(z.get("lab") for z in b["st"][:2]) else 0.25; yield box(x, y - g / 2, max(rows), sum(hs) + g * len(hs), T(q["at"]), min(end, T(b["st"][i + 1]["at"]) if i + 1 < len(b["st"]) else INF), f"balls {i}")
class G(Lesson):
    def __init__(s, file, id, title, head, sub):
        super().__init__(file, id, title, {}); s.ep["speed"] = 0.88; s.head, s.sub = head, sub
    def board(s, name, chapter, blocks, *beats, acc="dec", ok=()):
        """ok: names of texts that may touch something"""
        bl = [b for x in blocks for b in (x if isinstance(x, list) else [x])]
        for b in bl:  # answers that are too long get smaller letters
            if b["k"] == "opts": b["h"] = round(min(b.get("h", 0.52), 0.99 * (b.get("w", 5.2) - 1.3) / max(wid(t, 1) for t in b["t"])), 3); assert b["h"] > 0.33, (name, b["h"])
        s.scene(name, chapter, dict(type="board", acc=acc, blocks=bl), *beats)
        solid = [str(c) for b in bl for c in (b["t"] if b["k"] in ("tiles", "shift") else [q[0] for q in b["v"]] if b["k"] in ("num", "bits") else [])]  # 3D letters: a missing one becomes "?"
        lost = {c for w in solid for c in w if c not in _F["glyphs"]}; assert not lost, f"{name}: the 3D font has no {lost}"
        n = [b["say"].count("|") for b in s.ep["beats"] if b["scene"] == name]; A = []
        for b in bl:
            for r in cues(b):
                if r in ("0", "") or r[0] == "+": continue
                assert CUE.match(r), f"{name}: cue {r!r} in {b}"; i, c = map(int, r.split(".")); assert i < len(n) and c <= n[i], f"{name}: no cue {r}, beats have {n}"
            for q in boxes(b):
                if q[0] < -7.75 or q[2] > 7.75 or q[1] < -2.05 or q[3] > 5.05: print(f"  OUT {name}: {q[6]} x {q[0]:.1f}..{q[2]:.1f} y {q[1]:.1f}..{q[3]:.1f}")
                A.append((q, id(b)))
        for i, (a, ia) in enumerate(A):
            for b, ib in A[i + 1:]:
                if ia != ib and a[4] < b[5] and b[4] < a[5] and a[0] < b[2] - .04 and b[0] < a[2] - .04 and a[1] < b[3] - .04 and b[1] < a[3] - .04 and not ({a[6], b[6]} & set(ok)): print(f"  OVERLAP {name}: {a[6]} / {b[6]}")
    def title(s, say):
        s.scene("title", "", dict(type="title", top="GATE QUESTIONS, STEP BY STEP", sub=s.sub, n=1, text=s.head, size=1.1), "Welcome to Get Your Roots. |Today: " + say)
    def doubt(s, h, blocks, *beats):
        s.d = getattr(s, "d", []) + [f"d{len(getattr(s, 'd', [])) + 1}"]; s.board(s.d[-1], "Common doubt: " + h, blocks, *beats)
    def turn(s, cards, say, pic, pw=5.4):
        """practice: cards = [[text, colour]] x 3, say has the cues .1 .. .n, pic = blocks at the right side (x 1.6 .. 7.4)"""
        bl = []
        for i, (t, c) in enumerate(cards): y = 3.7 - i * 1.75; bl += [dict(k="plate", x=-3.1, y=y, w=8.2, h=1.35, at=f"0.{i + 1}", c="#182231"), dict(k="num", x=-6.5, y=y, size=0.8, v=[[str(i + 1), f"0.{i + 1}", c]]), txt(t, -2.6, y, f"0.{i + 1}", c, min(0.62, 0.62 * 6.4 / wid(t, 0.62)))]
        s.board("home", "Your turn", bl + pic, (say, f"{len(cards)} questions for you"), acc="bin")
    def end(s, say, cap): s.scene("end", "", dict(type="end"), (say + " This is Get Your Roots. See you in the next question.", cap))
    def done(s, early=()):
        first = lambda b: min([T(b["at"])] if b.get("at") else [T(q["at"]) if isinstance(q, dict) else T(q[1]) for q in b.get("v") or b.get("st") or b.get("items") or b.get("parts")])
        empty = [k for k, v in s.ep["sets"].items() if v["type"] == "board" and not any(first(b) == (0, 0) and b["k"] != "plate" for b in v["blocks"])]  # nothing on stage at the start: the first cue comes at once
        s.opening(early=[*early, *[k for k in empty if k not in early]]); s.save()
txt = lambda t, x, y, at, c="white", h=0.6, off=None, **k: dict(k="txt", t=t, x=x, y=y, at=at, c=c, h=h, **({"off": off} if off else {}), **k)
say = lambda v, x, y, h=0.6, c="white", off=None: dict(k="txt", x=x, y=y, h=h, c=c, v=v, **({"off": off} if off else {}))
tiles = lambda t, x, y, at, w=1.0, c="bin", off=None, **k: dict(k="tiles", t=t, x=x, y=y, at=at, w=w, c=c, **({"off": off} if off else {}), **k)
arrow = lambda a, b, at, c="dec", off=None, w=0.08: dict(k="arrow", a=a, b=b, at=at, c=c, w=w, **({"off": off} if off else {}))
def plate(x, y, w, h, at="0", off=None, c="#141e29"): return dict(k="plate", x=x, y=y, w=w, h=h, at=at, c=c, **({"off": off} if off else {}))
def quest(lines, at="0", x=0, y=4.2, h=0.56, dy=0.85, off=None, w=None):
    """the question as in the exam: lines = text or [text, colour]"""
    L = [(l, "white") if isinstance(l, str) else l for l in lines]; w = w or max(wid(t, h) for t, _ in L) + 0.9; n = len(L)
    return [plate(x, y - (n - 1) * dy / 2, w, n * dy + 0.35, at, off), *[txt(t, x, y - i * dy, at, c, h, off) for i, (t, c) in enumerate(L)]]
def opts(t, ok, at="0", x=4.6, y=3.9, **k): return dict(k="opts", t=t, ok=ok if isinstance(ok, list) else [ok], at=at, x=x, y=y, **k)
def f32(x):
    import struct; return "".join(f"{b:08b}" for b in struct.pack(">f", x))
def unf32(b):
    import struct; return struct.unpack(">f", int(b, 2).to_bytes(4, "big"))[0]
def flt(b, y, at, lab=None, w=0.385, off=None, e="dec", f="oct"):
    """the 32 bits of a float in three colours: sign, exponent, fraction. lab = cue of the three names below"""
    p = w * 1.13; X = -(32 * p + 0.6) / 2; L = [tiles(b[0], X + p / 2, y, at, w, "red", off, colors=["red"]), tiles(b[1:9], X + p + 0.3 + 4 * p, y, at, w, e, off, colors=[e] * 8), tiles(b[9:], X + 9 * p + 0.6 + 11.5 * p, y, at, w, f, off, colors=[f] * 23)]
    if lab: L += [txt("sign", X + 0.35, y - 0.6, lab, "red", 0.4, off), txt("exponent: 8 bits", X + p + 0.35 + 4 * p, y - 0.6, lab, e, 0.4, off), txt("fraction: 23 bits", X + 9 * p + 0.6 + 11.5 * p, y - 0.6, lab, f, 0.4, off)]
    return L
