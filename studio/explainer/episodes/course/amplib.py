"""the amplifier stage of the chapter on BJT amplifiers, drawn and calculated: source, C1, divider, transistor, RC, RE, CE, C2, load"""
from biaslib import *
def AMP(peak=.005, fr=1000, r1=47e3, r2=1e4, rc=2200, re=680, b=100, v=12, c1=1e-5, c2=1e-5, ce=1e-4, rl=None, rs=0, lab=True, kind="CE"):
    """parts S, C1, R1, R2, Q1, RC, RE, CE, C2, RL, V.  None = this part is not there"""
    t = lambda q: q if lab else ""; cu = lambda q: (f"{q * 1e6:g} µF" if q >= 1e-6 else f"{q * 1e9:g} nF")
    c = Ckt().BAT((.9, 4.4), (.9, -.8), "V", v, nm="", vt=f"{v:g} V").wire((.9, 4.4), (-3.25, 4.4)).wire((-3.25, 4.4), (-5.4, 4.4)).R((-3.25, 4.4), (-3.25, 2.8), "RC", rc, nm="", vt=t(R_(rc)), side=-1 if rl else 1).wire((-3.25, 2.8), (-3.25, 2.5)).NPN((-3.6, 1.6), "Q1", nm="", b=b).wire((-5.4, 1.6), (-4.5, 1.6))
    c.R((-5.4, 4.4), (-5.4, 1.6), "R1", r1, nm="", vt=t(R_(r1)), side=-1).R((-5.4, 1.6), (-5.4, -.8), "R2", r2, nm="", vt=t(R_(r2)))
    c.R((-3.25, .7), (-3.25, -.8), "RE", re, nm="", vt=t(R_(re))).wire((-5.4, -.8), (-3.25, -.8)).wire((-3.25, -.8), (.9, -.8))
    if peak is not None:
        c.AC((-7.2, 1.6), (-7.2, -.8), "S", sine(peak, fr), nm="", vt="").wire((-7.2, -.8), (-5.4, -.8))
        if c1: c.C((-7.2, 1.6), (-5.4, 1.6), "C1", c1, nm="", vt=t(cu(c1)))
        else: c.wire((-7.2, 1.6), (-5.4, 1.6))
    if ce: q = -1.0; c.wire((-3.25, .7), (q, .7)).C((q, .7), (q, -.8), "CE", ce, nm="", vt="" if rl else t(cu(ce)))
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
