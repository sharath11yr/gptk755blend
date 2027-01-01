"""Pictures for scenes that had only words. The spoken text stays the same, so the voice is not made again.
VIS[lesson number][scene] = (kind, things, options)
  cols: every row of the table becomes a column, one thing stands above it
        options: drop = leave the first row out, lab = the first row becomes the names of the lines
  head: the table stays, one thing stands above every column of the first row (None = nothing)
  side: the lines move to the right, the thing stands on the left (several things: one below the other)
        options: lines = keep the order of the lines (not of the speech)
  add:  nothing moves, the things are only added (each with x, y)
  new:  all blocks are written new
a thing = "phone" or ("phone", dict(v=.5, s=1.2, at="0.2")). Things: src/course/propkit.tsx and powkit.tsx."""
from gqlib import wid
import pathlib, re as _re
WAVES = set(_re.findall(r"(\w+): \(", (pathlib.Path(__file__).parents[2] / "src/course/powkit.tsx").read_text().split("const W: Record", 1)[1].split("\n};" , 1)[0]))  # a wrong name would stop the drawing
def thing(t, x, y, at, s=1.0):
    m, o = (t, {}) if isinstance(t, str) else t; o = {**dict(v=5.0), **o} if m == "meter" else {**dict(tr=[["sin", "dec", .9, 0]]), **o} if m == "scope" else o
    if m == "wave": assert o.get("w", "sin") in WAVES, ("no such wave", o["w"])
    return {**dict(k="prop", m=m, x=round(x, 2), y=round(y, 2), at=at, s=s), **o}
def put(b, x, y, w, h=None):
    h = h or b.get("h", .5); g = wid(b["t"], h); return dict(b, x=round(x, 2), y=round(y, 2), h=round(h * min(1, w / g), 3))
def two(b, x, y, w, h):
    """a cell of a column: words that would get too small stand in two lines"""
    q = put(b, x, y, w, h); t = b["t"]; cut = [i for i, c in enumerate(t) if c == " " and 0 < i < len(t) - 1]
    if q["h"] >= .36 or not cut: return [q]
    i = min(cut, key=lambda i: max(wid(t[:i].strip(), 1), wid(t[i:].strip(), 1)) + (3 if t[i:].strip()[0] in "%)→" or (t[:i].strip()[-1].isdigit() and t[i:].strip()[:1].isalpha()) or t[:i].strip()[-1] in "·÷=(" else .5 if t[i:].strip()[0] in "·÷" else 0)); g = min(.4, *[.4 * w / wid(z.strip(), .4) for z in (t[:i], t[i:])])
    return [put(dict(b, t=t[:i].strip()), x, y + .2, w, g), put(dict(b, t=t[i:].strip()), x, y - .2, w, g)]
def rows(bl):
    R = {}
    for b in bl: R.setdefault(round(b["y"], 2), []).append(b)
    return [sorted(r, key=lambda b: b["x"]) for _, r in sorted(R.items(), reverse=True)]
