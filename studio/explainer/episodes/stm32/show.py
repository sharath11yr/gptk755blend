"""The new version shows real 3D models (src/course/stm2.tsx) instead of boxes and tables. up(L) changes the scenes of a lesson, just before it is saved."""
import re
from lesson import O, S
Mo = lambda at, x, y, s, m, **k: O("mo", at, x, y, s=s, m=m, **k)
Lb = lambda at, x, y, t, h=0.5, c="white", **k: O("lbl", at, x, y, t=t, h=h, c=c, **k)
def split(m): a, *b = m.split(":"); return dict(m=a, **({"t": b[0].replace("_", " ")} if b else {}))
fit = lambda t, w, h: round(min(h, w * 2.35 / max(2, len(t))), 3)
# ---- text of a box -> model. The first rule that fits wins
PIC = [(re.compile(a, re.I), b) for a, b in [q.split(" => ") for q in open(__file__.replace("show.py", "pic.txt")).read().splitlines() if " => " in q and q[0] != "#"]]
SCENE, SKIN, TAB, EXTRA, SKIP = {}, {}, {}, {}, set()
exec(open(__file__.replace("show.py", "pics.py")).read())
def pic(key, t):
    for a, b in SCENE.get(key, {}).items():
        if re.search(a, t, re.I): return b
    return next((b for a, b in PIC if a.search(t)), None)
def box(key, q):
    "models follow the moves of the old box (x, y, s)"
    out = box0(key, q); M = [(a, d, r) for a, d, *r in q.get("mv", []) if set(d) & {"x", "y", "s", "o"}]
    if out == [q] or not M or out[0].get("m") in ("hall", "drawer", "road", "layer"): return out
    for z in out:
        px, py, s0, X, Y, K = z["x"] - q["x"], z["y"] - q["y"], z.get("s", 1), q["x"], q["y"], q.get("s", 1); add = []; z["x"], z["y"] = X + px * K, Y + py * K
        if K != 1: z["s"] = s0 * K
        for a, d, r in M:
            X, Y, K = d.get("x", X), d.get("y", Y), d.get("s", K); add.append([a, {"x": round(X + px * K, 3), "y": round(Y + py * K, 3), "s": round(s0 * K, 3), **({"o": d["o"]} if "o" in d else {})}, *r])
        z["mv"] = z.get("mv", []) + add
    return out
def box0(key, q):
    "a box with text becomes a model with text beside or below it"
    L = q["t"] if isinstance(q.get("t"), list) else [q["t"]] if q.get("t") else []; w, h = q.get("w") or 2.4, q.get("h") or 1.2; keep = {k: q[k] for k in ("at", "till", "z") if k in q}
    for a, skin in SKIN.get(key, {}).items():
        if L and re.search(a, L[0], re.I): return [{**q, "k": "mo", "m": skin, "w": w, "h": h, "t": L}]
    if not L or w < 1.85 or h < 0.75 or any("t" in m[1] for m in q.get("mv", [])): return [q]
    m = pic(key, " / ".join(L))
    if not m or m == "-": return [q]
    c, x, y, at = q.get("c", "white"), q["x"], q["y"], q.get("at"); mv = [[a, {k: v for k, v in d.items() if k == "hi"}, *r] for a, d, *r in q.get("mv", []) if "hi" in d]
    bar = {**keep, "k": "box", "x": x, "y": round(y - h / 2 + 0.03, 3), "w": w, "h": 0.07, "d": 0.5, "t": "", "c": c, "bc": c, "glow": 0.5}
    if w - h * 1.2 >= 1.5:  # beside
        s = min(h * 1.08, 1.9) / 2.45; mx = x - w / 2 + s * 1.25; x0 = mx + s * 1.3; tw = x + w / 2 - x0; cx = (x0 + x + w / 2) / 2; th = min(q.get("th") or 0.5, h * 0.9 / len(L))
        return [bar, {**Mo(at, mx, y + 0.06, round(s, 3), c=c, **split(m)), **keep, "hi": 0}, *[{**Lb(at, round(cx, 3), round(y + ((len(L) - 1) / 2 - i) * th * 1.15 + 0.03, 3), t, fit(t, tw, th * (0.88 if i else 1)), "soft" if i else c), **keep, **({"mono": 1} if q.get("mono") else {})} for i, t in enumerate(L)]]
    n = len(L); th = 0.34; y0 = y - h / 2 + 0.22 + (n - 1) * 0.35; s = max(h * 0.72, 0.95) / 2.45  # above
    return [bar, {**Mo(at, x, round(y0 + 0.2 + s * 1.25, 3), round(s, 3), c=c, **split(m)), **keep}, *[{**Lb(at, x, round(y0 - i * 0.35, 3), t, fit(t, w * 0.98, th), "soft" if i else c), **keep} for i, t in enumerate(L)]]
