"""Pictures that the 'First steps' and the 'Deep inside' parts of the ESP32 and the Raspberry Pi course share."""
import sys, pathlib; sys.path.append(str(pathlib.Path(__file__).parent / "stm32"))
from lesson import O, S
Lb = lambda at, x, y, t, h=0.5, c="white", **k: O("lbl", at, x, y, t=t, h=h, c=c, **k)
Bx = lambda at, x, y, w, h, t, c="white", **k: O("box", at, x, y, w=w, h=h, t=t, c=c, **k)
Ln = lambda pts, at="+0.0", w=0.1, c="#3a5068", **k: O("line", at, pts=pts, w=w, c=c, **{"glow": 0.2, **k})
def bread(x=-3.4, y=2.6, k=0.5, rails="0.1", five="0.2", gap="0.3"):
    """a breadboard: 2 power rails, 12 columns of 5 + 5 holes. The connected holes light up."""
    H = lambda i, j: (x + (i - 5.5) * k, y + j * k)
    o = [Bx("+0.0", x, y, 13.4 * k, 8.6 * k, "", "white", bc="#d7dde3", z=-0.3)]
    rows = [(3.6, "red"), (-3.6, "oct")] + [(j, "white") for j in (2.7, 2.2, 1.7, 1.2, 0.7)] + [(j, "white") for j in (-0.7, -1.2, -1.7, -2.2, -2.7)]
    o += [O("ball", "+0.0", *H(i, j), w=0.16 * k, c="#1b222c", z=0.0) for j, _ in rows for i in range(12)]
    o += [Ln([H(-0.3, 3.6), H(11.3, 3.6)], rails, c="red", w=0.12 * k * 2, z=0.05), Ln([H(-0.3, -3.6), H(11.3, -3.6)], rails, c="oct", w=0.12 * k * 2, z=0.05)]
    o += [Ln([H(i, 0.6), H(i, 2.8)], five, c="dec", w=0.1, z=0.06) for i in (2, 3)] + [Ln([H(i, -0.6), H(i, -2.8)], gap, c="bin", w=0.1, z=0.06) for i in (2, 3)]
    return o
def matrix(x, y, bits, at="+0.0", k=0.62, row=None, col=None, c="bin"):
    """a field of memory cells: rows and columns. row / col = [(cue, number)]: the wire that is switched on."""
    n, m = len(bits), len(bits[0]); X = lambda j: x + (j - (m - 1) / 2) * k; Y = lambda i: y - (i - (n - 1) / 2) * k; o = []
    for i in range(n): o.append(Ln([[X(0) - k, Y(i)], [X(m - 1) + k * 0.6, Y(i)]], at, w=0.04, z=-0.1))
    for j in range(m): o.append(Ln([[X(j), Y(0) + k * 0.7], [X(j), Y(n - 1) - k * 0.9]], at, w=0.04, z=-0.1))
    o += [Bx(at, X(j), Y(i), k * 0.72, k * 0.72, bits[i][j], c if bits[i][j] == "1" else "soft", th=0.8 * k * 0.6, d=0.12) for i in range(n) for j in range(m)]
    for a, i in row or []: o.append(Ln([[X(0) - k * 1.1, Y(i)], [X(m - 1) + k * 0.6, Y(i)]], a, w=0.13, c="dec", z=-0.05))
    for a, j in col or []: o.append(Ln([[X(j), Y(0) + k * 0.7], [X(j), Y(n - 1) - k * 0.9]], a, w=0.13, c="red", z=-0.05))
    return o
BITS = ["10110010", "01100101", "11010110", "00111001", "10010111", "01011100"]
def pad(name, up, strength, a=("+0.0", "0.1", "0.2", "0.3", "0.4")):
    """one pin, cut open: two transistors for the output, pull resistors, an input that only listens"""
    return [Bx(a[0], 5.2, 2.4, 2.2, 1.1, name, "dec", th=0.5), Ln([[0.3, 2.4], [4.1, 2.4]], a[0], w=0.12),
      Bx(a[1], 0.3, 4.0, 3.0, 0.95, "upper switch: 1", "bin", th=0.36), Lb(a[1], 0.3, 4.85, "3.3 V", 0.4, "red"), Ln([[0.3, 3.5], [0.3, 2.4]], a[1], c="bin"), Bx(a[1], 0.3, 0.8, 3.0, 0.95, "lower switch: 0", "oct", th=0.36), Lb(a[1], 0.3, 0.0, "GND", 0.4, "soft"), Ln([[0.3, 2.4], [0.3, 1.3]], a[1], c="oct"),
      Bx(a[2], 3.1, 3.7, 1.7, 0.75, up, "hex", th=0.34), Ln([[3.1, 3.3], [3.1, 2.4]], a[2], c="hex"), Lb(a[2], 3.1, 4.4, "pull-up", 0.36, "hex"),
      Bx(a[3], -4.8, 2.4, 4.0, 1.1, ["input", "only listens"], "white", th=0.45), O("arrow", a[3], pts=[[0.0, 2.4], [-2.6, 2.4]], c="white"), Lb(a[4], 0, -1.2, strength, 0.52, "red")]
def sar(at0="0.1"):
    q = [("more than 1.65 V?", "yes", "1"), ("more than 2.48 V?", "no", "0"), ("more than 2.06 V?", "no", "0"), ("more than 1.86 V?", "yes", "1")]
    f = [0.5, 0.75, 0.625, 0.5625]; o = [O("tank", "+0.0", -5.9, 1.5, w=1.4, h=4.6, v=0.606, c="dec", t=["2.0 V"])]
    for i, (t, r, b) in enumerate(q):
        a, e = f"0.{i+1}", ({"till": f"0.{i+2}"} if i < 3 else {}); o += [Ln([[-6.9, -0.8 + 4.6 * f[i]], [-4.9, -0.8 + 4.6 * f[i]]], a, c="red", glow=0.8, **e), Bx(a, -0.9, 3.9 - i * 1.05, 5.6, 0.88, t, "white", th=0.46), Lb(a, 3.1, 3.9 - i * 1.05, r, 0.55, "bin" if b == "1" else "red"), O("tile", a, 4.9, 3.9 - i * 1.05, t=b, w=0.72, c="bin", on0=1 if b == "0" else 0)]
    return o
def uart(at=("+0.0", "0.1", "0.2", "0.3")):
    w = "1101000001011"; W = 12.6 / len(w); lb = ["", "", "start", "1", "0", "0", "0", "0", "0", "1", "0", "stop", ""]
    return [O("wave", at[1], 0, 3.6, w=12.6, h=1.1, t=w, c="dec"), *[Lb(at[1], -6.3 + (i + 0.5) * W, 2.6, t, 0.36, "red" if t == "start" else "oct" if t == "stop" else "bin") for i, t in enumerate(lb) if t]]
