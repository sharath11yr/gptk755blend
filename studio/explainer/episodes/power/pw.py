"""Helper for the power supply course. Scene(name, chapter, items, beats..., cam, ph). Numbers of the machine are worked out here once."""
import sys, pathlib, math; sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "course"))
from lesson import Lesson
VAC, TURNS1, TURNS2, VD, I, C, F = 9, 2300, 90, .7, .5, 2200e-6, 50
PEAK1 = 230 * math.sqrt(2); PEAK2 = VAC * math.sqrt(2); TOP = PEAK2 - 2 * VD
ripple = lambda i, c: i / (2 * F * c)
RIP = ripple(I, C); LOW = TOP - RIP; AVG = TOP - RIP / 2; HEAT = (AVG - 5) * I
assert round(PEAK1) == 325 and round(PEAK2, 1) == 12.7 and round(TOP, 1) == 11.3 and round(230 * TURNS2 / TURNS1) == 9 and round(RIP, 1) == 2.3 and round(LOW, 1) == 9.1 and round(AVG, 1) == 10.2 and round(HEAT, 1) == 2.6
def k(*v, lin=0): return dict(k=[list(x) for x in v], **({"lin": 1} if lin else {}))
def m(model, x=0, y=1, z=0, **q): return dict(m=model, p=[x, y, z], **q)
def t(s, x, y, at="0", c="white", h=.5, z=.6, **q): return dict(m="txt", t=s, p=[x, y, z], at=at, c=c, h=h, **q)
def big(s, x, y, at="0", c="dec", h=.85, **q): return dict(m="txt", big=1, t=s, p=[x, y, .5], at=at, c=c, h=h, **q)
def num(v, x, y, at="0", c="dec", h=.85, **q): return dict(m="num", v=v, p=[x, y, .5], at=at, c=c, h=h, **q)
FRONT = ["0", 0, 1.6, 15.8, 0, .9, 0]
class Part(Lesson):
    def __init__(s, file, n, title): super().__init__(file, pathlib.Path(file).stem, title, {}); s.n = n; s.ep["speed"] = .92
    def go(s, name, chapter, items, *beats, cam=None, ph=None, acc="dec"):
        st = dict(type="pow", items=items, acc=acc, cam=[FRONT] if cam is None else cam); st.update({"ph": ph} if ph else {}); s.scene(name, chapter, st, *beats)
        cs = [str(c) for c in _walk(items + ([ph] if ph else []) + [dict(at=c[0]) for c in st["cam"]])]; n = [b["say"].count("|") for b in s.ep["beats"] if b["scene"] == name]
        for c in cs:
            if c != "0": a, b = map(int, c.split(".")); assert a < len(n) and b <= n[a], f"{s.ep['id']} {name}: no cue {c}, beats have {n}"
def _walk(o):
    if isinstance(o, list):
        for x in o: yield from _walk(x)
    elif isinstance(o, dict):
        for a, v in o.items():
            if a in ("at", "off") and isinstance(v, str): yield v
            elif a == "k" and isinstance(v, list): yield from (x[0] for x in v)
            else: yield from _walk(v)