def draw(bl, kind, things, o):
    txts = [b for b in bl if b["k"] == "txt" and "t" in b]; rest = [b for b in bl if b not in txts]; R = rows(txts); out = []
    if kind == "new": return things
    if o.get("merge"):  # the two lines of names above the table become one: merge = the new names
        R = R[1:]; R[0] = [dict(b, t=t) for b, t in zip(R[0], o["merge"])]
    if kind == "add": return bl + [thing(t, t[1]["x"], t[1]["y"], t[1].get("at", "0")) for t in things]
    if kind == "side":
        n = len(things); ys = {1: [1.7], 2: [3.1, .2], 3: [3.6, 1.5, -.6]}[n]; W = o.get("w", 9.4); c = 7.5 - W / 2
        for t, y in zip(things, ys): out.append(thing(t, -5.3, y, "0", {1: 1.55, 2: 1.1, 3: .85}[n]))
        if any(len(r) == 1 and abs(r[0]["x"]) > .6 for r in R):  # two lists side by side become one list, in the order of the speech
            L = sorted((b for r in R for b in r), key=(lambda b: (-b["y"], b["x"])) if o.get("lines") else lambda b: ([float(q) for q in str(b["at"]).split(".")], -b["y"])); st = min(1.1, 5.6 / max(1, len(L) - 1)); R = [[dict(b, y=4.1 - i * st)] for i, b in enumerate(L)]
        for n in {len(r) for r in R if len(r) > 1}:
            Q = [r for r in R if len(r) == n]; gap = .55; cw = [max(wid(r[j]["t"], r[j].get("h", .5)) for r in Q) for j in range(n)]; k = min(1, (W - gap * (n - 1)) / sum(cw)); cw = [q * k for q in cw]; free = (W - sum(cw)) / n; x = 7.5 - W
            if k < .8:  # too small: every cell gets its share of the width, and two lines if needed
                q = [c ** .6 for c in cw]; cw = [(W - gap * (n - 1)) * c / sum(q) for c in q]; x = 7.5 - W
                for j in range(n):
                    for r in Q: out += two(r[j], x + cw[j] / 2, r[j]["y"], cw[j], .46)
                    x += cw[j] + gap
                continue
            for j in range(n):
                mid = x + (cw[j] + free) / 2; x += cw[j] + free
                for r in Q: out.append(dict(r[j], x=round(mid, 2), h=round(r[j].get("h", .5) * k, 3)))
        out += [z for r in R if len(r) == 1 for z in two(r[0], c, r[0]["y"], W, r[0].get("h", .5))]
        return rest + out
    multi = [r for r in R if len(r) > 1]; top = [r[0] for r in R if len(r) == 1 and multi and r[0]["y"] > multi[0][0]["y"]]; low = [r[0] for r in R if len(r) == 1 and r[0] not in top]
    y = 4.45
    for b in top: out.append(put(b, 0, y, 14.6)); y -= .75
    py = (3.45 if not top else y - .55); s = o.get("s", 1.0 if not top else .9)
    if kind == "cols":
        if o.get("drop"): multi = multi[o["drop"]:]    # words above the table that the pictures make unnecessary
        lab = multi.pop(0) if o.get("lab") else None    # the words above the table become the names of the lines
        n = len(multi); assert n == len(things), (n, len(things)); g = {2: 7.2, 3: 5.0, 4: 3.8, 5: 3.0, 6: 2.5}[n]; x0 = 0
        if lab: g = {2: 5.6, 3: 4.1, 4: 3.1, 5: 2.5}[n]; x0 = 7.6 - g * n / 2
        full = [b["x"] for b in max(multi, key=len)]    # a line with a gap keeps its gap
        multi = [r if len(r) == len(full) else (lambda m: [m.get(j) for j in range(max(m) + 1)])({min(range(len(full)), key=lambda j: abs(full[j] - b["x"])): b for b in r}) for r in multi]
        big = [any(r[j] and len(two(r[j], 0, 0, g - .3, max(r[j].get("h", .46), .46))) > 1 for r in multi if j < len(r)) for j in range(len(full))]
        Y = [0]
        for j in range(1, len(big) + 1): Y.append(Y[-1] + .78 + .1 * (big[j - 1] + (big[j] if j < len(big) else 0)))
        Y = Y[:len(big)]; room = py - 1.75 + (1.75 - .55 * (len(low) - 1) - .75 if low else 1.8)
        if Y[-1] > room: Y = [q * room / Y[-1] for q in Y]
        if lab:
            for j, b in enumerate(lab): out += two(dict(b, c="soft"), -6.15, py - 1.75 - Y[j + len(full) - len(lab)], 2.7, .42)
        for i, (r, t) in enumerate(zip(multi, things)):
            x = x0 + (i - (n - 1) / 2) * g
            if t: out.append(thing(t, x, py, next(b for b in r if b)["at"], s * (1 if n < 4 else .85 if n == 4 else .68)))
            for j, b in enumerate(r): out += [] if not b else two(b, x, py - 1.75 - Y[j], g - .3, max(b.get("h", .46), .46))
        yb = py - 1.75 - Y[-1] - .93
    else:
        h, body = multi[0], multi[1:]; off = len(body[0]) - len(h) if body else 0; cols = list(things)
        if body and len(h) == len(body[0]) == len(cols) + 1: cols = [None, *cols]    # the first cell only names the lines
        assert len(cols) == len(h), (len(cols), [b["t"] for b in h])
        for b, t in zip(h, cols):
            if t: out.append(thing(t, b["x"], py, b["at"], s * .9))
            out.append(dict(b, y=round(py - 1.5, 2)))
        step = min(.85, (py - 2.2 + (.9 if low else 1.7)) / max(1, len(body)))
        for j, r in enumerate(body):
            q = [dict(b, y=round(py - 2.3 - j * step, 2)) for b in r]; E = [(b["x"] - wid(b["t"], b.get("h", .5)) / 2, b["x"] + wid(b["t"], b.get("h", .5)) / 2) for b in q]
            if E[0][0] < -7.6 or E[-1][1] > 7.6 or any(a[1] > b[0] - .1 for a, b in zip(E, E[1:])):  # too long side by side: two lines
                X = [b["x"] for b in q]; g = [min([2 * (7.7 - abs(x))] + [abs(x - z) - .2 for z in X if z != x]) for x in X]; q = [z for b, w in zip(q, g) for z in two(b, b["x"], b["y"], w, b.get("h", .5))]
            out += q
        yb = py - 2.3 - len(body) * step - .1
    for j, b in enumerate(low): out.append(put(b, 0, max(yb - j * .72, -1.75 + .6 * (len(low) - 1 - j)), 14.6))
    return rest + out
