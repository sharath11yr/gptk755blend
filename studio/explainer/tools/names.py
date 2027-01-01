# names.py <course>: every model name used in the lessons must exist in the kit (else the film shows "?name")
import re, glob, sys
T = "".join(open(f).read() for f in glob.glob("src/course/*.tsx"))
for f in sorted(glob.glob(f"episodes/{sys.argv[1]}/*.py")):
    for n in sorted(set(re.findall(r'\b[MF]\("([a-z0-9_]+)"', open(f).read()))):
        if not re.search(r'[{,\s]' + n + r'(:| *[,}])', T) and f'"{n}"' not in T: print(f.split("/")[-1], "NO MODEL", n)
