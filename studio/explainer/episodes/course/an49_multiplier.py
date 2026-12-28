from analib import *
L = A(__file__, "an49_multiplier", "Voltage Doubler, Tripler, Multiplier", "Voltage Multipliers", "Analog Electronics · Lesson 49")
def DB(C1=.02, C2=.02, RL=1e4, Vm=10, vf=.7):
    """half-wave doubler: C1 in the line, D1 up from ground, D2 to C2"""
    c = Ckt().AC((-7.2, 3.4), (-7.2, -.6), "V", sine(Vm, 1), vt="", nm="").C((-7.2, 3.4), (-4.8, 3.4), "C1", C1, vt="").D((-4.8, -.6), (-4.8, 3.4), "D1", vf=vf).D((-4.8, 3.4), (-2.6, 3.4), "D2", vf=vf).CP((-2.6, 3.4), (-2.6, -.6), "C2", C2, vt="")
    return c.R((-.8, 3.4), (-.8, -.6), "RL", RL, lab=False).wire((-2.6, 3.4), (-.8, 3.4)).wire((-7.2, -.6), (-4.8, -.6)).wire((-4.8, -.6), (-2.6, -.6)).wire((-2.6, -.6), (-.8, -.6))
def FW(C=.02, RL=1e4):
    return Ckt().AC((-5.6, 1.5), (-3.0, 1.5), "V", sine(10, 1), vt="", nm="").D((-5.6, 1.5), (-5.6, 4.0), "D1").D((-5.6, -1.0), (-5.6, 1.5), "D2").CP((-3.0, 4.0), (-3.0, 1.5), "C1", C, vt="").CP((-3.0, 1.5), (-3.0, -1.0), "C2", C, vt="").wire((-5.6, 4.0), (-3.0, 4.0)).wire((-3.0, 4.0), (-1.0, 4.0)).wire((-5.6, -1.0), (-3.0, -1.0)).wire((-3.0, -1.0), (-1.0, -1.0)).R((-1.0, 4.0), (-1.0, -1.0), "RL", RL, lab=False)
def LAD(C=.02, RL=1e6):
    u, d, g = 3.8, .8, -1.0
    return Ckt().AC((-7.4, u), (-7.4, d), "V", sine(10, 1), vt="", nm="").C((-7.4, u), (-5.7, u), "C1", C, vt="").D((-5.7, d), (-5.7, u), "D1", lab=False).C((-5.7, d), (-4.1, d), "C2", C, vt="", side=-1).D((-4.1, u), (-4.1, d), "D2", lab=False).C((-4.1, u), (-2.6, u), "C3", C, vt="").D((-2.6, d), (-2.6, u), "D3", lab=False).C((-2.6, d), (-1.0, d), "C4", C, vt="", side=-1).D((-1.0, u), (-1.0, d), "D4", lab=False).wire((-5.7, u), (-4.1, u)).wire((-2.6, u), (-1.0, u)).wire((-7.4, d), (-5.7, d)).wire((-4.1, d), (-2.6, d)).wire((-7.4, d), (-7.4, g)).wire((-1.0, d), (-1.0, g)).R((-7.4, g), (-1.0, g), "RL", RL, lab=False)
near = lambda a, b, t=.15: abs(a - b) <= t
def peaks(c, k, q="V(C2)"): c.tr(k, [], per=1); W = c.wave(q); n = len(W) - 1; return [float(W[int(n * j / k)]) for j in range(k + 1)]
P = peaks(DB(RL=1e6), 12); assert near(P[1], 6.6) and near(P[2], 11.6) and near(P[3], 15.1) and near(P[12], 18.6), P
def low(R): c = DB(RL=R); c.tr(1, [], per=1, warm=60); W = c.wave("V(C2)"); return sum(map(float, W)) / len(W)
LO = [low(r) for r in (1e6, 2e3, 500, 200)]; print("load", LO)
q = FW(); q.tr(1, [], per=1, warm=20); print("FW", min(q.wave("V(RL)")), max(q.wave("V(RL)")))
q = LAD(); q.tr(1, [], per=1, warm=120); print("LAD", max(abs(q.wave("V(RL)"))), [max(abs(q.wave(f"V(C{j})"))) for j in (1, 2, 3, 4)])
