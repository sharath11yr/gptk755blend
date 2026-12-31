"The Vivado course: same stage as the FPGA course, plus our own drawn Vivado windows (win/*.py -> public/vivado)."
import pathlib, importlib.util, json, sys
H = pathlib.Path(__file__).parent; _fs = importlib.util.spec_from_file_location("fpga_lesson", H.parent / "fpga" / "lesson.py"); _fm = importlib.util.module_from_spec(_fs); _fs.loader.exec_module(_fm)
globals().update({k: v for k, v in vars(_fm).items() if not k.startswith("__")}); PARTS = 12
POS = json.loads((H / "win" / "pos.json").read_text())
def title(n, text, size=1.2): return dict(type="title", over="VIVADO COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
def at(win, text, n=0, pad=8):
    "rectangle of a text in a window; text may be the beginning; n = which one if there are several (-1 = last)"
    L = [r for r in POS[win] if r[0] == text] or [r for r in POS[win] if r[0].startswith(text)] or [r for r in POS[win] if text in r[0]]
    assert L, f"no text {text!r} in {win}"; r = L[n]; return [r[1] - pad, r[2] - pad // 2, r[3] + 2 * pad, r[4] + pad]
def Im(win, t0="+0.0", z=(), marks=(), click=(), till=None, x=0, y=1.6, w=14.3, **k):
    """a Vivado window. z = [[cue, text or (x, y), zoom]]; marks = [[cue, till, text or (x, y, w, h) or [text, nth], colour, label, where]]; click = [[cue, text or (x, y)]] (mouse goes there and clicks)"""
    R = lambda q: list(q) if isinstance(q, tuple) else at(win, *q) if isinstance(q, list) else at(win, q)
    def mid(q): r = R(q); return [r[0] + r[2] / 2, r[1] + r[3] / 2] if len(r) == 4 else r
    z = [[c, *(mid(q) if q else [960, 540]), s] for c, q, s in z]; first = z.pop(0) if z and z[0][0] == "+0.0" else ["+0.0", 960, 540, 1]
    ms = [[m[0], m[1], *R(m[2]), *m[3:]] for m in marks]; mo = [[c[0], *mid(c[1]), 0 if len(c) > 2 and not c[2] else 1] for c in click]
    if mo and mo[0][0] != "+0.0": mo.insert(0, ["+0.0", 1300, 960, 0])
    o = O("img", t0, x, y, src=f"vivado/{win}.jpg", w=w, zx=first[1], zy=first[2], zs=first[3], mv=[[c, dict(zx=a, zy=b, zs=s), 24] for c, a, b, s in z], marks=ms, mouse=mo, len=8, **k)
    if till: o["till"] = till
    o["_c"] = [c for m in ms for c in m[:2] if c] + [c[0] for c in mo]; return o
class Lesson(_fm.Lesson):
    def scene(self, i, title, stage, say, key=None, **k):
        if isinstance(say, tuple): say, key = say
        n = say.count("|")
        for q in stage.get("o", []):
            for r in q.pop("_c", []):
                if r[0] != "+": b, c = (r.split("+")[0].split(".") + ["0"])[:2]; assert int(b) == 0 and int(c) <= n, f"{i}: no cue {r}, there are {n}"
        super().scene(i, title, stage, say, key, **k)
