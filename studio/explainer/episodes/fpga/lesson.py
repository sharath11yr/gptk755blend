"The same helpers as in the STM32 course (episodes/stm32), plus the stage of the FPGA course (src/course/fpg.tsx)."
import pathlib, importlib.util, sys
D = pathlib.Path(__file__).parents[1] / "stm32"; sys.path.append(str(D))
_s = importlib.util.spec_from_file_location("stm_lesson", D / "lesson.py"); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
O, PARTS = _m.O, 14
_old = _m._refs; _m._refs = lambda o, key="": iter(()) if isinstance(o, dict) and o.get("type") == "fpga" else _old(o, key)
def _cues(s):
    for q in s.get("o", []):
        yield from (q[k] for k in ("at", "till", "f0") if q.get(k)); yield from (m[0] for m in q.get("mv", []))
        for k, i in (("ways", 2), ("use", 3), ("tags", 5), ("on", 2)):
            if isinstance(q.get(k), list): yield from (w[i] for w in q[k] if len(w) > i and w[i])
    yield from (c[0] for c in s.get("cam", []))
class Lesson(_m.Lesson):
    def scene(self, i, title, stage, say, key=None, **k):
        big = [q for q in stage.get("o", []) if q.get("m") == "arty" and max([q.get("s", 1)] + [m[1].get("s", 0) for m in q.get("mv", [])]) > 1.05]
        if big and self.ep["id"][:1] == "b" or big and self.ep["id"] == "f00":   # the white board fills the picture: names get a dark plate in front of it
            for q in stage["o"]:
                if q["k"] == "lbl": q.update(k="fp", m="plate", z=2.4, s=0.86, x=round(q["x"] * 0.86, 2), y=round((q["y"] - 1.4) * 0.86 + 1.4, 2), pop=0)
        super().scene(i, title, stage, (say, key) if key else say)
        if key:
            for q in stage.get("o", []):
                if q["k"] in ("lbl", "num") and q.get("y", 0) < -2.06: print("  LOW LABEL", self.ep["id"], i, q["y"], q.get("t"))
        n = self.ep["beats"][-1]["say"].count("|")
        for r in _cues(stage):
            if r[0] != "+": b, c = (r.split("+")[0].split(".") + ["0"])[:2]; assert int(b) == 0 and int(c) <= n, f"{i}: no cue {r}, there are {n}"
def S(*o, acc="bin", cam=None, **k):
    st = dict(type="fpga", acc=acc, o=[q for x in o if x for q in (x if isinstance(x, list) else [x])], **k)
    if cam: st["cam"] = [[c[0], *c[1:]] for c in cam]
    return st
F = lambda m, at="+0.0", x=0, y=1.2, **k: O("fp", at, x, y, m=m, **k)          # a model of the chip
M = lambda m, at="+0.0", x=0, y=1.2, **k: O("mo", at, x, y, m=m, **k)          # a model of the everyday world (stm2.tsx)
Lb = lambda at, x, y, t, h=0.5, c="white", **k: O("lbl", at, x, y, t=t, h=h, c=c, **k)
Ln = lambda pts, at="+0.0", w=0.06, c="#3a5068", **k: O("line", at, pts=pts, w=w, c=c, **{"glow": 0.3, **k})
Ar = lambda at, pts, c="dec", **k: O("arrow", at, pts=pts, c=c, **k)
Fl = lambda at, pts, c="dec", **k: O("flow", at, pts=pts, c=c, **k)
Cd = lambda at, x, y, w, lines, **k: O("code", at, x, y, w=w, lines=lines, **{"lh": 0.56, "hl": -1, **k})
def title(n, text, size=1.2): return dict(type="title", over="FPGA COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
def tour(items, last=None, **k):
    "recap: small models in rows of 3 with a name and one line. items = (model tuple or everyday name, name, line, colour)"
    o = []
    for i, (m, n, d, c) in enumerate(items):
        x, y, at = -5.3 + (i % 3) * 5.3, 3.9 - (i // 3) * 3.1, f"0.{i+1}"
        o.append({**m, "at": at, "x": x, "y": y} if isinstance(m, dict) else M(m, at, x, y, s=0.8, c=c)); o += [Lb(at, x, y - 1.3, n, 0.44, c), Lb(at, x, y - 1.72, d, 0.32, "soft")]
    return S(*o, *([Lb(last[0], 0, -2.6, last[1], 0.5, "dec")] if last else []), acc="dec", **k)

def near(px, py, s, dy=1.6, dx=0.0): return dict(s=s, x=round(-(px - 629.5) / 73.3 * s + dx, 2), y=round(-(474 - py) / 73.3 * s + dy, 2))   # puts the place px, py of the board (pixels of the maker's photo) into the middle
AR = lambda at="+0.0", **k: F("arty", at, **{"y": 1.5, "s": 0.92, **k})
def btitle(n, text, size=1.2): return dict(type="title", over="FPGA COMPLETE COURSE", sub=f"The board, {n} of 6", text=text, size=size)
V = dict(rx=0.35, ry=-0.4)   # a model seen a little from above
