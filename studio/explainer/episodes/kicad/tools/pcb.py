import pcbnew as p,subprocess,re,sys,json; from q import parse
MM=p.FromMM
def build(d,name,size,place,rules):
    f=f"{d}/{name}"; subprocess.run(["kicad-cli","sch","export","netlist",f+".kicad_sch","-o",f+".net"],check=True,capture_output=True)
    n=parse(open(f+".net").read()); S=lambda x:x.strip('"'); get=lambda x,k:next(y for y in x if isinstance(y,list) and y[0]==k)
    b=p.BOARD(); W,H=size
    comps={S(get(c,"ref")[1]):(S(get(c,"footprint")[1]),S(get(c,"value")[1]),S(get(c,"tstamps")[1]) if any(y[0]=="tstamps" for y in c if isinstance(y,list)) else "") for c in get(n,"components")[1:]}
    F={}
    for r,(fp,v,ts) in comps.items():
        l,m=fp.split(":"); q=p.FootprintLoad(f"/usr/share/kicad/footprints/{l}.pretty",m); q.SetFPIDAsString(fp); q.SetReference(r); q.SetValue(v)
        if ts: q.SetPath(p.KIID_PATH("/"+ts))
        b.Add(q); x,y,a=place[r]; q.SetPosition(p.VECTOR2I(MM(x),MM(y))); q.SetOrientationDegrees(a); F[r]=q
        q.Reference().SetTextSize(p.VECTOR2I(MM(.8),MM(.8))); q.Reference().SetTextThickness(MM(.12)); q.Value().SetVisible(False)
    for i,(x,y) in enumerate(place.get("holes",[])):
        q=p.FootprintLoad("/usr/share/kicad/footprints/MountingHole.pretty","MountingHole_3.2mm_M3"); q.SetFPIDAsString("MountingHole:MountingHole_3.2mm_M3"); q.SetReference(f"H{i+1}"); q.Reference().SetVisible(False); q.Value().SetVisible(False); q.SetPosition(p.VECTOR2I(MM(x),MM(y))); q.SetAttributes(p.FP_BOARD_ONLY|p.FP_EXCLUDE_FROM_BOM|p.FP_EXCLUDE_FROM_POS_FILES); b.Add(q)
    N={}
    for t in get(n,"nets")[1:]:
        nm=S(get(t,"name")[1]); ni=p.NETINFO_ITEM(b,nm); b.Add(ni); N[nm]=ni
        for nd in t:
            if isinstance(nd,list) and nd[0]=="node":
                for pad in F[S(get(nd,"ref")[1])].Pads():
                    if pad.GetNumber()==S(get(nd,"pin")[1]): pad.SetNet(ni)
    R=2
    def seg(kind,*a):
        s=p.PCB_SHAPE(b,kind); s.SetLayer(p.Edge_Cuts); s.SetWidth(MM(.1)); b.Add(s); return s
    V=lambda x,y:p.VECTOR2I(MM(x),MM(y))
    for x1,y1,x2,y2 in ((R,0,W-R,0),(W,R,W,H-R),(W-R,H,R,H),(0,H-R,0,R)): s=seg(p.SHAPE_T_SEGMENT); s.SetStart(V(x1,y1)); s.SetEnd(V(x2,y2))
    k=R*(1-2**-.5)
    for a,m,c in (((0,R),(k,k),(R,0)),((W-R,0),(W-k,k),(W,R)),((W,H-R),(W-k,H-k),(W-R,H)),((R,H),(k,H-k),(0,H-R))): s=seg(p.SHAPE_T_ARC); s.SetArcGeometry(V(*a),V(*m),V(*c))
    return b,F,N
def zone(b,net,layer,W,H,prio=0,m=.4,poly=None):
    z=p.ZONE(b); z.SetLayer(layer); z.SetNet(net); o=z.Outline(); o.NewOutline()
    for x,y in poly or ((m,m),(W-m,m),(W-m,H-m),(m,H-m)): o.Append(MM(x),MM(y))
    z.SetLocalClearance(MM(.25)); z.SetMinThickness(MM(.2)); z.SetThermalReliefGap(MM(.25)); z.SetThermalReliefSpokeWidth(MM(.3)); z.SetPadConnection(p.ZONE_CONNECTION_THERMAL); z.SetAssignedPriority(prio); z.SetIslandRemovalMode(p.ISLAND_REMOVAL_MODE_ALWAYS); b.Add(z); return z
def text(b,t,x,y,sz=1.2,layer=p.F_SilkS,a=0,mir=False):
    q=p.PCB_TEXT(b); q.SetText(t); q.SetPosition(p.VECTOR2I(MM(x),MM(y))); q.SetTextSize(p.VECTOR2I(MM(sz),MM(sz))); q.SetTextThickness(MM(sz*.15)); q.SetLayer(layer); q.SetTextAngleDegrees(a); q.SetMirrored(mir); b.Add(q)
