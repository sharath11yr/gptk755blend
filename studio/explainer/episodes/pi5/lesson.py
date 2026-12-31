"The same helpers as in the FPGA course, plus the boards of the Raspberry Pi course (src/course/pi5.tsx)."
import pathlib, importlib.util, sys
D = pathlib.Path(__file__).parents[1] / "fpga"
_s = importlib.util.spec_from_file_location("fpga_lesson", D / "lesson.py"); _f = importlib.util.module_from_spec(_s); _s.loader.exec_module(_f)
O, F, M, Lb, Ln, Ar, Fl, Cd, S, tour, V = _f.O, _f.F, _f.M, _f.Lb, _f.Ln, _f.Ar, _f.Fl, _f.Cd, _f.S, _f.tour, _f.V
PARTS = 24
_Cd = Cd
def Cd(at, x, y, w, lines, hls=(), **k):
    "code; hls = [[cue, line], ...] moves the light bar, the first line is 1 (the helper below counts from 0)"
    if hls: k["mv"] = k.get("mv", []) + [[c, dict(hl=n - 1), 1] for c, n in hls]
    return _Cd(at, x, y, w, lines, **k)
class Lesson(_f.Lesson):
    def scene(self, i, title, stage, say, key=None, **k):
        # the board fills the picture: names get a dark plate in front of it
        if any(q.get("m") in ("rpi5", "rpi4") and max([q.get("s", 1)] + [m[1].get("s", 0) for m in q.get("mv", [])]) > 1.0 for q in stage.get("o", [])):
            for q in stage["o"]:
                if q["k"] == "lbl": q.update(k="fp", m="plate", z=2.9, s=0.83, x=round(q["x"] * 0.83, 2), y=round((q["y"] - 1.4) * 0.83 + 1.4, 2), pop=0)
        super().scene(i, title, stage, say, key, **k)
def title(n, text, size=1.2): return dict(type="title", over="RASPBERRY PI COMPLETE COURSE", sub=f"Part {n} of {PARTS}", text=text, size=size)
R = lambda at="+0.0", **k: F("rpi5", at, **{"y": 1.5, "s": 0.92, "rx": -0.5, **k})      # the Raspberry Pi 5
R4 = lambda at="+0.0", **k: F("rpi4", at, **{"y": 1.5, "s": 0.92, "rx": -0.5, **k})
def near(mx, my, s, dy=1.5, dx=0.0, rx=-0.5):
    "brings the place mx, my of the board (mm) into the middle"
    import math; return dict(s=s, rx=rx, x=round(-(mx - 42.5) * 0.13 * s + dx, 2), y=round(-(28 - my) * 0.13 * s * math.cos(rx) + dy, 2), z=round(-(28 - my) * 0.13 * s * math.sin(rx), 2))
