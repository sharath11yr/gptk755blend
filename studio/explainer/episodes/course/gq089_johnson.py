from gqseq import *
L = G(__file__, "gq089", "GATE 2015: the counting sequence of a Johnson counter", "Fill It Up, Empty It Again", "Digital Electronics · GATE 2015 · 1 mark")
nx = lambda s: str(1 - int(s[-1])) + s[:-1]; R = ["0000"]
for _ in range(8): R.append(nx(R[-1]))
assert [int(s, 2) for s in R] == [0, 8, 12, 14, 15, 7, 3, 1, 0]
T3 = ["000"]; T5 = ["00000"]; B = ["0100"]
for _ in range(6): T3.append(nx(T3[-1]))
for _ in range(10): T5.append(nx(T5[-1]))
for _ in range(8): B.append(nx(B[-1]))
assert T3[-1] == "000" and len(set(T3)) == 6 and [int(s, 2) for s in T3] == [0, 4, 6, 7, 3, 1, 0] and T5[-1] == "00000" and len(set(T5)) == 10 and B[-1] == "0100" and len(set(B)) == 8 and not set(B) & set(R)
def jo(st, look=(), x=0, y=0.7, sc=0.9, at="0", n4=4):
    n = Seq("A B C D", nx, lambda i: {"nd": 1 - int(i["D"])}); X = [-4.8, -1.6, 1.6, 4.8]
    for i, a in enumerate("ABCD"): n.box(a, X[i], 1.8, 1.7, 2.2, "", [("D", 0.6), (">", -0.55)], [("q|Q", 0.6), ("n|Q̅", -0.55)], th=0.42)
    for i, a in enumerate("ABC"): n.P(a, X[i] + 0.85, 2.4, X[i + 1] - 0.85, 2.4)
    n.P("D", 5.65, 2.4, 6.4, 2.4).P("nd", 5.65, 1.25, 6.9, 1.25, 6.9, 4.4, -6.4, 4.4, -6.4, 2.4, -5.65, 2.4).P("clk", -7.2, 0.2, 4.0 - 0.25, 0.2, 4.0 - 0.25, 1.25, 3.95, 1.25, dots=[(x - 1.05, 0.2) for x in X[:3]])
    for q in X[:3]: n.P("clk", q - 1.05, 0.2, q - 1.05, 1.25, q - 0.85, 1.25)
    n.lab("clock", -7.0, -0.2, 0.4)
    for i, a in enumerate("ABCD"): n.t.append(dict(net=a, x=X[i], y=1.75, t="", w=0.72, c="bin"))
    return n.go(st, look, at, x, y, sc)
O = ["0, 1, 3, 7, 15, 14, 12, 8, 0", "0, 1, 3, 5, 7, 9, 11, 13, 15, 0", "0, 2, 4, 6, 8, 10, 12, 14, 0", "0, 8, 12, 14, 15, 7, 3, 1, 0"]; Q = lambda x, y, at="0", w=8.4, **k: dict(k="opts", t=O, ok=[3], at=at, x=x, y=y, w=w, h=0.52, dy=0.95, **k)
L.board("hook", "", [jo("0000", y=1.0, sc=0.8), txt("4-bit Johnson counter,  start 0 0 0 0", 0, 0.2, "0.1", "dec", 0.6), txt("in which order does it count?", 0, -0.9, "0.2", "bin", 0.62)],
  "Four flip-flops in a row, and one wire goes back from the end to the beginning. |That's a Johnson counter. It starts with four zeros. |In which order does it count? One, two, three? Not at all! It fills up with ones like a glass with water, and then it gets empty again.")
L.title("GATE two thousand fifteen, a four bit Johnson counter.")
L.board("read", "The one special wire", [jo("0000", [("0.1", "0000", "A B C"), ("0.2", "0000", "nd", "D A")], y=1.0, sc=0.86), txt("every box copies its left neighbour", 0, 0.0, "0.1", "white", 0.62), txt("the first box gets the OPPOSITE of the last one", 0, -1.0, "0.2", "dec", 0.62)],
  ("All boxes are D flip-flops with the same clock. |Each box copies its neighbor on the left. So the bits walk one step to the right. |Only the first box is special. Its wire comes from the not Q of the last box. So it gets the opposite of the last bit. |As long as the last bit is zero, ones come in. When the last bit is one, zeros come in.", "Shift right, opposite comes in"), acc="oct")
