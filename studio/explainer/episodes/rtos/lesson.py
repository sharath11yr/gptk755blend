"The same helpers as in the FPGA course, plus the RTOS models (src/course/rtos.tsx)."
import pathlib, importlib.util
D = pathlib.Path(__file__).parents[1] / "fpga"
_s = importlib.util.spec_from_file_location("fpga_lesson", D / "lesson.py"); _f = importlib.util.module_from_spec(_s); _s.loader.exec_module(_f)
O, F, M, Lb, Ln, Ar, Fl, Cd, S, tour, V, Lesson = _f.O, _f.F, _f.M, _f.Lb, _f.Ln, _f.Ar, _f.Fl, _f.Cd, _f.S, _f.tour, _f.V, _f.Lesson
PARTS = 16
def Cd(at, x, y, w, lines, hls=(), **k):
    "code; hls = [[cue, line], ...] moves the light bar"
    if hls: k["mv"] = k.get("mv", []) + [[c, dict(hl=n), 1] for c, n in hls]
    return _f.Cd(at, x, min(y, 3.3), w, lines, **k)
def title(n, text, size=1.2): return dict(type="title", over="RTOS COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
play = lambda cue, u, n, **k: [cue, dict(u=u, lin=1, **k), n]      # let the time run to u in n frames
# the three jobs of the whole course
LAMP, SENS, SCRN = ["Lamp", "red", 3, "lamp"], ["Sensor", "bin", 2, "sensor"], ["Screen", "oct", 1, "screen"]
JOBS = [LAMP, SENS, SCRN]
