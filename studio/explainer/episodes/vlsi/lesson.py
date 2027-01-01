"The same helpers as in the protocols course, plus the chip factory (src/course/vlsi.tsx)."
import pathlib, importlib.util
D = pathlib.Path(__file__).parents[1] / "proto"
_s = importlib.util.spec_from_file_location("proto_lesson", D / "lesson.py"); _f = importlib.util.module_from_spec(_s); _s.loader.exec_module(_f)
O, F, M, Lb, Ln, Ar, Fl, Cd, S, tour, V, Lesson, W = _f.O, _f.F, _f.M, _f.Lb, _f.Ln, _f.Ar, _f.Fl, _f.Cd, _f.S, _f.tour, _f.V, _f.Lesson, _f.W
PARTS = 33
def title(n, text, size=1.2): return dict(type="title", over="ROADMAP TO VLSI", sub=f"Part {n} of {PARTS}", text=text, size=size)
