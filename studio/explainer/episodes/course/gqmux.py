"""Multiplexer circuits of the GATE questions 65 to 74, drawn like the figures in the exam (class Net of gqlib)."""
from gqlib import *
m2 = lambda s, a, b: b if int(s) else a
def one(names=("b", "a"), out="y", sel="x", x=0, y=2.2, f=None):
    """a 2:1 multiplexer"""
    n = Net(f or (lambda i: {**i, out: m2(i[sel], i[names[0]], i[names[1]])}), [" ".join([*names, sel]), out]); n.mux("M", x, y, 2.0, 2.4, out=out, sel=(("s", None),), t="MUX", tx=0.15, ty=0.15)
    n.inp(names[0], x - 3.6, y + .6).inp(names[1], x - 3.6, y - .6).inp(sel, x, y - 2.3, lx=-0.85).out(out, x + 3.4, y)
    return n.wire(names[0], names[0], "M.0").wire(names[1], names[1], "M.1").wire(sel, sel, "M.s").wire(out, "M." + out, "=" + out)
def four(inp, sel=("P", "Q"), out="f", x=0, y=2.3, f=None, vals=None, bare=(), trap=0.45, w=2.0, h=3.8, lab=("",) * 4):
    """a 4:1 multiplexer; inp = names of the four wires at the inputs (values out of f), sel = most significant first"""
    n = Net(f, [" ".join(sel), " ".join(f"I{i}" for i in range(4)), out]); h = h if trap else h + 0.6; n.box("M", x, y, w, h, "4:1\nMUX", [(str(i), 1.72 - 0.95 * i if not trap else None) for i in range(4)], [out + "|"], [(sel[0] + "|" + ("" if trap else "S1"), -0.42), (sel[1] + "|" + ("" if trap else "S0"), 0.42)], tx=0.15, ty=0.1, th=0.4, **({"mux": trap} if trap else {}))
    for i, t in enumerate(inp): Y = n.p[f"M.{i}"][1]; n.inp(f"I{i}", x - 3.0, Y, t); n.wire(f"I{i}", f"I{i}", f"M.{i}")
    n.inp(sel[0], x - 0.75, y - h / 2 - 1.15, lx=-0.75, w=0.74).inp(sel[1], x + 0.75, y - h / 2 - 1.15, lx=0.75, w=0.74).out(out, x + 2.9, y)
    for k, q in enumerate(sel): B = n.p[f"M.{q}"]; n.w.append(dict(net=q, pts=[[x + (-0.75, 0.75)[k], y - h / 2 - 0.8], [x + (-0.75, 0.75)[k], y - h / 2 - 0.45], [B[0], y - h / 2 - 0.45], [B[0], B[1]]]))
    return n.wire(out, "M." + out, "=" + out)
def f4(fn, sel, out="f"):
    """fn(selects, other inputs) = the four values at the inputs"""
    def g(i): v = [int(z) for z in fn(i)]; return {**i, **{f"I{k}": v[k] for k in range(4)}, out: v[int(i[sel[0]]) * 2 + int(i[sel[1]])]}
    return g
def hot4(sel, out="f"): return lambda i: dict(hot=f"I{int(i[sel[0]]) * 2 + int(i[sel[1]])} {out}")
D = lambda names, bits: dict(zip(names, bits))
def grid(heads, rows, x, y, at="0", dx=0.95, dy=0.85, h=0.55, ats=None, hc=None, cc=None, off=None, gap=None, hl=()):
    """a table out of letters: rows = strings or lists, ats = cue of every row, cc = colour(column, value), gap = (first column of the outputs, extra space), hl = [(row, cue, till)]"""
    X = lambda c: x + (c - (len(heads) - 1) / 2) * dx + (gap[1] * (0.5 if c >= gap[0] else -0.5) if gap else 0); L = []
    W = len(heads) * dx + (gap[1] if gap else 0) + 0.2
    for r, a, b in hl: L.append(plate(x, y - (r + 1) * dy - 0.1 * 0, W, dy * 0.92, a, b, "#35506e"))
    L += [txt(q, X(c), y, at, (hc[c] if hc else "dec"), h * 0.92, off) for c, q in enumerate(heads)]
    for r, row in enumerate(rows):
        for c, q in enumerate(row): L.append(txt(str(q), X(c), y - (r + 1) * dy, (ats[r] if ats else at), cc(c, str(q)) if cc else ("bin" if str(q) == "1" else "soft"), h, off))
    return L
