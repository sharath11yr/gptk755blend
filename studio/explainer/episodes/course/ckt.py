"""Circuits that are drawn once and calculated from the drawing. Wires and parts are placed on the stage; what touches is connected, the solver finds
every voltage and current, and src/course/cktkit.tsx shows them: moving charge, coloured wires, meters, scope.
c = Ckt(); c.V((-6,0),(-6,3),"V1",10) … c.wire(p, q, …) … b = c.dc([("0", {}), ("1.1", {"V1": 5})]) or c.tr(T=2, per=1, st=[(cue, time, sec)], …)
Two-pole parts go from the first point (plus, anode) to the second one. Units: V, A, Ω, F, H, s."""
import math, re
import numpy as np
from gqlib import wid, INF, T as _T
import gqlib
VT = 0.02585
HB = dict(R=.55, POT=.55, C=.14, CP=.14, L=.75, V=.2, BAT=.2, AC=.62, I=.5, D=.34, Z=.34, LED=.34, SCH=.34, PD=.34, VAR=.34, TUN=.34, LAMP=.5, SW=.5, AM=.5, VM=.5, MOT=.6, SPK=.45, X=.35, NTC=.55, LDR=.55, FUSE=.5, BOX=.8, PULSE=.62, SOL=.34, OPEN=.1, DIAC=.34)
key = lambda p: (round(p[0], 3), round(p[1], 3))
def eng(v, u, d=None):
    """4700, "Ω" -> 4.7 kΩ"""
    if v == 0: return f"0 {u}"
    a = abs(v)
    for s, n in ((1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "µ"), (1e-9, "n"), (1e-12, "p")):
        if a >= s * 0.99999: q = v / s; t = f"{q:.{d}f}" if d is not None else f"{q:.6g}"; return f"{t} {n}{u}"
    return f"{v} {u}"
