import pcbnew as p,subprocess,math
MM=p.FromMM; T=p.ToMM
def route(b,F,N,W,H,skip,width,gndvias=True,default=.2):
    ids={n:i for i,n in enumerate(N)}; P=[];K=[]
    for f in b.GetFootprints():
        for q in f.Pads():
            if q.GetAttribute()==p.PAD_ATTRIB_NPTH: net=-2
            else: net=ids.get(q.GetNetname(),-1)
            s=q.GetSize(p.F_Cu); lay=2 if q.GetAttribute() in(p.PAD_ATTRIB_PTH,p.PAD_ATTRIB_NPTH) else 0; c=q.GetPosition()
            P.append((net,lay,T(c.x),T(c.y),T(s.x)/2,T(s.y)/2,q.GetOrientationDegrees(),int(lay==2))); K.append((f.GetReference(),q.GetNumber()))
    np=len(P)
    for t in b.GetTracks():
        i=ids[t.GetNetname()]; a,c=t.GetStart(),t.GetEnd()
        if t.Type()==p.PCB_VIA_T: P.append((i,2,T(a.x),T(a.y),.27,.27,0,0))
        else: L=math.dist((a.x,a.y),(c.x,c.y)); P.append((i,1 if t.GetLayer()==p.B_Cu else 0,T(a.x+c.x)/2,T(a.y+c.y)/2,T(L)/2,T(t.GetWidth())/2,-math.degrees(math.atan2(c.y-a.y,c.x-a.x)),0))
    C=[]
    for n,i in ids.items():
        if n in skip: continue
        L=[k for k in range(np) if P[k][0]==i]
        if len(L)<2: continue
        A=[L[0]];R=L[1:]
        while R:
            a,c=min(((a,c) for a in A for c in R),key=lambda t:math.dist(P[t[0]][2:4],P[t[1]][2:4])); A.append(c);R.remove(c); C.append((i,a,c,width.get(n,default)))
    # power vias: each skipped-net SMD pad gets a short track to a via
    C.sort(key=lambda c:math.dist(P[c[1]][2:4],P[c[2]][2:4]))
    s=f"{int(W/.05)+1} {int(H/.05)+1} {len(P)}\n"+"\n".join(" ".join(map(str,q)) for q in P)+f"\n{len(C)}\n"+"\n".join(" ".join(map(str,c)) for c in C)
    r=subprocess.run(["/tmp/claude-0/s/895968274179/scratchpad/kc/route"],input=s,capture_output=True,text=True); print(r.stderr[-900:]); names=list(N)
    for l in r.stderr.splitlines():
        if l.startswith("FAIL"): _,n,a,c=l.split(); print("FAIL",names[int(n)],K[int(a)],K[int(c)])
    out=[]
    for l in r.stdout.splitlines():
        q=l.split()
        if q[0]=="S":
            t=p.PCB_TRACK(b); t.SetStart(p.VECTOR2I(MM(float(q[3])),MM(float(q[4])))); t.SetEnd(p.VECTOR2I(MM(float(q[5])),MM(float(q[6])))); t.SetWidth(MM(float(q[7]))); t.SetLayer(p.B_Cu if q[2]=="1" else p.F_Cu); t.SetNet(N[names[int(q[1])]]); b.Add(t); out.append(t)
        else: via(b,N[names[int(q[1])]],float(q[2]),float(q[3]))
def via(b,net,x,y,d=.6,h=.3):
    v=p.PCB_VIA(b); v.SetPosition(p.VECTOR2I(MM(x),MM(y))); v.SetWidth(MM(d)); v.SetDrill(MM(h)); v.SetNet(net); b.Add(v)
def stitch(b,net,W,H,pads=True,fill=True):
    """put GND vias where nothing else is: next to each GND pad, and all over the board"""
    ob=[]; 
    for f in b.GetFootprints():
        for q in f.Pads(): c=q.GetPosition(); s=q.GetBoundingBox(); ob.append((T(s.GetLeft()),T(s.GetTop()),T(s.GetRight()),T(s.GetBottom()),q.GetNetname()==net.GetNetname(),q.GetAttribute()==p.PAD_ATTRIB_NPTH))
    tr=[(T(t.GetStart().x),T(t.GetStart().y),T(t.GetEnd().x),T(t.GetEnd().y),T(t.GetWidth(p.F_Cu) if t.Type()==p.PCB_VIA_T else t.GetWidth())/2,t.GetNetname()==net.GetNetname()) for t in b.GetTracks()]
    def line(x0,y0,x,y,me,w):
        for k in range(21):
            X,Y=x0+(x-x0)*k/20,y0+(y-y0)*k/20
            for i,(a,c,d,e,own,hole) in enumerate(ob):
                if not own and math.hypot(max(a-X,0,X-d),max(c-Y,0,Y-e))<w/2+.16: return False
        return True
    def ok(x,y,m=.52):
        if not(1<x<W-1 and 1<y<H-1): return False
        for a,c,d,e,own,hole in ob:
            if math.hypot(max(a-x,0,x-d),max(c-y,0,y-e))<(.38 if own else m if not hole else .7): return False
        for a,c,d,e,w,own in tr:
            L=(d-a)**2+(e-c)**2;u=0 if L==0 else max(0,min(1,((x-a)*(d-a)+(y-c)*(e-c))/L))
            if math.hypot(x-a-u*(d-a),y-c-u*(e-c))<(.3+.25+w if L==0 else .3+.2+w): return False
        return True
    n=0; miss=[]
    for f in b.GetFootprints():
        for q in f.Pads() if pads else []:
            if q.GetNetname()!=net.GetNetname() or q.GetAttribute()!=p.PAD_ATTRIB_SMD: continue
            c=q.GetPosition(); x0,y0=T(c.x),T(c.y); best=None; bb=q.GetBoundingBox(); wd=min(.4,T(min(bb.GetWidth(),bb.GetHeight()))-.02)
            for i in range(-28,29):
                for j in range(-28,29):
                    x,y=x0+i*.1,y0+j*.1; d=math.hypot(i,j)
                    if (best is None or d<best[0]) and ok(x,y) and line(x0,y0,x,y,None,wd): best=(d,x,y)
            if best:
                via(b,net,best[1],best[2]); t=p.PCB_TRACK(b); t.SetStart(c); t.SetEnd(p.VECTOR2I(MM(best[1]),MM(best[2]))); t.SetWidth(MM(wd)); t.SetLayer(p.F_Cu); t.SetNet(net); b.Add(t)
                tr.append((best[1],best[2],best[1],best[2],.3,True)); n+=1
            else: miss.append((f.GetReference(),q.GetNumber()))
    y=2.
    while fill and y<H-1:
        x=2.
        while x<W-1:
            if ok(x,y,.8) and all(math.hypot(x-t[0],y-t[1])>3 for t in tr if t[0]==t[2] and t[1]==t[3]): via(b,net,x,y); tr.append((x,y,x,y,.3,True)); n+=1
            x+=.5
        y+=.5
    print("gnd vias",n,"no room",miss)