L.board("fill", "Four clocks: it fills up", [jo("0000", [(f"0.{k}", R[k], "nd", "A", 1) for k in range(1, 5)], y=1.05, sc=0.82), *hist(R[:5], ["0", "0.1", "0.2", "0.3", "0.4"], 0.1, 0, 3.0, 0.52, "", "bin", dec=True)],
  ("At the start, the last bit is zero. The opposite is one. |First clock: a one comes in. One, zero, zero, zero, that's eight. |Second clock: all move, and another one comes in. Twelve. |Fourteen. |And fifteen. Now all the boxes are full.", "0, 8, 12, 14, 15"), acc="bin")
L.board("empty", "Four more: it gets empty", [jo("1111", [(f"0.{k}", R[k + 4], "nd", "A", 1) for k in range(1, 5)], y=1.05, sc=0.82), *hist(R[4:], ["0", "0.1", "0.2", "0.3", "0.4"], 0.1, 0, 3.0, 0.52, "", "bin", dec=True)],
  ("Now the last bit is one. The opposite is zero. |A zero comes in: zero, one, one, one. That's seven. |The next zero: three. |One. |And zero. We're back at the start, after eight clocks.", "15, 7, 3, 1, 0"), acc="oct")
L.board("ans", "Compare with the options", [Q(0, 3.9, "0", out=[dict(at="0.1", k=0), dict(at="0.1", k=1), dict(at="0.1", k=2)], yes=[[3, "0.2"]]), txt("0,  8,  12,  14,  15,  7,  3,  1,  0", 0, -0.9, "0.2", "bin", 0.72)],
  ("Now compare. After zero comes eight. |A, B and C don't begin with zero, eight. They're out. |D is correct. After a single step, you already knew the answer!", "Answer: D"), acc="bin")
L.board("fast", "The fast way: only the first step", [txt("0 0 0 0   →   1 0 0 0   =   8", 0, 4.0, "0.1", "bin", 0.8), txt("only one option begins with  0, 8", 0, 2.8, "0.1", "white", 0.64), txt("number of states  =  2 · flip-flops", 0, 1.3, "0.2", "dec", 0.72), txt("4  →  8       5  →  10       3  →  6", 0, 0.2, "0.2", "white", 0.66), txt("ring counter:   only as many as flip-flops", 0, -1.1, "0.3", "oct", 0.6)],
  ("The fast way: do only the first step. |A one comes in at the left side. The left side is worth eight. So after zero comes eight, and only one option fits. |And remember the number of states: twice the number of the flip-flops. Four times to fill it, four times to empty it. |A ring counter without the twist only has as many states as flip-flops.", "2 · n states"), acc="dec")
L.board("trap", "The mistake: shifting to the other side", [txt("option A :   0, 1, 3, 7, 15, 14, 12, 8, 0", 0, 4.0, "0.1", "red", 0.68), txt("also a Johnson counter, but it moves to the LEFT", 0, 2.8, "0.1", "white", 0.6), txt("the usual one:   the new bit comes in at the MSB", 0, 1.4, "0.2", "bin", 0.62), txt("0 0 0 0  →  1 0 0 0", 0, 0.4, "0.2", "bin", 0.72), txt("no drawing in the question?   Then shift right", 0, -1.0, "0.3", "dec", 0.6)],
  ("Option A looks good, too. Zero, one, three, seven, fifteen. |It's the same game, but the ones come in from the right side, and everything moves to the left. |In the usual Johnson counter, the new bit comes in at the left, at the biggest place, and everything moves to the right. |The question gives no drawing, and then the usual direction is meant.", "New bit at the MSB"), acc="red")
