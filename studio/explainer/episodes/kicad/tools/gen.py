import uuid,math,json,copy,sys; sys.path.insert(0,"/tmp/claude-0/s/895968274179/scratchpad/kc")
from q import load,pins
U=lambda:str(uuid.uuid4()); G=1.27
def dump(x): return x if isinstance(x,str) else "("+" ".join(dump(y) for y in x)+")"
def flat(lib,name):
    s=load(lib,name); ex=[y for y in s if y[0]=="extends"]
    if ex:
        b=copy.deepcopy(load(lib,ex[0][1].strip('"'))); bn=b[1].strip('"'); pr={y[1]:y for y in s if y[0]=="property"}
        b=[pr.pop(y[1],y) if isinstance(y,list) and y[0]=="property" else y for y in b]+[]
        for y in b:
            if isinstance(y,list) and y[0]=="symbol": y[1]=y[1].replace(bn+"_",name+"_",1)
        i=next(k for k,y in enumerate(b) if isinstance(y,list) and y[0]=="symbol"); b[i:i]=list(pr.values()); s=b
    s=copy.deepcopy(s); s[1]=f'"{lib}:{name}"'; return s
class Sch:
    def __init__(o,name,title,paper="A4",rev="1.0"): o.name,o.title,o.paper,o.rev=name,title,paper,rev; o.libs={}; o.it=[]; o.P={}; o.uid=U(); o.npw=0; o.W=[]; o.L=[]
    def sym(o,lid,ref,val,x,y,rot=0,mir="",fp="",rp=None,vp=None,hide=False,extra=None,dnp="no",just=None):
        if lid not in o.libs: o.libs[lid]=flat(*lid.split(":"))
        L=o.libs[lid]; pw=lid.startswith("power:")
        def T(px,py):
            py=-py
            r=math.radians(rot); a,b=px*math.cos(r)+py*math.sin(r),-px*math.sin(r)+py*math.cos(r)
            if mir=="y": a=-a
            if mir=="x": b=-b
            return round(x+a,3),round(y+b,3)
        for n,nm,px,py,an,ty in pins(L): o.P[(ref,n)]=T(px,py)
        rp=rp or (x+2.54,y-1.27); vp=vp or (x+2.54,y+1.27); J="" if just=="c" else "(justify left)"
        pa=(360-rot)%180 if rot%180 else 0
        o.it.append(f'''(symbol (lib_id "{lid}") (at {x} {y} {rot}) {f"(mirror {mir})" if mir else ""} (unit 1) (exclude_from_sim no) (in_bom {"no" if pw else "yes"}) (on_board {"no" if pw else "yes"}) (dnp {dnp}) (uuid "{U()}")
 (property "Reference" "{ref}" (at {rp[0]} {rp[1]} {pa}) {"(hide yes)" if pw else ""} (effects (font (size 1.27 1.27)) {J}))
 (property "Value" "{val}" (at {vp[0]} {vp[1]} {pa}) {"(hide yes)" if hide else ""} (effects (font (size 1.27 1.27)) {J if not pw else ""}))
 (property "Footprint" "{fp}" (at {x} {y} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Datasheet" "~" (at {x} {y} 0) (hide yes) (effects (font (size 1.27 1.27))))
 {"".join(f'(property "{k}" "{v}" (at {x} {y} 0) (hide yes) (effects (font (size 1.27 1.27))))' for k,v in (extra or {}).items())}
 {"".join(f'(pin "{n}" (uuid "{U()}"))' for n in dict.fromkeys(p[0] for p in pins(L)))}
 (instances (project "{o.name}" (path "/{o.uid}" (reference "{ref}") (unit 1)))))''')
    def pw(o,kind,x,y,rot=0):
        o.npw+=1; v=(x,y+4.4) if "GND" in kind else (x,y-3.8)
        if rot==270: v=(x-4.6,y)
        if rot==180: v=(x,2*y-v[1])
        o.sym("power:"+kind,f"#PWR{o.npw:03d}",kind,x,y,rot,vp=v,rp=(x,y),just="c")
    def flag(o,x,y,rot=0): o.npw+=1; o.sym("power:PWR_FLAG",f"#FLG{o.npw:03d}","PWR_FLAG",x,y,rot,vp=(x,y-4 if rot==0 else y+4),rp=(x,y),just="c")
    def w(o,*pts):
        p=[o.P[q] if isinstance(q,tuple) and isinstance(q[0],str) else q for q in pts]; p=[(round(a,3),round(b,3)) for a,b in p]
        for a,b in zip(p,p[1:]):
            o.W.append((a,b)); assert a[0]==b[0] or a[1]==b[1],(a,b)
            o.it.append(f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) (stroke (width 0) (type default)) (uuid "{U()}"))')
    def j(o,x,y): x,y=round(x,3),round(y,3); o.it.append(f'(junction (at {x} {y}) (diameter 0) (color 0 0 0 0) (uuid "{U()}"))')
    def nc(o,p): x,y=o.P[p]; o.it.append(f'(no_connect (at {x} {y}) (uuid "{U()}"))')
    def lab(o,t,x,y,rot=0): o.L.append((t,round(x,3),round(y,3),rot))
    def lab_(o,t,x,y,rot=0): o.it.append(f'(label "{t}" (at {x} {y} {rot}) (effects (font (size 1.27 1.27)) (justify {"right" if rot in(180,270) else "left"} bottom)) (uuid "{U()}"))')
    def txt(o,t,x,y,sz=2): o.it.append(f'(text "{t}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {sz} {sz}) (bold yes)) (justify left bottom)) (uuid "{U()}"))')
    def box(o,a,b,c,d): o.it.append(f'(rectangle (start {a} {b}) (end {c} {d}) (stroke (width 0.2) (type dash)) (fill (type none)) (uuid "{U()}"))')
    def save(o,path):
        E=[q for w in o.W for q in w]+list(o.P.values())
        for t,x,y,rot in o.L:
            if rot==0:
                for a,b in o.W:
                    a,b=sorted((a,b))
                    if a[1]==b[1]==y and a[0]<x<=b[0]:
                        if E.count(b)==1: x,rot=b[0],180
                        elif E.count(a)==1: x=a[0]
                        break
            o.lab_(t,x,y,rot)
        open(path,"w").write(f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "9.0") (uuid "{o.uid}") (paper "{o.paper}") (title_block (title "{o.title}") (rev "{o.rev}"))\n(lib_symbols {" ".join(dump(l) for l in o.libs.values())})\n'+"\n".join(o.it)+'\n(sheet_instances (path "/" (page "1"))) (embedded_fonts no))')
