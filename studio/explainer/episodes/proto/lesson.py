"The same helpers as in the RTOS course, plus the models of the protocols course (src/course/proto.tsx)."
import pathlib, importlib.util
D = pathlib.Path(__file__).parents[1] / "rtos"
_s = importlib.util.spec_from_file_location("rtos_lesson", D / "lesson.py"); _f = importlib.util.module_from_spec(_s); _s.loader.exec_module(_f)
O, F, M, Lb, Ln, Ar, Fl, Cd, S, tour, V, Lesson = _f.O, _f.F, _f.M, _f.Lb, _f.Ln, _f.Ar, _f.Fl, _f.Cd, _f.S, _f.tour, _f.V, _f.Lesson
PARTS = 24
_Cd = Cd
def Cd(at, x, y, w, lines, hls=(), **k):
    "code; hls = [[cue, line], ...] moves the light bar, the first line is 1 (the helper below counts from 0)"
    return _Cd(at, x, y, w, lines, hls=[[c, n - 1] for c, n in hls], **k)
def title(n, text, size=1.2): return dict(type="title", over="COMMUNICATION PROTOCOLS COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
W = lambda at="+0.0", y=2.0, u=1, **k: F("waves", at, y=y, w=k.pop("w", 11), u=u, **k)
def Bt(at, x, y, bits, s=0.7, on="dec", off="oct", bad=(), **k):
    "a row of bits as solid blocks; bad = places that are red"
    return F("train", at, x=x, y=y, s=s, nb=1, wh=0, mn=0.7, w=len(bits) * 0.95, fl=[[b, 1, "red" if i in bad else on if b == "1" else off] for i, b in enumerate(bits)], **k)
