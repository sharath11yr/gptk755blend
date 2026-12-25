"""Shorts of the GATE questions: one Short = the question, the fast way, the answer. No year on the picture. G(n, name, ask, ans, ansAt, title, desc, blocks, *say)"""
import glob, json, pathlib
from tallkit import Shorts
H = pathlib.Path(__file__).parent; ALL = {}
def t(s, y, at, c="white", h=0.72, x=0, off=None): return dict(k="txt", t=s, x=x, y=y, at=at, c=c, h=h, **({"off": off} if off else {}))
def tl(s, y, at, c="bin", w=None, x=0, off=None, **k): return dict(k="tiles", t=s, x=x, y=y, at=at, c=c, w=w or min(1.15, 7.4 / (len(s) * 1.13)), **({"off": off} if off else {}), **k)
def seq(y, h, *v, x=0): return dict(k="txt", x=x, y=y, h=h, v=[list(q) for q in v])          # texts that replace each other
def rows(y, gap, h, *v): return dict(k="rows", y=y, gap=gap, h=h, items=[dict(t=q[0], at=q[1], **({"c": q[2]} if len(q) > 2 else {})) for q in v])
def brd(blocks, y=0.8, s=0.8, x=0, at="0", off=None): return dict(k="set", x=x, y=y, s=s, at=at, set=dict(type="board", acc="dec", blocks=blocks), **({"off": off} if off else {}))
def circ(st, border="0", y=1.0, s=1.0, bits=4, at="0", r=2.7, off=None): return brd([dict(k="circle", x=0, y=0, r=r, bits=bits, at="0", border=border, st=st)], y, s, at=at, off=off)
mk = lambda ok, x, y, at, big=0.9: dict(k="mark", ok=ok, x=x, y=y, at=at, big=big)
def G(n, name, ask, ans, ansAt, title, desc, blocks, *say, tags=(), acc="bin", **k):
    ep = pathlib.Path(glob.glob(str(H.parent / f"gq{n:03}_*.json"))[0]).stem
    if ep not in ALL: ALL[ep] = Shorts(str(H / f"gq{n:03}.py"), ep)
    bl = [b for q in blocks for b in (q if isinstance(q, list) else [q])]
    ALL[ep].add(name, "A real GATE question", ask, ans, ansAt, title + " #shorts", desc, bl, *say, tags=("gate", "gate question", *tags), acc=acc, **k)
def save():
    for s in ALL.values(): s.save()
