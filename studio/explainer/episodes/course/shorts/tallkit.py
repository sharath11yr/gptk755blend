"""Shorts of a lesson. One Short = one example: the question is on top from the first second, the answer replaces it at the end.
Stage: x -4..4, y -3.4..3.6 (see src/course/tall.tsx). "|" before a word = cue "beat.cue"."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from lesson import _refs, TIMES
CUE = re.compile(r"\d+\.\d+$")
def cues(o, nested=False):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "set": yield from (r for r in _refs(v) if "." in r)
            elif k in ("t", "v", "over", "under", "parts", "items") and isinstance(v, list):
                for q in v:
                    if isinstance(q, dict): yield from cues(q)
                    elif isinstance(q, list) and len(q) > 1 and isinstance(q[1], str): yield q[1]
            elif k in ("lit", "ptr"): yield from (x for x in v if x)
            elif isinstance(v, str) and (k in ("at", "off", "rat", "ansAt", "noise", "on", "at2") or k.endswith("At") or k == "ptrOff"): yield v
class Shorts:
    def __init__(s, file, lesson): s.p, s.lesson, s.L = pathlib.Path(file).with_suffix(".json"), lesson, []
    def add(s, name, small, ask, ans, ansAt, title, desc, blocks, *say, tags=(), acc="bin", letterA=False):   # letterA: a hexadecimal Short, A is the letter and not the article
        id = f"{s.lesson.split(chr(95))[0]}s_{name}"; beats = [dict(scene="s", say=" ".join(b.split()), cap="") for b in say]; n = [b["say"].count("|") for b in beats]; w = sum(len(b["say"].replace("|", "").split()) for b in beats)
        for r in [ansAt, *cues({"items": blocks})]:
            if r == "0": continue
            assert CUE.match(r), f"{id}: cue {r!r}"; b, c = map(int, r.split(".")); assert b < len(n) and c <= n[b], f"{id}: no cue {r}, beats have {n}"
        assert w <= 140, f"{id}: {w} words is too long for 60 seconds"; assert len(title) <= 100 and not any(x["id"] == id for x in s.L)
        s.L.append(dict(id=id, title=title, desc=desc, tags=list(tags), ep=dict(id=id, small=small, ask=ask, ans=ans, ansAt=ansAt, acc=acc, kokoro_voice="af_heart", speed=1.0, blocks=blocks, beats=beats, **({"letterA": letterA} if letterA else {})))); print(f"{id:34} {w:4} words")
    def save(s): s.p.write_text(json.dumps(dict(lesson=s.lesson, shorts=s.L), indent=1, ensure_ascii=False)); print(len(s.L), "Shorts")
# written calculation: column c counted from the right side (0, 1, 2 …) of n columns
X = lambda c, n=5: round(((n - 1) / 2 - c) * 1.36, 3)
D = lambda t, c, y, at, col=None, n=5, off=None: dict(k="tiles", t=t, x=X(c, n), y=y, at=at, w=1.15, colors=[col], **({"off": off} if off else {}))
num = lambda s, y, at, n=5, sh=0, col=None, off=None: [D(t, len(s) - 1 - i + sh, y, at, col, n, off) for i, t in enumerate(s)]
small = lambda t, c, y, at, col="red", n=5: dict(k="txt", t=t, x=X(c, n), y=y, h=0.55, at=at, c=col)
line = lambda y, at="0.1", w=7.0, x=0, off=None: dict(k="plate", x=x, y=y, w=w, h=0.07, at=at, c="soft", **({"off": off} if off else {}))
# a picture of the long lesson: pic("21", "gps", {"0.1": "0.2", ...}) takes the set of that scene and gives it the cues of the Short (a cue that is not in the list goes away)
LISTS = ("steps", "w", "dig", "all", "take", "ends", "lights", "levels", "codes", "a", "d", "dec", "groups", "nodes", "open", "at", "cs", "read")
def pic(lesson, scene, cues, y=1.05, s=0.5, at="0", x=0, off=None, drop=(), **over):
    import glob
    e = json.load(open(glob.glob(str(pathlib.Path(__file__).parent.parent / f"de{lesson}_*.json"))[0])); C = re.compile(r"\+?\d+\.\d+$")
    def go(v, k=None):
        if isinstance(v, dict):
            o = {a: go(b, a) for a, b in v.items() if a not in drop}; return None if "at" in v and o["at"] is None else {a: b for a, b in o.items() if b is not None}
        if isinstance(v, list): return [b for b in (go(a, k) for a in v) if b is not None]
        if isinstance(v, str) and (k in TIMES or k in LISTS) and C.match(v): return cues.get(v, "0" if v == "+0.0" else None)
        return v
    src = e["sets"][scene]; d = go(src); d.update(over); lost = [k for k, v in src.items() if k not in drop and (k not in d or k == "steps" and len(d[k]) < len(v))]
    if lost: print(f"  LOST in {lesson} {scene}: {lost}")  # a cue of the lesson without a cue here: mostly the picture stays away
    return dict(k="set", x=x, y=y, s=s, at=at, set=d, **({"off": off} if off else {}))
