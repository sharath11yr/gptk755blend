from analib import *
L = A(__file__, "an67_alpha_beta", "Alpha, Beta and the Three Currents", "Alpha, Beta, Three Currents", "Analog Electronics · Lesson 67")
near = lambda a, b, t=.05: abs(a - b) <= t
bj = lambda **k: dict(k="bjt", **{**dict(at="0", x=0, y=2.7), **k})
def T(rows, xs, cols, y=4.0, d=1.1, h=.48, c0=0): return [txt(q, x, y - d * i, f"0.{i + c0}" if i + c0 else "0", c if i else "white", h) for i, r in enumerate(rows) for q, x, c in zip(r, xs, cols) if q]
rows = lambda *ls, y=3.6, d=1.1, x=4.6, c0=1: [txt(q, x, y - d * i, f"0.{i + c0}", c, w) for i, (q, c, w) in enumerate(ls)]
def CE(ib=2e-5, b=100, rc=1000):
    return Ckt().I((-6.4, -.8), (-6.4, 1.6), "IB", ib, nm="", vt=f"{ib * 1e6:.0f} µA").wire((-6.4, 1.6), (-4.0, 1.6)).NPN((-3.1, 1.6), "Q1", nm="", b=b).R((-2.75, 4.4), (-2.75, 2.5), "RC", rc, nm="", vt="1 kΩ").wire((-2.75, 4.4), (.2, 4.4)).BAT((.2, 4.4), (.2, -.8), "V", 12, nm="", vt="12 V").wire((-2.75, .7), (-2.75, -.8)).wire((-6.4, -.8), (-2.75, -.8)).wire((-2.75, -.8), (.2, -.8))
def DAR(ib=2e-6):
    return Ckt().I((-7.0, -.8), (-7.0, 2.8), "IB", ib, nm="", vt="2 µA").wire((-7.0, 2.8), (-5.6, 2.8)).NPN((-4.7, 2.8), "Q1", nm="", b=100).NPN((-3.0, 1.4), "Q2", nm="", b=100).wire((-4.35, 1.9), (-4.35, 1.4)).wire((-4.35, 1.4), (-3.9, 1.4)).wire((-4.35, 3.7), (-2.65, 3.7)).wire((-2.65, 3.7), (-2.65, 2.3)).LAMP((-2.65, 4.6), (-2.65, 3.7), "LA", 200, nm="", vt="").wire((-2.65, 4.6), (.2, 4.6)).BAT((.2, 4.6), (.2, -.8), "V", 12, nm="", vt="12 V").wire((-2.65, .5), (-2.65, -.8)).wire((-7.0, -.8), (-2.65, -.8)).wire((-2.65, -.8), (.2, -.8))
c = CE(); c.dc([("0", {})]); print("CE", c.val("I(RC)", 0), c.val("I(V)", 0))
c = DAR(); c.dc([("0", {})]); print("DAR", c.val("I(LA)", 0))
