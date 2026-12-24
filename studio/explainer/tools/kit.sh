# kit.sh NAME file: import a new kit and look for doubled set names
cd $(dirname $0)/..
python3 - "$1" "$2" <<'P'
import sys,re,glob
n,fi=sys.argv[1:3]; p="src/course/kit.tsx"; t=open(p).read()
if f'import {{ {n} }}' not in t:
    m=re.search(r'= \{ \.\.\.(\w+),',t); t=t.replace(m[0],f'= {{ ...{n}, ...{m[1]},',1)
    k=re.search(r'import \{ '+m[1]+r'[^\n]*\n',t); t=t.replace(k[0],k[0]+f'import {{ {n} }} from "./{fi}";\n',1); open(p,"w").write(t)
names={}
for f in glob.glob("src/course/*.tsx"):
    for m in re.finditer(r"(?:^|[{,]\s*)([a-z][A-Za-z0-9]*): \[[A-Z]\w*, (?:cam\(|\[|[A-Z])",open(f).read(),re.M): names.setdefault(m[1],set()).add(f)
print(len(names),"sets, doubled:",{k:v for k,v in names.items() if len(v)>1})
P
npx tsc --noEmit -p . 2>/dev/null | grep "src/course\|Root" | head -8
