"""the four bias circuits of the chapter on transistors, drawn and calculated; val = {part: text}"""
from analib import *
def T(rows, xs, cols, y=4.0, d=1.1, h=.48, c0=0): return [txt(q, x, y - d * i, f"0.{i + c0}" if i + c0 else "0", c if i else "white", h) for i, r in enumerate(rows) for q, x, c in zip(r, xs, cols) if q]
rows = lambda *ls, y=3.6, d=1.1, x=4.8, c0=1: [txt(q, x, y - d * i, f"0.{i + c0}", c, w) for i, (q, c, w) in enumerate(ls)]
def R_(r): return f"{r / 1e6:g} MΩ" if r >= 1e6 else f"{r / 1e3:g} kΩ" if r >= 1e3 else f"{r:g} Ω"
def top(v): return Ckt().BAT((.2, 4.4), (.2, -.8), "V", v, nm="", vt=f"{v:g} V").wire((.2, 4.4), (-2.75, 4.4))
def FIX(rb=188e3, rc=1000, b=100, v=12): return top(v).wire((-2.75, 4.4), (-5.2, 4.4)).R((-2.75, 4.4), (-2.75, 2.5), "RC", rc, nm="", vt=R_(rc)).NPN((-3.1, 1.6), "Q1", nm="", b=b).R((-5.2, 4.4), (-5.2, 1.6), "RB", rb, nm="", vt=R_(rb), side=-1).wire((-5.2, 1.6), (-4, 1.6)).wire((-2.75, .7), (-2.75, -.8)).wire((-2.75, -.8), (.2, -.8))
def COL(rb=88e3, rc=1000, b=100, v=12): return top(v).R((-2.75, 4.4), (-2.75, 2.8), "RC", rc, nm="", vt=R_(rc)).wire((-2.75, 2.8), (-2.75, 2.5)).NPN((-3.1, 1.6), "Q1", nm="", b=b).R((-2.75, 2.8), (-5.2, 2.8), "RB", rb, nm="", vt=R_(rb)).wire((-5.2, 2.8), (-5.2, 1.6)).wire((-5.2, 1.6), (-4, 1.6)).wire((-2.75, .7), (-2.75, -.8)).wire((-2.75, -.8), (.2, -.8))
def EM(rb=170e3, rc=1000, re=1000, b=100, v=12): return top(v).wire((-2.75, 4.4), (-5.2, 4.4)).R((-2.75, 4.4), (-2.75, 2.5), "RC", rc, nm="", vt=R_(rc)).NPN((-3.1, 1.6), "Q1", nm="", b=b).R((-5.2, 4.4), (-5.2, 1.6), "RB", rb, nm="", vt=R_(rb), side=-1).wire((-5.2, 1.6), (-4, 1.6)).R((-2.75, .7), (-2.75, -.8), "RE", re, nm="", vt=R_(re)).wire((-2.75, -.8), (.2, -.8))
def TWO(rb=1e4, rc=2200, re=4700, b=100, v=12): return Ckt().BAT((.2, 4.6), (.2, 1.9), "V", v, nm="", vt=f"+ {v:g} V").BAT((.2, 1.9), (.2, -.8), "W", v, nm="", vt=f"− {v:g} V").gnd((.2, 1.9)).wire((.2, 4.6), (-2.75, 4.6)).R((-2.75, 4.6), (-2.75, 2.8), "RC", rc, nm="", vt=R_(rc)).NPN((-3.1, 1.9), "Q1", nm="", b=b).R((-6.4, 1.9), (-4.0, 1.9), "RB", rb, nm="", vt=R_(rb)).gnd((-6.4, 1.9)).R((-2.75, 1.0), (-2.75, -.8), "RE", re, nm="", vt=R_(re)).wire((-2.75, -.8), (.2, -.8))
def DIV(r1=47e3, r2=10e3, rc=2200, re=680, b=100, v=12, tre=None): return top(v).wire((-2.75, 4.4), (-5.2, 4.4)).R((-2.75, 4.4), (-2.75, 2.5), "RC", rc, nm="", vt=R_(rc)).NPN((-3.1, 1.6), "Q1", nm="", b=b).R((-5.2, 4.4), (-5.2, 1.6), "R1", r1, nm="", vt=R_(r1), side=-1).R((-5.2, 1.6), (-5.2, -.8), "R2", r2, nm="", vt=R_(r2), side=-1).wire((-5.2, 1.6), (-4, 1.6)).R((-2.75, .7), (-2.75, -.8), "RE", re, nm="", vt=tre or R_(re)).wire((-2.75, -.8), (.2, -.8)).wire((-5.2, -.8), (-2.75, -.8))
def Q(c):  # collector current in mA, volts at the transistor
    c.dc([("0", {})]); return c.val("I(RC)", 0) * 1e3, c.val("V(Q1.C,Q1.E)", 0)
def ok(c, i, v, ti=.04, tv=.04):
    a = Q(c); assert abs(a[0] - i) <= max(.05, ti * i) and abs(a[1] - v) <= max(.12, tv * v), (a, i, v)
IC = lambda i, v: 100 * i * 1e-3 * (1 - math.exp(-v / .07)); _vs = [i * .05 for i in range(21)] + [1 + i * .25 for i in range(1, 45)]
def MAP(pts, x=5.15, w=4.5, h=4.0, y=2.0, foot=12, topI=12, c="bin"):
    "load line with walking Q; pts = [[volts, mA, cue], ...]"
    return plot(x, y, w, h, (0, 12), (0, 13), [dict(p=[[round(v, 3), round(IC(i, v), 3)] for v in _vs], c="#4d6d92", at="0", r=.026, sec=1) for i in (20, 40, 60, 80, 100, 120)] + [dict(p=[[foot * i / 40, topI - topI * i / 40] for i in range(41)], c="dec", at="0", r=.045, sec=1)], at="0", xt=[(0, "0 "), (6, "6 "), (12, "12 V")], yt=[(6, "6 "), (12, "12 mA")], pts=[dict(v=pts, c=c)])
