"""the amplifier stage of the chapter on BJT amplifiers, drawn and calculated: source, C1, divider, transistor, RC, RE, CE, C2, load"""
from biaslib import *
def AMP(peak=.005, fr=1000, r1=47e3, r2=1e4, rc=2200, re=680, b=100, v=12, c1=1e-5, c2=1e-5, ce=1e-4, rl=None, rs=0, lab=True, kind="CE", cbc=None, cbe=None):
    """parts S, C1, R1, R2, Q1, RC, RE, CE, C2, RL, V.  None = this part is not there"""
    t = lambda q: q if lab else ""; cu = lambda q: (f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF")
    c = Ckt().BAT((.9, 4.4), (.9, -.8), "V", v, nm="", vt=f"{v:g} V").wire((.9, 4.4), (-3.25, 4.4)).wire((-3.25, 4.4), (-5.4, 4.4)).R((-3.25, 4.4), (-3.25, 2.8), "RC", rc, nm="", vt=t(R_(rc)), side=-1 if rl else 1).wire((-3.25, 2.8), (-3.25, 2.5)).NPN((-3.6, 1.6), "Q1", nm="", b=b).wire((-5.4, 1.6), (-4.5, 1.6))
    c.R((-5.4, 4.4), (-5.4, 1.6), "R1", r1, nm="", vt=t(R_(r1)), side=-1).R((-5.4, 1.6), (-5.4, -.8), "R2", r2, nm="", vt=t(R_(r2)))
    c.R((-3.25, .7), (-3.25, -.8), "RE", re, nm="", vt=t(R_(re))).wire((-5.4, -.8), (-3.25, -.8)).wire((-3.25, -.8), (.9, -.8))
    if peak is not None:
        if rs: c.AC((-7.2, 1.6), (-7.2, .5), "S", sine(peak, fr), nm="", vt="").R((-7.2, .5), (-7.2, -.8), "RS", rs, nm="", vt="", side=-1).wire((-7.2, -.8), (-5.4, -.8))
        else: c.AC((-7.2, 1.6), (-7.2, -.8), "S", sine(peak, fr), nm="", vt="").wire((-7.2, -.8), (-5.4, -.8))
        if c1: c.C((-7.2, 1.6), (-5.4, 1.6), "C1", c1, nm="", vt=t(cu(c1)))
        else: c.wire((-7.2, 1.6), (-5.4, 1.6))
    if ce: q = -1.0; c.wire((-3.25, .7), (q, .7)).C((q, .7), (q, -.8), "CE", ce, nm="", vt="" if rl else t(cu(ce)))
    if cbc: c.wire((-4.5, 1.6), (-4.5, 2.8)).C((-4.5, 2.8), (-3.25, 2.8), "CBC", cbc, nm="", vt="")
    if cbe: c.C((-4.5, 1.6), (-4.5, .7), "CBE", cbe, nm="", vt="").wire((-4.5, .7), (-3.25, .7))
    if rl: c.C((-3.25, 2.8), (-.1, 2.8), "C2", c2, nm="", vt=t(cu(c2))).R((-.1, 2.8), (-.1, -.8), "RL", rl, nm="", vt=t(R_(rl)), side=-1)
    return c
SCO = dict(x=3.1, w=4.6, y=4.3, h=5.0)
def WAV(st, rows, cyc=2, at="0", ir=2e-3, sc=None, warm=20, pts=60, **k):
    """the stage with a running signal: rows = [(quantity, name, colour, lo, hi)], st = phases in cycles"""
    fr = k.get("fr", 1000); c = AMP(**k); d = c.tr(cyc / fr, st, per=1 / fr, warm=warm / fr, n=60 * cyc, dt=1 / fr / pts, rows=[dict(q=q, k=1e3 if q[0] == "I" or q == "V(S)" else 1, n=n, c=c_, lo=lo, hi=hi) for q, n, c_, lo, hi in rows], sc=sc or SCO, at=at, ir=ir); WAV.c = c; return d
def pp(q, **k):
    """smallest and biggest value of a quantity with the signal running"""
    fr = k.get("fr", 1000); c = AMP(**k); c.tr(2 / fr, per=1 / fr, warm=k.pop("warm", 20) / fr if 0 else 20 / fr, n=120, dt=1 / fr / 60); w = c.wave(q); return float(min(w)), float(max(w))
def gain(**k): a, b = pp("V(RL)" if k.get("rl") else "V(Q1.C)", **k); return (b - a) / 2 / k.get("peak", .005)
def TM(re=13.7, rb=8250, rc=2200, b=100, peak=.005, fr=1000, tq=("re", "α · ie")):
    """T-model: re from base to emitter, current source from collector to base"""
    s = sine(peak, fr); c = Ckt().AC((-7.0, 1.6), (-7.0, -.8), "S", s, nm="", vt="").wire((-7.0, 1.6), (-5.2, 1.6)).R((-5.2, 1.6), (-5.2, -.8), "RB", rb, nm="", vt="R1 ∥ R2").wire((-5.2, 1.6), (-2.9, 1.6))
    c.I((-2.9, 4.2), (-2.9, 1.6), "IC", lambda t: s(t) / re * b / (b + 1), nm="", vt=tq[1]).R((-2.9, 1.6), (-2.9, -.8), "re", re, nm="", vt=tq[0]).wire((-2.9, 4.2), (.2, 4.2)).R((.2, 4.2), (.2, -.8), "RC", rc, nm="", vt="RC")
    return c.wire((-7.0, -.8), (-5.2, -.8)).wire((-5.2, -.8), (-2.9, -.8)).wire((-2.9, -.8), (.2, -.8)).gnd((-5.2, -.8)).text("B", -3.3, 2.0, .46, "hex").text("C", -2.9, 4.7, .46, "bin").text("E", -2.4, -1.25, .46, "oct")
def PIM(rpi=1380, gm=.0727, rb=8250, rc=2200, ro=None, peak=.005, fr=1000, tq=("rπ", "gm · v"), rh=None):
    """hybrid-pi model: rpi from base to emitter, current source from collector to emitter"""
    s = sine(peak, fr); c = Ckt().AC((-7.2, 3.4), (-7.2, -.8), "S", s, nm="", vt="").wire((-7.2, 3.4), (-6.0, 3.4)).R((-6.0, 3.4), (-6.0, -.8), "RB", rb, nm="", vt="RB").wire((-6.0, 3.4), (-4.3, 3.4)).R((-4.3, 3.4), (-4.3, -.8), "rp", rpi, nm="", vt=tq[0])
    c.I((-2.7, 3.4), (-2.7, -.8), "IC", lambda t: s(t) * gm, nm="", vt=tq[1])
    if ro: c.R((-.3, 3.4), (-.3, -.8), "ro", ro, nm="", vt="").text(tq[2], -.3, 3.9, .46, "dec").text("RC", 1.5, 3.9, .46, "dec").wire((-2.7, 3.4), (-.3, 3.4)).wire((-.3, 3.4), (1.5, 3.4)); x = 1.5
    else: c.wire((-2.7, 3.4), (.2, 3.4)); x = .2
    c.R((x, 3.4), (x, -.8), "RC", rc, nm="", vt="" if ro else "RC").wire((-7.2, -.8), (-6.0, -.8)).wire((-6.0, -.8), (-4.3, -.8)).wire((-4.3, -.8), (-2.7, -.8)).wire((-2.7, -.8), (x, -.8)).gnd((-6.0, -.8))
    return c.text("B", -4.3, 3.9, .46, "hex").text("C", -2.7, 3.9, .46, "bin").text("E", -3.5, -1.25, .46, "oct")
def MW(c, st, rows, cyc=2, fr=1000, at="0", sc=None, ir=4e-4): return c.tr(cyc / fr, st, per=1 / fr, n=60 * cyc, dt=1 / fr / 60, rows=[dict(q=q, k=1e3 if q == "V(S)" else 1, n=n, c=c_, lo=lo, hi=hi) for q, n, c_, lo, hi in rows], sc=sc or SCO, at=at, ir=ir)
def CBA(peak=.005, fr=1000, r1=47e3, r2=1e4, rc=2200, re=680, b=100, v=12, ci=1e-4, cb=1e-5, lab=True, src=0):
    """common base: the signal comes to the emitter, CB holds the base still"""
    t = lambda q: q if lab else ""
    c = Ckt().BAT((.9, 4.4), (.9, -.8), "V", v, nm="", vt=f"{v:g} V").wire((.9, 4.4), (-3.25, 4.4)).wire((-3.25, 4.4), (-5.6, 4.4)).R((-3.25, 4.4), (-3.25, 2.8), "RC", rc, nm="", vt=t(R_(rc))).wire((-3.25, 2.8), (-3.25, 2.5)).NPN((-3.6, 1.6), "Q1", nm="", b=b).wire((-5.6, 1.6), (-4.5, 1.6))
    c.R((-5.6, 4.4), (-5.6, 1.6), "R1", r1, nm="", vt=t(R_(r1))).R((-5.6, 1.6), (-5.6, -.8), "R2", r2, nm="", vt=t(R_(r2))).wire((-7.0, 1.6), (-5.6, 1.6)).C((-7.0, 1.6), (-7.0, -.8), "CB", cb, nm="", vt="").wire((-7.0, -.8), (-5.6, -.8))
    c.R((-3.25, .7), (-3.25, -.8), "RE", re, nm="", vt=t(R_(re))).wire((-5.6, -.8), (-3.25, -.8)).wire((-3.25, -.8), (-.6, -.8)).wire((-.6, -.8), (.9, -.8)).C((-3.25, .7), (-.6, .7), "C1", ci, nm="", vt="").AC((-.6, .7), (-.6, -.8), "S", sine(peak, fr), nm="", vt="")
    return c
def CCA(peak=2, fr=1000, r1=1e5, r2=15e4, re=2200, b=100, v=12, c1=1e-5, c2=1e-3, rl=None, lab=True):
    """common collector (emitter follower): collector at plus, output at the emitter"""
    t = lambda q: q if lab else ""
    c = Ckt().BAT((.9, 4.4), (.9, -.8), "V", v, nm="", vt=f"{v:g} V").wire((.9, 4.4), (-3.25, 4.4)).wire((-3.25, 4.4), (-5.4, 4.4)).wire((-3.25, 4.4), (-3.25, 3.3)).NPN((-3.6, 2.4), "Q1", nm="", b=b).wire((-5.4, 2.4), (-4.5, 2.4))
    c.R((-5.4, 4.4), (-5.4, 2.4), "R1", r1, nm="", vt=t(R_(r1)), side=-1).R((-5.4, 2.4), (-5.4, -.8), "R2", r2, nm="", vt=t(R_(r2))).AC((-7.2, 2.4), (-7.2, -.8), "S", sine(peak, fr), nm="", vt="").wire((-7.2, -.8), (-5.4, -.8)).C((-7.2, 2.4), (-5.4, 2.4), "C1", c1, nm="", vt="")
    c.R((-3.25, 1.5), (-3.25, -.8), "RE", re, nm="", vt=t(R_(re))).wire((-5.4, -.8), (-3.25, -.8)).wire((-3.25, -.8), (.9, -.8))
    if rl: c.C((-3.25, 1.5), (-1.0, 1.5), "C2", c2, nm="", vt="").R((-1.0, 1.5), (-1.0, -.8), "RL", rl, nm="", vt=t(R_(rl)))
    return c
def RUN(c, st, rows, fr=1000, cyc=2, at="0", ir=2e-3, warm=20, sc=None): return c.tr(cyc / fr, st, per=1 / fr, warm=warm / fr, n=60 * cyc, dt=1 / fr / 60, rows=[dict(q=q, k=1e3 if q[0] == "I" or n.endswith("mV") else 1, n=n, c=c_, lo=lo, hi=hi) for q, n, c_, lo, hi in rows], sc=sc or SCO, at=at, ir=ir)
def CAS(peak=.005, fr=1000, rs=1000, cbc=None, cbe=None, rl=1e4, bias=True):
    """cascode: Q1 (common emitter) below, Q2 (common base) on top of it"""
    c = Ckt().BAT((1.0, 4.8), (1.0, -1.4), "V", 15, nm="", vt="15 V").wire((1.0, 4.8), (-2.65, 4.8)).R((-2.65, 4.8), (-2.65, 3.4), "RC", 4700, nm="", vt="")
    c.NPN((-3.0, 2.5), "Q2", nm="Q2", b=150).NPN((-3.0, .7), "Q1", nm="Q1", b=150).R((-2.65, -.2), (-2.65, -1.4), "RE", 1200, nm="", vt="").wire((-2.65, -.2), (-1.2, -.2)).C((-1.2, -.2), (-1.2, -1.4), "CE", 1e-4, nm="", vt="")
    c.wire((-2.65, 4.8), (-4.6, 4.8)).wire((-4.6, 4.8), (-5.7, 4.8)).R((-5.7, 4.8), (-5.7, 2.5), "R1", 24e3, nm="", vt="", side=-1).R((-5.7, 2.5), (-5.7, .7), "R2", 8200, nm="", vt="", side=-1).R((-5.7, .7), (-5.7, -1.4), "R3", 6800, nm="", vt="")
    c.wire((-5.7, 2.5), (-4.6, 2.5)).wire((-4.6, 2.5), (-3.9, 2.5)).C((-4.6, 4.8), (-4.6, 2.5), "CB", 1e-5, nm="", vt="").wire((-5.7, .7), (-3.9, .7))
    c.AC((-7.3, .7), (-7.3, -.4), "S", sine(peak, fr), nm="", vt="").R((-7.3, -.4), (-7.3, -1.4), "RS", rs, nm="", vt="").C((-7.3, .7), (-5.7, .7), "C1", 1e-5, nm="", vt="").wire((-7.3, -1.4), (-5.7, -1.4)).wire((-5.7, -1.4), (-2.65, -1.4)).wire((-2.65, -1.4), (-1.2, -1.4))
    if rl: c.C((-2.65, 3.4), (-.2, 3.4), "C2", 1e-5, nm="", vt="").R((-.2, 3.4), (-.2, -1.4), "RL", rl, nm="", vt="").wire((-1.2, -1.4), (-.2, -1.4)).wire((-.2, -1.4), (1.0, -1.4))
    else: c.wire((-1.2, -1.4), (1.0, -1.4))
    P = {"B1": (-3.9, .7), "X": (-2.65, 1.6), "E1": (-2.65, -.2), "B2": (-3.9, 2.5), "C2": (-2.65, 3.4)}
    for n, a, b, v in (("K1", "B1", "X", cbc), ("K2", "B2", "C2", cbc), ("K3", "B1", "E1", cbe), ("K4", "B2", "X", cbe)):
        if v: c.C(P[a], P[b], n, v, nm="", vt="")   # inside the transistors: calculated, not drawn
    return c
def hid(d): d["parts"] = [q for q in d["parts"] if q["n"] not in ("K1", "K2", "K3", "K4")]; return d
def MIR(v=12, rr=11300, rl=2000, b=100, area=1, va=None, link=True, lr=None, lo=None, re2=None, b2=None):
    """current mirror: Q1 as a diode at the left, Q2 copies its current through the load"""
    c = Ckt().BAT((1.0, 4.6), (1.0, -.8), "V", v, nm="", vt=f"{v:g} V").wire((1.0, 4.6), (-1.6, 4.6)).wire((-1.6, 4.6), (-5.6, 4.6)).R((-5.6, 4.6), (-5.6, 2.7), "RR", rr, nm="", vt=R_(rr) if lr is None else lr)
    c.NPN((-5.25, 1.0), "Q1", nm="Q1", b=b, fl=-1, va=va, lx=-6.55).NPN((-1.95, 1.0), "Q2", nm="Q2", b=b2 or b, va=va, **{"is": 1.5e-14 * area}).wire((-5.6, 2.7), (-5.6, 1.9)).wire((-5.6, .1), (-5.6, -.8)).wire((-3.6, 1.0), (-4.35, 1.0)).wire((-3.6, 1.0), (-2.85, 1.0))
    c.wire((-5.6, 2.7), (-3.6, 2.7)).wire((-3.6, 2.7), (-3.6, 1.0)) if link else None
    c.R((-1.6, 4.6), (-1.6, 1.9), "RL", rl, nm="", vt=R_(rl) if lo is None else lo)
    c.R((-1.6, .1), (-1.6, -.8), "RE", re2, nm="", vt=R_(re2)) if re2 else c.wire((-1.6, .1), (-1.6, -.8))
    return c.wire((-5.6, -.8), (-1.6, -.8)).wire((-1.6, -.8), (1.0, -.8))
def HLP(v=12, rr=10700, rl=2000, b=100, va=None, lab3="Q3"):
    """mirror with a helper: Q3 gives the base currents, taken from plus"""
    c = MIR(v, rr, rl, b, va=va, link=False)
    return c.NPN((-3.95, 2.7), lab3, nm=lab3, b=b, lx=-2.85).wire((-5.6, 2.7), (-4.85, 2.7)).wire((-3.6, 3.6), (-3.6, 4.6)).wire((-3.6, 1.8), (-3.6, 1.0))
def WIL(v=12, rr=10700, rl=2000, b=100, va=None):
    """Wilson mirror: Q3 stands on Q2 and carries the load"""
    c = Ckt().BAT((1.0, 4.7), (1.0, -.8), "V", v, nm="", vt=f"{v:g} V").wire((1.0, 4.7), (-1.6, 4.7)).wire((-1.6, 4.7), (-5.6, 4.7)).R((-5.6, 4.7), (-5.6, 2.5), "RR", rr, nm="", vt=R_(rr)).R((-1.6, 4.7), (-1.6, 3.4), "RL", rl, nm="", vt=R_(rl))
    c.NPN((-5.25, .7), "Q1", nm="Q1", b=b, fl=-1, va=va, lx=-6.55).NPN((-1.95, .7), "Q2", nm="Q2", b=b, va=va).NPN((-1.95, 2.5), "Q3", nm="Q3", b=b, va=va).wire((-5.6, 2.5), (-5.6, 1.6)).wire((-5.6, 2.5), (-2.85, 2.5))
    return c.wire((-5.6, -.2), (-5.6, -.8)).wire((-1.6, -.2), (-1.6, -.8)).wire((-3.6, .7), (-4.35, .7)).wire((-3.6, .7), (-2.85, .7)).wire((-1.6, 1.6), (-3.6, 1.6)).wire((-3.6, 1.6), (-3.6, .7)).wire((-5.6, -.8), (-1.6, -.8)).wire((-1.6, -.8), (1.0, -.8))
def DIF(a1=.005, a2=-.005, dc1=0, dc2=0, fr=1000, rc=5600, re=5650, i=None, b=100, src="AC", com=0, cf=1000, lab=True, va=None):
    """differential amplifier between +12 V and -12 V: S1 at the base of Q1, S2 at the base of Q2; com = hum on both; i = current source instead of RE"""
    t = lambda q: q if lab else ""
    s = lambda a, d: (d if src == "DC" else (lambda x: a * math.sin(2 * math.pi * fr * x) + com * math.sin(2 * math.pi * cf * x) + d))
    c = Ckt().BAT((1.5, 4.5), (1.5, 1.8), "V", 12, nm="", vt="").BAT((1.5, 1.8), (1.5, -.9), "VN", 12, nm="", vt="").text("+12 V", .2, 4.82, .4, "dec").text("−12 V", -.6, -1.22, .4, "hex").gnd((1.5, 1.8)).wire((1.5, 4.5), (-1.55, 4.5)).wire((-1.55, 4.5), (-4.25, 4.5))
    c.R((-4.25, 4.5), (-4.25, 2.8), "RC1", rc, nm="", vt=t(R_(rc)), side=-1).R((-1.55, 4.5), (-1.55, 2.8), "RC2", rc, nm="", vt=t(R_(rc)))
    c.NPN((-4.6, 1.9), "Q1", nm="Q1", b=b, va=va, lx=-3.4).NPN((-1.2, 1.9), "Q2", nm="Q2", b=b, fl=-1, va=va, lx=-2.4).wire((-4.25, 1.0), (-2.9, 1.0)).wire((-2.9, 1.0), (-1.55, 1.0))
    if i: c.I((-2.9, 1.0), (-2.9, -.9), "IE", i, nm="", vt="")
    else: c.R((-2.9, 1.0), (-2.9, -.9), "RE", re, nm="", vt=t(R_(re)))
    for x, n, q, d in ((-6.6, "S1", a1, dc1), (.3, "S2", a2, dc2)): (c.BAT if src == "DC" else c.AC)((x, 1.9), (x, .2), n, s(q, d), nm="", vt=""); c.gnd((x, .2))
    return c.wire((-6.6, 1.9), (-5.5, 1.9)).wire((-.3, 1.9), (.3, 1.9)).wire((1.5, -.9), (-2.9, -.9))
def FSA(kind="J", peak=.1, fr=1000, rd=2200, rs=1000, rg=1e6, r1=None, cs=1e-4, c1=1e-7, c2=1e-5, rl=None, src=0, v=12, i0=8e-3, vp=-4.0, vt=2.0, kn=2e-3, la=0, lab=True, cgd=None, cgs=None, cap=True):
    """FET stage, common source: JFET (kind J, gate leak RG) or MOSFET (kind M, divider R1 / RG); rd=0: source follower with the load at the source"""
    t = lambda q: q if lab else ""; cu = lambda q: (f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF")
    c = Ckt().BAT((.9, 4.4), (.9, -.8), "V", v, nm="", vt=f"{v:g} V").wire((.9, 4.4), (-3.25, 4.4))
    if rd: c.R((-3.25, 4.4), (-3.25, 2.8), "RD", rd, nm="", vt=t(R_(rd)), side=-1 if rl else 1).wire((-3.25, 2.8), (-3.25, 2.5))
    else: c.wire((-3.25, 4.4), (-3.25, 2.5))
    if cgd: c.wire((-4.5, 1.6), (-4.5, 2.8)).C((-4.5, 2.8), (-3.25, 2.8), "CGD", cgd, nm="", vt="")
    if cgs: c.C((-4.5, 1.6), (-4.5, .7), "CGS", cgs, nm="", vt="").wire((-4.5, .7), (-3.25, .7))
    c.NJF((-3.6, 1.6), "Q1", nm="", idss=i0, vp=vp, la=la) if kind == "J" else c.NMOS((-3.6, 1.6), "Q1", nm="", vt=vt, kn=kn, la=la)
    c.wire((-5.4, 1.6), (-4.5, 1.6)).R((-5.4, 1.6), (-5.4, -.8), "RG", rg, nm="", vt=t(R_(rg)))
    if r1: c.R((-5.4, 4.4), (-5.4, 1.6), "R1", r1, nm="", vt=t(R_(r1)), side=-1).wire((-5.4, 4.4), (-3.25, 4.4))
    if rs: c.R((-3.25, .7), (-3.25, -.8), "RS", rs, nm="", vt=t(R_(rs)))
    else: c.wire((-3.25, .7), (-3.25, -.8))
    c.wire((-5.4, -.8), (-3.25, -.8)).wire((-3.25, -.8), (.9, -.8))
    if peak is not None:
        if src: c.AC((-7.2, 1.6), (-7.2, .5), "S", sine(peak, fr), nm="", vt="").R((-7.2, .5), (-7.2, -.8), "RI", src, nm="", vt="", side=-1).wire((-7.2, -.8), (-5.4, -.8))
        else: c.AC((-7.2, 1.6), (-7.2, -.8), "S", sine(peak, fr), nm="", vt="").wire((-7.2, -.8), (-5.4, -.8))
        c.C((-7.2, 1.6), (-5.4, 1.6), "C1", c1, nm="", vt=t(cu(c1)) if cap else "")
    if cs and rd: q = -1.0; c.wire((-3.25, .7), (q, .7)).C((q, .7), (q, -.8), "CS", cs, nm="", vt="" if rl else t(cu(cs)))
    if rl and rd: c.C((-3.25, 2.8), (-.1, 2.8), "C2", c2, nm="", vt=t(cu(c2))).R((-.1, 2.8), (-.1, -.8), "RL", rl, nm="", vt=t(R_(rl)), side=-1)
    if rl and not rd: c.C((-3.25, .7), (-1.0, .7), "C2", c2, nm="", vt="").R((-1.0, .7), (-1.0, -.8), "RL", rl, nm="", vt=t(R_(rl)))
    return c
def fpp(q, warm=20, **k):
    fr = k.get("fr", 1000); c = FSA(**k); c.tr(2 / fr, per=1 / fr, warm=warm / fr, n=120, dt=1 / fr / 60); w = c.wave(q); return float(min(w)), float(max(w))
def fgain(q="V(Q1.D)", **k): a, b = fpp(q, **k); return (b - a) / 2 / k.get("peak", .1)
def SWC(rg=250, f=2e4, cgs=2e-9, cgd=5e-10, rl=6, v=12, vg=10):
    """MOSFET switch with its real gate capacitances, driven by a square wave through RG"""
    c = Ckt().BAT((.6, 4.4), (.6, -.8), "V", v, nm="", vt=f"{v:g} V").R((-2.6, 4.4), (-2.6, 2.8), "RL", rl, nm="", vt=R_(rl)).wire((-2.6, 2.8), (-2.6, 2.5)).wire((-2.6, 4.4), (.6, 4.4)).NMOS((-2.95, 1.6), "Q1", nm="", vt=2.0, kn=.5).wire((-2.6, .7), (-2.6, -.8)).wire((-2.6, -.8), (.6, -.8))
    c.AC((-7.0, 1.6), (-7.0, -.8), "S", square(vg, 0, f), nm="", vt="").R((-7.0, 1.6), (-4.8, 1.6), "RG", rg, nm="", vt=R_(rg)).wire((-4.8, 1.6), (-3.85, 1.6)).wire((-7.0, -.8), (-4.8, -.8)).wire((-4.8, -.8), (-2.6, -.8))
    return c.C((-4.8, 1.6), (-4.8, -.8), "CG", cgs, nm="", vt="").wire((-4.8, 1.6), (-4.8, 2.8)).C((-4.8, 2.8), (-2.6, 2.8), "CGD", cgd, nm="", vt="")
def MIRM(v=12, rr=4500, rl=2000, k1=2e-3, k2=2e-3, la=0, vt=2.0):
    """current mirror of two MOSFETs: Q1 as a diode at the left, Q2 copies"""
    c = Ckt().BAT((1.0, 4.6), (1.0, -.8), "V", v, nm="", vt=f"{v:g} V").wire((1.0, 4.6), (-1.6, 4.6)).wire((-1.6, 4.6), (-5.6, 4.6)).R((-5.6, 4.6), (-5.6, 2.7), "RR", rr, nm="", vt=R_(rr))
    c.NMOS((-5.25, 1.0), "Q1", nm="Q1", vt=vt, kn=k1, la=la, fl=-1, lx=-6.55).NMOS((-1.95, 1.0), "Q2", nm="Q2", vt=vt, kn=k2, la=la).wire((-5.6, 2.7), (-5.6, 1.9)).wire((-5.6, .1), (-5.6, -.8)).wire((-3.6, 1.0), (-4.35, 1.0)).wire((-3.6, 1.0), (-2.85, 1.0))
    c.wire((-5.6, 2.7), (-3.6, 2.7)).wire((-3.6, 2.7), (-3.6, 1.0)).R((-1.6, 4.6), (-1.6, 1.9), "RL", rl, nm="", vt=R_(rl)).wire((-1.6, .1), (-1.6, -.8))
    return c.wire((-5.6, -.8), (-1.6, -.8)).wire((-1.6, -.8), (1.0, -.8))
def CGM(peak=.1, fr=1000, rd=2200, rs=1000, r1=1.4e6, rg=1e6, c1=1e-4, src=0, vt=2.0, kn=2e-3, la=0):
    """MOSFET common gate stage: the signal goes into the source, the gate is held still by a capacitor"""
    c = Ckt().BAT((.9, 4.4), (.9, -.8), "V", 12, nm="", vt="12 V").wire((.9, 4.4), (-3.25, 4.4)).R((-3.25, 4.4), (-3.25, 2.8), "RD", rd, nm="", vt=R_(rd)).wire((-3.25, 2.8), (-3.25, 2.5)).NMOS((-3.6, 1.6), "Q1", nm="", vt=vt, kn=kn, la=la)
    c.R((-5.4, 4.4), (-5.4, 1.6), "R1", r1, nm="", vt=R_(r1), side=-1).wire((-5.4, 4.4), (-3.25, 4.4)).wire((-5.4, 1.6), (-4.5, 1.6)).R((-5.4, 1.6), (-5.4, -.8), "RG", rg, nm="", vt=R_(rg)).wire((-5.4, 1.6), (-7.0, 1.6)).C((-7.0, 1.6), (-7.0, -.8), "CG", 1e-6, nm="", vt="").wire((-7.0, -.8), (-5.4, -.8))
    c.R((-3.25, .7), (-3.25, -.8), "RS", rs, nm="", vt=R_(rs), side=-1).wire((-5.4, -.8), (-3.25, -.8)).wire((-3.25, -.8), (-.9, -.8)).wire((-.9, -.8), (.9, -.8)).C((-3.25, .7), (-.9, .7), "C1", c1, nm="", vt="")
    if src: return c.R((-.9, .7), (-.9, -.05), "RI", src, nm="", vt="").AC((-.9, -.05), (-.9, -.8), "S", sine(peak, fr), nm="", vt="")
    return c.AC((-.9, .7), (-.9, -.8), "S", sine(peak, fr), nm="", vt="")
def LSW(kind="M", vg=10, rl=6, rb=39, b=60):
    """a 12 V lamp switched by a MOSFET (kind M) or a bipolar transistor (kind B, with a base resistor)"""
    c = Ckt().BAT((.6, 4.2), (.6, -.8), "V", 12, nm="", vt="12 V").LAMP((-2.6, 4.2), (-2.6, 2.5), "RL", rl, nm="", vt=R_(rl)).wire((-2.6, 4.2), (.6, 4.2)).wire((-2.6, .7), (-2.6, -.8)).wire((-2.6, -.8), (.6, -.8)).BAT((-6.6, 1.6), (-6.6, -.8), "VG", vg, nm="", vt="").wire((-6.6, -.8), (-2.6, -.8))
    if kind == "M": return c.NMOS((-2.95, 1.6), "Q1", nm="", vt=2.0, kn=.5).wire((-6.6, 1.6), (-3.85, 1.6))
    return c.NPN((-2.95, 1.6), "Q1", nm="", b=b).R((-6.6, 1.6), (-4.6, 1.6), "RB", rb, nm="", vt=R_(rb)).wire((-4.6, 1.6), (-3.85, 1.6))
def LSC(v=12, rl=6, tx=None, lamp=True):
    """a load with an SCR, a main switch S and a push button B at the gate"""
    c = Ckt().BAT((.6, 4.4), (.6, -.8), "V", v, nm="", vt=f"{v:g} V").SW((-2.25, 4.4), (.6, 4.4), "S", 1, nm="").SCR((-2.6, 1.7), "T", nm="SCR").wire((-2.25, .8), (-2.25, -.8)).wire((-2.25, -.8), (.6, -.8))
    getattr(c, "LAMP" if lamp else "R")((-2.25, 4.4), (-2.25, 2.6), "RL", rl, nm="", vt=tx or eng(rl, "Ω"))
    return c.BAT((-6.9, 1.7), (-6.9, -.8), "VG", 2, nm="", vt="2 V", side=-1).SW((-6.9, 1.7), (-5.4, 1.7), "B", 0, nm="").R((-5.4, 1.7), (-3.5, 1.7), "RG", 47, nm="", vt="47 Ω").wire((-6.9, -.8), (-2.25, -.8))
def PHC(a, kind="SCR", rl=529, vp=325):
    """230 V, 50 Hz, a lamp and an SCR or TRIAC whose gate gets a short pulse a degrees after every zero"""
    c = Ckt().AC((-6.4, 4.4), (-6.4, -.8), "V", lambda t: vp * math.sin(2 * math.pi * 50 * t), nm="", vt="").text("230 V", -5.2, 3.8, c="dec").wire((-6.4, 4.4), (-1.75, 4.4)).LAMP((-1.75, 4.4), (-1.75, 2.6), "RL", rl, nm="", vt="100 W")
    getattr(c, kind)((-2.1, 1.7), "T", nm=kind).wire((-1.75, .8), (-1.75, -.8)).wire((-1.75, -.8), (-6.4, -.8)).wire((-4.3, -.8), (-4.3, -.8))
    return c.PULSE((-4.3, 1.7), (-4.3, -.8), "VG", lambda t: 3 if 0 <= (t % .01) - a / 180 * .01 < 4e-4 else 0, nm="", vt="", side=-1).wire((-4.3, 1.7), (-3.0, 1.7))
def PHB(a, st, kind="SCR", at="0", cyc=2, **k): c = PHC(a, kind, **k); d = c.tr(cyc * .02, st, per=.02, dt=2e-5, rows=[dict(q="V(V)", n="socket, V", c="dec", hi=340, lo=-340), dict(q="V(RL)", n="lamp, V", c="bin", hi=340, lo=-340)], sc=dict(x=2.3, w=4.9, y=4.3, h=4.6), at=at, ir=.6); WAV.c = c; return d
def DIM(r=100e3, rl=529, c1=1e-7, tx="60 W"):
    """the light dimmer in the wall: knob R and capacitor C wait, the DIAC fires, the TRIAC lights the lamp. 230 V, 50 Hz"""
    c = Ckt().AC((-6.9, 4.4), (-6.9, -.8), "V", lambda t: 325 * math.sin(2 * math.pi * 50 * t), nm="", vt="").LAMP((-6.9, 4.4), (-4.6, 4.4), "RL", rl, nm="", vt=tx, side=-1).wire((-4.6, 4.4), (-.35, 4.4))
    c.wire((-.35, 4.4), (-.35, 2.4)).TRIAC((-.7, 1.5), "T", nm="TRIAC", rg=1000, igt=5e-3, ih=.01, von=1.2).wire((-.35, .6), (-.35, -.8)).wire((-.35, -.8), (-6.9, -.8))
    c.R((-4.6, 4.4), (-4.6, 1.5), "R", r, nm="", vt=R_(r), side=-1).C((-4.6, 1.5), (-4.6, -.8), "C", c1, nm="", vt="100 nF", side=-1)
    return c.DIAC((-4.6, 1.5), (-1.6, 1.5), "DI", nm="", vt="DIAC")
def DIMB(r, st, at="0", cyc=2, warm=4, **k): c = DIM(r, **k); d = c.tr(cyc * .02, st, per=.02, dt=2e-5, warm=warm * .02, rows=[dict(q="V(C)", n="capacitor, V", c="hex", hi=40, lo=-40), dict(q="V(RL)", n="lamp, V", c="bin", hi=340, lo=-340)], sc=dict(x=3.0, w=4.4, y=4.3, h=4.6), at=at, ir=.3); WAV.c = c; return d
def MS2(peak=1e-4, fr=1000, c2=1e-5, ce=1e-4, c1=1e-5, two=True, rl=None, b=100, v=12, lab=True, rc=2200, wave=None, wire=False):
    """two common emitter stages, one behind the other (47 k / 10 k, 2.2 k, 680). parts S C1 Q1 RC RE C2 Q2 RD ...; two=False: C2 is open"""
    c = Ckt(); X = -6.15, -2.75; t = lambda q: q if lab else ""; c.BAT((1.3, 4.4), (1.3, -.8), "V", v, nm="", vt=f"{v:g} V")
    c.AC((-7.3, 1.6), (-7.3, -.8), "S", wave or sine(peak, fr), nm="", vt="").C((-7.3, 1.6), (X[0], 1.6), "C1", c1, nm="", vt="").wire((-7.3, -.8), (X[0], -.8)); xs = [X[0]]
    for i, x in enumerate(X):
        q = x + 1.5; n = i + 1; c.R((x, 4.4), (x, 1.6), f"R{n}1", 47e3, nm="", vt="").R((x, 1.6), (x, -.8), f"R{n}2", 1e4, nm="", vt="").NPN((q - .35, 1.6), f"Q{n}", nm="", b=b).wire((x, 1.6), (q - 1.25, 1.6))
        c.R((q, 4.4), (q, 2.9), f"RC{n}", rc, nm="", vt="").wire((q, 2.9), (q, 2.5)).R((q, .7), (q, -.8), f"RE{n}", 680, nm="", vt="").wire((q, .7), (q + .85, .7)).C((q + .85, .7), (q + .85, -.8), f"CE{n}", ce, nm="", vt=""); xs += [q, q + .85]
    ys = X[0] + 1.5; c.wire((ys, 2.9), (ys + .55, 2.9)); (c.wire((ys + .55, 2.9), (ys + 1.3, 2.9)) if wire else c.C((ys + .55, 2.9), (ys + 1.3, 2.9), "C2", c2 if two else 1e-15, nm="", vt="")).wire((ys + 1.3, 2.9), (ys + 1.3, 1.6)).wire((ys + 1.3, 1.6), (X[1], 1.6))
    if rl: q = X[1] + 1.5; c.C((q, 2.9), (.45, 2.9), "C3", 1e-5, nm="", vt="").R((.45, 2.9), (.45, -.8), "RL", rl, nm="", vt=t(R_(rl))); xs.append(.45)
    top_ = [X[0], X[0] + 1.5, X[1], X[1] + 1.5, 1.3]; [c.wire((a, 4.4), (z, 4.4)) for a, z in zip(top_, top_[1:])]; xs = sorted(set(xs + [X[1], 1.3])); [c.wire((a, -.8), (z, -.8)) for a, z in zip(xs, xs[1:])]; return c
def mpp(q, fr=1000, warm=30, **k):
    c = MS2(fr=fr, **k); c.tr(2 / fr, per=1 / fr, warm=warm / fr, n=120, dt=1 / fr / 60); w = c.wave(q); return float(w.min()), float(w.max())
def mg(q, **k): a, b = mpp(q, **k); return (b - a) / 2 / k.get("peak", 1e-4)
def TRC(peak=1.0, fr=1000, n=10, rl=8, r1=5600, r2=1500, re=100, b=100, v=12, lm=20, xf=True, ce=None, lab=True, wave=None):
    """transformer coupled stage: primary n : 1 in the collector, loudspeaker rl at the secondary; xf=False: the loudspeaker itself sits in the collector. lm = inductance of the primary in henry"""
    c = Ckt(); X, C, B = -6.2, -4.35, 1.0; t = lambda q: q if lab else ""; c.BAT((B, 4.4), (B, -.8), "V", v, nm="", vt=f"{v:g} V")
    c.AC((-7.4, 1.0), (-7.4, -.8), "S", wave or sine(peak, fr), nm="", vt="").C((-7.4, 1.0), (X, 1.0), "C1", 1e-3, nm="", vt="").R((X, 4.4), (X, 1.0), "R1", r1, nm="", vt="").R((X, 1.0), (X, -.8), "R2", r2, nm="", vt="").wire((X, 1.0), (C - 1.25, 1.0))
    c.NPN((C - .35, 1.0), "Q1", nm="", b=b).R((C, .1), (C, -.8), "RE", re, nm="", vt=t(R_(re))).wire((X, 4.4), (C, 4.4)).wire((C, 4.4), (B, 4.4)).wire((-7.4, -.8), (X, -.8)).wire((X, -.8), (C, -.8))
    if xf:
        s, L_ = C + 1.5, -1.35; c.wire((C, 4.4), (C, 3.8)).TR((C + .75, 2.85), "T1", 1 / n).L((C, 3.8), (C, 1.9), "LM", lm, nm="", vt="", hid=1)
        c.wire((s, 3.8), (L_, 3.8)).R((L_, 3.8), (L_, 1.9), "RL", rl, nm="", vt=t(R_(rl))).wire((s, 1.9), (L_, 1.9)).wire((L_, 1.9), (L_, -.8)).wire((C, -.8), (L_, -.8)).wire((L_, -.8), (B, -.8))
    else: c.wire((C, 4.4), (C, 3.9)).R((C, 3.9), (C, 1.9), "RL", rl, nm="", vt=t(R_(rl))).wire((C, -.8), (B, -.8))
    return c
def DC2(step=0, wave=None, rb1=6000, rb2=1000, re1=1000, rc1=2700, re2=2000, rc2=6000, v=12, b=100, dvbe=0, lab=True):
    """direct coupled NPN + PNP, not one capacitor. S = signal in series with the base of Q1 (volts). Gain about rc1/re1 * rc2/re2"""
    c = Ckt(); t = lambda q: q if lab else ""; B = 1.0; X, C, D = -5.6, -3.6, -.9; c.BAT((B, 4.4), (B, -.8), "V", v, nm="", vt=f"{v:g} V")
    c.R((X, 4.4), (X, 2.6), "R1", rb1, nm="", vt="").R((X, 2.6), (X, -.8), "R2", rb2, nm="", vt="").wire((X, 2.6), (X - 1.4, 2.6)).AC((X - 1.4, .4), (X - 1.4, 2.6), "S", wave or (lambda t: step), nm="", vt="", show=False).wire((X - 1.4, .4), (X + .55, .4)).wire((X + .55, .4), (X + .55, 1.4)).wire((X + .55, 1.4), (C - 1.25, 1.4))
    c.NPN((C - .35, 1.4), "Q1", nm="", b=b).R((C, 4.4), (C, 2.8), "RC1", rc1, nm="", vt=t(R_(rc1))).wire((C, 2.8), (C, 2.3)).R((C, .5), (C, -.8), "RE1", re1, nm="", vt=t(R_(re1)))
    c.wire((C, 2.8), (D - 1.25, 2.8)).PNP((D - .35, 2.8), "Q2", nm="", b=b).R((D, 4.4), (D, 3.7), "RE2", re2, nm="", vt=t(R_(re2))).wire((D, 1.9), (D, 1.4)).R((D, 1.4), (D, -.8), "RC2", rc2, nm="", vt=t(R_(rc2)))
    for a, z in ((X, C), (C, D), (D, B)): c.wire((a, 4.4), (z, 4.4)).wire((a, -.8), (z, -.8))
    return c
def CLA(vs=0, fr=1000, rl=8, rb=1500, rs=1000, v=12, b=100, lab=True, wave=None, q=None):
    """class A power stage: the load itself in the collector. The source pushes a base current through 1 k, so the collector current is a clean copy. rest: 6 V, 0.75 A"""
    c = Ckt(); t = lambda s: s if lab else ""; B, X, C = .6, -5.3, -3.2; c.BAT((B, 4.4), (B, -.8), "V", v, nm="", vt=f"{v:g} V")
    c.AC((-7.3, 1.2), (-7.3, -.8), "S", wave or sine(vs, fr), nm="", vt="").wire((-7.3, 1.2), (-7.3, 2.0)).C((-7.3, 2.0), (-6.5, 2.0), "C1", 1e-3, nm="", vt="").R((-6.5, 2.0), (X, 2.0), "RS", rs, nm="", vt="", ) .wire((X, 2.0), (X, 1.2)).wire((X, 1.2), (C - 1.25, 1.2))
    c.R((X, 4.4), (X, 2.0), "RB", rb, nm="", vt=t(R_(rb))).NPN((C - .35, 1.2), "Q1", nm="", b=b).R((C, 4.4), (C, 2.1), "RL", rl, nm="", vt=t(f"{rl:g} Ω")).wire((C, .3), (C, -.8))
    for a, z in ((X, C), (C, B)): c.wire((a, 4.4), (z, 4.4))
    c.wire((-7.3, -.8), (C, -.8)).wire((C, -.8), (B, -.8)); return c
def CLT(vs=0, fr=1000, rl=8, n=1.41, rb=1500, rs=1000, v=12, b=100, lm=2, lab=True, wave=None):
    """class A with a transformer (n : 1) in the collector: rests at the full battery voltage, 0.75 A, sees n * n * rl"""
    c = Ckt(); t = lambda s: s if lab else ""; B, X, C = 1.0, -5.6, -3.9; s, E = C + 1.5, -1.0; c.BAT((B, 4.4), (B, -.8), "V", v, nm="", vt=f"{v:g} V")
    c.AC((-7.4, .9), (-7.4, -.8), "S", wave or sine(vs, fr), nm="", vt="").wire((-7.4, .9), (-7.4, 1.8)).C((-7.4, 1.8), (-6.7, 1.8), "C1", 1e-3, nm="", vt="").R((-6.7, 1.8), (X, 1.8), "RS", rs, nm="", vt="").wire((X, 1.8), (X, .9)).wire((X, .9), (C - 1.25, .9))
    c.R((X, 4.4), (X, 1.8), "RB", rb, nm="", vt="").NPN((C - .35, .9), "Q1", nm="", b=b).wire((C, 4.4), (C, 3.75)).TR((C + .75, 2.8), "T1", 1 / n).L((C, 3.75), (C, 1.85), "LM", lm, nm="", vt="", hid=1).wire((C, 1.85), (C, 1.8)).wire((C, 0), (C, -.8))
    c.wire((s, 3.75), (E, 3.75)).R((E, 3.75), (E, 1.85), "RL", rl, nm="", vt=t(f"{rl:g} Ω")).wire((s, 1.85), (E, 1.85)).wire((E, 1.85), (E, -.8)).wire((X, 4.4), (C, 4.4)).wire((C, 4.4), (B, 4.4))
    c.wire((-7.4, -.8), (C, -.8)).wire((C, -.8), (E, -.8)).wire((E, -.8), (B, -.8)); return c
def PP(vs=5, fr=1000, rl=8, v=12, b=100, bias=0, lab=True, wave=None, two=True, re=0.05):
    """push-pull: NPN on top, PNP below, plus and minus v, loudspeaker in the middle. bias = volts between the two bases (two little batteries); the source drives the middle"""
    c = Ckt(); t = lambda s: s if lab else ""; B, C = 1.0, -3.0; M = 1.6
    c.BAT((B, 4.4), (B, M), "V", v, nm="", vt=f"+ {v:g} V").BAT((B, M), (B, -1.2), "W", v, nm="", vt=f"− {v:g} V").wire((C, 4.4), (B, 4.4)).wire((C, -1.2), (B, -1.2))
    c.NPN((C - .35, 3.0), "Q1", nm="Q1", b=b).PNP((C - .35, .2), "Q2", nm="Q2", b=b).wire((C, 4.4), (C, 3.9)).wire((C, 2.1), (C, M)).wire((C, M), (C, 1.1)).wire((C, -.7), (C, -1.2))
    c.wire((C, M), (-1.6, M)).R((-1.6, M), (B, M), "RL", rl, nm="", vt=t(f"{rl:g} Ω")).gnd((B, M))
    X = -5.4
    if bias: c.BAT((X, 3.0), (X, M), "B1", bias / 2, nm="", vt=t(f"{bias / 2:g} V"), side=-1).BAT((X, M), (X, .2), "B2", bias / 2, nm="", vt="")
    else: c.wire((X, 3.0), (X, M)).wire((X, M), (X, .2))
    c.wire((X, 3.0), (C - 1.25, 3.0)).wire((X, .2), (C - 1.25, .2)).AC((-7.2, M), (-7.2, -1.2), "S", wave or sine(vs, fr), nm="", vt="").wire((-7.2, M), (X, M)).gnd((-7.2, -1.2)); return c
def PPX(vs, st, rows, fr=1000, sc=None, **k): return PP(vs, fr=fr, **k).tr(2 / fr, st, per=1 / fr, warm=2 / fr, n=160, dt=1 / fr / 80, rows=[dict(q=q, k=kk, n=n, c=c, lo=lo, hi=hi) for q, kk, n, c, lo, hi in rows], sc=sc or dict(SCO, x=4.9, w=3.6), at="0", ir=.12)
def PPW(vs, **k):
    """power balance of the push-pull stage for a sine of vs volts"""
    import numpy as np
    c = PP(vs, **k); c.tr(1e-3, per=1e-3, warm=.002, n=200, dt=5e-6); I = lambda q: np.array(c.wave(q)[:200], float); o, a, b = I("I(RL)"), I("I(Q1.C)"), I("I(Q2.C)"); R = k.get("rl", 8)
    Pin = 12 * (abs(a).mean() + abs(b).mean()); Po = (o ** 2).mean() * R; f = np.fft.rfft(o); th = float(np.sqrt((abs(f[2:20]) ** 2).sum()) / max(abs(f[1]), 1e-12)); return dict(Pin=float(Pin), Pout=float(Po), heat=float(Pin - Po), peak=float(o.max() * R), thd=th * 100, rest=float(a.min()))
def BARS(items, k=.42, x0=-6.0, dx=2.6, y=.1, w=1.5):
    """stacked bars: items = [(cue, name, [(value, colour)])]"""
    out = []
    for i, (at, name, vs) in enumerate(items):
        x, yy = x0 + dx * i, y
        for v, c in vs:
            if v * k > .05: out.append(dict(k="plate", x=x, y=round(yy + v * k / 2, 3), w=w, h=round(v * k - .04, 3), at=at, c=c)); yy += v * k
        out.append(txt(name, x, y - .55, at, "white", .46))
    return out
def CLC(vs=2.0, bias=1.0, fr=1e6, f0=1e6, q=10, c1=1e-8, rs=20, v=12, b=100, tank=True, wave=None, lab=True):
    """class C: base biased below zero (bias volts), tank L C with the load R = q * X in the collector. tank=False: the plain resistor"""
    c = Ckt(); t = lambda s: s if lab else ""; X = 1 / (2 * math.pi * f0 * c1); L_ = X / (2 * math.pi * f0); R = q * X; B, C = 1.0, -3.6
    c.BAT((B, 4.6), (B, -1.0), "V", v, nm="", vt=f"{v:g} V").wire((C, 4.6), (-2.4, 4.6)).wire((-2.4, 4.6), (-1.1, 4.6)).wire((-1.1, 4.6), (B, 4.6))
    if tank: c.L((C, 4.6), (C, 2.2), "L", L_, nm="", vt="").C((-2.4, 4.6), (-2.4, 2.2), "C", c1, nm="", vt="").wire((C, 2.2), (-2.4, 2.2)).wire((-2.4, 2.2), (-1.1, 2.2)).R((-1.1, 4.6), (-1.1, 2.2), "RL", R, nm="", vt=t("load"))
    else: c.R((C, 4.6), (C, 2.2), "RL", R, nm="", vt=t("load"))
    c.wire((C, 2.2), (C, 1.9)).NPN((C - .35, 1.0), "Q1", nm="", b=b).wire((C, .1), (C, -1.0)); w = wave or sine(vs, fr)
    c.AC((-7.0, 3.0), (-7.0, 1.0), "S", w, nm="", vt="").BAT((-7.0, -1.0), (-7.0, 1.0), "W", bias, nm="", vt=t(f"− {bias:g} V")).wire((-7.0, 3.0), (-6.4, 3.0)).R((-6.4, 3.0), (-6.4, 1.0), "RS", rs, nm="", vt="").wire((-6.4, 1.0), (C - 1.25, 1.0))
    c.wire((-7.0, -1.0), (C, -1.0)).wire((C, -1.0), (B, -1.0)); return c
def tri(f, a): return lambda t: a * (4 * abs((t * f + .25237) % 1 - .5) - 1) * -1
def CLD(m=.7, fr=1000, fc=24000, rl=8, v=12, L_=360e-6, c=2.8e-6, filt=True, lab=True, wave=None, ron=.1):
    """class D: comparator (sound at -, triangle at +) switches PMOS on top and NMOS below, L C filter, loudspeaker. m = sound peak in volts, the triangle has 1 V"""
    k = Ckt(); t = lambda s: s if lab else ""; k.labs += [dict(x=-6.9, y=2.42, h=.46, c="hex", v=[["sound", "0"]], of=("S", False), off=None)] if lab else []; D, M, B, O = -2.2, 1.6, 1.7, -.4; MM = dict(ron=ron, vt=2.0)
    k.BAT((B, 4.4), (B, M), "V", v, nm="", vt=t(f"+ {v:g} V")).BAT((B, M), (B, -1.2), "W", v, nm="", vt=t(f"− {v:g} V")).wire((D, 4.4), (B, 4.4)).wire((D, -1.2), (B, -1.2)).gnd((B, M))
    k.PMOS((D - .35, 3.1), "Q1", nm="Q1", **MM).NMOS((D - .35, .1), "Q2", nm="Q2", **MM).wire((D, 4.4), (D, 4.0)).wire((D, 2.2), (D, M)).wire((D, M), (D, 1.0)).wire((D, -.8), (D, -1.2))
    if filt: k.L((D, M), (O, M), "L", L_, nm="", vt="").C((O, M), (O, .1), "C", c, nm="", vt="").gnd((O, .1))
    else: k.wire((D, M), (O, M))
    k.R((O, M), (B, M), "RL", rl, nm="", vt=t(f"{rl:g} Ω"))
    X = -3.75; k.wire((X, 3.1), (D - 1.25, 3.1)).wire((X, 3.1), (X, M)).wire((X, M), (X, .1)).wire((X, .1), (D - 1.25, .1))
    k.OA((-5.0, M), "U1", up="-", k=.8, vs=v, tau=1e-12).wire((-4.0, M), (X, M)).AC((-7.15, 2.0), (-7.15, 0), "S", wave or sine(m, fr), nm="", vt="").gnd((-7.15, 0)).wire((-7.15, 2.0), (-5.92, 2.0))
    return k.AC((-6.0, .2), (-6.0, -1.4), "T", tri(fc, 1.0), nm="", vt=t("triangle")).gnd((-6.0, -1.4)).wire((-6.0, .2), (-6.0, 1.2)).wire((-6.0, 1.2), (-5.92, 1.2))
def HEAT(P=10, rs=((1.5, "inside"), (.5, "paste"), (3, "cooler")), ta=40, at=None, temps=True, t0="0"):
    """heat as a circuit: P watts = current, degrees = volts, degrees per watt = ohms. returns blocks: circuit and the temperatures at the nodes (cues in at, from the chip down)"""
    c = Ckt(); X, Y = -6.0, -1.6; n = len(rs); y0, y1 = 4.5, .3; d = (y0 - y1) / n; T = ta + P * sum(r for r, _ in rs)
    c.I((X, -1.3), (X, y0), "P", P, nm="heat", vt=f"{P:g} W").wire((X, y0), (Y, y0)); out = []; tt = T
    for i, (r, nm) in enumerate(rs):
        c.R((Y, y0 - d * i), (Y, y0 - d * (i + 1)), f"R{i}", r, nm=nm, vt=f"{r:g} °C / W")
        if temps: out.append(txt(f"{tt:g} °C", Y - 1.35, y0 - d * i - (.5 if i == 0 else 0), (at or ["0"] * (n + 1))[i], "red" if tt > 150 else "dec", .5))
        tt -= r * P
    c.BAT((Y, y1), (Y, -1.3), "TA", ta, nm="air", vt=f"{ta:g} °C").wire((X, -1.3), (Y, -1.3)).gnd((Y, -1.3))
    if temps: out.append(txt(f"{ta:g} °C", Y - 1.35, y1, (at or ["0"] * (n + 1))[n], "dec", .5))
    return [c.dc([(t0, {})]), *out]
def TUN(peak=.002, fr=455e3, f0=455e3, q=45.5, c1=1e-9, v=12, b=100, m=480, wave=None, lab=True, tank=True):
    """class A stage with a tank in the collector (single tuned). the solver itself damps a little (m steps per cycle): the load is made that much larger"""
    c = Ckt(); t = lambda s: s if lab else ""; X = 1 / (2 * math.pi * f0 * c1); L_ = X / (2 * math.pi * f0); R = X / (1 / q - 2 * math.pi / m); B, C, D = 1.4, -3.4, -5.4
    c.BAT((B, 4.6), (B, -1.0), "V", v, nm="", vt=f"{v:g} V").wire((D, 4.6), (C, 4.6)).wire((C, 4.6), (-2.2, 4.6)).wire((-2.2, 4.6), (-.9, 4.6)).wire((-.9, 4.6), (B, 4.6))
    c.L((C, 4.6), (C, 2.4), "L", L_, nm="", vt="").C((-2.2, 4.6), (-2.2, 2.4), "C", c1, nm="", vt="").wire((C, 2.4), (-2.2, 2.4)).wire((-2.2, 2.4), (-.9, 2.4)).R((-.9, 4.6), (-.9, 2.4), "RL", R, nm="", vt=t("load"))
    c.wire((C, 2.4), (C, 2.2)).NPN((C - .35, 1.3), "Q1", nm="", b=b).R((C, .4), (C, -1.0), "RE", 680, nm="", vt="").wire((C, .4), (-2.0, .4)).C((-2.0, .4), (-2.0, -1.0), "CE", 1e-7, nm="", vt="")
    c.R((D, 4.6), (D, 1.3), "R1", 47e3, nm="", vt="").R((D, 1.3), (D, -1.0), "R2", 1e4, nm="", vt="").wire((D, 1.3), (C - 1.25, 1.3)).C((-7.1, 1.3), (D, 1.3), "CI", 1e-8, nm="", vt="").AC((-7.1, 1.3), (-7.1, -1.0), "S", wave or sine(peak, fr), nm="", vt="")
    c.wire((-7.1, -1.0), (D, -1.0)).wire((D, -1.0), (C, -1.0)).wire((C, -1.0), (-2.0, -1.0)).wire((-2.0, -1.0), (B, -1.0)); return c
def FBK(vi=1.0, A=1000, r1=9000, r2=1000, rl=1000, v=15, fr=None, lab=True, loop=True, wave=None):
    """an amplifier with the gain A (triangle), its output divided by r1, r2 back to the minus input. fr: a sine instead of a battery"""
    c = Ckt(); t = lambda s: s if lab else ""; O, D = -.6, -2.6
    c.OA((-3.8, 3.0), "U1", up="+", vs=v, A=A, tau=1e-12)
    if fr or wave: c.AC((-6.6, 3.5), (-6.6, 1.0), "S", wave or sine(vi, fr), nm="", vt="")
    else: c.BAT((-6.6, 3.5), (-6.6, 1.0), "S", vi, nm="", vt=t(f"{vi:g} V") if vi >= 1 else "", side=1)
    c.gnd((-6.6, 1.0)).wire((-6.6, 3.5), (-4.95, 3.5)).wire((-2.55, 3.0), (O, 3.0)).wire((O, 3.0), (1.4, 3.0)).R((1.4, 3.0), (1.4, -1.2), "RL", rl, nm="", vt=t("load")).gnd((1.4, -1.2))
    if loop: c.R((O, 3.0), (O, .9), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).R((O, .9), (O, -1.2), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).gnd((O, -1.2)).wire((O, .9), (-4.95, .9)).wire((-4.95, .9), (-4.95, 2.5))
    else: c.gnd((-4.95, 2.5))
    return c
def FBB(vs=2.0, fr=1000, A=1000, loop=True, rl=8, v=12, b=100, lab=True):
    """a class B push-pull stage behind an amplifier A; loop: its output goes back to the minus input (wire below). without the loop A = 1"""
    k = Ckt(); t = lambda s: s if lab else ""; D, M, B, X = -2.2, 1.6, 1.7, -3.85
    k.BAT((B, 4.4), (B, M), "V", v, nm="", vt=t(f"+ {v:g} V")).BAT((B, M), (B, -1.2), "W", v, nm="", vt=t(f"− {v:g} V")).wire((D, 4.4), (B, 4.4)).wire((D, -1.2), (B, -1.2)).gnd((B, M))
    k.NPN((D - .35, 3.1), "Q1", nm="", b=b).PNP((D - .35, .1), "Q2", nm="", b=b).wire((D, 4.4), (D, 4.0)).wire((D, 2.2), (D, M)).wire((D, M), (D, 1.0)).wire((D, -.8), (D, -1.2)).wire((D, M), (-.9, M)).R((-.9, M), (B, M), "RL", rl, nm="", vt=t("speaker"))
    k.wire((X, 3.1), (D - 1.25, 3.1)).wire((X, 3.1), (X, M)).wire((X, M), (X, .1)).wire((X, .1), (D - 1.25, .1)).AC((-7.15, 2.0), (-7.15, 0), "S", sine(vs, fr), nm="", vt="").gnd((-7.15, 0))
    if loop: k.OA((-5.1, M), "U1", up="+", k=.8, vs=v, A=A, tau=1e-12).wire((-4.1, M), (X, M)).wire((-7.15, 2.0), (-6.02, 2.0)).wire((-.9, M), (-.9, -1.8)).wire((-.9, -1.8), (-6.02, -1.8)).wire((-6.02, -1.8), (-6.02, 1.2))
    else: k.wire((-7.15, 2.0), (-7.15, 2.6)).wire((-7.15, 2.6), (-5.4, 2.6)).wire((-5.4, 2.6), (-5.4, M)).wire((-5.4, M), (X, M))
    return k
def FB4(kind="VS", rl=1000, x=None, r1=None, r2=None, A=1e5, lab=True, v=15):
    """the four kinds of feedback around one amplifier. first letter pair: V or C = what is looked at (voltage, current), S or P = how it comes back (series, parallel)
    VS: 1 V in, 10 V out. VP: 1 mA in, 5 V out. CS: 1 V in, 20 mA out. CP: 1 mA in, 20 mA out"""
    c = Ckt(); t = lambda s: s if lab else ""; O, F = -2.0, .3
    x = x if x is not None else dict(VS=1.0, VP=1e-3, CS=1.0, CP=1e-3)[kind]; ser = kind[1] == "S"
    c.OA((-3.6, 3.0), "U1", up="+" if ser else "-", vs=v, A=A, tau=1e-12); I2 = (-4.75, 2.5); I1 = (-4.75, 3.5)
    if ser: c.BAT((-6.7, 3.5), (-6.7, 1.2), "S", x, nm="", vt=t(f"{x:g} V")).gnd((-6.7, 1.2)).wire((-6.7, 3.5), I1)
    else: c.I((-6.7, 1.2), (-6.7, 3.5), "S", x, nm="", vt=t(eng(x, "A"))).gnd((-6.7, 1.2)).wire((-6.7, 3.5), (-5.6, 3.5)).wire((-5.6, 3.5), I1).wire(I2, (-4.75, 1.9)).gnd((-4.75, 1.9))
    c.wire((-2.35, 3.0), (F, 3.0))
    if kind == "VS": r1, r2 = r1 or 9000, r2 or 1000; c.wire((F, 3.0), (1.9, 3.0)).R((1.9, 3.0), (1.9, -1.0), "RL", rl, nm="", vt=t("load")).gnd((1.9, -1.0)).R((F, 3.0), (F, 1.0), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).R((F, 1.0), (F, -1.0), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).gnd((F, -1.0)).wire((F, 1.0), (-4.75, 1.0)).wire((-4.75, 1.0), I2)
    if kind == "VP": r1 = r1 or 5000; c.R((F, 3.0), (F, -1.0), "RL", rl, nm="", vt=t("load")).gnd((F, -1.0)).wire((F, 3.0), (F, 4.6)).R((F, 4.6), (-5.6, 4.6), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).wire((-5.6, 4.6), (-5.6, 3.5))
    if kind == "CS": r2 = r2 or 50; c.R((F, 3.0), (F, 1.0), "RL", rl, nm="", vt=t("load")).R((F, 1.0), (F, -1.0), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).gnd((F, -1.0)).wire((F, 1.0), (-4.75, 1.0)).wire((-4.75, 1.0), I2)
    if kind == "CP": r1, r2 = r1 or 1900, r2 or 100; c.R((F, 3.0), (F, 1.0), "RL", rl, nm="", vt=t("load")).R((F, 1.0), (F, -1.0), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).gnd((F, -1.0)).wire((F, 1.0), (1.9, 1.0)).wire((1.9, 1.0), (1.9, 4.6)).R((1.9, 4.6), (-5.6, 4.6), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).wire((-5.6, 4.6), (-5.6, 3.5))
    return c
def FBR(loop=True, rl=None, A=1000, ri=100e3, ro=100, vi=.01, lab=True):
    """like FBK, but with the real resistances of the amplifier drawn: ri between its inputs, ro behind its output"""
    c = Ckt(); t = lambda s: s if lab else ""; O = -.2; vi = vi if loop else vi / 101
    c.BAT((-7.0, 3.7), (-7.0, 1.0), "S", vi, nm="", vt="").gnd((-7.0, 1.0)).wire((-7.0, 3.7), (-5.4, 3.7)).wire((-5.4, 3.7), (-4.65, 3.7)).R((-5.4, 3.7), (-5.4, 2.0), "RI", ri, nm="", vt="").wire((-5.4, 2.0), (-4.65, 2.0)).wire((-4.65, 2.0), (-4.65, 2.35)).wire((-4.65, 3.7), (-4.65, 3.35))
    c.OA((-3.5, 2.85), "U1", up="+", vs=50, A=A, tau=1e-12).R((-2.25, 2.85), (O, 2.85), "RO", ro, nm="", vt=t("100 Ω"))
    if loop: c.R((O, 2.85), (O, .85), "R1", 9e3, nm="", vt=t("9 kΩ")).R((O, .85), (O, -1.2), "R2", 1e3, nm="", vt=t("1 kΩ")).gnd((O, -1.2)).wire((O, .85), (-5.4, .85)).wire((-5.4, .85), (-5.4, 2.0))
    else: c.wire((-5.4, 2.0), (-5.4, 1.4)).gnd((-5.4, 1.4))
    if rl: c.wire((O, 2.85), (1.9, 2.85)).R((1.9, 2.85), (1.9, -1.2), "RL", rl, nm="", vt=t("load")).gnd((1.9, -1.2))
    return c
def OPT(n=3, vp=None, v=15, b=200, itail=20e-6, i2=300e-6, cc=30e-12, va=100, lab=True, rl=None, fb=False, bias=True, nl=False):
    """a small op-amp made of 7 transistors, n = drawn stages. 1: pair Q1 (minus) Q2 (plus) with the mirror Q3 Q4, 2: Q5 with CC, 3: push-pull Q6 Q7. vp = voltage or wave at the plus input, fb: output wired to the minus input"""
    c = Ckt(); t = lambda s: s if lab else ""; T, B, k = 4.7, -1.5, .8; X = 2.0; nm = lambda s: s if nl else ""
    c.rail((-3.9, T), "+15 V", v, h=.4).rail((-3.9, B), "−15 V", -v, up=False, h=.4)
    c.wire((-5.58, T), (-3.9, T)).wire((-3.9, T), (-3.22, T)).wire((-5.58, T), (-5.58, 4.42)).wire((-3.22, T), (-3.22, 4.42)).wire((-4.4, B), (-3.9, B))
    c.PNP((-5.3, 3.7), "Q3", k=k, fl=-1, nm="", b=b, lab=False).PNP((-3.5, 3.7), "Q4", k=k, nm="", b=b, va=va, lab=False).wire((-4.58, 3.7), (-4.4, 3.7)).wire((-4.4, 3.7), (-4.22, 3.7)).wire((-4.4, 3.7), (-4.4, 2.98)).wire((-4.4, 2.98), (-5.58, 2.98))
    c.NPN((-5.86, 1.9), "Q1", k=k, nm="", b=b, lab=False).NPN((-2.94, 1.9), "Q2", k=k, fl=-1, nm="", b=b, va=va, lab=False).wire((-5.58, 2.98), (-5.58, 2.62)).wire((-3.22, 2.98), (-3.22, 2.62))
    c.wire((-5.58, 1.18), (-4.4, 1.18)).wire((-4.4, 1.18), (-3.22, 1.18)).I((-4.4, 1.18), (-4.4, B), "I1", itail, nm="", vt=t(eng(itail, "A")))
    if vp is not None: (c.AC if callable(vp) else c.BAT)((-2.22, 1.9), (-2.22, -.4), "S", vp, nm="", vt="").gnd((-2.22, -.4))
    if n >= 2:
        c.wire((-3.22, 2.98), (-1.72, 2.98)).PNP((-1.0, 2.98), "Q5", k=k, nm="", b=b, va=va, lab=False).wire((-3.22, T), (-.72, T)).wire((-.72, T), (-.72, 3.7)).wire((-.72, 2.26), (-.72, 2.1))
        c.wire((-1.72, 2.98), (-1.72, 2.1)).C((-1.72, 2.1), (-.72, 2.1), "CC", cc, nm="", vt="")
        if bias: c.D((-.72, 2.1), (-.72, 1.1), "D1", nm="", vt="").D((-.72, 1.1), (-.72, .1), "D2", nm="", vt="")
        else: c.wire((-.72, 2.1), (-.72, .1))
        c.I((-.72, .1), (-.72, B), "I2", i2, nm="", vt=t(eng(i2, "A"))).wire((-3.9, B), (-.72, B))
    if n >= 3:
        c.NPN((.9, 2.1), "Q6", k=k, nm="", b=b, lab=False).PNP((.9, .1), "Q7", k=k, nm="", b=b, lab=False).wire((-.72, 2.1), (.18, 2.1)).wire((-.72, .1), (.18, .1)).wire((-.72, T), (1.18, T)).wire((1.18, T), (1.18, 2.82)).wire((-.72, B), (1.18, B)).wire((1.18, B), (1.18, -.62))
        c.wire((1.18, 1.38), (1.18, 1.1)).wire((1.18, 1.1), (1.18, .82)).wire((1.18, 1.1), (X, 1.1))
        if rl: c.R((X, 1.1), (X, -.9), "RL", rl, nm="", vt="").gnd((X, -.9))
        if fb: c.wire((1.18, 1.1), (1.18, 1.1)) if 0 else c.wire((X, 1.1), (X, -2.15)).wire((X, -2.15), (-6.95, -2.15)).wire((-6.95, -2.15), (-6.95, 1.9)).wire((-6.95, 1.9), (-6.58, 1.9))
    return c
def INV(vi=1.0, r1=1000, r2=10000, A=2e5, lim=14, lab=True, wave=None, vp=0):
    """source - R1 - minus input, R2 back from the output; plus input to the ground or to vp"""
    c = Ckt(); t = lambda s: s if lab else ""
    c.OA((-1.9, 2.0), "U1", up="-", vs=lim, A=A, tau=1e-12)
    (c.AC if wave else c.BAT)((-6.8, 2.5), (-6.8, .2), "S", wave or vi, nm="", vt="").gnd((-6.8, .2)).R((-6.8, 2.5), (-3.9, 2.5), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).wire((-3.9, 2.5), (-3.05, 2.5))
    c.wire((-3.9, 2.5), (-3.9, 4.0)).R((-3.9, 4.0), (.3, 4.0), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).wire((.3, 4.0), (.3, 2.0)).wire((-.65, 2.0), (.3, 2.0)).wire((.3, 2.0), (1.5, 2.0)).R((1.5, 2.0), (1.5, -.4), "RL", 2000, nm="", vt="").gnd((1.5, -.4))
    if vp: c.wire((-3.05, 1.5), (-3.5, 1.5)).BAT((-3.5, 1.5), (-3.5, -.8), "P", vp, nm="", vt="").gnd((-3.5, -.8))
    else: c.wire((-3.05, 1.5), (-3.5, 1.5)).wire((-3.5, 1.5), (-3.5, .7)).gnd((-3.5, .7))
    return c
def NIV(vi=1.0, r1=1000, r2=9000, A=2e5, lim=14, lab=True, wave=None, rs=0, rl=2000, oa=True, rin=None):
    """source - (RS) - plus input, r2 back from the output to minus, r1 from minus to the ground. r2=0 and r1=None: the follower. oa=False: the source straight at the load"""
    c = Ckt(); t = lambda s: s if lab else ""; X = .4
    (c.AC if wave else c.BAT)((-7.0, 3.5), (-7.0, 1.0), "S", wave or vi, nm="", vt="").gnd((-7.0, 1.0)); a = (-4.4, 3.5)
    if rs: c.R((-7.0, 3.5), a, "RS", rs, nm="", vt=t(eng(rs, "Ω")))
    else: c.wire((-7.0, 3.5), a)
    if not oa: return c.wire(a, (1.9, 3.5)).R((1.9, 3.5), (1.9, .4), "RL", rl, nm="", vt=t(eng(rl, "Ω"))).gnd((1.9, .4))
    c.wire(a, (-3.65, 3.5)).OA((-2.5, 3.0), "U1", up="+", vs=lim, A=A, tau=1e-12).wire((-1.25, 3.0), (X, 3.0))
    if rl: c.wire((X, 3.0), (1.9, 3.0)).R((1.9, 3.0), (1.9, -.6), "RL", rl, nm="", vt=t(eng(rl, "Ω")) if rs else "").gnd((1.9, -.6))
    if r1: c.R((X, 3.0), (X, 1.2), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).R((X, 1.2), (X, -.6), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).gnd((X, -.6)).wire((X, 1.2), (-3.65, 1.2)).wire((-3.65, 1.2), (-3.65, 2.5))
    else: c.wire((X, 3.0), (X, 1.2)).wire((X, 1.2), (-3.65, 1.2)).wire((-3.65, 1.2), (-3.65, 2.5))
    return c
def ADD(vs=(1.0, 2.0, .5), rs=(1e4, 1e4, 1e4), rf=1e4, lim=14, A=2e5, lab=True, wave=None, nms=None):
    """adder: up to three voltages, each with its resistor, at the minus input"""
    c = Ckt(); t = lambda s: s if lab else ""; P = -3.3; Y = (3.9, 2.5, 1.1)[:len(vs)]
    c.OA((-1.4, 2.0), "U1", up="-", vs=lim, A=A, tau=1e-12).wire((P, 2.5), (-2.55, 2.5)).wire((-2.55, 1.5), (-2.8, 1.5)).wire((-2.8, 1.5), (-2.8, .4)).gnd((-2.8, .4))
    for i, (v, r, y) in enumerate(zip(vs, rs, Y)):
        n = nms[i] if nms else f"{v:g} V"; c.rail((-6.2, y), n if [f"{q:g} V" for q in vs].count(n) < 2 else n + " " * (i + 1), wave[i] if wave else v, h=.44).wire((-6.2, y), (-5.7, y)).R((-5.7, y), (P, y), "R" + "ABC"[i], r, nm="", vt=t(eng(r, "Ω")))
    c.wire((P, 3.9), (P, 2.5)); len(vs) > 2 and c.wire((P, 2.5), (P, 1.1))
    c.wire((P, 3.9), (P, 4.6)).R((P, 4.6), (.6, 4.6), "RF", rf, nm="", vt=t(eng(rf, "Ω")), side=-1).wire((.6, 4.6), (.6, 2.0)).wire((-.15, 2.0), (.6, 2.0)).wire((.6, 2.0), (1.7, 2.0)).R((1.7, 2.0), (1.7, -.4), "RL", 2000, nm="", vt="").gnd((1.7, -.4))
    return c
def SUB(va=3.0, vb=5.0, r1=1e4, r2=1e4, r3=None, r4=None, lim=14, A=2e5, lab=True, rsa=0, rl=2000, nm=("A", "B"), low=False):
    """subtractor: A over R1 to the minus input (R2 back), B over R3 to the plus input (R4 to the ground). out = (B - A) · R2 / R1. low: nothing but the picture of A and B"""
    c = Ckt(); t = lambda s: s if lab else ""; P = -3.4; f = lambda n, v: n if callable(v) else f"{n}  {v:g} V"; r3, r4 = r3 or r1, r4 or r2
    c.OA((-1.4, 2.0), "U1", up="-", vs=lim, A=A, tau=1e-12).wire((P, 2.5), (-2.55, 2.5)).wire((P, 1.5), (-2.55, 1.5))
    c.rail((-6.4, 2.5), f(nm[0], va), va, h=.42).rail((-6.4, 1.5), f(nm[1], vb), vb, up=False, h=.42)
    c.wire((-6.4, 2.5), (-5.6, 2.5)).R((-5.6, 2.5), (P, 2.5), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).wire((-6.4, 1.5), (-5.6, 1.5)).R((-5.6, 1.5), (P, 1.5), "R3", r3, nm="", vt=t(eng(r3, "Ω")), side=-1)
    c.wire((P, 2.5), (P, 4.2)).R((P, 4.2), (.6, 4.2), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).wire((.6, 4.2), (.6, 2.0)).wire((-.15, 2.0), (.6, 2.0)).wire((.6, 2.0), (1.7, 2.0)).R((1.7, 2.0), (1.7, -.4), "RL", rl, nm="", vt="").gnd((1.7, -.4))
    return c.R((P, 1.5), (P, -.7), "R4", r4, nm="", vt=t(eng(r4, "Ω"))).gnd((P, -.7))
def INA(va=2.5, vb=2.51, rg=2000, r=1e4, rs=1e4, rf=1e4, lim=14, A=2e5, lab=True, nm=("A", "B")):
    """instrumentation amplifier: two op-amps in front that share RG, then the subtractor. out = (B - A) · (1 + 2 R / RG) · RF / RS"""
    c = Ckt(); t = lambda s: s if lab else ""; X, M = -2.9, -1.1; f = lambda n, v: n if callable(v) else f"{n}  {v:g} V"
    c.OA((-4.6, 3.9), "U1", up="+", k=.8, vs=lim, A=A, tau=1e-12).OA((-4.6, .3), "U2", up="-", k=.8, vs=lim, A=A, tau=1e-12).OA((1.0, 2.1), "U3", up="-", k=.8, vs=lim, A=A, tau=1e-12)
    c.node("A", (-6.4, 4.3)).node("B", (-6.4, -.1)); c.rail((-6.4, 4.3), f(nm[0], va), va, h=.4).rail((-6.4, -.1), f(nm[1], vb), vb, up=False, h=.4).wire((-6.4, 4.3), (-5.52, 4.3)).wire((-6.4, -.1), (-5.52, -.1))
    c.wire((-3.6, 3.9), (X, 3.9)).wire((-3.6, .3), (X, .3)).R((X, 3.9), (X, 2.7), "Ra", r, nm="", vt=t(eng(r, "Ω"))).R((X, 2.7), (X, 1.5), "RG", rg, nm="", vt=t("RG " + eng(rg, "Ω"))).R((X, 1.5), (X, .3), "Rb", r, nm="", vt=t(eng(r, "Ω")))
    c.wire((-5.52, 3.5), (-5.9, 3.5)).wire((-5.9, 3.5), (-5.9, 2.7)).wire((-5.9, 2.7), (X, 2.7)).wire((-5.52, .7), (-5.9, .7)).wire((-5.9, .7), (-5.9, 1.5)).wire((-5.9, 1.5), (X, 1.5))
    c.wire((X, 3.9), (X, 4.4)).R((X, 4.4), (M, 4.4), "R1", rs, nm="", vt="").wire((M, 4.4), (M, 2.5)).wire((M, 2.5), (.08, 2.5)).R((M, 4.4), (2.6, 4.4), "R2", rf, nm="", vt="").wire((2.6, 4.4), (2.6, 2.1)).wire((2.0, 2.1), (2.6, 2.1))
    c.wire((X, .3), (X, -.2)).R((X, -.2), (M, -.2), "R3", rs, nm="", vt="").wire((M, -.2), (M, 1.7)).wire((M, 1.7), (.08, 1.7)).R((M, -.2), (1.2, -.2), "R4", rf, nm="", vt="").gnd((1.2, -.2))
    return c.wire((2.6, 2.1), (3.3, 2.1)).R((3.3, 2.1), (3.3, -.2), "RL", 2000, nm="", vt="").gnd((3.3, -.2))
def ITG(vi=1.0, r=1e5, c=1e-6, rp=None, sw=None, lim=14, A=2e5, lab=True, wave=None, cap=True):
    """integrator: source - R1 - minus input, C1 back from the output (rp: resistor across C1, sw: switch across C1 that empties it)"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = lambda q: (f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF")
    k.OA((-1.9, 1.6), "U1", up="-", vs=lim, A=A, tau=1e-12)
    (k.AC if wave else k.BAT)((-6.8, 2.1), (-6.8, -.2), "S", wave or vi, nm="", vt="").gnd((-6.8, -.2)).R((-6.8, 2.1), (-3.9, 2.1), "R1", r, nm="", vt=t(eng(r, "Ω"))).wire((-3.9, 2.1), (-3.05, 2.1))
    k.wire((-3.9, 2.1), (-3.9, 3.4)).C((-3.9, 3.4), (.3, 3.4), "C1", c, nm="", vt=t(cu(c)), side=-1).wire((.3, 3.4), (.3, 1.6)).wire((-.65, 1.6), (.3, 1.6)).wire((.3, 1.6), (1.5, 1.6)).R((1.5, 1.6), (1.5, -.6), "RL", 2000, nm="", vt="").gnd((1.5, -.6))
    if rp: k.wire((-3.9, 3.4), (-3.9, 4.6)).R((-3.9, 4.6), (.3, 4.6), "RP", rp, nm="", vt=t(eng(rp, "Ω"))).wire((.3, 4.6), (.3, 3.4))
    if sw: k.wire((-3.9, 3.4), (-3.9, 4.6)).SW((-3.9, 4.6), (.3, 4.6), "SW", sw, lab=False).wire((.3, 4.6), (.3, 3.4))
    return k.wire((-3.05, 1.1), (-3.5, 1.1)).wire((-3.5, 1.1), (-3.5, .3)).gnd((-3.5, .3))
def DFT(wave, rf=1e4, c=1e-7, rs=0, lim=14, A=2e5, lab=True):
    """differentiator: source - (RS) - C1 - minus input, RF back from the output"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = lambda q: (f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF"); a = -5.2 if rs else -6.8
    k.OA((-1.5, 1.6), "U1", up="-", vs=lim, A=A, tau=1e-12).AC((-6.8, 2.1), (-6.8, -.2), "S", wave, nm="", vt="").gnd((-6.8, -.2))
    if rs: k.R((-6.8, 2.1), (a, 2.1), "RS", rs, nm="", vt=t(eng(rs, "Ω")))
    k.C((a, 2.1), (-3.5, 2.1), "C1", c, nm="", vt=t(cu(c))).wire((-3.5, 2.1), (-2.65, 2.1)).wire((-3.5, 2.1), (-3.5, 3.9)).R((-3.5, 3.9), (.6, 3.9), "RF", rf, nm="", vt=t(eng(rf, "Ω"))).wire((.6, 3.9), (.6, 1.6)).wire((-.25, 1.6), (.6, 1.6)).wire((.6, 1.6), (1.7, 1.6)).R((1.7, 1.6), (1.7, -.6), "RL", 2000, nm="", vt="").gnd((1.7, -.6))
    return k.wire((-2.65, 1.1), (-3.1, 1.1)).wire((-3.1, 1.1), (-3.1, .3)).gnd((-3.1, .3))
def VIT(vi=1.0, re=100, rl=200, v=12, b=150, wave=None, lab=True, A=2e5):
    """voltage to current with a transistor: vi - plus input, output - base, RE at the emitter back to the minus input, load RL between the supply and the collector"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.OA((-3.2, 1.9), "U1", up="+", vs=v, lo=0, A=A, tau=1e-12); (k.AC if wave else k.BAT)((-6.6, 2.4), (-6.6, .1), "S", wave or vi, nm="", vt=t(f"{vi:g} V") if not wave else "").gnd((-6.6, .1)).wire((-6.6, 2.4), (-4.35, 2.4))
    k.NPN((-.4, 1.9), "Q1", nm="", b=b, lab=False).wire((-1.95, 1.9), (-1.3, 1.9)).rail((-.05, 4.7), f"+{v:g} V", v, h=.4).R((-.05, 4.7), (-.05, 2.8), "RL", rl, nm="", vt=t(eng(rl, "Ω")))
    return k.wire((-.05, 1.0), (-.05, .7)).R((-.05, .7), (-.05, -1.0), "RE", re, nm="", vt=t(eng(re, "Ω"))).gnd((-.05, -1.0)).wire((-.05, .7), (-4.8, .7)).wire((-4.8, .7), (-4.8, 1.4)).wire((-4.8, 1.4), (-4.35, 1.4))
def IVC(i=1e-6, rf=1e6, lim=14, lab=True, A=2e5):
    """current to voltage: a current source at the minus input, RF back from the output. out = - i · RF (the source pulls the current out of the input: + )"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.OA((-1.7, 1.6), "U1", up="-", vs=lim, A=A, tau=1e-12).I((-5.8, 2.1), (-5.8, -.2), "S", i, nm="", vt=t(eng(i, "A")), side=-1).gnd((-5.8, -.2)).wire((-5.8, 2.1), (-3.7, 2.1)).wire((-3.7, 2.1), (-2.85, 2.1)).wire((-3.7, 2.1), (-3.7, 3.9)).R((-3.7, 3.9), (.4, 3.9), "RF", rf, nm="", vt=t(eng(rf, "Ω"))).wire((.4, 3.9), (.4, 1.6)).wire((-.45, 1.6), (.4, 1.6)).wire((.4, 1.6), (1.6, 1.6)).R((1.6, 1.6), (1.6, -.6), "RL", 2000, nm="", vt="").gnd((1.6, -.6))
    return k.wire((-2.85, 1.1), (-3.3, 1.1)).wire((-3.3, 1.1), (-3.3, .3)).gnd((-3.3, .3))
def LOG(vi=1.0, r=1e4, lab=True, lim=14, wave=None, rl=1e5):
    """log amplifier: source - R1 - minus input, a diode back from the minus input to the output"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.OA((-1.9, 1.6), "U1", up="-", vs=lim, A=2e5, tau=1e-12); (k.AC if wave else k.BAT)((-6.8, 2.1), (-6.8, -.2), "S", wave or vi, nm="", vt="").gnd((-6.8, -.2)).R((-6.8, 2.1), (-3.9, 2.1), "R1", r, nm="", vt=t(eng(r, "Ω"))).wire((-3.9, 2.1), (-3.05, 2.1))
    k.wire((-3.9, 2.1), (-3.9, 3.8)).D((-3.9, 3.8), (.3, 3.8), "D1", nm="", vt="").wire((.3, 3.8), (.3, 1.6)).wire((-.65, 1.6), (.3, 1.6)).wire((.3, 1.6), (1.5, 1.6)).R((1.5, 1.6), (1.5, -.6), "RL", rl, nm="", vt="").gnd((1.5, -.6))
    return k.wire((-3.05, 1.1), (-3.5, 1.1)).wire((-3.5, 1.1), (-3.5, .3)).gnd((-3.5, .3))
def ALOG(vi=.58, r=1e4, lab=True, lim=14):
    """antilog: source - diode - minus input, RF back"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.OA((-1.9, 1.6), "U1", up="-", vs=lim, A=2e5, tau=1e-12).BAT((-6.8, 2.1), (-6.8, -.2), "S", vi, nm="", vt="").gnd((-6.8, -.2)).D((-6.8, 2.1), (-3.9, 2.1), "D1", nm="", vt="").wire((-3.9, 2.1), (-3.05, 2.1))
    k.wire((-3.9, 2.1), (-3.9, 3.8)).R((-3.9, 3.8), (.3, 3.8), "RF", r, nm="", vt=t(eng(r, "Ω"))).wire((.3, 3.8), (.3, 1.6)).wire((-.65, 1.6), (.3, 1.6)).wire((.3, 1.6), (1.5, 1.6)).R((1.5, 1.6), (1.5, -.6), "RL", 2000, nm="", vt="").gnd((1.5, -.6))
    return k.wire((-3.05, 1.1), (-3.5, 1.1)).wire((-3.5, 1.1), (-3.5, .3)).gnd((-3.5, .3))
def CMP(va=3.0, r1=1e4, r2=1e4, v=12, wave=None, lab=True, ref=True, rl=1000, led=True, lim=14, nm=None):
    """comparator: signal at the plus input, the reference (divider r1 over r2 from the supply, or the ground) at the minus input; LED at the output"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.OA((-1.9, 2.2), "U1", up="-", vs=v if ref else lim, lo=0 if ref else -lim, A=2e5, tau=1e-12); (k.AC if wave else k.BAT)((-6.8, 1.7), (-6.8, -.6), "S", wave or va, nm="", vt=t(nm or f"{va:g} V") if not wave else "").gnd((-6.8, -.6)).wire((-6.8, 1.7), (-3.05, 1.7))
    if ref: k.rail((-7.0, 4.3), f"+{v:g} V", v, h=.4).R((-7.0, 4.3), (-4.2, 4.3), "R1", r1, nm="", vt=t(eng(r1, "Ω")), side=-1).R((-4.2, 4.3), (-1.4, 4.3), "R2", r2, nm="", vt=t(eng(r2, "Ω")), side=-1).gnd((-1.4, 4.3)).wire((-4.2, 4.3), (-4.2, 2.7)).wire((-4.2, 2.7), (-3.05, 2.7))
    else: k.wire((-3.05, 2.7), (-3.8, 2.7)).wire((-3.8, 2.7), (-3.8, 2.5)).gnd((-3.8, 2.5))
    k.wire((-.65, 2.2), (1.5, 2.2))
    if led: k.R((1.5, 2.2), (1.5, .7), "RL", rl, nm="", vt="").LED((1.5, .7), (1.5, -.7), "D1", nm="", vt="").gnd((1.5, -.7))
    else: k.R((1.5, 2.2), (1.5, -.4), "RL", 2000, nm="", vt="").gnd((1.5, -.4))
    return k
def SCH(wave=None, vi=0.0, r1=1e4, r2=5e4, lim=12, lab=True, non=False, tau=2e-7):
    """Schmitt trigger. inverting: signal at the minus input, the plus input at the divider r2 / r1 from the output. limits = +- lim · r1 / (r1 + r2)
    non: signal over r1 to the plus input, r2 from the output; limits = +- lim · r1 / r2"""
    k = Ckt(); t = lambda s: s if lab else ""; src = lambda x, y, z: (k.AC if wave else k.BAT)((x, y), (x, z), "S", wave or vi, nm="", vt="").gnd((x, z))
    k.OA((-2.6, 2.8), "U1", up="-", vs=lim, A=2e4, tau=tau).wire((-1.35, 2.8), (.2, 2.8)).wire((.2, 2.8), (1.6, 2.8)).R((1.6, 2.8), (1.6, .2), "RL", 2000, nm="", vt="").gnd((1.6, .2))
    if non:
        k.wire((-3.75, 3.3), (-4.4, 3.3)).wire((-4.4, 3.3), (-4.4, 3.1)).gnd((-4.4, 3.1)); src(-7.0, 1.2, -1.0); k.R((-7.0, 1.2), (-4.4, 1.2), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).wire((-4.4, 1.2), (-4.4, 2.3)).wire((-4.4, 2.3), (-3.75, 2.3)).R((-4.4, 1.2), (.2, 1.2), "R2", r2, nm="", vt=t(eng(r2, "Ω")), side=-1).wire((.2, 1.2), (.2, 2.8))
    else:
        src(-6.6, 3.3, 1.0); k.wire((-6.6, 3.3), (-3.75, 3.3)).wire((-3.75, 2.3), (-4.4, 2.3)).wire((-4.4, 2.3), (-4.4, 1.0)).R((-4.4, 1.0), (.2, 1.0), "R2", r2, nm="", vt=t(eng(r2, "Ω")), side=-1).wire((.2, 1.0), (.2, 2.8)).R((-4.4, 1.0), (-4.4, -1.0), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).gnd((-4.4, -1.0))
    return k
def PRH(wave=None, vi=.2, oa=True, lab=True, A=2e5, tau=1e-9):
    """precision half-wave rectifier: the diode sits inside the feedback. oa=False: only the diode"""
    k = Ckt(); (k.AC if wave else k.BAT)((-6.8, 3.1), (-6.8, .8), "S", wave or vi, nm="", vt="").gnd((-6.8, .8))
    if not oa: return k.wire((-6.8, 3.1), (-3.4, 3.1)).D((-3.4, 3.1), (-1.2, 3.1), "D1", nm="", vt="").wire((-1.2, 3.1), (1.4, 3.1)).R((1.4, 3.1), (1.4, .4), "RL", 10000, nm="", vt="").gnd((1.4, .4))
    k.wire((-6.8, 3.1), (-4.95, 3.1)).OA((-3.8, 2.6), "U1", up="+", vs=14, A=A, tau=tau).D((-2.55, 2.6), (-.5, 2.6), "D1", nm="", vt="").wire((-.5, 2.6), (1.4, 2.6)).R((1.4, 2.6), (1.4, .0), "RL", 10000, nm="", vt="").gnd((1.4, .0))
    return k.wire((-.5, 2.6), (-.5, .9)).wire((-.5, .9), (-5.4, .9)).wire((-5.4, .9), (-5.4, 2.1)).wire((-5.4, 2.1), (-4.95, 2.1))
def PRF(wave, r=1e4, lab=True, tau=1e-9):
    """precision full-wave rectifier: inverting half-wave with two diodes, then an adder (input once, half-wave twice)"""
    k = Ckt(); t = lambda s: s if lab else ""; R = lambda a, b, n, v, **q: k.R(a, b, n, v, nm="", vt=t(eng(v, "Ω")), **q)
    k.AC((-7.0, 2.0), (-7.0, -.3), "S", wave, nm="", vt="").gnd((-7.0, -.3)); R((-7.0, 2.0), (-5.3, 2.0), "R1", r); k.OA((-3.9, 1.6), "U1", up="-", k=.8, vs=14, A=2e5, tau=tau).wire((-5.3, 2.0), (-4.82, 2.0)).wire((-4.82, 1.2), (-5.1, 1.2)).wire((-5.1, 1.2), (-5.1, .6)).gnd((-5.1, .6))
    k.wire((-5.3, 2.0), (-5.3, 2.7)).D((-2.9, 2.7), (-5.3, 2.7), "D1", nm="", vt="").wire((-2.9, 2.7), (-2.9, 1.6)).D((-1.5, 1.6), (-2.9, 1.6), "D2", nm="", vt="").wire((-5.3, 2.7), (-5.3, 3.5)); R((-5.3, 3.5), (-1.5, 3.5), "R2", r); k.wire((-1.5, 3.5), (-1.5, 1.6))
    R((-1.5, 1.6), (.2, 1.6), "R3", r / 2, side=-1); k.wire((-7.0, 2.0), (-7.0, 4.4)).wire((-7.0, 4.4), (-1.5, 4.4)); R((-1.5, 4.4), (.2, 4.4), "R4", r); k.wire((.2, 4.4), (.2, 3.0)).wire((.2, 3.0), (.2, 1.6))
    k.OA((1.9, 1.2), "U2", up="-", k=.8, vs=14, A=2e5, tau=tau).wire((.2, 1.6), (.98, 1.6)).wire((.98, .8), (.6, .8)).wire((.6, .8), (.6, .2)).gnd((.6, .2)); R((.2, 3.0), (3.3, 3.0), "R5", r)
    return k.wire((3.3, 3.0), (3.3, 1.2)).wire((2.9, 1.2), (3.3, 1.2)).R((3.3, 1.2), (3.3, -.8), "RL", 2000, nm="", vt="").gnd((3.3, -.8))
def PKD(wave, c=1e-7, rl=None, sw=None, buf=True, lab=True, tau=1e-9):
    """peak detector: super diode + capacitor (sw: emptying switch, function of time; rl: load straight at the capacitor when buf=False)"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.AC((-7.1, 3.1), (-7.1, .8), "S", wave, nm="", vt="").gnd((-7.1, .8)).wire((-7.1, 3.1), (-5.95, 3.1)).OA((-4.8, 2.6), "U1", up="+", vs=14, A=2e5, tau=tau).D((-3.55, 2.6), (-2.0, 2.6), "D1", nm="", vt="")
    k.wire((-2.0, 2.6), (-2.0, 4.2)).wire((-2.0, 4.2), (-6.3, 4.2)).wire((-6.3, 4.2), (-6.3, 2.1)).wire((-6.3, 2.1), (-5.95, 2.1)).C((-2.0, 2.6), (-2.0, .2), "C1", c, nm="", vt=t(f"{c * 1e9:g} nF" if c < 1e-6 else f"{c * 1e6:g} µF"), side=-1).gnd((-2.0, .2)); x = -2.0
    if sw: k.wire((x, 2.6), (-.7, 2.6)).SW((-.7, 2.6), (-.7, .2), "SW", sw, lab=False).gnd((-.7, .2)); x = -.7
    if not buf: return k.wire((x, 2.6), (1.0, 2.6)).R((1.0, 2.6), (1.0, .2), "RL", rl or 1e7, nm="", vt=t(eng(rl or 1e7, "Ω"))).gnd((1.0, .2))
    return k.wire((x, 2.6), (.2, 2.6)).OA((1.2, 2.2), "U2", up="+", k=.8, vs=14, A=2e5, tau=tau).wire((.2, 2.6), (.28, 2.6)).wire((.28, 1.8), (.0, 1.8)).wire((.0, 1.8), (.0, 1.0)).wire((.0, 1.0), (2.6, 1.0)).wire((2.6, 1.0), (2.6, 2.2)).wire((2.2, 2.2), (2.6, 2.2)).R((2.6, 1.0), (2.6, -.9), "RL", 10000, nm="", vt="").gnd((2.6, -.9))
def SAH(wave, sw, c=1e-8, lab=True, tau=1e-9):
    """sample and hold: buffer - switch - capacitor - buffer"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.AC((-7.1, 3.0), (-7.1, .8), "S", wave, nm="", vt="").gnd((-7.1, .8)).wire((-7.1, 3.0), (-5.92, 3.0)).OA((-5.0, 2.6), "U1", up="+", k=.8, vs=14, A=2e5, tau=tau).wire((-5.92, 2.2), (-6.2, 2.2)).wire((-6.2, 2.2), (-6.2, 1.4)).wire((-6.2, 1.4), (-3.7, 1.4)).wire((-3.7, 1.4), (-3.7, 2.6)).wire((-4.0, 2.6), (-3.7, 2.6))
    k.SW((-3.7, 2.6), (-1.6, 2.6), "SW", sw, lab=False).C((-1.6, 2.6), (-1.6, .2), "C1", c, nm="", vt=t(f"{c * 1e9:g} nF"), side=-1).gnd((-1.6, .2)).wire((-1.6, 2.6), (.08, 2.6)).OA((1.0, 2.2), "U2", up="+", k=.8, vs=14, A=2e5, tau=tau)
    return k.wire((.08, 1.8), (-.2, 1.8)).wire((-.2, 1.8), (-.2, 1.0)).wire((-.2, 1.0), (2.4, 1.0)).wire((2.4, 1.0), (2.4, 2.2)).wire((2.0, 2.2), (2.4, 2.2)).R((2.4, 1.0), (2.4, -.9), "RL", 10000, nm="", vt="").gnd((2.4, -.9))
def AF1(wave, hp=False, r=1e4, c=16e-9, rf=0, rg=0, rl=2000, buf=True, lab=True, tau=1e-9):
    """first-order active filter: RC (hp: CR) in front of a follower / non-inverting amplifier. buf=False: the RC straight at the load"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = t(f"{c * 1e9:g} nF")
    k.AC((-7.0, 2.9), (-7.0, .6), "S", wave, nm="", vt="").gnd((-7.0, .6))
    if hp: k.C((-7.0, 2.9), (-4.4, 2.9), "C1", c, nm="", vt=cu).R((-4.4, 2.9), (-4.4, .6), "R1", r, nm="", vt=t(eng(r, "Ω")), side=-1).gnd((-4.4, .6))
    else: k.R((-7.0, 2.9), (-4.4, 2.9), "R1", r, nm="", vt=t(eng(r, "Ω"))).C((-4.4, 2.9), (-4.4, .6), "C1", c, nm="", vt=cu, side=-1).gnd((-4.4, .6))
    if not buf: return k.wire((-4.4, 2.9), (1.6, 2.9)).R((1.6, 2.9), (1.6, .6), "RL", rl, nm="", vt=t(eng(rl, "Ω"))).gnd((1.6, .6))
    k.wire((-4.4, 2.9), (-2.95, 2.9)).OA((-1.8, 2.4), "U1", up="+", vs=14, A=2e5, tau=tau).wire((-.55, 2.4), (.3, 2.4)).wire((.3, 2.4), (1.9, 2.4)).R((1.9, 2.4), (1.9, -.2), "RL", rl, nm="", vt=t(eng(rl, "Ω"))).gnd((1.9, -.2)).wire((-2.95, 1.9), (-3.3, 1.9)).wire((-3.3, 1.9), (-3.3, .8))
    if rf: return k.R((-3.3, .8), (.3, .8), "RF", rf, nm="", vt=t(eng(rf, "Ω")), side=-1).wire((.3, .8), (.3, 2.4)).R((-3.3, .8), (-3.3, -1.0), "RG", rg, nm="", vt=t(eng(rg, "Ω"))).gnd((-3.3, -1.0))
    return k.wire((-3.3, .8), (.3, .8)).wire((.3, .8), (.3, 2.4))
def SKF(wave, hp=False, r=1e4, c1=22e-9, c2=11e-9, lab=True, tau=1e-9):
    """second-order Sallen-Key filter, follower. low: R - R, C1 back from the output, C2 to ground. hp: C - C, R1 back from the output, R2 = 2 R1 to ground"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = lambda c: t(f"{c * 1e9:g} nF")
    k.AC((-7.2, 2.5), (-7.2, .4), "S", wave, nm="", vt="").gnd((-7.2, .4))
    if hp: k.C((-7.2, 2.5), (-5.5, 2.5), "C1", c1, nm="", vt=cu(c1), side=-1).C((-5.5, 2.5), (-3.3, 2.5), "C2", c1, nm="", vt=cu(c1), side=-1).R((-5.5, 3.95), (.6, 3.95), "R1", r, nm="", vt=t(eng(r, "Ω"))).R((-3.3, 2.5), (-3.3, .4), "R2", 2 * r, nm="", vt=t(eng(2 * r, "Ω")), side=-1).gnd((-3.3, .4))
    else: k.R((-7.2, 2.5), (-5.5, 2.5), "R1", r, nm="", vt=t(eng(r, "Ω"))).R((-5.5, 2.5), (-3.3, 2.5), "R2", r, nm="", vt=t(eng(r, "Ω"))).C((-5.5, 3.95), (.6, 3.95), "C1", c1, nm="", vt=cu(c1)).C((-3.3, 2.5), (-3.3, .4), "C2", c2, nm="", vt=cu(c2), side=-1).gnd((-3.3, .4))
    return k.wire((-5.5, 2.5), (-5.5, 3.95)).wire((.6, 3.95), (.6, 2.0)).wire((-3.3, 2.5), (-2.35, 2.5)).OA((-1.2, 2.0), "U1", up="+", vs=14, A=2e5, tau=tau).wire((.05, 2.0), (.6, 2.0)).wire((.6, 2.0), (2.0, 2.0)).R((2.0, 2.0), (2.0, -.4), "RL", 2000, nm="", vt="").gnd((2.0, -.4)).wire((-2.35, 1.5), (-2.6, 1.5)).wire((-2.6, 1.5), (-2.6, .5)).wire((-2.6, .5), (.6, .5)).wire((.6, .5), (.6, 2.0))
def BPF(wave, f0=1000, q=5, g=1, c=1e-8, lab=True, tau=1e-9):
    """band-pass with one op-amp (multiple feedback), centre f0, sharpness q, gain -g"""
    k = Ckt(); t = lambda s: s if lab else ""; r2 = q / (math.pi * f0 * c); r1 = r2 / (2 * g); r3 = r1 / (2 * q * q / g - 1); ro = lambda r: t(f"{r / 1000:.3g} kΩ"); cu = t(f"{c * 1e9:g} nF"); k.vals_ = (r1, r2, r3)
    k.AC((-7.2, 2.4), (-7.2, .3), "S", wave, nm="", vt="").gnd((-7.2, .3)).R((-7.2, 2.4), (-5.2, 2.4), "R1", r1, nm="", vt=ro(r1)).R((-5.2, 2.4), (-5.2, .3), "R3", r3, nm="", vt=ro(r3)).gnd((-5.2, .3)).C((-5.2, 2.4), (-3.2, 2.4), "C1", c, nm="", vt=cu)
    k.wire((-5.2, 2.4), (-5.2, 4.4)).C((-5.2, 4.4), (.7, 4.4), "C2", c, nm="", vt="").wire((-3.2, 2.4), (-3.2, 3.3)).R((-3.2, 3.3), (.7, 3.3), "R2", r2, nm="", vt=ro(r2)).wire((.7, 4.4), (.7, 3.3)).wire((.7, 3.3), (.7, 1.9))
    return k.wire((-3.2, 2.4), (-2.35, 2.4)).OA((-1.2, 1.9), "U1", up="-", vs=14, A=2e5, tau=tau).wire((.05, 1.9), (.7, 1.9)).wire((.7, 1.9), (2.1, 1.9)).R((2.1, 1.9), (2.1, -.5), "RL", 2000, nm="", vt="").gnd((2.1, -.5)).wire((-2.35, 1.4), (-2.7, 1.4)).wire((-2.7, 1.4), (-2.7, .7)).gnd((-2.7, .7))
def TWT(wave, r=1e4, c=16e-9, lab=True, tau=1e-9):
    """twin-T notch and a follower: R R with 2C to the ground, C C with R/2 to the ground"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = lambda q: t(f"{q * 1e9:g} nF")
    k.AC((-7.2, 2.4), (-7.2, .4), "S", wave, nm="", vt="").gnd((-7.2, .4)).wire((-7.2, 2.4), (-6.2, 2.4)).wire((-6.2, 2.4), (-6.2, 3.9)).wire((-6.2, 2.4), (-6.2, 1.2))
    k.R((-6.2, 3.9), (-4.4, 3.9), "R1", r, nm="", vt=t(eng(r, "Ω"))).R((-4.4, 3.9), (-2.4, 3.9), "R2", r, nm="", vt=t(eng(r, "Ω"))).C((-4.4, 3.9), (-4.4, 2.1), "C3", 2 * c, nm="", vt=cu(2 * c), side=1).gnd((-4.4, 2.1))
    k.C((-6.2, 1.2), (-4.4, 1.2), "C1", c, nm="", vt=cu(c)).C((-4.4, 1.2), (-2.4, 1.2), "C2", c, nm="", vt=cu(c)).R((-4.4, 1.2), (-4.4, -.8), "R3", r / 2, nm="", vt=t(eng(r / 2, "Ω"))).gnd((-4.4, -.8)).wire((-2.4, 3.9), (-2.4, 2.4)).wire((-2.4, 1.2), (-2.4, 2.4))
    return k.wire((-2.4, 2.4), (-1.35, 2.4)).OA((-.2, 1.9), "U1", up="+", vs=14, A=2e5, tau=tau).wire((-1.35, 1.4), (-1.6, 1.4)).wire((-1.6, 1.4), (-1.6, .3)).wire((-1.6, .3), (1.5, .3)).wire((1.5, .3), (1.5, 1.9)).wire((1.05, 1.9), (1.5, 1.9)).wire((1.5, 1.9), (2.4, 1.9)).R((2.4, 1.9), (2.4, -.4), "RL", 2000, nm="", vt="").gnd((2.4, -.4))
def APF(wave, r=1e4, c=16e-9, r1=1e4, lab=True, tau=1e-9):
    """first-order all-pass: height stays, phase moves (90 degrees late at the corner)"""
    k = Ckt(); t = lambda s: s if lab else ""
    k.AC((-7.1, 2.6), (-7.1, .4), "S", wave, nm="", vt="").gnd((-7.1, .4)).wire((-7.1, 2.6), (-5.9, 2.6)).R((-5.9, 2.6), (-3.7, 2.6), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).wire((-3.7, 2.6), (-2.75, 2.6)).wire((-3.7, 2.6), (-3.7, 4.0)).R((-3.7, 4.0), (.4, 4.0), "R2", r1, nm="", vt=t(eng(r1, "Ω"))).wire((.4, 4.0), (.4, 2.1))
    k.wire((-5.9, 2.6), (-5.9, 1.6)).R((-5.9, 1.6), (-3.7, 1.6), "R3", r, nm="", vt=t(eng(r, "Ω")), side=-1).wire((-3.7, 1.6), (-2.75, 1.6)).C((-3.7, 1.6), (-3.7, -.4), "C1", c, nm="", vt=t(f"{c * 1e9:g} nF")).gnd((-3.7, -.4))
    return k.OA((-1.6, 2.1), "U1", up="-", vs=14, A=2e5, tau=tau).wire((-.35, 2.1), (.4, 2.1)).wire((.4, 2.1), (1.9, 2.1)).R((1.9, 2.1), (1.9, -.3), "RL", 2000, nm="", vt="").gnd((1.9, -.3))
import cmath
def LPB(kind="bu", n=4, rip=1.0):
    """low-pass prototype, corner 1 rad/s: list of (w0, Q) pairs (even n) for bu(tterworth), ch(ebyshev, rip dB), be(ssel, n = 4, corner at 71 %)"""
    if kind == "be": return [(1.4302, .5219), (1.6034, .8055)]
    e = math.sqrt(10 ** (rip / 10) - 1); a = math.asinh(1 / e) / n if kind == "ch" else None; o = []
    for i in range(n // 2):
        th = math.pi * (2 * i + 1) / (2 * n); p = complex(-math.sin(th), math.cos(th)) if a is None else complex(-math.sinh(a) * math.sin(th), math.cosh(a) * math.cos(th)); o.append((abs(p), abs(p) / (-2 * p.real)))
    return o
def LPM(ps, x): return math.prod(1 / math.sqrt((1 - (x / w) ** 2) ** 2 + (x / w / q) ** 2) for w, q in ps)
def LPS(ps, T, n, u=lambda t: 1.0, sub=20):
    """time response of the cascade to u(t), n+1 points"""
    dt = T / n / sub; st = [[0.0, 0.0] for _ in ps]; o = [0.0]
    for i in range(n * sub):
        v = u(i * dt)
        for s, (w, q) in zip(st, ps): s[1] += dt * (w * w * (v - s[0]) - w / q * s[1]); s[0] += dt * s[1]; v = s[0]
        if (i + 1) % sub == 0: o.append(v)
    return o
def TANK(v=10.0, l=1e-3, c=1e-6, r=0.0, lab=True):
    """capacitor and coil as a ring, r: resistance of the wire (start with ic C1 = v)"""
    k = Ckt(); t = lambda s: s if lab else ""; k.C((-6.0, 3.6), (-6.0, .4), "C1", c, nm="", vt=t(f"{c * 1e6:g} µF" if c >= 1e-7 else f"{c * 1e12:g} pF"), side=-1)
    if r: k.R((-6.0, 3.6), (-2.0, 3.6), "RW", r, nm="", vt=t(f"{r:g} Ω"))
    else: k.wire((-6.0, 3.6), (-2.0, 3.6))
    return k.L((-2.0, 3.6), (-2.0, .4), "L1", l, nm="", vt=t(f"{l * 1e3:g} mH" if l >= 1e-3 else f"{l * 1e6:g} µH")).wire((-2.0, .4), (-6.0, .4)).gnd((-4.0, .4))
def LCO(kind="hartley", a=1e-4, b=1e-5, c=2.3e-10, v=9, re=1000, r1=47e3, r2=1e4, rp=1e4, lab=True, cs=None, rt=100, cb=1e-9, ce=1e-8, kick=.05, xt=False):
    """one-transistor LC oscillator, common emitter, tap of the tank at the ground. hartley: a, b = L1 (collector side), L2 (base side), c = C. colpitts: a, b = C1, C2, c = L (cs: clapp capacitor in line with L).
    rp: load of the tank; rt: resistor in line with CE (limits the gain)"""
    k = Ckt(); t = lambda s: s if lab else ""; fc = lambda q: t(f"{q * 1e9:g} nF" if q >= 1e-9 else f"{q * 1e12:g} pF"); fl = lambda q: t(f"{q * 1e6:.3g} µH")
    k.rail((-4.4, 4.5), f"+{v:g} V", lambda t: v + (kick if t > 0 else 0), h=.4).wire((-4.4, 4.5), (-5.4, 4.5)).wire((-4.4, 4.5), (-3.25, 4.5)).L((-3.25, 4.5), (-3.25, 2.9), "LC", 2e-3, nm="", vt="").wire((-3.25, 2.9), (-3.25, 2.5)).NPN((-3.6, 1.6), "Q1", nm="", b=100).wire((-5.4, 1.6), (-4.5, 1.6))
    k.R((-5.4, 4.5), (-5.4, 1.6), "R1", r1, nm="", vt="").R((-5.4, 1.6), (-5.4, -.5), "R2", r2, nm="", vt="").gnd((-5.4, -.5)).R((-3.25, .7), (-3.25, -.6), "RE", re, nm="", vt="").gnd((-3.25, -.6))
    (k.R((-3.25, .7), (-1.9, .7), "RT", rt, nm="", vt="") if rt else k.wire((-3.25, .7), (-1.9, .7))).C((-1.9, .7), (-1.9, -.6), "CE", ce, nm="", vt="").gnd((-1.9, -.6))
    k.C((-3.25, 2.9), (-.9, 2.9), "CC", 1e-8, nm="", vt="").wire((-.9, 2.9), (-.3, 2.9)).wire((-.3, 2.9), (-.3, 3.6)); P = k.L if kind == "hartley" else k.C; f = fl if kind == "hartley" else fc
    P((-.3, 3.6), (-.3, 1.7), "T1", a, nm="", vt=f(a)); P((-.3, 1.7), (-.3, -.2), "T2", b, nm="", vt=f(b)); k.wire((-.3, 1.7), (.6, 1.7)).gnd((.6, 1.7)); X = 2.3 if cs or xt else 1.9
    k.wire((-.3, 3.6), (X, 3.6)).wire((X, -.2), (-.3, -.2))
    if kind == "hartley": k.C((X, 3.6), (X, -.2), "T3", c, nm="", vt=fc(c))
    elif cs: k.C((X, 3.6), (X, 1.7), "CS", cs, nm="", vt=fc(cs)).L((X, 1.7), (X, -.2), "T3", c, nm="", vt=fl(c))
    else: k.L((X, 3.6), (X, -.2), "T3", c, nm="", vt="" if xt else fl(c))
    return k.wire((-.3, -.2), (-.3, -1.5)).wire((-.3, -1.5), (-6.7, -1.5)).wire((-6.7, -1.5), (-6.7, 1.6)).C((-6.7, 1.6), (-5.4, 1.6), "CB", cb, nm="", vt="")
def PSO(r=1e4, c=1e-8, rf=3e5, lim=10, A=2e5, lab=True, r1=None, rows=3):
    """RC phase shift oscillator: three times C in line and R to the ground (the last R is the input resistor of the op-amp), RF back"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = f"{c * 1e9:g} nF"; y = 2.5
    k.C((-6.9, y), (-5.4, y), "C1", c, nm="", vt=t(cu)).R((-5.4, y), (-5.4, .4), "R1", r, nm="", vt="").gnd((-5.4, .4)).C((-5.4, y), (-3.9, y), "C2", c, nm="", vt=t(cu)).R((-3.9, y), (-3.9, .4), "R2", r, nm="", vt="").gnd((-3.9, .4)).C((-3.9, y), (-2.5, y), "C3", c, nm="", vt=t(cu)).R((-2.5, y), (-1.0, y), "R3", r1 or r, nm="", vt=t("3 × " + eng(r, "Ω")), side=-1)
    k.OA((.5, 2.0), "U1", up="-", vs=lim, A=A, tau=1e-12).wire((-1.0, y), (-.65, y)).wire((-1.0, y), (-1.0, 4.1)).R((-1.0, 4.1), (2.3, 4.1), "RF", rf, nm="", vt=t(eng(rf, "Ω"))).wire((2.3, 4.1), (2.3, 2.0)).wire((1.75, 2.0), (2.3, 2.0)).wire((-.65, 1.5), (-1.0, 1.5)).wire((-1.0, 1.5), (-1.0, .7)).gnd((-1.0, .7))
    return k.wire((2.3, 2.0), (2.3, -1.2)).wire((2.3, -1.2), (-6.9, -1.2)).wire((-6.9, -1.2), (-6.9, y))
def WIE(r=1e4, c=1e-8, rf=2.2e4, rg=1e4, rd=None, lim=10, A=2e5, lab=True):
    """Wien bridge oscillator: C and R in line from the output to the plus input, R and C side by side to the ground, RF and RG set the gain.
    rd: a part of the way back with two diodes beside it (keeps the height steady)"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = t(f"{c * 1e9:g} nF"); ru = t(eng(r, "Ω")); O = 2.2
    k.OA((0, 2.0), "U1", up="+", vs=lim, A=A, tau=1e-12).wire((1.25, 2.0), (O, 2.0)).wire((O, 2.0), (O, 4.2)).C((O, 4.2), (.2, 4.2), "C1", c, nm="", vt=cu).R((.2, 4.2), (-2.4, 4.2), "R1", r, nm="", vt=ru).wire((-2.4, 4.2), (-2.4, 2.5)).wire((-2.4, 2.5), (-1.15, 2.5))
    k.wire((-2.4, 2.5), (-4.0, 2.5)).R((-4.0, 2.5), (-4.0, .3), "R2", r, nm="", vt=ru).gnd((-4.0, .3)).wire((-4.0, 2.5), (-5.8, 2.5)).C((-5.8, 2.5), (-5.8, .3), "C2", c, nm="", vt=cu, side=-1).gnd((-5.8, .3))
    k.wire((-1.15, 1.5), (-1.7, 1.5)).wire((-1.7, 1.5), (-1.7, 0)).R((-1.7, 0), (-1.7, -1.5), "RG", rg, nm="", vt=t(eng(rg, "Ω")), side=-1).gnd((-1.7, -1.5))
    if rd: k.R((-1.7, 0), (.2, 0), "RF", rf, nm="", vt=t(eng(rf, "Ω"))).R((.2, 0), (O, 0), "RD", rd, nm="", vt=t(eng(rd, "Ω"))).wire((.2, 0), (.2, -1.45)).wire((O, 0), (O, -1.45)).D((.2, -.75), (O, -.75), "D1", nm="", vt="").D((O, -1.45), (.2, -1.45), "D2", nm="", vt="")
    else: k.R((-1.7, 0), (O, 0), "RF", rf, nm="", vt=t(eng(rf, "Ω")))
    return k.wire((O, 0), (O, 2.0))
def NRO(rn=900, rp=1000, l=1e-2, c=1e-6, lim=10, A=2e5, lab=True):
    """tank (L, C and its loss RP side by side) with a negative resistance from an op-amp: -RN (the two lower resistors are equal)"""
    k = Ckt(); t = lambda s: s if lab else ""; O = 2.6; y = 2.5
    k.wire((-6.05, y), (-4.98, y)).wire((-4.98, y), (-3.3, y)).wire((-3.3, y), (-2.0, y)).wire((-2.0, y), (-.75, y)).L((-6.05, y), (-6.05, .2), "L1", l, nm="", vt=t(f"{l * 1e3:g} mH"), side=-1).gnd((-6.05, .2)).C((-4.98, y), (-4.98, .2), "C1", c, nm="", vt=t(f"{c * 1e6:g} µF")).gnd((-4.98, .2)).R((-3.3, y), (-3.3, .2), "RP", rp, nm="", vt=t(eng(rp, "Ω"))).gnd((-3.3, .2))
    k.OA((.4, 2.0), "U1", up="+", vs=lim, A=A, tau=1e-12).wire((1.65, 2.0), (O, 2.0)).wire((O, 2.0), (O, 4.0)).R((O, 4.0), (-2.0, 4.0), "RN", rn, nm="", vt=t(eng(rn, "Ω"))).wire((-2.0, 4.0), (-2.0, y))
    return k.wire((-.75, 1.5), (-1.2, 1.5)).wire((-1.2, 1.5), (-1.2, 0)).R((-1.2, 0), (-1.2, -1.5), "R2", 1e4, nm="", vt="").gnd((-1.2, -1.5)).R((-1.2, 0), (O, 0), "R1", 1e4, nm="", vt="").wire((O, 0), (O, 2.0))
def MVB(ra=1e4, rb=1e4, ca=1e-5, cb=1e-5, rc=1000, v=5, kind="astable", lab=True, led=False, src=None):
    """two transistors that switch each other. astable: CA from collector 1 to base 2 (RB2 = rb fills it), CB from collector 2 to base 1 (RB1 = ra).
    monostable: resistor from collector 2 to base 1, trigger at base 2 (src); bistable: two resistors, triggers"""
    k = Ckt(); k.cst = 1e-10; t = lambda s: s if lab else ""; Y = 4.4; cu = lambda q: t(f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF"); ro = lambda q: t(eng(q, "Ω"))
    A, B, P, Q = -6.4, 1.4, -4.1, -.9     # collectors at A, B; the base resistors come down at P (goes to base 2) and Q (goes to base 1)
    k.rail((A, Y), f"+{v:g} V", v, h=.42); [k.wire(a, b) for a, b in ([((A, Y), (P, Y)), ((P, Y), (Q, Y)), ((Q, Y), (B, Y))] if ca else [((A, Y), (B, Y))])]
    [k.R((x, Y), (x, 3.45), n, rc, nm="", vt="").LED((x, 3.45), (x, 2.5), m, nm="", vt="", col=u) if led else k.R((x, Y), (x, 2.9), n, rc, nm="", vt="").wire((x, 2.9), (x, 2.5)) for x, n, m, u in ((A, "RC1", "L1", "red"), (B, "RC2", "L2", "bin"))]
    k.wire((A, 2.5), (A, .4)).wire((B, 2.5), (B, .4))
    k.NPN((A + .35, -.5), "Q1", nm="Q1", fl=-1, b=100, lx=A - .75).NPN((B - .35, -.5), "Q2", nm="Q2", b=100, lx=B + .75).gnd((A, -1.4)).gnd((B, -1.4))
    k.wire((A + 1.25, -.5), (-4.4, -.5)).wire((B - 1.25, -.5), (-.6, -.5))
    return k, (A, B, P, Q, Y, cu, ro)
def AST(ra=1e4, rb=1e4, ca=1e-5, cb=1e-5, rc=1000, v=5, lab=True, led=False):
    k, (A, B, P, Q, Y, cu, ro) = MVB(ra, rb, ca, cb, rc, v, lab=lab, led=led)
    k.C((A, 2.5), (P, 2.5), "CA", ca, nm="", vt=cu(ca), side=-1).C((B, 2.5), (Q, 2.5), "CB", cb, nm="", vt=cu(cb), side=-1).R((P, Y), (P, 2.5), "RB2", rb, nm="", vt=ro(rb), side=-1).R((Q, Y), (Q, 2.5), "RB1", ra, nm="", vt=ro(ra))
    return k.wire((P, 2.5), (-.6, -.5)).wire((Q, 2.5), (-4.4, -.5))
def MNO(rb=4.7e4, ca=1e-5, rc=1000, r=1e4, v=5, press=None, lab=True, led=False):
    """monostable: Q2 is on at rest (RB2 = rb). The button (press: function of time) pulls collector 1 to the ground; Q2 is off while CA climbs back through rb"""
    k, (A, B, P, Q, Y, cu, ro) = MVB(rb, rb, ca, ca, rc, v, lab=lab, led=led)
    k.C((A, 2.5), (P, 2.5), "CA", ca, nm="", vt=cu(ca), side=-1).R((Q, 2.5), (B, 2.5), "RF", r, nm="", vt=ro(r)).R((P, Y), (P, 2.5), "RB2", rb, nm="", vt=ro(rb), side=-1)
    k.wire((A, 1.3), (-7.6, 1.3)).SW((-7.6, 1.3), (-7.6, -.9), "S", press or 0, nm="", vt="").gnd((-7.6, -.9))
    return k.wire((P, 2.5), (-.6, -.5)).wire((Q, 2.5), (-4.4, -.5))
def BIS(r=1e4, rc=1000, v=5, p1=None, p2=None, lab=True, led=False):
    """bistable: two transistors, each base gets its current from the other collector. Buttons p1, p2 pull collector 1 or 2 to the ground"""
    k, (A, B, P, Q, Y, cu, ro) = MVB(r, r, 0, 0, rc, v, lab=lab, led=led)
    k.R((A, 2.5), (P, 2.5), "R1", r, nm="", vt=ro(r)).R((Q, 2.5), (B, 2.5), "R2", r, nm="", vt=ro(r))
    k.wire((A, 1.3), (-7.6, 1.3)).SW((-7.6, 1.3), (-7.6, -.9), "S1", p1 or 0, nm="", vt="").gnd((-7.6, -.9)).wire((B, 1.3), (2.7, 1.3)).SW((2.7, 1.3), (2.7, -.9), "S2", p2 or 0, nm="", vt="").gnd((2.7, -.9))
    return k.wire((P, 2.5), (-.6, -.5)).wire((Q, 2.5), (-4.4, -.5))
def SWP(cc=False, v=12, r=1e4, re=1500, r1=2200, r2=1e4, c=1e-7, rb=1000, drive=None, lab=True, half=.8e-3, back=.2e-3):
    """sweep: a resistor or (cc) a transistor as current source fills C, Q2 empties it when its base is driven. V(C) = ramp"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = f"{c * 1e6:g} µF" if c >= .9e-7 else f"{c * 1e9:g} nF"; X = -1.6; T_ = half + back
    drive = drive or (lambda s: 5 if (s % T_) > half else 0)
    k.rail((X, 4.4), f"+{v:g} V", v, h=.4)
    if cc:
        k.R((X, 4.4), (X, 3.7), "RE", re, nm="", vt=t(eng(re, "Ω"))).PNP((X - .35, 2.8), "Q1", nm="Q1", b=100, lx=X + .8).wire((X, 1.9), (X, 1.5))
        k.wire((X, 4.4), (-4.4, 4.4)).R((-4.4, 4.4), (-4.4, 2.8), "R1", r1, nm="", vt=t(eng(r1, "Ω")), side=-1).R((-4.4, 2.8), (-4.4, 1.5), "R2", r2, nm="", vt=t(eng(r2, "Ω")), side=-1).gnd((-4.4, 1.5)).wire((-4.4, 2.8), (X - 1.25, 2.8))
    else: k.R((X, 4.4), (X, 1.5), "R", r, nm="", vt=t(eng(r, "Ω")))
    k.wire((X, 1.5), (1.4, 1.5)).C((1.4, 1.5), (1.4, -1.0), "C", c, nm="", vt=t(cu)).gnd((1.4, -1.0)).wire((X, 1.5), (X, 1.2)).NPN((X - .35, .3), "Q2", nm="Q2", b=100, lx=X + .8).wire((X, -.6), (X, -1.0)).gnd((X, -1.0))
    return k.R((-5.0, .3), (X - 1.25, .3), "RB", rb, nm="", vt="").rail((-5.0, .3), "", drive, up=0)
def BTS(v=12, r=1e4, c=1e-7, cb=1e-5, re=4700, drive=None, lab=True, half=.8e-3, back=.2e-3):
    """bootstrap sweep: D - P - R - A (C to the ground, Q2 empties it), Q3 follows A and lifts P through CB. V(C) = ramp, V(CB.1) = P"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = lambda q: f"{q * 1e6:g} µF"; T_ = half + back; A = -4.6; drive = drive or (lambda s: 5 if (s % T_) > half else 0)
    k.rail((A, 4.5), f"+{v:g} V", v, h=.4).D((A, 4.5), (A, 3.4), "D", nm="").R((A, 3.4), (A, 1.4), "R", r, nm="", vt=t(eng(r, "Ω")), side=-1).wire((A, 1.4), (A, 1.0)).NPN((A - .35, .1), "Q2", nm="Q2", b=100, lx=A + .75).wire((A, -.8), (A, -1.0)).gnd((A, -1.0))
    k.R((-7.4, .1), (A - 1.25, .1), "RB", 1000, nm="", vt="").rail((-7.4, .1), "", drive, up=0)
    k.wire((A, 1.4), (-2.6, 1.4)).C((-2.6, 1.4), (-2.6, -1.0), "C", c, nm="", vt=t(cu(c))).gnd((-2.6, -1.0)).wire((-2.6, 1.4), (-.75, 1.4)).NPN((.15, 1.4), "Q3", nm="Q3", b=100, lx=1.25).rail((.5, 2.3), f"+{v:g} V", v, h=.38)
    k.R((.5, .5), (.5, -1.0), "RE", re, nm="", vt=t(eng(re, "Ω")), side=-1).gnd((.5, -1.0))
    return k.wire((A, 3.4), (-2.4, 3.4)).C((-2.4, 3.4), (-.4, 3.4), "CB", cb, nm="", vt=t(cu(cb))).wire((-.4, 3.4), (2.2, 3.4)).wire((2.2, 3.4), (2.2, .5)).wire((2.2, .5), (.5, .5))
def UJO(v=12, r=1e4, c=1e-7, r2=470, r1=47, eta=.6, lab=True, sync=None):
    """UJT relaxation oscillator. V(C) = the saw at the emitter, V(R1) = short pulses at base 1. sync: function, voltage of an own rail for base 2"""
    k = Ckt(); t = lambda s: s if lab else ""; cu = f"{c * 1e6:g} µF" if c >= .9e-7 else f"{c * 1e9:g} nF"; X = -1.4
    k.rail((-4.6, 4.4), f"+{v:g} V", v, h=.4).R((-4.6, 4.4), (-4.6, 1.6), "R", r, nm="", vt=t(eng(r, "Ω")), side=-1).C((-4.6, 1.6), (-4.6, -1.0), "C", c, nm="", vt=t(cu), side=-1).gnd((-4.6, -1.0)).wire((-4.6, 1.6), (X - 1.25, 1.6))
    k.UJT((X - .35, 1.6), "Q1", nm="UJT", eta=eta, lx=X + .85);  k.wire((-4.6, 4.4), (X, 4.4)) if not sync else k.rail((X, 4.4), "sync", sync, h=.4); k.R((X, 4.4), (X, 2.5), "R2", r2, nm="", vt=t(eng(r2, "Ω")))
    return k.R((X, .7), (X, -1.0), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).gnd((X, -1.0))
def BLO(v=1.5, rb=2200, lm=1e-4, n=1.0, load="LED", b=100, vf=3.0, lab=True, turn=-1):
    """blocking oscillator: Q1 with a transformer, primary (LM, right) in the collector, feedback winding (n : 1) turned around, to the base. V(Q1.2) = collector, I(LM) = magnet current"""
    k = Ckt(); k.cst = 3e-10; k.dry = [("Q1", 0), ("T1", 0)]; t = lambda s: s if lab else ""; T, G = 4.6, -.9
    k.BAT((-6.0, T), (-6.0, G), "V", v, nm="", vt=f"{v:g} V").wire((-6.0, T), (-4.6, T)).wire((-4.6, T), (.15, T)).wire((.15, T), (.15, 3.95)).wire((-4.6, T), (-4.6, 3.6)).R((-4.6, 3.6), (-2.0, 3.6), "RB", rb, nm="", vt=t(eng(rb, "Ω")), side=-1).wire((-2.0, 3.6), (-2.0, 3.95)).wire((-2.0, 3.95), (-1.35, 3.95))
    k.TR((-.6, 3.0), "T1", turn / n).L((.15, 3.95), (.15, 2.05), "LM", lm, nm="", vt="", hid=1).wire((-1.35, 2.05), (-1.35, .6)).wire((-1.35, .6), (-1.1, .6)).NPN((-.2, .6), "Q1", nm="Q1", b=b, lx=.95).wire((.15, 2.05), (.15, 1.7)).wire((.15, 1.7), (.15, 1.5)).wire((.15, -.3), (.15, G))
    k.wire((.15, 1.7), (2.3, 1.7)).LED((2.3, 1.7), (2.3, G), "D1", nm="", vt="", vf=vf, col="white") if load == "LED" else load(k)
    return k.wire((-6.0, G), (.15, G)).wire((.15, G), (2.3, G))
def GT1(wave, gate, kind="diode", r=1e4, rl=1e4, lab=True):
    """sampling gate. diode: one diode in series, the gate voltage comes over RG. shunt: resistor in series, NMOS to the ground. mos: NMOS in series"""
    k = Ckt(); t = lambda s: s if lab else ""; Y = 2.6
    k.AC((-7.0, Y), (-7.0, -.6), "S", wave, nm="", vt="").gnd((-7.0, -.6)).R((1.8, Y), (1.8, -.6), "RL", rl, nm="", vt=t(eng(rl, "Ω"))).gnd((1.8, -.6))
    if kind == "diode": k.R((-7.0, Y), (-3.4, Y), "RS", r, nm="", vt=t(eng(r, "Ω"))).D((-3.4, Y), (-.6, Y), "D1", nm="").wire((-.6, Y), (1.8, Y)).R((-3.4, Y), (-3.4, .4), "RG", r, nm="", vt=t(eng(r, "Ω")), side=-1).rail((-3.4, .4), "gate", gate, up=0, h=.44)
    elif kind == "shunt": k.R((-7.0, Y), (-3.4, Y), "RS", r, nm="", vt=t(eng(r, "Ω"))).wire((-3.4, Y), (-1.0, Y)).wire((-1.0, Y), (1.8, Y)).wire((-1.0, Y), (-1.0, 1.9)).NMOS((-1.35, 1.0), "Q1", nm="", ron=20, vt=2).wire((-1.0, .1), (-1.0, -.6)).gnd((-1.0, -.6)).wire((-2.25, 1.0), (-3.6, 1.0)).rail((-3.6, 1.0), "gate", gate, up=0, h=.44)
    return k
def GT4(wave, gate, rc=1e4, rl=1e4, lab=True):
    """four diode gate: two control voltages +gate and -gate over two resistors"""
    k = Ckt(); t = lambda s: s if lab else ""; Y, X = 1.7, -2.4
    k.AC((-7.0, Y), (-7.0, -.8), "S", wave, nm="", vt="").gnd((-7.0, -.8)).wire((-7.0, Y), (X - 1.6, Y))
    k.D((X, Y + 1.3), (X - 1.6, Y), "D1", nm="").D((X, Y + 1.3), (X + 1.6, Y), "D2", nm="").D((X - 1.6, Y), (X, Y - 1.3), "D3", nm="").D((X + 1.6, Y), (X, Y - 1.3), "D4", nm="")
    k.R((X, 4.5), (X, Y + 1.3), "R1", rc, nm="", vt=t(eng(rc, "Ω"))).rail((X, 4.5), "+ gate", gate, h=.4).R((X, Y - 1.3), (X, -1.1), "R2", rc, nm="", vt=t(eng(rc, "Ω"))).rail((X, -1.1), "− gate", lambda s: -gate(s), up=0, h=.4)
    return k.wire((X + 1.6, Y), (1.6, Y)).R((1.6, Y), (1.6, -.8), "RL", rl, nm="", vt=t(eng(rl, "Ω"))).gnd((1.6, -.8))
def TIN(v=9, ra=1e4, rb=1e4, c=1e-5, wave=None, full=True, lab=True, vc="6 V", vt_="3 V"):
    """the 555 from inside: divider, two comparators, memory, discharge transistor. wave: a source at pins 2 and 6 instead of RA, RB, C"""
    k = Ckt(); t = lambda s: s if lab else ""; D = -4.0; fmt = lambda q: f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF"
    k.rail((D, 4.5), f"+{v:g} V", v, h=.4).R((D, 4.5), (D, 3.4), "R1", 5e3, nm="", vt=t("5 kΩ")).wire((D, 3.4), (D, 2.2)).R((D, 2.2), (D, 1.1), "R2", 5e3, nm="", vt=t("5 kΩ")).wire((D, 1.1), (D, 1.0)).wire((D, 1.0), (D, 0)).R((D, 0), (D, -1.1), "R3", 5e3, nm="", vt=t("5 kΩ")).gnd((D, -1.1))
    k.OA((-1.8, 2.6), "U1", up="+", k=.8, vs=v, lo=0, A=2e5).OA((-1.8, .6), "U2", up="+", k=.8, vs=v, lo=0, A=2e5).wire((D, 2.2), (-2.72, 2.2)).wire((D, 1.0), (-2.72, 1.0)).wire((-4.9, 3.0), (-2.72, 3.0)).wire((-4.9, .2), (-2.72, .2)).wire((-4.9, 3.0), (-4.9, 1.6)).wire((-4.9, 1.6), (-4.9, .2))
    k.SRF((.9, 1.6), "FF", vs=v, dy=1.0, bh=2.7).wire((-.8, 2.6), (-.2, 2.6)).wire((-.8, .6), (-.2, .6)).R((2.0, 2.6), (2.9, 2.6), "RO", 100, nm="", vt="").LED((2.9, 2.6), (2.9, .9), "LED", nm="", vt="", col="bin", r=300).gnd((2.9, .9))
    if wave: k.AC((-6.4, 1.6), (-6.4, -.6), "S", wave, nm="", vt="").gnd((-6.4, -.6)).wire((-6.4, 1.6), (-4.9, 1.6)).R((2.0, .6), (2.0, -.6), "RX", 1e5, nm="", vt="").gnd((2.0, -.6))
    else:
        k.rail((-5.7, 4.5), "", v).R((-5.7, 4.5), (-5.7, 3.2), "RA", ra, nm="", vt=t(eng(ra, "Ω")), side=-1).R((-5.7, 3.1), (-5.7, 1.6), "RB", rb, nm="", vt=t(eng(rb, "Ω")), side=-1).wire((-5.7, 3.2), (-5.7, 3.1)).C((-5.7, 1.6), (-5.7, .2), "C", c, nm="", vt=t(fmt(c)), side=-1).gnd((-5.7, .2)).wire((-5.7, 1.6), (-4.9, 1.6))
        k.wire((-5.7, 3.1), (-7.6, 3.1)).wire((-7.6, 3.1), (-7.6, .8)).NPN((-7.25, -.1), "Q1", lab=False, b=100, fl=-1).gnd((-7.6, -1.0)).R((2.0, -1.6), (.4, -1.6), "RBQ", 2200, nm="", vt="").wire((2.0, .6), (2.0, -1.6)).wire((.4, -1.6), (-6.0, -1.6)).wire((-6.0, -1.6), (-6.0, -.1))
        k.wire((-6.35, -.1), (-6.0, -.1))
    return k
def T5A(v=9, ra=1e4, rb=1e4, c=1e-5, rl=330, load="LED", lab=True, dio=False, ctrl=None):
    """555 astable from outside: RA, RB, C, LED at pin 3 (dio: diode across RB; ctrl: function, voltage at pin 5)"""
    k = Ckt(); t = lambda s: s if lab else ""; fmt = lambda q: f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF"; X = -5.0
    k.rail((X, 4.4), f"+{v:g} V", v, h=.4).wire((X, 4.4), (-1.8, 4.4)).wire((-1.8, 4.4), (-.6, 4.4)).wire((-1.8, 4.4), (-1.8, 3.4)).wire((-.6, 4.4), (-.6, 3.4)).T555((-1.2, 1.5), "U1", rst=True).wire((-1.2, -.4), (-1.2, -.8)).gnd((-1.2, -.8))
    k.R((X, 4.4), (X, 2.5), "RA", ra, nm="", vt=t(eng(ra, "Ω")), side=-1).wire((X, 2.5), (-3.0, 2.5)).R((X, 2.5), (X, .5), "RB", rb, nm="", vt=t(eng(rb, "Ω")), side=-1).C((X, .5), (X, -1.0), "C", c, nm="", vt=t(fmt(c)), side=-1).gnd((X, -1.0)).wire((X, .5), (-3.6, .5)).wire((-3.6, .5), (-3.0, .5)).wire((-3.6, .5), (-3.6, 1.5)).wire((-3.6, 1.5), (-3.0, 1.5))
    if dio: k.wire((X, 2.5), (-4.1, 2.5)).D((-4.1, 2.5), (-4.1, .5), "DB", nm="")
    if ctrl: k.wire((.6, .6), (1.0, .6)).rail((1.0, .6), "pin 5", ctrl, up=0, h=.4)
    else: k.wire((.6, .6), (1.0, .6)).C((1.0, .6), (1.0, -.8), "C5", 1e-8, nm="", vt="").gnd((1.0, -.8))
    k.wire((.6, 1.8), (2.3, 1.8))
    if load == "LED": k.R((2.3, 1.8), (2.3, .5), "RL", rl, nm="", vt="").LED((2.3, .5), (2.3, -.8), "LED", nm="", vt="", col="bin").gnd((2.3, -.8))
    else: k.R((2.3, 1.8), (2.3, -.8), "RL", rl, nm="", vt=t(eng(rl, "Ω"))).gnd((2.3, -.8))
    return k
def T5M(v=9, ra=1e5, c=1e-5, press=None, rl=330, lab=True):
    """555 monostable: button at pin 2 (press: function of time), RA and C at pins 6 and 7, LED at pin 3"""
    k = Ckt(); t = lambda s: s if lab else ""; fmt = lambda q: f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF"; X = -3.9; Y = -6.6
    k.rail((Y, 4.4), f"+{v:g} V", v, h=.4).wire((Y, 4.4), (X, 4.4)).wire((X, 4.4), (-1.8, 4.4)).wire((-1.8, 4.4), (-.6, 4.4)).wire((-1.8, 4.4), (-1.8, 3.4)).wire((-.6, 4.4), (-.6, 3.4)).T555((-1.2, 1.5), "U1", rst=True).wire((-1.2, -.4), (-1.2, -.8)).gnd((-1.2, -.8))
    k.R((X, 4.4), (X, 2.5), "RA", ra, nm="", vt=t(eng(ra, "Ω"))).wire((X, 2.5), (-3.0, 2.5)).wire((X, 2.5), (X, 1.5)).wire((X, 1.5), (-3.0, 1.5)).C((X, 1.5), (X, 0), "C", c, nm="", vt=t(fmt(c)), side=-1).gnd((X, 0))
    k.R((Y, 4.4), (Y, 2.5), "RT", 1e4, nm="", vt=t("10 kΩ"), side=-1).wire((Y, 2.5), (Y, 1.2)).SW((Y, 1.2), (Y, -.4), "S", press or 0, nm="", vt="").gnd((Y, -.4)).wire((Y, 1.2), (-5.6, 1.2)).wire((-5.6, 1.2), (-5.6, -1.2)).wire((-5.6, -1.2), (-3.3, -1.2)).wire((-3.3, -1.2), (-3.3, .5)).wire((-3.3, .5), (-3.0, .5))
    k.wire((.6, .6), (1.0, .6)).C((1.0, .6), (1.0, -.8), "C5", 1e-8, nm="", vt="").gnd((1.0, -.8))
    return k.wire((.6, 1.8), (2.3, 1.8)).R((2.3, 1.8), (2.3, .5), "RL", rl, nm="", vt="").LED((2.3, .5), (2.3, -.8), "LED", nm="", vt="", col="bin").gnd((2.3, -.8))
def T5B(v=9, s=None, r=None, lab=True):
    """555 bistable: button ON at pin 2, button OFF at pin 4 (functions of time), pin 6 at the ground, no capacitor for time"""
    k = Ckt(); t = lambda q: q if lab else ""; X = -5.6; U = 2.4
    k.rail((X, 4.4), f"+{v:g} V", v, h=.4).wire((X, 4.4), (-1.8, 4.4)).wire((-1.8, 4.4), (U, 4.4)).wire((-1.8, 4.4), (-1.8, 3.4)).T555((-1.2, 1.5), "U1", rst=True, nc=True).wire((-1.2, -.4), (-1.2, -.8)).gnd((-1.2, -.8))
    k.R((X, 4.4), (X, 2.5), "RT", 1e4, nm="", vt=t("10 kΩ"), side=-1).wire((X, 2.5), (X, .5)).SW((X, .5), (X, -1.0), "SA", s or 0, nm="", vt="").gnd((X, -1.0)).wire((X, .5), (-3.0, .5))
    k.wire((-3.0, 1.5), (-4.3, 1.5)).gnd((-4.3, 1.5))
    k.R((U, 4.4), (U, 3.4), "RR", 1e4, nm="", vt=t("10 kΩ")).wire((U, 3.4), (-.6, 3.4)).SW((U, 3.4), (U, 2.4), "SB", r or 0, nm="", vt="").gnd((U, 2.4))
    k.wire((.6, .6), (1.0, .6)).C((1.0, .6), (1.0, -.8), "C5", 1e-8, nm="", vt="").gnd((1.0, -.8))
    k.wire((.6, 1.8), (1.4, 1.8)).wire((1.4, 1.8), (1.4, .9)).wire((1.4, .9), (2.4, .9)).R((2.4, .9), (2.4, .1), "RL", 330, nm="", vt="").LED((2.4, .1), (2.4, -.9), "LED", nm="", vt="", col="bin").gnd((2.4, -.9))
    return k
def RSQ(r=1e4, c=1e-7, r1=1e4, r2=1e4, lim=12, lab=True):
    """square wave with one op-amp: C at the minus input is charged through r from the output; divider r2 / r1 at the plus input"""
    k = Ckt(); t = lambda s: s if lab else ""; k.OA((-2.6, 2.2), "U1", up="-", vs=lim, A=2e4, tau=2e-7).wire((-1.35, 2.2), (.4, 2.2)).wire((.4, 2.2), (1.7, 2.2)).R((1.7, 2.2), (1.7, .2), "RL", 2000, nm="", vt="").gnd((1.7, .2))
    k.wire((-3.75, 2.7), (-6.0, 2.7)).wire((-4.4, 2.7), (-4.4, 4.2)).R((-4.4, 4.2), (.4, 4.2), "R", r, nm="", vt=t(eng(r, "Ω"))).wire((.4, 4.2), (.4, 2.2)).C((-6.0, 2.7), (-6.0, .6), "C", c, nm="", vt=t(f"{c * 1e9:g} nF"), side=-1).gnd((-6.0, .6))
    return k.wire((-3.75, 1.7), (-4.4, 1.7)).wire((-4.4, 1.7), (-4.4, .8)).R((-4.4, .8), (.4, .8), "R2", r2, nm="", vt=t(eng(r2, "Ω"))).wire((.4, .8), (.4, 2.2)).R((-4.4, .8), (-4.4, -1.0), "R1", r1, nm="", vt=t(eng(r1, "Ω"))).gnd((-4.4, -1.0))
def FGN(r=1e4, c=1e-7, r1=1e4, r2=2e4, lim=12, lab=True):
    """function generator: Schmitt trigger U1 (square) and integrator U2 (triangle) in a ring. limits +- lim · r1 / r2, f = r2 / (4 · r1 · r · c)"""
    k = Ckt(); t = lambda s: s if lab else ""; k.OA((-4.6, 2.6), "U1", up="-", vs=lim, A=2e4, tau=2e-7).wire((-5.75, 3.1), (-6.2, 3.1)).wire((-6.2, 3.1), (-6.2, 3.5)).wire((-6.2, 3.5), (-7.0, 3.5)).gnd((-7.0, 3.5)).wire((-5.75, 2.1), (-6.6, 2.1)).wire((-6.6, 2.1), (-6.6, 1.1)).R((-6.6, 1.1), (-3.1, 1.1), "R2", r2, nm="", vt=t(eng(r2, "Ω")), side=-1).wire((-3.1, 1.1), (-3.1, 2.6)).wire((-3.35, 2.6), (-3.1, 2.6))
    k.R((-3.1, 2.6), (-1.0, 2.6), "R", r, nm="", vt=t(eng(r, "Ω"))).OA((.6, 2.1), "U2", up="-", vs=lim + 2, A=2e5, tau=1e-12).wire((-1.0, 2.6), (-.55, 2.6)).wire((-1.0, 2.6), (-1.0, 4.35)).C((-1.0, 4.35), (2.2, 4.35), "C", c, nm="", vt=t(f"{c * 1e9:g} nF"), side=-1).wire((2.2, 4.35), (2.2, 2.1)).wire((1.85, 2.1), (2.2, 2.1)).wire((-.55, 1.6), (-1.0, 1.6)).wire((-1.0, 1.6), (-1.0, 1.0)).gnd((-1.0, 1.0))
    return k.wire((2.2, 2.1), (2.2, -.6)).R((2.2, -.6), (-6.6, -.6), "R1", r1, nm="", vt=t(eng(r1, "Ω")), side=-1).wire((-6.6, -.6), (-6.6, 1.1))
def SSH(wave, r=1e4, pairs=1, lab=True, rs=0):
    """sine shaper: triangle over r to the output, diodes in both directions to the ground cut the tips"""
    k = Ckt(); t = lambda s: s if lab else ""; k.AC((-6.0, 3.0), (-6.0, .4), "S", wave, nm="", vt="").gnd((-6.0, .4)).R((-6.0, 3.0), (-2.6, 3.0), "R1", r, nm="", vt=t(eng(r, "Ω"))).wire((-2.6, 3.0), (-1.8, 3.0)).wire((-1.8, 3.0), (.2, 3.0)).wire((.2, 3.0), (2.0, 3.0))
    if rs: k.R((-1.8, 3.0), (-1.8, 1.8), "RS", rs, nm="", vt=t(eng(rs, "Ω")), side=-1).R((.2, 3.0), (.2, 1.8), "RT", rs, nm="", vt=t(eng(rs, "Ω")))
    else: k.wire((-1.8, 3.0), (-1.8, 1.8)).wire((.2, 3.0), (.2, 1.8))
    return k.D((-1.8, 1.8), (-1.8, .2), "D1", nm="").gnd((-1.8, .2)).D((.2, .2), (.2, 1.8), "D2", nm="").gnd((.2, .2)).R((2.0, 3.0), (2.0, .2), "RL", 1e6, nm="", vt="").gnd((2.0, .2))
def PLLSIM(fin, T=6e-4, f0=1e5, ko=2e3, tau=5e-5, dt=1e-7, v0=2.5):
    """phase locked loop: XOR gate (0 / 5 V), RC filter, VCO with f = f0 + ko · (v - 2.5). fin: function of time. returns lists t, v, fvco, in, out"""
    v, a, b, R = v0, 0.0, -.25, ([], [], [], [], [])
    for i in range(int(T / dt)):
        t = i * dt; p, q = a % 1 < .5, b % 1 < .5; f = f0 + ko * (v - 2.5); v += (5 * (p != q) - v) * dt / tau; a += fin(t) * dt; b += f * dt
        for r, z in zip(R, (t, v, f, int(p), int(q))): r.append(z)
    return R
def AMD(wave, r=1e4, c=47e-9, lab=True, src=0.0):
    """AM detector: source - diode - C and R side by side"""
    k = Ckt(); t = lambda s: s if lab else ""; k.AC((-6.6, 3.2), (-6.6, .4), "S", wave, nm="", vt="").gnd((-6.6, .4)).D((-6.6, 3.2), (-3.4, 3.2), "D1", nm="").wire((-3.4, 3.2), (-2.6, 3.2)).wire((-2.6, 3.2), (.2, 3.2))
    if c: k.C((-2.6, 3.2), (-2.6, .4), "C", c, nm="", vt=t(f"{c * 1e9:g} nF"), side=-1).gnd((-2.6, .4))
    return k.R((.2, 3.2), (.2, .4), "R", r, nm="", vt=t(eng(r, "Ω"))).gnd((.2, .4))
