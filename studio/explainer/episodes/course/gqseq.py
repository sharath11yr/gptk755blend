"""Flip-flop circuits of the GATE questions 81 to 99, drawn like the figures in the exam. One state = one string, for example "010"."""
from gqmux import *
class Seq(Net):
    """names = outputs of the flip-flops, nxt(state string) = next state, inp(dict) = values of all other wires"""
    def __init__(s, names, nxt, inp, order=()):
        s.names, s.nxt, s.free = names.split(), nxt, {}
        super().__init__(lambda i: {"clk": 0, **i, **inp(i)}, order)
    def P(s, net, *xy, dots=(), **k):
        s.w.append(dict(net=net, pts=[[round(xy[i], 3), round(xy[i + 1], 3)] for i in range(0, len(xy), 2)], **({"dots": [list(d) for d in dots]} if dots else {}), **k)); return s
    def tap(s, net, x, y, h=0.8, t=None, lx=-0.85, w=0.72, c="dec", up=1):
        """the value of an output on a short branch above (or below) its wire"""
        s.P(net, x, y, x, y + up * (h - 0.36), dots=[(x, y)]); s.t.append(dict(net=net, x=x, y=y + up * h, t=net if t is None else t, w=w, c=c, lx=lx, ly=0)); return s
    def d(s, st, **more): return {**dict(zip(s.names, st)), **more}
    def run(s, st, n):
        L = [st]
        for _ in range(n): L.append(s.nxt(L[-1]))
        return L
    def go(s, st, look=(), at="0", x=0, y=0, sc=0.9, off=None, more=None, dl=2, **k):
        """look = [(cue, state, "wires that glow", "boxes that glow", clock?)]"""
        S = [("0" if at == "0" else at, s.d(st, **(more or {})), {})]
        for q in look:
            c, z, hot, hl, tick = (*q, "", "", 0)[:5] if len(q) < 5 else q; o = dict(hot=hot, hl=hl)
            if tick: o.update(tick=1, hot=(hot + " clk").strip())
            S.append((c, s.d(z, **(more or {})), o))
        return s.show(S, at, x, y, sc, off, dl)
def hist(L, cues, y=-1.0, x=0, dx=None, w=0.62, names="", c="bin", h=0.5, dec=False):
    """the states one after the other, with arrows; L = strings"""
    n = len(L); W = len(L[0]) * w; dx = dx or W + 0.95; X = lambda i: x + (i - (n - 1) / 2) * dx; o = []
    if names: o.append(txt(names, X(0) - W / 2 - 0.35 - wid(names, h) / 2, y, "0", "soft", h))
    for i, s in enumerate(L):
        o.append(tiles(s, X(i), y, cues[i], w, c if i else "oct"))
        if dec: o.append(txt(str(int(s, 2)), X(i), y - 0.75, cues[i], "white", 0.46))
        if i: o.append(txt("→", X(i) - dx / 2, y, cues[i], "soft", 0.55))
    return o
def ring(L, y=-1.0, **k): return hist(L, ["0"] * len(L), y, **k)