UNIT = dict(R="Ω", POT="Ω", C="F", CP="F", L="H", V="V", BAT="V", I="A", Z="V", NTC="Ω", LDR="Ω")
class Ckt:
    def __init__(s): s.scr = {}; s.P = []; s.W = []; s.G = []; s.labs = []; s.probes = []; s.vals = {}; s.N = {}; s.extra = []; s.cst = 0; s.nox = set(); s.dry = []
    # ---- drawing ----
    def wire(s, *pts, at=None, off=None): s.W.append(dict(p=[key(p) for p in pts], at=at, off=off)); return s
    def gnd(s, *ps, at=None):
        for p in ps: s.G.append((key(p), at))
        return s
    def node(s, name, p): s.N[name] = key(p); return s
    def two(s, t, a, b, n=None, v=None, show=True, at=None, side=1, lab=True, h=.46, ui=None, off=None, vt=None, nm=None, **k):
        """n = name, v = value; show: the value stands beside it (vt = other text, side = -1 other side, nm = name on the screen)"""
        n = n or f"_{len(s.P)}"; s.vals[n] = v; s.P.append(dict(t=t, a=key(a), b=key(b), n=n, at=at, off=off, k=k, pins=[key(a), key(b)]))
        nm = n if nm is None else nm; tx = vt if vt is not None else (eng(v, UNIT[t]) if show and v is not None and t in UNIT and not callable(v) else None)
        if lab and not n.startswith("_") or vt: s._lab(s.P[-1], nm if not n.startswith("_") and lab else "", tx, side, h)
        return s
    def _lab(s, q, nm, tx, side, h):
        (x0, y0), (x1, y1) = q["a"], q["b"]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; ver = abs(y1 - y0) > abs(x1 - x0); at = q["at"] or "0"; off = q["off"]
        w = dict(BAT=.75, V=.75, AC=.85, PULSE=.85, LAMP=.75, MOT=.8, AM=.7, VM=.7, I=.7, SPK=.8, BOX=.9, LED=1.0, PD=1.0, LDR=.8).get(q["t"], .5)
        L = [z for z in (nm, tx) if z]
        if not ver and q["t"] in ("C", "CP"): w = .74
        for i, z in enumerate(L):
            c = "white" if z == nm else "dec"
            if ver: d = (0 if len(L) < 2 else .3 - .6 * i); W = wid(z, h); s.labs.append(dict(x=round(cx + side * (w + W / 2), 3), y=round(cy + d, 3), h=h, c=c, v=[[z, at]], of=(q["n"], z == tx), off=off, side=side, x0=cx + side * w))
            else: up = side if len(L) < 2 or i == 0 else -side; s.labs.append(dict(x=cx, y=round(cy + up * (w + .12), 3), h=h, c=c, v=[[z, at]], of=(q["n"], z == tx), off=off))
    def __getattr__(s, t):
        if t in HB: return lambda a, b, n=None, v=None, **k: s.two(t, a, b, n, v, **k)
        raise AttributeError(t)
    def three(s, t, c, n, fl=1, k=1, at=None, lab=True, h=.46, lx=None, nm=None, **par):
        """NPN, PNP, NMOS, PMOS, NJF, PJF, DMOS, IGBT with the middle c. fl = -1: control pin at the right. pins: c.pin(n, "B" | "C" | "E" or "G" | "D" | "S")"""
        x, y = c; names = {"NPN": "BCE", "PNP": "BEC", "NMOS": "GDS", "PMOS": "GSD", "NJF": "GDS", "PJF": "GSD", "DMOS": "GDS", "IGBT": "GCE", "SCR": "GAK", "TRIAC": "G21", "UJT": "E21"}[t]
        P = [key((x - .9 * fl * k, y)), key((x + .35 * fl * k, y + .9 * k)), key((x + .35 * fl * k, y - .9 * k))]
        s.P.append(dict(t=t, n=n, c=key(c), fl=fl, s=k, pins=P, names=names, at=at, off=None, k=par)); s.vals[n] = None
        if lab: z = nm or n; W = wid(z, h); s.labs.append(dict(x=round(lx if lx is not None else x + fl * ((1.15 if t in ("SCR", "TRIAC") else .85) * k + W / 2), 3), y=y, h=h, c="white", v=[[z, at or "0"]], of=(n, False), off=None))
        return s
    def NPN(s, c, n="Q1", **k): return s.three("NPN", c, n, **k)
    def PNP(s, c, n="Q1", **k): return s.three("PNP", c, n, **k)
    def NMOS(s, c, n="M1", **k): return s.three("NMOS", c, n, **k)
    def DMOS(s, c, n="M1", **k): return s.three("DMOS", c, n, **k)
    def PMOS(s, c, n="M1", **k): return s.three("PMOS", c, n, **k)
    def NJF(s, c, n="J1", **k): return s.three("NJF", c, n, **k)
    def SCR(s, c, n="T1", **k): return s.three("SCR", c, n, **k)      # G, A (top), K; igt = gate current that starts it, ih = holding current, von = volts when on
    def TRIAC(s, c, n="T1", **k): return s.three("TRIAC", c, n, **k)  # G, 2 (top), 1
    def UJT(s, c, n="Q1", **k): return s.three("UJT", c, n, **k)      # E, 2 (top), 1; eta, rbb = bar resistance, vd = emitter junction, von + ron = after the breakdown, iv = valley current
    def OA(s, c, n="U1", up="-", k=1, vs=15, at=None, lo=None, **par):
        """op-amp; up = the input that stands at the top. pins + - O"""
        x, y = c; T, B = key((x - 1.15 * k, y + .5 * k)), key((x - 1.15 * k, y - .5 * k)); P = [B, T] if up == "-" else [T, B]
        s.P.append(dict(t="OA", n=n, c=key(c), s=k, up=up, pins=[*P, key((x + 1.25 * k, y))], names="+-O", at=at, off=None, k=dict(vs=vs, lo=-vs if lo is None else lo, **par))); s.vals[n] = None; return s
    def SRF(s, c, n="FF", vs=9.0, at=None, w=1.5, bh=2.2, dy=.8, **par):
        """the memory cell of a 555. pins R (upper left), S (lower left), Q (upper right), N = the opposite of Q (lower right)"""
        x, y = c; X = w / 2 + .35; s.P.append(dict(t="SRF", n=n, c=key(c), pins=[key((x - X, y + dy)), key((x - X, y - dy)), key((x + X, y + dy)), key((x + X, y - dy))], names="RSQN", at=at, off=None, k=dict(vs=vs, w=w, bh=bh, **par))); s.vals[n] = None; return s
    def T555(s, c, n="U1", at=None, w=2.6, bh=3.0, **par):
        """timer chip. pins: V G T (trigger) H (threshold) C (control) O D (discharge) R (reset; rst=True if it's connected). left D H T, right O C, top V R, bottom G"""
        x, y = c; X, Y = w / 2 + .5, bh / 2 + .4
        P = dict(V=(x - .6, y + Y), G=(x, y - Y), T=(x - X, y - 1), H=(x - X, y), C=(x + X, y - .9), O=(x + X, y + .3), D=(x - X, y + 1), R=(x + .6, y + Y))
        s.P.append(dict(t="T555", n=n, c=key(c), pins=[key(P[q]) for q in "VGTHCODR"], names="VGTHCODR", at=at, off=None, k=dict(w=w, bh=bh, **par))); s.vals[n] = None; return s
    def REG(s, c, name="L7805", vref=5.0, n="U1", neg=False, drop=2.0, iq=5e-3, at=None):
        """regulator chip with the middle c. pins I (left), O (right), G (below; the ADJ leg of an LM317). vref = V between O and G; neg = 79xx"""
        x, y = c; s.P.append(dict(t="REG", n=n, c=key(c), pins=[key((x - 1.5, y)), key((x, y - 1.2)), key((x + 1.5, y))], names="IGO", at=at, off=None, k=dict(vref=vref, w=-1 if neg else 1, drop=drop, iq=iq, name=name))); s.vals[n] = None; return s
    def TR(s, c, n="T1", r=1.0, ct=False, at=None, tx=None, hh=.95, **par):
        """transformer; r = secondary : primary (with centre tap: each half gets r / 2). pins 1 2 3 4 (5 = centre)"""
        x, y = c; P = [key((x - .75, y + hh)), key((x - .75, y - hh)), key((x + .75, y + hh)), key((x + .75, y - hh))] + ([key((x + .75, y))] if ct else [])
        s.P.append(dict(t="TR", n=n, c=key(c), ct=ct, hh=hh, pins=P, names="12345"[:len(P)], at=at, off=None, k=par)); s.vals[n] = r
        if tx: s.labs.append(dict(x=x, y=y + hh + .45, h=.46, c="white", v=[[tx, at or "0"]], of=(n, True), off=None))
        return s
    def rail(s, p, name, v, at=None, up=True, h=.5, c="dec"):
        """a point that hangs at a supply voltage, only its name is drawn"""
        n = f"rail{len(s.P)}"; s.vals[n] = v; s.P.append(dict(t="RAIL", n=n, a=key(p), pins=[key(p)], at=at, off=None, up=up, k={})); s.labs.append(dict(x=p[0], y=p[1] + (.42 if up else -.42), h=h, c=c, v=[[name, at or "0"]], of=(n, True), off=None)); return s
    def pin(s, n, q=None):
        for p in s.P:
            if p["n"] == n: return p["pins"][p["names"].index(q)] if q else p["pins"]
        raise KeyError(n)
    def text(s, t, x, y, h=.46, c="white", at="0", off=None): s.labs.append(dict(x=x, y=y, h=h, c=c, v=t if isinstance(t, list) else [[t, at]], of=(None, False), off=off)); return s
    def show(s, what, x, y, u="V", d=1, c="dec", h=.6, at="0", off=None, k=1, pre=""):
        """a live number: what = "V(name)", "V(a,b)", "I(part)"; k = factor (1000 for mA)"""
        s.probes.append(dict(q=what, x=x, y=y, u=u, d=d, c=c, h=h, at=at, off=off, k=k, pre=pre)); return s
    # ---- nets from the drawing ----
    def nets(s):
        seg = []
        for w in s.W: seg += [(a, b, i) for i0, (a, b) in enumerate(zip(w["p"], w["p"][1:])) for i in [s.W.index(w)]]
        pts = {p for a, b, _ in seg for p in (a, b)} | {q for p in s.P for q in p["pins"]} | {g for g, _ in s.G} | set(s.N.values())
        E = []
        for a, b, i in seg:
            on = [p for p in pts if abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) < 2e-3 * (abs(b[0] - a[0]) + abs(b[1] - a[1])) and min(a[0], b[0]) - 1e-3 <= p[0] <= max(a[0], b[0]) + 1e-3 and min(a[1], b[1]) - 1e-3 <= p[1] <= max(a[1], b[1]) + 1e-3]
            on.sort(key=lambda p: (p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2); E += [(p, q, i) for p, q in zip(on, on[1:])]
        par = {p: p for p in pts}
        def f(p):
            while par[p] != p: p = par[p]
            return p
        for a, b, _ in E: par[f(a)] = f(b)
        comp = {p: f(p) for p in pts}; ids = {}; gs = {comp[g] for g, _ in s.G}
        for c in sorted(set(comp.values())): ids[c] = 0 if c in gs else None
        if not gs:  # no ground drawn: the minus of the first source is the reference
            q = next((p for p in s.P if p["t"] in ("BAT", "V", "AC", "PULSE", "TR", "I")), s.P[0]); ids[comp[q["pins"][{"TR": 3, "I": 0}.get(q["t"], 1)]]] = 0
        n = 1
        for c in ids:
            if ids[c] is None: ids[c] = n; n += 1
        deg = {}
        for a, b, _ in E: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
        term = [q for p in s.P for q in p["pins"]]
        for p in s.P:
            for q in p["pins"]: assert deg.get(q, 0) + term.count(q) + [g for g, _ in s.G].count(q) > 1 or p["k"].get("nc") or p["t"] == "RAIL", f"{p['n']}: the end at {q} is not connected"
        for a in deg: assert deg[a] + term.count(a) + [g for g, _ in s.G].count(a) > 1 or a in s.N.values(), f"wire ends in the air at {a}"
        return E, comp, ids, n, deg, term
    # ---- solver: one step (backward Euler; dt = big: operating point) ----
    def _build(s, comp, ids, n):
        s.net = lambda p: ids[comp[p]]; m = n - 1; s.br = {}
        for p in s.P:
            if p["t"] in ("V", "BAT", "AC", "PULSE", "RAIL", "L", "OA", "TR", "AM", "REG"): s.br[p["n"]] = m; m += 1 if not p.get("ct") else 2
        s.nn, s.m = n, m; s.oa = {}; s.mos = any(p["t"] in ("NMOS", "PMOS", "NJF", "PJF", "DMOS") and "ron" not in p["k"] for p in s.P)
    def _step(s, x, st, t, dt, va, prev):
        """one time point. x = first guess, st = state of C, L, OA, va = values now"""
        nn, m = s.nn, s.m; V = lambda n: 0.0 if n == 0 else x[n - 1]; J = {}; s.lm = False; oa = s.oa; seen = {}
        for it in range(300):
            s.lm = False
            A = np.zeros((m, m)); b = np.zeros(m); A[range(nn - 1), range(nn - 1)] += getattr(s, "gmin", 1e-11)
            def g(a, c, G):
                if a: A[a - 1, a - 1] += G
                if c: A[c - 1, c - 1] += G
                if a and c: A[a - 1, c - 1] -= G; A[c - 1, a - 1] -= G
            def gm(a, c, p, q, G):
                for o, w in ((a, 1), (c, -1)):
                    if o:
                        if p: A[o - 1, p - 1] += w * G
                        if q: A[o - 1, q - 1] -= w * G
            def i(a, c, I):  # current I runs from a to c inside the part
                if a: b[a - 1] -= I
                if c: b[c - 1] += I
            def br(k, a, c):
                if a: A[a - 1, k] += 1; A[k, a - 1] += 1
                if c: A[c - 1, k] -= 1; A[k, c - 1] -= 1
            lim = 0.0
            if s.cst and "#x" in st:  # stray capacitance of every node, so that two transistors can flip
                for q in range(min(s.br.values(), default=s.m)):
                    if q in s.nox: continue
                    A[q, q] += s.cst / dt; b[q] += s.cst / dt * st["#x"][q]
            for p in s.P:
                t_, n, K = p["t"], p["n"], p["k"]; N = [s.net(q) for q in p["pins"]]; v = va.get(n); v = v(t) if callable(v) else v
                if isinstance(v, str): continue  # "x": this part is broken
                if t_ in ("R", "POT", "LAMP", "MOT", "SPK", "NTC", "LDR", "FUSE", "BOX", "X"): g(*N, 1 / max(v or K.get("r", 1e3), 1e-6))
                elif t_ == "SW": g(*N, 1 / (1e-3 if v else 1e10))
                elif t_ == "VM": g(*N, 1 / v if v else 1e-9)
                elif t_ == "OPEN": pass
                elif t_ in ("C", "CP"): G = v / dt; g(*N, G); i(*N, -G * st.get(n, 0.0))
                elif t_ == "I": i(*N, v)
                elif t_ in ("V", "BAT", "AC", "PULSE"): k = s.br[n]; br(k, *N); b[k] += v; A[k, k] -= K.get("ri", 0)
                elif t_ == "AM": br(s.br[n], *N)
                elif t_ == "RAIL": k = s.br[n]; A[N[0] - 1, k] += 1; A[k, N[0] - 1] += 1; b[k] += v
                elif t_ == "L": k = s.br[n]; br(k, *N); G = v / dt; A[k, k] -= G + K.get("rs", 0); b[k] -= G * st.get(n, 0.0)
                elif t_ in ("D", "Z", "LED", "SCH", "PD", "VAR", "TUN", "SOL"): 
                    I, G, u = s._dio(t_, K, v, s._lim(J, n, t_, K, v, V(N[0]) - V(N[1]))); g(*N, G); i(*N, I - G * u)
                elif t_ in ("NPN", "PNP"):
                    B = N[0]; C, E = (N[1], N[2]) if t_ == "NPN" else (N[2], N[1]); w = 1 if t_ == "NPN" else -1; bF, bR, Is = va.get(n + ".b", K.get("b", 100)), K.get("br", 2), K.get("is", 1.5e-14)
                    e = lambda u: (math.exp(min(u, 1.2) / VT) * (1 + max(0, u - 1.2) / VT)); be, bc = s._lim(J, n + '1', 'Q', K, 0, w * (V(B) - V(E))), s._lim(J, n + '2', 'Q', K, 0, w * (V(B) - V(C))); f1, f2 = Is * (e(be) - 1), Is * (e(bc) - 1); g1, g2 = Is * e(be) / VT, Is * e(bc) / VT
                    va_ = K.get("va"); q = 1 + max(0, -bc) / va_ if va_ else 1; ic = (f1 - f2) * q - f2 / bR; ib = f1 / bF + f2 / bR
                    for (a, c, I, Gb, Gc) in ((C, E, ic, g1 * q, -g2 * q - g2 / bR), (B, E, ib, g1 / bF, g2 / bR)):
                        gm(a, c, B, E, Gb); gm(a, c, B, C, Gc); i(a, c, w * I - Gb * w * be - Gc * w * bc)
                elif t_ in ("NMOS", "PMOS", "NJF", "PJF", "DMOS"):
                    Gt = N[0]; Dn, S = (N[1], N[2]) if t_ in ("NMOS", "NJF", "DMOS") else (N[2], N[1]); w = 1 if t_ in ("NMOS", "NJF", "DMOS") else -1; vt = K.get("vt", 2.0); k = K.get("kn", 2e-3); la = K.get("la", 0.0)
                    if t_ in ("NJF", "PJF"): vt = K.get("vp", -4.0); k = K.get("idss", 8e-3) / vt ** 2
                    ds = w * (V(Dn) - V(S)); swp = ds < 0 and "ron" not in K
                    if swp: Dn, S, ds = S, Dn, -ds
                    ov = w * (V(Gt) - V(S)) - vt
                    if "ron" in K: Go = 1 / K["ron"] if ov > 0 else 1e-9; I = Go * ds; Gm = 0.0   # a pure switch: closed = ron ohms
                    elif ov <= 0: I = Gm = 0.0; Go = 1e-10
                    elif ds >= ov: I = k * ov * ov * (1 + la * ds); Gm = 2 * k * ov * (1 + la * ds); Go = k * ov * ov * la + 1e-10
                    else: I = k * (2 * ov * ds - ds * ds) * (1 + la * ds); Gm = 2 * k * ds * (1 + la * ds); Go = 2 * k * (ov - ds) + 1e-10
                    gm(Dn, S, Gt, S, Gm); g(Dn, S, Go); i(Dn, S, w * (I - Gm * (ov + vt) - Go * ds))
                elif t_ == "DIAC":  # blocks up to vbo in both directions, then it conducts with von left on it
                    z = s.scr.get(n, 0); G = 1 / K.get("ron", 10) if z else 1e-9; g(*N, G); i(*N, -G * z * K.get("von", 22.0))
                elif t_ == "SRF":
                    z = s.scr.get(n, K.get("q0", 0)); vs = K.get("vs", 9.0)
                    for o, q in ((N[2], z), (N[3], 1 - z)): g(o, 0, 1 / 50); i(o, 0, -vs * q / 50)
                elif t_ == "T555":
                    z = s.scr.get(n, K.get("q0", 0)); g(N[0], N[4], 1 / 5e3); g(N[4], N[1], 1 / 1e4); g(N[5], N[0] if z else N[1], 1 / K.get("ro", 20)); g(N[6], N[1], 1e-9 if z else 1 / K.get("rd", 10))
                elif t_ == "UJT":
                    z = s.scr.get(n, 0); rb = K.get("rbb", 7e3)
                    if z: g(N[1], N[2], 1 / (rb * (1 - K.get("eta", .6)))); G = 1 / K.get("ron", 30); g(N[0], N[2], G); i(N[0], N[2], -G * K.get("von", 1.0))
                    else: g(N[1], N[2], 1 / rb); g(N[0], N[2], 1e-9)
                elif t_ in ("SCR", "TRIAC"):
                    z = s.scr.get(n, 0); g(N[0], N[2], 1 / K.get("rg", 100))
                    if z: G = 1 / K.get("ron", .02); g(N[1], N[2], G); i(N[1], N[2], -G * z * K.get("von", 1.0))
                    else: g(N[1], N[2], 1e-8)
                elif t_ == "OA":
                    k = s.br[n]; Av, hi, lo, tau = K.get("A", 2e5), K["vs"], K["lo"], K.get("tau", 1e-7); md = (hi + lo) / 2; r = dt / (tau + dt); o0 = st.get(n, 0.0); z = oa.get(n, 0); A[N[2] - 1, k] += 1; A[k, N[2] - 1] += 1
                    if abs(z) == 2: b[k] += o0 + z / 2 * K["sr"] * dt
                    elif z: b[k] += o0 + r * ((hi if z > 0 else lo) - o0)
                    else:
                        if N[0]: A[k, N[0] - 1] -= r * Av
                        if N[1]: A[k, N[1] - 1] += r * Av
                        b[k] += o0 + r * (md - o0)
                elif t_ == "REG":
                    k = s.br[n]; w = K["w"]; I_, G_, O_ = N; i(I_, G_, w * K["iq"]); low = oa.get(n, 0)
                    if O_: A[O_ - 1, k] += 1; A[k, O_ - 1] += 1
                    if I_: A[I_ - 1, k] -= 1
                    z = I_ if low else G_; b[k] += -w * K["drop"] if low else w * K["vref"]
                    if z: A[k, z - 1] -= 1
                elif t_ == "TR":
                    k = s.br[n]; a, c, d, e_ = N[:4]
                    for j, (h, l, rr) in enumerate([(d, e_, v)] if not p["ct"] else [(d, N[4], v / 2), (N[4], e_, v / 2)]):
                        kk = k + j
                        for o, w in ((h, 1), (l, -1), (a, -rr), (c, rr)):
                            if o: A[kk, o - 1] += w; A[o - 1, kk] -= w
                else: raise KeyError(t_)
            y = np.linalg.solve(A, b); d = y - x; mx = np.max(np.abs(d[:nn - 1])) if nn > 1 else 0; ch = False; W = lambda n: 0.0 if n == 0 else y[n - 1]
            for p in s.P:  # regulator chips: they regulate, or the input is too low
                if p["t"] != "REG": continue
                n, K = p["n"], p["k"]; I_, G_, O_ = [W(s.net(q)) for q in p["pins"]]; w, z = K["w"], oa.get(n, 0); nz = (1 if w * (I_ - O_) < K["drop"] - 1e-9 else 0) if not z else (0 if w * (O_ - G_) > K["vref"] + 1e-9 else 1)
                if nz != z: oa[n] = nz; ch = True
            for p in s.P:
                if p["t"] != "DIAC" or mx > 1e-3: continue
                n, K = p["n"], p["k"]; u = W(s.net(p["pins"][0])) - W(s.net(p["pins"][1])); z = nz = s.scr.get(n, 0)
                if not z and abs(u) > K.get("vbo", 32.0): nz = 1 if u > 0 else -1
                elif z and (z * u - K.get("von", 22.0)) / K.get("ron", 10) < K.get("ih", 1e-4): nz = 0
                if nz != z: s.scr[n] = nz; ch = True
            for p in s.P:  # unijunction transistors: they break down at eta * VBB + vd, and recover below the valley current
                if p["t"] != "UJT" or mx > 1e-3: continue
                n, K = p["n"], p["k"]; E_, B2, B1 = [W(s.net(q)) for q in p["pins"]]; z = s.scr.get(n, 0); nz = z
                if not z and E_ - B1 > K.get("eta", .6) * (B2 - B1) + K.get("vd", .6): nz = 1
                elif z and (E_ - B1 - K.get("von", 1.0)) / K.get("ron", 30) < K.get("iv", 4e-3): nz = 0
                if nz != z: s.scr[n] = nz; ch = True
            for p in s.P:  # the memory of the 555: trigger under a third sets it, threshold over two thirds clears it
                if p["t"] not in ("SRF", "T555") or mx > 1e-3: continue
                n, K = p["n"], p["k"]; N = [s.net(q) for q in p["pins"]]; z = s.scr.get(n, K.get("q0", 0)); nz = z
                if p["t"] == "SRF": st1, rs = W(N[1]) > K.get("vs", 9.0) / 2, W(N[0]) > K.get("vs", 9.0) / 2
                else: b0 = W(N[1]); st1, rs = W(N[2]) - b0 < (W(N[4]) - b0) / 2, W(N[3]) > W(N[4])
                if p["t"] == "T555" and K.get("rst") and W(N[7]) - W(N[1]) < .7: nz = 0
                elif st1: nz = 1
                elif rs: nz = 0
                if nz != z: s.scr[n] = nz; ch = True
            for p in s.P:  # thyristors: a gate current starts them, too little current ends it
                if p["t"] not in ("SCR", "TRIAC") or mx > 1e-3: continue
                n, K = p["n"], p["k"]; Gn, A_, K_ = [W(s.net(q)) for q in p["pins"]]; z = s.scr.get(n, 0); u = A_ - K_; ig = (Gn - K_) / K.get("rg", 100); trig = (ig if p["t"] == "SCR" else abs(ig)) >= K.get("igt", 5e-3); von = K.get("von", 1.0); nz = z
                if not z and trig and (u > von or p["t"] == "TRIAC" and u < -von): nz = 1 if u > 0 else -1
                elif z and (z * u - von) / K.get("ron", .02) < (0 if trig else K.get("ih", .02)): nz = 0
                if nz != z: s.scr[n] = nz; ch = True
            for p in s.P:  # the op-amps: linear, at a rail, or as fast as they can
                if p["t"] != "OA": continue
                n, K = p["n"], p["k"]; N = [s.net(q) for q in p["pins"]]; hi, lo = K["vs"], K["lo"]; Av, sl, z = K.get("A", 2e5), K.get("sr"), oa.get(n, 0); w = Av * (W(N[0]) - W(N[1])) + (hi + lo) / 2; o0 = st.get(n, 0.0); vo = W(N[2]); nz = z
                if z == 0: nz = 1 if vo > hi + 1e-6 else -1 if vo < lo - 1e-6 else 0
                elif z == 1 and w < hi - 1e-6: nz = 0
                elif z == -1 and w > lo + 1e-6: nz = 0
                if sl and dt < 1:
                    if abs(z) == 2: nz = z if (min(hi, max(lo, w)) - o0) * z > 2 * sl * dt * .999 else 0
                    elif abs(vo - o0) > sl * dt * 1.0001: nz = 2 if vo > o0 else -2
                if nz != z:
                    c = seen.setdefault(n, []); c.append(z)
                    if z == 0 and nz in c and len(c) < 9: nz = -nz  # it can't stay in the middle: it falls to the other side
                    oa[n] = nz; ch = True
            if mx < (1e-7 if it < 25 else 2e-5 if it < 90 else 3e-4) and it and not s.lm and not ch: return y
            f = min(1.0, 3 / mx) if mx > 3 and s.mos and not ch else 1.0
            x = x + (f if it < 30 else f * .5 if it < 100 else f * .15) * d
        raise RuntimeError(f"no solution at t={t} mx={mx:.2g} lm={s.lm} ch={ch} J={J} oa={oa}")
    def _lim(s, J, n, t, K, v, u):
        """Newton steps over a junction must stay small, else the exponential explodes"""
        o = J.get(n); nv = K.get("nf", 2.0 if t == "LED" else 1.0) * VT; vf = K.get("vf", dict(LED=2.0, SCH=.3).get(t, .7)); vc = vf - .1
        if o is None: o = min(u, vc) if u > 0 else u
        z = u
        if u > vc and abs(u - o) > 2 * nv: z = (o + nv * math.log(1 + (u - o) / nv) if u > o else o - 4 * nv) if o > vc - .1 else vc
        elif t == "Z" and u < -v - .05 and abs(u - o) > .05: z = max(u, o - .05) if o < -v + .05 else -v
        if abs(z - u) > 1e-9: s.lm = True
        J[n] = z; return z
    def _dio(s, t, K, v, u):
        nf, vf, i0 = K.get("nf", 1.0), K.get("vf", dict(LED=2.0, SCH=.3).get(t, .7)), K.get("i0", 1e-2)
        if t == "LED": nf = K.get("nf", 2.0)
        Is = i0 / math.exp(vf / (nf * VT)); a = u / (nf * VT); c = (vf + .25) / (nf * VT)
        if a < c: e = math.exp(a); I, G = Is * (e - 1), Is * e / (nf * VT)
        else: e = math.exp(c); I, G = Is * (e * (1 + a - c) - 1), Is * e / (nf * VT)
        G += 1e-9; I += 1e-9 * u
        if t == "Z": z = -(u + v) / .02; e = math.exp(min(z, 30)) * (1 + max(0, z - 30)); I -= 5e-3 * e; G += 5e-3 * math.exp(min(z, 30)) / .02
        if t in ("PD", "SOL"): I -= K.get("ph", 0) if v is None else v
        return I, G, u
    def _cur(s, x, st, t, dt, va):
        """the current that runs into every pin of every part"""
        V = lambda n: 0.0 if n == 0 else x[n - 1]; O = {}
        for p in s.P:
            t_, n, K = p["t"], p["n"], p["k"]; N = [s.net(q) for q in p["pins"]]; v = va.get(n); v = v(t) if callable(v) else v; u = V(N[0]) - V(N[1]) if len(N) > 1 else 0
            if isinstance(v, str): O[n] = [0] * len(N)
            elif t_ in ("R", "POT", "LAMP", "MOT", "SPK", "NTC", "LDR", "FUSE", "BOX", "X"): I = u / max(v or K.get("r", 1e3), 1e-6); O[n] = [I, -I]
            elif t_ == "SW": I = u / (1e-3 if v else 1e10); O[n] = [I, -I]
            elif t_ == "VM": I = u / v if v else 0; O[n] = [I, -I]
            elif t_ == "OPEN": O[n] = [0, 0]
            elif t_ in ("C", "CP"): I = v / dt * (u - st.get(n, 0.0)) if dt < 1e6 else 0.0; O[n] = [I, -I]
            elif t_ == "I": O[n] = [v, -v]
            elif t_ in ("V", "BAT", "AC", "PULSE", "AM", "L"): I = x[s.br[n]]; O[n] = [I, -I]
            elif t_ == "RAIL": O[n] = [x[s.br[n]]]
            elif t_ in ("NPN", "PNP"):
                w = 1 if t_ == "NPN" else -1; C, E = (N[1], N[2]) if w > 0 else (N[2], N[1]); bF, bR, Is = va.get(n + ".b", K.get("b", 100)), K.get("br", 2), K.get("is", 1.5e-14); e = lambda q: math.exp(min(q, 1.2) / VT) * (1 + max(0, q - 1.2) / VT)
                be, bc = w * (V(N[0]) - V(E)), w * (V(N[0]) - V(C)); f1, f2 = Is * (e(be) - 1), Is * (e(bc) - 1); q = 1 + max(0, -bc) / K["va"] if K.get("va") else 1; ic, ib = w * ((f1 - f2) * q - f2 / bR), w * (f1 / bF + f2 / bR); O[n] = [ib, ic, -ic - ib] if w > 0 else [ib, -ic - ib, ic]
            elif t_ in ("NMOS", "PMOS", "NJF", "PJF", "DMOS"):
                w = 1 if t_ in ("NMOS", "NJF", "DMOS") else -1; D, S = (N[1], N[2]) if w > 0 else (N[2], N[1]); vt, k, la = K.get("vt", 2.0), K.get("kn", 2e-3), K.get("la", 0.0)
                if t_ in ("NJF", "PJF"): vt = K.get("vp", -4.0); k = K.get("idss", 8e-3) / vt ** 2
                ds = w * (V(D) - V(S)); r = 1
                if ds < 0 and 'ron' not in K: D, S, ds, r = S, D, -ds, -1
                ov = max(0, w * (V(N[0]) - V(S)) - vt); I = (k * ov * ov if ds >= ov else k * (2 * ov * ds - ds * ds)) * (1 + la * ds) * r * w; I = (ds / K['ron'] if ov > 0 else 0.0) * r * w if 'ron' in K else I; O[n] = [0, I, -I] if w > 0 else [0, -I, I]
            elif t_ == "DIAC": z = s.scr.get(n, 0); I = (u - z * K.get("von", 22.0)) / K.get("ron", 10) if z else u * 1e-9; O[n] = [I, -I]
            elif t_ == "SRF":
                z = s.scr.get(n, K.get("q0", 0)); vs = K.get("vs", 9.0); O[n] = [0, 0, (V(N[2]) - vs * z) / 50, (V(N[3]) - vs * (1 - z)) / 50]
            elif t_ == "T555":
                z = s.scr.get(n, K.get("q0", 0)); vv, vg, vc, vo, vd = V(N[0]), V(N[1]), V(N[4]), V(N[5]), V(N[6]); i5 = (vv - vc) / 5e3; ig5 = (vc - vg) / 1e4; io = (vo - (vv if z else vg)) / K.get("ro", 20); id_ = (vd - vg) * (1e-9 if z else 1 / K.get("rd", 10))
                O[n] = [i5 - (io if z else 0), -ig5 - id_ - (0 if z else io), 0, 0, ig5 - i5, io, id_, 0]
            elif t_ == "UJT":
                z = s.scr.get(n, 0); u = V(N[0]) - V(N[2]); ie = (u - K.get("von", 1.0)) / K.get("ron", 30) if z else u * 1e-9; ib = (V(N[1]) - V(N[2])) / (K.get("rbb", 7e3) * (1 - K.get("eta", .6) if z else 1)); O[n] = [ie, ib, -ie - ib]
            elif t_ in ("SCR", "TRIAC"):
                z = s.scr.get(n, 0); ig = (V(N[0]) - V(N[2])) / K.get("rg", 100); u = V(N[1]) - V(N[2]); I = (u - z * K.get("von", 1.0)) / K.get("ron", .02) if z else u * 1e-8; O[n] = [ig, I, -I - ig]
            elif t_ == "OA": O[n] = [0, 0, x[s.br[n]]]
            elif t_ == "REG": j = x[s.br[n]]; q = K["w"] * K["iq"]; O[n] = [q - j, -q, j]
            elif t_ == "TR":
                k = s.br[n]
                if p["ct"]: i1, i2 = x[k], x[k + 1]; ip = (i1 + i2) * v / 2; O[n] = [ip, -ip, -i1, i2, i1 - i2]
                else: i1 = x[k]; O[n] = [v * i1, -v * i1, -i1, i1]
            else: I = s._dio(t_, K, v, u)[0]; O[n] = [I, -I]
        return O
    def _dc0(s, x, t, va):
        """the resting point. if it isn't found at once: first with a small leak at every node, that gets smaller and smaller"""
        try: return s._step(x, {}, t, 1e12, va, None)
        except RuntimeError as e:
            x = x * 0
            for q in [10 ** (-i / 2) for i in range(4, 23)]:
                s.gmin = q
                try: x = s._step(x, {}, t, 1e12, va, None)
                except RuntimeError: s.gmin = 1e-11; raise
            s.gmin = 1e-11; return x
    def solve(s, vals=None, T=None, dt=None, ic=None, warm=0, events=()):
        """vals = changed values. T: transient from 0 to T; warm = time that runs before. Returns the times, node voltages and pin currents"""
        E, comp, ids, n, deg, term = s.nets(); s._build(comp, ids, n); s._E, s._comp, s._ids, s._deg, s._term = E, comp, ids, deg, term
        s.nox = {s.net(p["pins"][j]) - 1 for p in s.P for n_, j in s.dry if p["n"] == n_}  # nodes without stray capacitance
        va = {**s.vals, **(vals or {})}; names = {p["n"]: p for p in s.P}
        for k in va: assert k in s.vals or k.split(".")[0] in s.vals, f"no part {k}"
        st = dict(ic or {})
        def keep(x, d):
            if s.cst: st["#x"] = x.copy()
            for p in s.P:
                N = [s.net(q) for q in p["pins"]]; V = lambda n: 0.0 if n == 0 else x[n - 1]
                if p["t"] in ("C", "CP"): st[p["n"]] = V(N[0]) - V(N[1])
                elif p["t"] == "L": st[p["n"]] = x[s.br[p["n"]]]
                elif p["t"] == "OA": st[p["n"]] = V(N[2])
        x = np.zeros(s.m)
        if T is None: x = s._dc0(x, 0.0, va); return [0.0], np.array([x]), [s._cur(x, {}, 0.0, 1e12, va)]
        if ic is None:
            x = s._dc0(x, -warm, va); keep(x, 0)
        k = int(round((T + warm) / dt)); ts, X, I = [], [], []
        for j in range(k + 1):
            t = -warm + j * dt
            try:
                y = s._step(x, st, t, dt, va, x)
                if s.cst and j: assert abs(y - x)[:min(s.br.values(), default=s.m)].max() < .4  # a jump: follow it in small steps
            except (RuntimeError, AssertionError):
                if not s.cst: raise
                u, h = 0.0, dt * 1e-6  # the flip in very small steps, that get longer again
                while u < dt * .999999:
                    h = min(h, dt - u)
                    try:
                        y = s._step(x, st, t - dt + u + h, h, va, x)
                        if s.dry and h > 5 * s.cst: assert abs(y - x)[:min(s.br.values(), default=s.m)].max() < .3  # not the other solution
                    except (RuntimeError, AssertionError):
                        h /= 4
                        if h < 1e-16: raise
                        continue
                    u += h; h *= 1.6; x = y; keep(x, h)
            if t > -dt / 2: ts.append(t); X.append(y.copy()); I.append(s._cur(y, st, t, dt, va))
            x = y; keep(x, dt)
        return ts, np.array(X), I
    # ---- block for the whiteboard ----
    def _sig(s, q, X, I):
        """"V(a)", "V(a,b)", "I(R1)", "I(Q1.C)", "P(R1)" as a row of numbers. a = name of a node, or part.pin (R1.1 = first end)"""
        def nv(a):
            a = a.strip()
            if a in s.N: k = s.net(s.N[a])
            else: n, _, pn = a.partition("."); p = next(p for p in s.P if p["n"] == n); k = s.net(p["pins"][(p["names"].index(pn) if "names" in p else int(pn or 1) - 1)])
            return np.zeros(len(X)) if k == 0 else X[:, k - 1]
        t, a = q[0], q[q.index("(") + 1:-1]
        if t == "V":
            if "," in a: u, w = a.split(","); return nv(u) - nv(w)
            if a in s.N or "." in a: return nv(a)
            return nv(a + ".1") - nv(a + ".2")
        n, _, pn = a.partition("."); p = next(p for p in s.P if p["n"] == n); j = p["names"].index(pn) if pn and "names" in p else 0; c = np.array([z[n][j] for z in I])
        return c if t == "I" else c * (nv(n + ".1") - nv(n + ".2"))
    def _pack(s, X, I, cues=None):
        S = []; tol = 1e-4
        def ref(a):
            a = np.asarray(a, float); m = np.max(np.abs(a)); 
            if m < 1e-9: return 0
            for j, z in enumerate(S):
                if np.max(np.abs(z - a)) < tol * m: return j + 1
                if np.max(np.abs(z + a)) < tol * m: return -j - 1
            S.append(a); return len(S)
        # current of every piece of wire: Kirchhoff on the wires of each net
        E, comp, ids, deg, term = s._E, s._comp, s._ids, s._deg, s._term; pts = sorted({p for e in E for p in e[:2]} | {q for p in s.P for q in p["pins"]}); ix = {p: k for k, p in enumerate(pts)}; earth = len(pts); M = len(E) + len(s.G); L = np.zeros((M, earth + 1))
        for j, (a, b, _) in enumerate(E): r = 1 / max(.05, math.dist(a, b)); L[j, ix[a]] = r; L[j, ix[b]] = -r
        for j, (g, _) in enumerate(s.G): 
            if g in ix: L[len(E) + j, ix[g]] = 1000; L[len(E) + j, earth] = -1000
        w = np.array([1 / max(.05, math.dist(a, b)) for a, b, _ in E] + [1000.0] * len(s.G)); Q = np.zeros((len(I), earth + 1))
        for r, o in enumerate(I):
            for p in s.P:
                for q, c in zip(p["pins"], o[p["n"]]): Q[r, ix[q]] -= c
                if p["t"] == "RAIL": Q[r, earth] += o[p["n"]][0]
        inc = (L != 0) * np.sign(L); lap = inc.T @ (w[:, None] * inc); phi = Q @ np.linalg.pinv(lap, rcond=1e-9); J = (phi @ inc.T) * w  # current from a to b
        nx = {}
        for j, (a, b, i) in enumerate(E): nx.setdefault(a, []).append((j, b, 1)); nx.setdefault(b, []).append((j, a, -1))
        stop = lambda p: deg.get(p, 0) != 2 or p in term or p in [g for g, _ in s.G]; used = set(); paths = []
        def walk(p, j, q, sg):
            P = [p, q]; js = [(j, sg)]; used.add(j)
            while not stop(q) and q != p:
                nxt = [z for z in nx[q] if z[0] not in used and s.W[E[z[0]][2]] is s.W[E[j][2]]] or []
                if not nxt: break
                j2, q2, s2 = nxt[0]; used.add(j2); js.append((j2, s2)); P.append(q2); q = q2; j = j2
            o = [P[0]]  # corners only
            for a, b, c in zip(P, P[1:], P[2:]):
                if abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) > 1e-6: o.append(b)
            o.append(P[-1]); w_ = s.W[E[js[0][0]][2]]; paths.append(dict(p=o, i=ref(J[:, js[0][0]] * js[0][1]), v=vref(p), **{k: w_[k] for k in ("at", "off") if w_[k]}))
        vref = lambda p: 0 if s.net(p) == 0 else ref(X[:, s.net(p) - 1])
        for p in sorted(nx):
            if stop(p):
                for j, q, sg in nx[p]:
                    if j not in used: walk(p, j, q, sg)
        for j, (a, b, _) in enumerate(E):
            if j not in used: walk(a, j, b, 1)
        cnt = {}
        seen_ = [q for p in s.P if not p["k"].get("hid") for q in p["pins"]]
        for p in pts: cnt[p] = deg.get(p, 0) + seen_.count(p)
        dots = [dict(p=p, v=vref(p), at=next((s.W[e[2]]["at"] for e in sorted(E, key=lambda e: _T(s.W[e[2]]["at"]), reverse=True) if p in e[:2]), None)) for p in pts if cnt[p] >= 3]
        PT = []
        for p in s.P:
            o = dict(t=p["t"], n=p["n"], i=[ref([z[p["n"]][j] for z in I]) for j in range(len(p["pins"]))], v=[vref(q) for q in p["pins"]])
            if p["k"].get("hid"): o["hid"] = 1  # a part of the calculation that nobody sees (the magnetizing coil of a transformer)
            for k in ("a", "b", "c", "fl", "s", "up", "ct", "hh", "at", "off"):
                if p.get(k) is not None and not (k in ("fl", "s") and p[k] == 1): o[k] = p[k]
            if p["t"] in ("C", "CP", "D", "Z", "LED", "SCH", "PD", "VAR", "TUN", "SOL", "DIAC"): o["u"] = ref(s._sig(f"V({p['n']})", X, I))
            for k in ("col", "load", "body", "name", "w", "bh"):
                if k in p["k"]: o[k] = p["k"][k]
            if p["t"] in ("NPN", "PNP", "NMOS", "PMOS", "NJF", "PJF", "DMOS", "IGBT", "SCR", "TRIAC", "UJT", "OA", "REG", "SRF", "T555"): o["pins"] = p["pins"]
            if p["t"] == "TR": o["pins"] = p["pins"]
            PT.append(o)
        pr = [{**{k: z[k] for k in ("x", "y", "u", "d", "c", "h", "at", "pre")}, **({"off": z["off"]} if z["off"] else {}), "k": z["k"], "r": ref(s._sig(z["q"], X, I))} for z in s.probes]
        lb = [{k: v for k, v in dict(x=round(l["x"], 3), y=round(l["y"], 3), h=l["h"], c=l["c"], v=l["v"], off=l["off"]).items() if v is not None} for l in s._L]
        return S, ref, dict(paths=paths, dots=dots, parts=PT, probes=pr, labs=lb, gnds=[dict(p=g, **({"at": a} if a else {})) for g, a in s.G])
    def dc(s, /, st=(("0", {}),), rows=(), sec=.9, **k):
        """states one after the other: st = [(cue, {part: new value})], the changes add up. Texts of the values change with them"""
        s.scr = {}; cur = {}; XX, II, cu = [], [], []; s._L = [dict(l, v=list(l["v"])) for l in s.labs]
        for at, ch in st:
            cur = {**cur, **{a: b for a, b in ch.items() if a != "_t"}}; _, X, I = s.solve(cur); XX.append(X[-1]); II.append(I[-1]); cu.append(at)
            for l in s._L:
                n, isv = l["of"]
                if isv and isinstance(ch.get(n), str): continue
                if isv and n in ch and at != "0": t = ch.get("_t", {}).get(n) or eng(ch[n], UNIT.get(next(p["t"] for p in s.P if p["n"] == n), "V")); l["v"].append([t, at])
                elif isv and n in ch: l["v"] = [[ch.get("_t", {}).get(n) or eng(ch[n], UNIT.get(next(p["t"] for p in s.P if p["n"] == n), "V")), l["v"][0][1]]]
        s.X, s.I = np.array(XX), II; S, ref, d = s._pack(s.X, s.I); sws = {p["n"]: s._sw(p, st) for p in s.P if p["t"] == "SW"}
        for p in d["parts"]:
            if p["t"] == "SW": p["sw"] = sws[p["n"]]
            if p["t"] in ("R", "POT"): p["bd"] = [["0", bands(s.vals[p["n"]])]] + [[a, bands(ch[p["n"]])] for a, ch in st if p["n"] in ch and not isinstance(ch[p["n"]], str)]
            for a, ch in st:
                if p["n"] in ch: p.pop("dead", 0)
                if isinstance(ch.get(p["n"]), str): p["dead"] = a
        return dict(k="ckt", at=k.pop("at", "0"), mode="dc", cu=cu, sec=sec, S=[[_r(v) for v in a] for a in S], **d, **k)
    def _sw(s, p, st):
        v = s.vals[p["n"]]; L = [["0", 1 if v else 0]]
        for at, ch in st:
            if p["n"] in ch: L.append([at, 1 if ch[p["n"]] else 0])
        return L
    def tr(s, T, /, st=(), rows=(), per=None, dt=None, n=None, vals=None, warm=0, ic=None, sc=None, **k):
        """time: T = end, per = length of one cycle (the unit of the phases, and the loop of `run`), st = [(cue, phase, sec)].
        rows = [dict(q="V(out)", n="output", c="bin", hi=10, lo=-10, at=cue, also=[("V(in)", "dec")])]; sc = dict(x, w, y, h) place of the scope"""
        s.scr = {}; per = per or T; n = n or max(120, min(600, int(120 * T / per))); dt = dt or T / n / 8; sub = max(1, int(round(T / n / dt))); dt = T / n / sub; s._L = s.labs
        ts, X, I = s.solve(vals, T=T, dt=dt, ic=ic, warm=warm); X, I = X[::sub], I[::sub]; s.X, s.I, s.ts = X, I, ts[::sub]; S, ref, d = s._pack(X, I); R = []
        for p in d["parts"]:
            if p["t"] in ("R", "POT"): p["bd"] = [["0", bands({**s.vals, **(vals or {})}[p["n"]])]]
        for r in rows:
            q = dict(r); q["r"] = ref((s._sig(r["q"], X, I) - r.get("off", 0)) * r.get("k", 1)); q["also"] = [[ref(s._sig(a, X, I) * r.get("k", 1)), c] for a, c in r.get("also", [])]
            for z in [q["r"]] + [a for a, _ in q["also"]]:
                if z: m = np.asarray(S[abs(z) - 1]) * (1 if z > 0 else -1); assert m.max() <= r["hi"] * 1.02 + 1e-9 and m.min() >= r.get("lo", 0) - abs(r.get("lo", 0)) * .02 - 1e-9 and (r.get("lo", 0) <= 0 or m.min() >= r["lo"] - .02 * (r["hi"] - r["lo"])), f"{r['q']}: {m.min():.3g}..{m.max():.3g} leaves the scope"
            q.pop("q"); q.pop("k", 0); q.pop("off", 0); R.append(q)
        for p in d["parts"]:
            q = next(z for z in s.P if z["n"] == p["n"])
            if p["t"] == "SW":
                f = {**s.vals, **(vals or {})}[p["n"]]; p["swr"] = ref(np.array([1.0 if (f(t) if callable(f) else f) else 1e-9 for t in s.ts]))
        return dict(k="ckt", at=k.pop("at", "0"), mode="tr", Tm=T / per, st=[dict(at=a, to=b, sec=c) for a, b, c in st], S=[_b64(a) for a in S], rows=R, **({"sc": sc} if sc else {}), **d, **k)
    def val(s, q, i=-1): return float(s._sig(q, s.X, s.I)[i])
    def wave(s, q): return s._sig(q, s.X, s.I)
