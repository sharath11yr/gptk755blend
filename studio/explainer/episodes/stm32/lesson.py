"""Tiny helper for lesson files: scenes hold a 3D set (see src/course/kit.tsx) and beats of speech. "|" before a word = cue."""
import json, pathlib, re
class Lesson:
    def __init__(s, file, id, title, yt): s.p = pathlib.Path(file).with_suffix(".json"); s.ep = dict(id=id, title=title, yt=yt, chapters={}, sets={}, early=[], kokoro_voice="af_heart", speed=0.95, beats=[])
    def scene(s, name, chapter, set, *beats):
        s.ep["chapters"][name] = chapter; s.ep["sets"][name] = set
        for b in beats:
            say, cap = b if isinstance(b, tuple) else (b, ""); s.ep["beats"].append(dict(scene=name, say=" ".join(say.split()), cap=cap))
        refs = [r for r in _refs(set)]; n = [b["say"].count("|") for b in s.ep["beats"] if b["scene"] == name]
        for r in refs:  # every cue used by the 3D set must exist in the script
            b, c = (r.split(".") + ["0"])[:2]; assert int(b) < len(n) and int(c) <= n[int(b)], f"{name}: no cue {r} (beats have {n})"
    def doubts(s, *items):
        """Common doubts, each one shown with its own picture: (heading, set, beat, beat ...). The first object is on stage at once."""
        s.d = [f"d{i + 1}" for i in range(len(items))]
        for n, (h, st, *beats) in zip(s.d, items): s.scene(n, f"Common doubt: {h}", {"acc": "dec", **st}, *beats)
    def opening(s, early=(), pre={}):
        """No empty stage. early: the first cue of the scene happens at once. pre: an opening picture until the first cue (its times: "+seconds")."""
        for n in [*early, *pre]: assert n.split(".")[0] in s.ep["sets"], f"no scene {n}"  # "scene.2": beat 2 of the scene (from 0)
        s.ep["early"] = list(dict.fromkeys([*early, *getattr(s, "d", []), *(["home"] if "home" in s.ep["sets"] and "home" not in pre else [])]))  # the practice starts at once too
        for n, k in pre.items(): s.ep["sets"][n]["pre"] = k
    def fit(s):
        """a long title gets smaller, so that it never leaves the picture"""
        G = json.loads((pathlib.Path(__file__).parents[2] / "src/course/inter600.typeface.json").read_text()); w = lambda t: sum(G["glyphs"].get(c, G["glyphs"]["?"])["ha"] for c in t) / G["resolution"]
        for q in s.ep["sets"].values():
            if q.get("type") == "title" and w(q["text"]) * q.get("size", 1.2) > 16: q["size"] = int(1560 / w(q["text"])) / 100
    def save(s): s.fit(); s.p.write_text(json.dumps(s.ep, indent=1, ensure_ascii=False)); print(s.ep["id"], len(s.ep["beats"]), "beats", sum(len(b["say"].split()) for b in s.ep["beats"]), "words")