VIS = {}
def apply(ep):
    import re
    m = re.match(r"an(\d+)_", ep["id"]); S = VIS.get(int(m[1]), {}) if m else {}
    for n, v in S.items():
        kind, things, o = (*v, {})[:3]; assert n in ep["sets"], (ep["id"], n); ep["sets"][n]["blocks"] = draw(ep["sets"][n]["blocks"], kind, things, o)
        fill(ep, n)
        if kind != "add": touch(ep, n)
def fill(ep, name):
    """no empty stage: when nothing but small grey words would stand there for more than 7 spoken words, the first picture stands there from the beginning"""
    num = lambda c: (0, 0) if c in ("0", "") or c[0] == "+" else tuple(map(int, c.split(".")))
    bl, say = ep["sets"][name]["blocks"], [b["say"] for b in ep["beats"] if b["scene"] == name]
    i, k = min(num(str(b.get("at", "0"))) for b in bl if not (b["k"] == "txt" and b.get("c") == "soft")); P = [b for b in bl if b["k"] == "prop"]
    if P and sum(len(q.split()) for q in say[:i]) + len(" ".join(say[i].split("|")[:k]).split()) > 7: min(P, key=lambda b: (num(str(b["at"])), b["x"]))["at"] = "0"
def touch(ep, name):
    """the same checks as in gqlib.board"""
    import gqlib
    A = []
    for b in ep["sets"][name]["blocks"]:
        cs = [b["at"], *[q[0] for v in b.values() if isinstance(v, dict) and "k" in v for q in v["k"]]] if b["k"] == "prop" else gqlib.cues(b)
        for c in cs:
            if c not in ("0", "") and c[0] != "+": i, k = map(int, c.split(".")); n = [q["say"].count("|") for q in ep["beats"] if q["scene"] == name]; assert i < len(n) and k <= n[i], (name, c, n)
        for q in gqlib.boxes(b):
            if q[0] < -7.75 or q[2] > 7.75 or q[1] < -2.05 or q[3] > 5.05: print(f"  OUT {name}: {q[6]} {[round(z, 1) for z in q[:4]]}")
            for r in A:
                if q[4] < r[5] and r[4] < q[5] and q[0] < r[2] - .04 and r[0] < q[2] - .04 and q[1] < r[3] - .04 and r[1] < q[3] - .04: print(f"  OVERLAP {name}: {q[6]} / {r[6]}")
        A += gqlib.boxes(b)
import picsdata  # noqa: fills VIS
