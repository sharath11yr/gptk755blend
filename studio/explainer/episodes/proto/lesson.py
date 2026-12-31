"The same helpers as in the RTOS course, plus the models of the protocols course (src/course/proto.tsx)."
import pathlib, importlib.util
D = pathlib.Path(__file__).parents[1] / "rtos"
_s = importlib.util.spec_from_file_location("rtos_lesson", D / "lesson.py"); _f = importlib.util.module_from_spec(_s); _s.loader.exec_module(_f)
O, F, M, Lb, Ln, Ar, Fl, Cd, S, tour, V, Lesson = _f.O, _f.F, _f.M, _f.Lb, _f.Ln, _f.Ar, _f.Fl, _f.Cd, _f.S, _f.tour, _f.V, _f.Lesson
PARTS = 24
def title(n, text, size=1.2): return dict(type="title", over="COMMUNICATION PROTOCOLS COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
W = lambda at="+0.0", y=2.0, u=1, **k: F("waves", at, y=y, w=k.pop("w", 11), u=u, **k)
