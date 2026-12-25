"The same helpers as in the STM32 course (episodes/stm32), loaded from there."
import pathlib, importlib.util
_s = importlib.util.spec_from_file_location("stm_lesson", pathlib.Path(__file__).parents[1] / "stm32/lesson.py"); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
Lesson, O, S = _m.Lesson, _m.O, _m.S
class Lesson(_m.Lesson):
    def scene(self, i, title, stage, say, key=None, **k): return super().scene(i, title, stage, (say, key) if key else say, **k)