def trip(steps, acc="bin", key=""):
    "one value walks from station to station: every station is a model on a small stand"
    n = len(steps); k = (n + 1) // 2; dx = 15.4 / k; P = [(-7.7 + dx * (i + 0.5), 3.5) if i < k else (-7.7 + dx * (2 * k - 1 - i + 0.5), 0.5) for i in range(n)]; s = 0.62; out = []
    for i, ((cue, t, v, c), (x, y)) in enumerate(zip(steps, P)):
        m = pic(key, f"{t} / {v}") or "gears"; nx = steps[i + 1][0] if i + 1 < n else None
        out += [Mo(cue, x, y, s, c=c, ped=1, hi=1, mv=[[cue, dict(s=s * 1.18), 8], *([[nx, dict(hi=0, s=s), 10]] if nx else [])], **split(m)), Lb(cue, x, y - 1.36, t, fit(t, dx - 0.5, 0.4), c), Lb(cue, x, y - 1.77, v, fit(v, dx - 0.3, 0.34), "soft")]
        if i: a, b = P[i - 1], (x, y); out.append(O("arrow", cue, pts=[[a[0] + 1.0, a[1] - 0.35], [b[0] - 1.0, b[1] - 0.35]] if b[0] > a[0] and a[1] == b[1] else [[a[0] - 1.0, a[1] - 0.35], [b[0] + 1.0, b[1] - 0.35]] if a[1] == b[1] else [[a[0] + 1.15, a[1] - 0.2], [a[0] + 1.45, a[1] - 0.6], [a[0] + 1.45, b[1] + 0.2], [b[0] + 1.05, b[1] - 0.1]], c=c, w=0.06))
    out.append(O("ball", steps[0][0], P[0][0] + 0.75, P[0][1] + 0.6, z=0.6, w=0.17, c="dec", mv=[[q[0], dict(x=p[0] + 0.75, y=p[1] + 0.6), 16] for q, p in zip(steps[1:], P[1:])]))
    return S(*out, acc=acc)
def tab(key, s):
    "a table becomes a show: the model of the row that we talk about, big, its numbers beside it, all the others small on a shelf below"
    B, hd, cd, st = s["body"], s["hd"], s["cds"], s["steps"]; n = len(B); Ms = TAB[key].split(); assert len(Ms) == n, (key, len(Ms), n); out = []; dx = 15.6 / n; nc = len(hd) - 1
    for j, (r, m) in enumerate(zip(B, Ms)):
        nx = {"till": st[j + 1]} if j + 1 < n else {}; a = "+0.0" if j == 0 else st[j]; bad = s.get("bad") == j; x = -7.8 + dx * (j + 0.5); lead = r[0] or r[1]
        out += [Mo(a, -4.5, 2.35, 1.32, ped=1, hi=1, c="red" if bad else cd[0], **split(m), **nx), O("lbl", st[j] if j else "+0.0", -0.9, 4.2, t=lead, h=fit(lead, 8.6, 0.85), c=cd[0], left=1, **nx)]
        V = [(hd[k], r[k], cd[k]) for k in range(1, nc + 1) if r[k] and not (k == 1 and not r[0])]; dy = min(1.35, 3.45 / len(V))
        for i, (h, v, c) in enumerate(V):
            y = 3.35 - i * dy; out += [O("lbl", st[j], -0.9, y, t=h or lead, h=0.36, c="soft", left=1, **nx), O("lbl", st[j], -0.9, y - 0.52, t=v, h=fit(v, 8.6, 0.74), c="red" if bad else c, left=1, **nx)]
        out += [Mo("+0.0", x, -0.72, 0.36, c=cd[0], still=1, mv=[[st[j], dict(s=0.44), 8], *([[st[j + 1], dict(s=0.36), 8]] if j + 1 < n else [])], **split(m)), Lb("+0.0", x, -1.42, lead, fit(lead, dx * 0.95, 0.36), "soft"), O("lbl", st[j], x, -1.84, t=r[-1] or r[-2], h=fit(r[-1] or r[-2], dx * 0.95, 0.34), c="red" if bad else cd[-1])]
    return S(*[q for q in out if q], O("line", "+0.0", pts=[[-7.8, -1.2], [7.8, -1.2]], c="#33475c", w=0.05), acc=s.get("acc", "bin"))
def istrip(o): return any(q["k"] == "ball" and len(q.get("mv", [])) == len([b for b in o if b["k"] == "box"]) - 1 for q in o) and all(isinstance(q.get("t"), list) and len(q["t"]) == 2 for q in o if q["k"] == "box") and sum(q["k"] == "box" for q in o) > 4
def up(L):
    e = L.ep; miss = []
    for n, s in e["sets"].items():
        key = f"{e['id']}.{n}"
        if key in SKIP: continue
        if s["type"] == "stab":
            if key not in TAB: miss.append(key); continue
            new = tab(key, s); e["sets"][n] = {**new, **{k: s[k] for k in ("pre",) if k in s}}
        elif s["type"] == "stage" and istrip(s["o"]): e["sets"][n] = {**trip([(q["at"], q["t"][0], q["t"][1], q["c"]) for q in s["o"] if q["k"] == "box"], s["acc"], key), "pre": s.get("pre")} if s.get("pre") else trip([(q["at"], q["t"][0], q["t"][1], q["c"]) for q in s["o"] if q["k"] == "box"], s["acc"], key)
        elif s["type"] == "stage": s["o"] = [z for q in s["o"] for z in (box(key, q) if q["k"] == "box" else [q])]
        else: continue
        s = e["sets"][n]; s["o"] += EXTRA.get(key, [])
        if any(q["k"] == "mo" for q in s["o"]): s["type"] = "show"
    if miss: print("tables without models:", miss)