def _b64(a):
    import base64
    m = float(np.max(np.abs(a))) or 1.0; m = m if _r(m) else 1.0; return [_r(m), base64.b64encode(np.round(np.asarray(a) / _r(m) * 32000).astype("<i2").tobytes()).decode()]
def bands(v):
    """the colour rings of a resistor: two digits and the exponent (-1 gold, -2 silver); no rings when it is a cable or an open end"""
    if isinstance(v, str) or v is None or not .1 <= v < 1e9: return None
    e = math.floor(math.log10(v) + 1e-9) - 1; q = round(v / 10 ** e)
    if q == 100: q, e = 10, e + 1
    return [q // 10, q % 10, e]
assert bands(200) == [2, 0, 1] and bands(4700) == [4, 7, 2] and bands(4.7) == [4, 7, -1] and bands(1e6) == [1, 0, 5]
def _r(v): return float(f"{v:.6g}") if abs(v) > 1e-9 else 0
sine = lambda A, f=1, off=0, ph=0: (lambda t: off + A * math.sin(2 * math.pi * f * t + ph))
square = lambda hi, lo=0, f=1, d=.5: (lambda t: hi if (t * f) % 1 < d else lo)
def _boxes(b):
    k = b.get("s", 1); X, Y = b.get("x", 0), b.get("y", 0); end = _T(b["off"]) if b.get("off") else INF; a0 = _T(b.get("at"))
    B = lambda x, y, w, h, a, z, n: (X + k * (x - w / 2), Y + k * (y - h / 2), X + k * (x + w / 2), Y + k * (y + h / 2), max(a0, a), min(end, z), n)
    for l in b["labs"]:
        z = _T(l["off"]) if l.get("off") else INF
        for i, q in enumerate(l["v"]): yield B(l["x"], l["y"], wid(q[0], l["h"]), l["h"] * .72, _T(q[1]), min(z, _T(l["v"][i + 1][1]) if i + 1 < len(l["v"]) else INF), q[0])
    for q in b["probes"]:
        z = b["S"][abs(q["r"]) - 1] if q["r"] else [0]; m = (z[0] if len(z) == 2 and isinstance(z[1], str) else max(abs(v) for v in z)) * q["k"]; t = f"{q['pre']}-{m:.{q['d']}f} {q['u']}"; yield B(q["x"], q["y"], wid(t, q["h"]), q["h"] * .72, _T(q["at"]), _T(q["off"]) if q.get("off") else INF, "live " + t)
    for p in b["parts"]:
        if "a" in p and "b" in p: 
            (x0, y0), (x1, y1) = p["a"], p["b"]; h = HB.get(p["t"], .4); ver = abs(y1 - y0) > abs(x1 - x0); t = dict(R=.5, D=.7, Z=.7, LED=.7, L=.6, C=.8, CP=.8, BAT=.9, V=.9).get(p["t"], min(1.2, 2 * h)); w, hh = (t, 2 * h) if ver else (2 * h, t); yield B((x0 + x1) / 2, (y0 + y1) / 2, w, hh, _T(p.get("at")), _T(p["off"]) if p.get("off") else INF, p["t"] + " " + p["n"])
        elif "c" in p: q = p.get("s", 1); w, h = dict(OA=(2.0, 1.9), TR=(1.7, 1.9)).get(p["t"], (1.1, 1.3)); yield B(*p["c"], w * q, h * q, _T(p.get("at")), INF, p["t"] + " " + p["n"])
    for i, r in enumerate(b.get("rows", [])): x0, W, y, H = scope(b, i); yield B(x0 + W / 2 - .2, y, W + .9, 2 * H + .2, _T(r.get("at")), INF, "scope " + r.get("n", ""))
def inner(b, name):
    """texts of a drawing that lie on each other or on a part"""
    A = list(_boxes(b)); L = [a for a in A if not re.match(r"[A-Z]+ \S+$|scope", a[6]) or a[6].startswith("live") or re.match(r"[\d.]", a[6])]
    for i, a in enumerate(L):
        for c in A:
            if c is a or (c in L and L.index(c) < i): continue
            if a[4] < c[5] and c[4] < a[5] and a[0] < c[2] - .03 and c[0] < a[2] - .03 and a[1] < c[3] - .03 and c[1] < a[3] - .03: print(f"  OVERLAP in circuit {name}: {a[6]} / {c[6]}")
    for l in [a for a in A if a in L]:  # a text on a wire
        for q in b["paths"]:
            for (x0, y0), (x1, y1) in zip(q["p"], q["p"][1:]):
                k = b.get("s", 1); X, Y = b.get("x", 0), b.get("y", 0); u0, u1, v0, v1 = X + k * min(x0, x1), X + k * max(x0, x1), Y + k * min(y0, y1), Y + k * max(y0, y1)
                if u0 < l[2] - .02 and u1 > l[0] + .02 and v0 < l[3] - .02 and v1 > l[1] + .02: print(f"  ON WIRE {name}: {l[6]} at {q['p']}"); break
def scope(b, i):
    """left end, width, middle and half height of a row; the same in cktkit.tsx"""
    n = len(b["rows"]); c = {"x": 1.3, "w": 5.9, "y": 4.6, "h": 6.1, **b.get("sc", {})}; d = c["h"] / n; return c["x"], c["w"], c["y"] - d * (i + .5) - .22, (d - .85) / 2
gqlib.EXT["ckt"] = _boxes
gqlib.EXT["plot"] = lambda b: [(b.get("x", 0) - b["w"] / 2 - .7, b.get("y", 0) - b["h"] / 2 - .5, b.get("x", 0) + b["w"] / 2 + .3, b.get("y", 0) + b["h"] / 2 + .35, _T(b.get("at")), _T(b["off"]) if b.get("off") else INF, "plot")]
def plot(x, y, w, h, xr, yr, curves=(), at="0", pts=(), xt=(), yt=(), xn="", yn="", lines=(), labs=(), off=None, **k):
    """axes with curves: curves = [dict(f=function or p=[(x, y)…], c, at, sec, n=name, nx, ny, dash)], pts = [dict(v=[(x, y, cue), …], c, n)] a point that walks, xt / yt = [(value, text)], lines = [dict(x= or y=, c, at)], labs = [(text, x, y, cue, colour)] in units of the axes"""
    C = []
    for c in curves:
        c = dict(c)
        if "f" in c: f = c.pop("f"); a, z = c.pop("r", xr); N = c.pop("N", 160); c["p"] = [(a + (z - a) * i / N, f(a + (z - a) * i / N)) for i in range(N + 1)]
        c["p"] = [[_r(a), _r(min(max(b, yr[0]), yr[1]))] for a, b in c["p"] if xr[0] - 1e-9 <= a <= xr[1] + 1e-9 and yr[0] - (yr[1] - yr[0]) * .02 <= b <= yr[1] + (yr[1] - yr[0]) * .02]; C.append(c)
    return dict(k="plot", x=x, y=y, w=w, h=h, xr=list(xr), yr=list(yr), curves=C, at=at, pts=list(pts), xt=[list(q) for q in xt], yt=[list(q) for q in yt], xn=xn, yn=yn, lines=list(lines), labs=[list(q) for q in labs], **({"off": off} if off else {}), **k)
gqlib.EXT["loop"] = gqlib.EXT["walk"] = lambda b: []
gqlib.EXT["bigr"] = lambda b: [(b.get("x", 0) - 4.8 * b.get("s", 1), b.get("y", 2) - .95 * b.get("s", 1), b.get("x", 0) + 4.8 * b.get("s", 1), b.get("y", 2) + .95 * b.get("s", 1), _T(b.get("at")), _T(b["off"]) if b.get("off") else INF, "bigr")]
gqlib.EXT["gen"] = lambda b: [(b.get("x", 0) - 6.4, b.get("y", 1.8) - 1.75, b.get("x", 0) + b.get("sx", -.6) + b.get("w", 7.2) + .2, b.get("y", 1.8) + 1.75, _T(b.get("at")), _T(b["off"]) if b.get("off") else INF, "gen")]
