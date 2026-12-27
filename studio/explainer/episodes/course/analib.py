"""Analog lessons: the whiteboard of gqlib.py plus a live circuit with a scope (src/course/anakit.tsx).
rect(): source, diode, load and the voltages over the time. st = [(cue, phase, seconds)]: at the cue the source runs to that phase (1 = one full cycle) and waits there."""
import math, re
from gqlib import *
def rect(st=(), at="0", **k): return dict(k="rect", at=at, st=[dict(at=a, to=b, sec=c) for a, b, c in st], **k)
class A(G):
    def __init__(s, file, id, title, head, sub="Cycle by cycle"):
        super().__init__(file, id, title, head, sub); s.ep["speed"] = 0.9
    def board(s, name, chapter, blocks, *beats, **k):
        super().board(name, chapter, blocks, *beats, **k); n = [b["say"].count("|") for b in s.ep["beats"] if b["scene"] == name]
        def walk(o):
            if isinstance(o, dict): [walk(v) for v in o.values()]
            elif isinstance(o, (list, tuple)): [walk(v) for v in o]
            elif isinstance(o, str) and re.fullmatch(r"\d\.\d+", o): i, c = map(int, o.split(".")); assert i < len(n) and c <= n[i], f"{name}: no cue {o}, beats have {n}"
        walk([b for b in s.ep["sets"][name]["blocks"] if b["k"] in ("rect", "avg", "radio", "torch", "wirein", "cellin", "tank", "bird", "car", "usb", "pack")])
    def title(s, say): s.scene("title", "", dict(type="title", top="ANALOG ELECTRONICS", sub=s.sub, n=1, text=s.head, size=1.0), "Welcome to Get Your Roots. |" + say)
    def end(s, say, cap): s.scene("end", "", dict(type="end"), (say + " This is Get Your Roots. See you there.", cap))
def f(x, d=1): return f"{x:.{d}f}"
def bk(k, at="0", **q): return dict(k=k, at=at, **q)