TIMES = {"tabAt", "ya", "mt", "runs", "showr", "hat", "known", "noise", "allrows", "demo", "ex", "wordAt", "grd", "dat", "fixAt", "boss", "lay", "rowsAt", "colsAt", "ninth", "par", "dies", "bread", "teamsAt", "placeAt", "judge", "screen", "common", "floors", "shows", "seven", "emoji", "sixteen", "sort", "codesAt", "glitch", "mark2", "degAt", "gray", "ready", "paper", "stampAt", "slide", "sides", "fold", "outAt", "flipAt", "round", "workAt", "relays", "scale2", "plainAt", "bars", "pack", "swap", "odd", "fill2", "free", "free2", "list", "all1", "pay1", "extra", "letters", "group", "pow", "powOff", "rivals", "sun", "ant", "sunkg", "antkg", "nail", "hop", "expo", "mant", "zeros", "hexAt", "go2", "even", "spread", "leftSum", "rightSum", "ext", "bad", "into", "outOf", "bitsAt", "run", "last", "days", "offAt", "loud", "edge", "wrap", "up", "over", "send", "sign", "pairs", "goals", "pay", "at", "show", "weights_at", "powers", "sumAt", "totalAt", "read", "result", "set", "add", "on", "textAt", "until", "coins", "lcdOut", "out", "lsb", "mix", "bits_at", "change", "off", "avg", "press", "short", "long", "blink", "split", "pad", "resultAt", "drop", "namesAt", "wordsAt", "digitsAt", "focus", "dial", "reply", "tagAt", "alarm", "alarmAt", "first", "bytes", "tap", "field", "card", "hex", "noteAt", "pinsAt", "warm", "tempAt", "needle", "hot", "move", "three", "four", "divide", "weightsAt", "lineAt", "fill", "count", "second", "leftAt", "rightAt", "vAt", "level", "ramp", "stairs", "roll", "stop", "push", "names", "nameA", "nameD", "knob", "open", "full", "real", "snap", "snap2", "lost", "more", "noise", "clean", "mid", "dig", "mag", "per", "freq", "fifty", "one", "ms", "comb", "comb2", "seq", "person", "dshow", "way", "balls", "alone", "fill", "val", "full", "gap", "res", "lineAt", "name", "two", "three", "cross", "top", "bottom", "clash", "glide", "tick", "dig", "endAt", "okAt", "loAt", "hiAt", "midAt", "midName", "lowAt", "highAt", "gnd", "gapAt", "warm", "time", "up", "down", "nameAt", "lead", "trail", "rest", "release", "en", "ideal", "tank", "rise", "fall", "pct", "p10", "p90", "c1", "c2", "name1", "name2", "hz", "keys", "high", "quarter", "duty", "br", "num", "every", "marks", "deg", "back", "far", "wire", "half", "rate", "width", "limit", "join", "burn", "fix", "turn", "ok", "gnd2", "vcc", "look", "wide", "thin", "minw", "servo", "close", "go", "stop", "box", "i1", "i2", "i3", "o1", "o2", "o3", "inName", "outName", "touch", "alu", "cu", "ask", "yes", "clock", "fast", "rom", "ram", "romName", "ramName", "empty", "still", "road", "mess", "lanes", "addr", "ctrl", "data", "ac", "jump", "zoom", "scan", "enc", "look", "found", "store", "c3", "cname", "dname", "tname", "mname", "carry", "cmp", "bin", "nine", "zero", "four", "cable", "serial", "parallel", "air", "gold", "cpu", "key", "pins", "rst", "clk", "io", "nobat", "cut", "save", "psu", "mem", "print", "flash", "erase", "write", "table", "cup", "take", "point", "far", "day", "broken", "fix", "fresh", "same", "leak", "wrong", "bit", "leak2", "stillOne", "word", "num", "sent", "v1", "v2", "one", "eight", "many", "wafer", "mic", "adc", "chip", "dac", "spk", "race", "stripes", "gap", "pics", "slow", "turn", "mark", "sees", "again", "often", "silent", "memory", "bad", "move", "update", "talk", "strip", "hot", "cool", "nochip", "middle", "copy1", "copy2", "nothing", "send1", "hit", "three", "hit2", "vote", "ripple", "check", "decAt", "breaks", "pick", "sum", "play", "a1", "b1", "diff", "other", "left", "right", "holes", "missing", "walk", "tip", "headAt", "binAt", "zero", "away", "point", "restAt", "all", "div", "holes2", "cost", "table", "jump", "boxes", "dec", "guess", "yesno", "gather", "make", "want", "takeP", "takeC", "conv", "calc", "octal", "label", "big", "dollar", "years", "give", "nums", "alpha", "sumUp", "lineUp", "err", "again", "begin", "need", "jump", "fwd", "flip", "plus", "comp", "carryAt", "minus", "copy", "dirAt", "anti", "pixel", "wrong"}
def O(k, at=None, x=0, y=0, **kw):
    """one object of the stage (src/course/stm1.tsx)"""
    d = dict(k=k, x=x, y=y, **kw)
    if at is not None: d["at"] = at
    return d
def S(*o, acc="bin", **k): return dict(type="stage", acc=acc, o=[q for x in o for q in (x if isinstance(x, list) else [x])], **k)
def _stage(s):
    for q in s["o"]: yield from (q[k] for k in ("at", "till") if q.get(k)); yield from (m[0] for m in [*q.get("mv", []), *q.get("set", [])])
    yield from (c[0] for c in s.get("cam", []))
def _refs(o, key=""):
    if isinstance(o, dict) and o.get("type") == "stage":
        for r in _stage(o):
            if r[0] != "+": yield r
        return
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "weights" and isinstance(v, str): yield v
            elif k == "bits" and isinstance(v, str) and re.fullmatch(r"\d\.\d", v): yield v
            elif k == "read" and isinstance(v, list): yield from v
            elif k in TIMES and isinstance(v, str) and re.fullmatch(r"\d+(\.\d+)?", v): yield v
            elif isinstance(v, list) and k in ("steps", "w", "dig", "all", "take", "ends", "lights", "levels", "codes", "a", "d", "dec", "groups", "nodes", "open", "at", "cs") and all(x is None or (isinstance(x, str) and re.fullmatch(r"\d+(\.\d+)?", x)) for x in v): yield from (x for x in v if x)
            else: yield from _refs(v)
    elif isinstance(o, list):
        for v in o: yield from _refs(v)
