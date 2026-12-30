"""python3 nested.py : no block may lie one list too deep, in all lessons and Shorts (gq102 stopped with "no block undefined", 30 December 2026)"""
import glob, json, sys
def bad(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "blocks" and isinstance(v, list): yield from (f"{p}.blocks[{i}]" for i, b in enumerate(v) if isinstance(b, list) or isinstance(b, dict) and not b.get("k"))
            yield from bad(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from bad(v, f"{p}[{i}]")
n = 0
for f in sorted(glob.glob("*.json") + glob.glob("shorts/*.json")):
    for b in bad(json.load(open(f))): print(f, b); n += 1
print(n, "problems"); sys.exit(bool(n))
