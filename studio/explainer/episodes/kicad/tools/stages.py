import os
L=open("lamp.py").read().splitlines()
def mk(n,w,p):
    os.makedirs(f"work/st/{n}",exist_ok=True); o=[]
    for l in L:
        if l.startswith("s.w(") and not w or l.startswith("s.pw(") and not p or l.startswith("s.flag(") or l.startswith("s.txt("): continue
        o.append(l.replace("work/lamp/",f"work/st/{n}/").replace("print(s.P); ",""))
    exec(compile("\n".join(o),n,"exec"),{})
mk("parts",0,0); mk("power",0,1); mk("wires",1,1)
