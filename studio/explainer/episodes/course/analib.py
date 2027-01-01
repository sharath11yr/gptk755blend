"""Analog lessons: the whiteboard of gqlib.py plus a live circuit with a scope (src/course/anakit.tsx).
rect(): source, diode, load and the voltages over the time. st = [(cue, phase, seconds)]: at the cue the source runs to that phase (1 = one full cycle) and waits there."""
import math, re
from gqlib import *
from ckt import Ckt, plot, sine, square, eng, inner
def rect(st=(), at="0", **k): return dict(k="rect", at=at, st=[dict(at=a, to=b, sec=c) for a, b, c in st], **k)
OWN = {"jfet", "mosin", "rect", "avg", "radio", "torch", "wirein", "cellin", "tank", "bird", "car", "usb", "pack", "ckt", "plot", "bar", "loop", "walk", "bigr", "gen", "capin", "capreal", "coilin", "indreal", "trafoin", "sheets", "domains", "cable", "tri", "phasor", "scr", "lattice", "bands", "lev", "peltier", "barsi", "bfan", "pnj", "dep", "tubs", "aval", "tunnel", "photon", "dpart"}  # blocks with cues inside: they are checked here
def empty_openings(ep, least=3.0):
    """scenes that would talk for `least` seconds or more before the first thing stands on the stage (bare axes of a graph count as nothing)"""
    z = lambda a: str(a) in ("0", "0.0", ""); out = []
    def vis(b):
        if b.get("k") == "plot": return any(z(c.get("at", "0")) for c in b.get("curves", []) + b.get("lines", []) + b.get("labs", []) if isinstance(c, dict)) or any(z(v[2]) if len(v) > 2 else True for p in b.get("pts", []) for v in p.get("v", [])[:1])
        if isinstance(b.get("v"), list): return any(z(x[1]) for x in b["v"] if isinstance(x, list) and len(x) > 1)
        return z(b.get("at", "0"))
    for n, st in ep["sets"].items():
        say = [b["say"] for b in ep["beats"] if b["scene"] == n]; B = [b for b in st.get("blocks", []) if isinstance(b, dict)]
        if B and say and "|" in say[0] and not any(vis(b) for b in B) and len(say[0].split("|")[0].split()) / 2.6 >= least: out.append(n)
    return out
class A(G):
    def save(s):
        import pics; pics.apply(s.ep)
        # no lesson talks over an empty stage: the first cue of such a scene comes at once (lessons 1 to 7 were finished before this rule)
        if int(re.match(r"an(\d+)|", s.ep["id"])[1] or 0) >= 8: s.ep["early"] = list(dict.fromkeys([*s.ep["early"], *empty_openings(s.ep)]))
        super().save()
    def __init__(s, file, id, title, head, sub="Cycle by cycle"):
        super().__init__(file, id, title, head, sub); s.ep["speed"] = 0.9
    def board(s, name, chapter, blocks, *beats, **k):
        super().board(name, chapter, blocks, *beats, **k); n = [b["say"].count("|") for b in s.ep["beats"] if b["scene"] == name]
        def walk(o):
            if isinstance(o, dict): [walk(v) for v in o.values()]
            elif isinstance(o, (list, tuple)): [walk(v) for v in o]
            elif isinstance(o, str) and re.fullmatch(r"\d\.\d+", o): i, c = map(int, o.split(".")); assert i < len(n) and c <= n[i], f"{name}: no cue {o}, beats have {n}"
        [inner(b, name) for b in s.ep["sets"][name]["blocks"] if b["k"] == "ckt"]
        cut = lambda b: {k: ([dict(l, v=[q[1] for q in l["v"]]) for l in v] if k == "labs" and b["k"] == "ckt" else [l[3] for l in v] if k == "labs" else v) for k, v in b.items() if k not in ("S", "xt", "yt", "t", "parts" if b["k"] == "plot" else "")}
        walk([cut(b) for b in s.ep["sets"][name]["blocks"] if b["k"] in OWN])
    def title(s, say): s.scene("title", "", dict(type="title", top="ANALOG ELECTRONICS", sub=s.sub, n=1, text=s.head, size=1.0), "Welcome to Get Your Roots. |" + say)
    def end(s, say, cap): s.scene("end", "", dict(type="end"), (say + " This is Get Your Roots. See you there.", cap))
def f(x, d=1): return f"{x:.{d}f}"
def bk(k, at="0", **q): return dict(k=k, at=at, **q)