L.board("m1", "3 flip-flops", [*hist(T3, ["0", "0.1", "0.1", "0.1", "0.2", "0.2", "0.2"], 3.2, 0, 2.05, 0.46, "", "bin", dec=True), txt("fill:   4,  6,  7           empty:   3,  1,  0", 0, 0.9, "0.2", "white", 0.66), txt("6 states  =  2 · 3", 0, -0.4, "0.3", "dec", 0.75)],
  ("With three flip-flops. |Fill it up: four, six, seven. |Empty it: three, one, zero. |Six states, two times three.", "0, 4, 6, 7, 3, 1, 0"), acc="hex")
L.board("m2", "5 flip-flops:  where is it after 7 clocks?", [txt("5 clocks:   1 1 1 1 1    full", 0, 3.9, "0.1", "bin", 0.74), txt("2 more:   0 0 1 1 1", 0, 2.7, "0.2", "oct", 0.74), txt("= 7", 0, 1.6, "0.2", "dec", 0.8), txt("one round  =  10 clocks", 0, 0.2, "0.3", "white", 0.66), txt("a decade counter without any gate!", 0, -0.9, "0.3", "white", 0.6)],
  ("Five flip-flops. Where are you after seven clocks? |After five clocks it's full: five ones. |Two more clocks: two zeros have come in. Zero, zero, one, one, one. |One round has ten clocks. So five flip-flops in a Johnson counter divide by ten, and you don't need a single gate to jump back.", "Five to fill, two to empty"), acc="hex")
assert T5[7] == "00111"
L.board("real", "The same idea in the running indicator of a car", [*[plate(-4.4 + 2.2 * i, 3.4, 1.9, 0.75, "0", None, "#3a2a10") for i in range(5)], *[plate(-4.4 + 2.2 * i, 3.4, 1.9, 0.75, f"0.{1}" if i < 2 else "0.2", None, "#ffb84d") for i in range(5)], txt("modern cars:  the light grows to the side", 0, 1.9, "0.1", "white", 0.6), txt("you see the direction,  not only a blinking", 0, 0.9, "0.2", "bin", 0.6), txt("fill:   like the first half of a Johnson counter", 0, -0.3, "0.3", "dec", 0.6), txt("only ONE lamp changes at each step", 0, -1.4, "0.4", "oct", 0.6)],
  ("Have you seen the new indicators on cars? They don't just blink. |The light begins inside, and grows to the outside, lamp by lamp. |So you don't only see that the car will turn. You see the direction, even from the corner of your eye. |It's the first half of our counter: one more in each step. |And that's the best thing about a Johnson counter: only one bit changes in every step. So nothing flickers in between.", "One more lamp at each step"), acc="bin")
L.doubt("What if it starts with 0 1 0 0?", [*hist(B, ["0"] + ["0.1"] * 4 + ["0.2"] * 4, 3.4, 0, 1.68, 0.27, "", "red", h=0.4), txt("4  →  10  →  13  →  6  →  11  →  5  →  2  →  9  →  4", 0, 1.9, "0.2", "white", 0.6), txt("another circle,  it never comes back to the good one", 0, 0.6, "0.3", "red", 0.58), txt("so real circuits always RESET to 0 0 0 0 first", 0, -0.7, "0.4", "bin", 0.62)],
  ("What happens, if the counter begins with zero, one, zero, zero? |It moves on, with the same rule. |But look: ten, thirteen, six, eleven. That's a completely different circle with eight other states! |And it never finds the way back to the good one. |So a Johnson counter has to be set to zero before it starts. Real circuits have a reset wire for this, or a small extra gate.", "Two separate circles"))
assert [int(s, 2) for s in B] == [4, 10, 13, 6, 11, 5, 2, 9, 4]
L.turn([["4 bits: after 1 1 1 0 ?", "dec"], ["4 bits, start 0 : after 6 clocks ?", "hex"], ["divide by 12 : how many FFs ?", "bin"]], "Now you. |One: four bits. What comes after one, one, one, zero? |Two: start with zero. Which number is it after six clocks? |Three: a Johnson counter should divide by twelve. How many flip-flops does it need? Write your answers in the comments.",
  [txt("last bit 0 :", 5.4, 3.2, "0", "white", 0.54), txt("a 1 comes in", 5.4, 2.3, "0", "bin", 0.54)])
L.end("The opposite of the last bit comes in at the front. It fills up, and then it gets empty.", "Fill up, empty again")
L.done()
