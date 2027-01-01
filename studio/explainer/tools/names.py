# names.py <course>: every model name used in the lessons must exist in the kit (else the film shows "?name")
import re, glob, sys
def keys(block):  # the names on the first level of an object
    out, d, i = set(), 0, 0
    while i < len(block):
        c = block[i]
        if d == 0:
            m = re.match(r'(?:(?<=[\s,{])|^)"?([A-Za-z_][\w]*)"?\s*:', block[i:]) if i == 0 or block[i - 1] in " ,{\n" else None
            if m: out.add(m.group(1)); i += m.end(); continue
        if c in "`'\"":
            j = i + 1
            while j < len(block) and block[j] != c: j += 2 if block[j] == "\\" else 1
            i = j + 1; continue
        if c in "({[": d += 1
        elif c in ")}]":
            d -= 1
            if d < 0: break
        i += 1
    return out
T = {f: open(f).read() for f in glob.glob("src/course/*.tsx")}; M, F = set(), set()
t = T["src/course/stm2.tsx"]; i = t.index("const M: Record"); M |= keys(t[t.index("{", i) + 1:])
for f, t in T.items():
    for m in re.finditer(r'(?:Object\.assign\((M|FM|MM|MO),\s*|export const (FM|PARTS|PIM): Record<[^=]*=\s*)\{', t): (M if m.group(1) in ("M", "MM", "MO") else F).update(keys(t[m.end():]))
if "-l" in sys.argv: print("M:", *sorted(M)); print("F:", *sorted(F))
for f in sorted(glob.glob(f"episodes/{sys.argv[1]}/*.py")):
    s = open(f).read()
    for k, K in (("M", M), ("F", F)):
        for n in sorted(set(re.findall(r'\b' + k + r'\("([A-Za-z0-9_]+)"', s)) - K): print(f.split("/")[-1], f"NO {k} MODEL", n)
