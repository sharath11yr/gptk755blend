import re,glob,sys,os
def tok(s):
    for m in re.finditer(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+',s): yield m.group()
def parse(s):
    st=[[]]
    for t in tok(s):
        if t=="(": st.append([])
        elif t==")": x=st.pop(); st[-1].append(x)
        else: st[-1].append(t)
    return st[0][0]
def load(lib,name):
    fs=glob.glob(f"/usr/share/kicad/symbols/{lib}.kicad_sym"); fs=[f"{fs[0]}/{name}.kicad_sym"] if fs and os.path.isdir(fs[0]) else fs
    for f in fs:
        for s in parse(open(f).read())[1:]:
            if isinstance(s,list) and s[0]=="symbol" and s[1]==f'"{name}"': return s
def pins(s,out=None):
    out=[] if out is None else out
    for x in s:
        if isinstance(x,list):
            if x and x[0]=="pin":
                d={y[0]:y for y in x if isinstance(y,list)}; out.append((d["number"][1].strip('"'),d["name"][1].strip('"'),float(d["at"][1]),float(d["at"][2]),float(d["at"][3]),x[1]))
            elif x and x[0]=="symbol": pins(x,out)
    return out
if __name__=="__main__":
    for a in sys.argv[1:]:
        s=load(*a.split(":")); print(a,"MISSING" if s is None else ([y for y in s if y[0]=="extends"], len(pins(s)), [p[:5] for p in pins(s)][:60]))
