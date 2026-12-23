"""Pronunciation check, no audio needed: lists words the voice does not know and a capital A spoken as "uh".
  python check_voice.py de01_number_systems ...   (needs misaki[en] + en_core_web_sm)"""
import json, re, sys, warnings; warnings.filterwarnings("ignore")
from misaki import en
g = en.G2P(trf=False, british=False, fallback=None); D = __file__.rsplit("/", 1)[0] + "/" if "/" in __file__ else ""
WATCH = {"read","live","lead","minute","close","use","record","object","present","wind","tear","bow","row","content","produce","project","separate","does","number","console","upload","Linux","Arduino","Python","I","v","V","ADC","LED","LEDs","WiFi","USB","byte","bits"}
seen = {}
for n in sys.argv[1:]:
    for i, b in enumerate(json.load(open(D + n + ".json"))["beats"]):
        _, tk = g(b["say"].replace("|", "")); T = [t for t in tk]
        for k, t in enumerate(T):
            w, ph = t.text, t.phonemes or ""
            bad = "❓" in ph or not ph and re.search(r"\w", w); art = w == "A" and ph == "ɐ"
            if bad or art or w in WATCH:
                key = (w, ph) if not art else (w, ph, i, n)
                if key not in seen: seen[key] = 1; print(n[:4], i, "UNKNOWN" if bad else "a?" if art else "ok ", w, ph, "|", " ".join(x.text for x in T[max(0, k-3):k+4]))
