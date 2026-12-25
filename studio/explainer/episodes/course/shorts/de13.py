from tallkit import Shorts
S = Shorts(__file__, "de13_binary_addition_and_subtraction"); T = ("binary addition", "binary subtraction")
X = lambda c, n=5: round(((n - 1) / 2 - c) * 1.36, 3)            # column c from the right side
D = lambda t, c, y, at, col="dec", n=5, off=None: dict(k="tiles", t=t, x=X(c, n), y=y, at=at, w=1.15, colors=[col], **({"off": off} if off else {}))
small = lambda t, c, y, at, col="red", n=5: dict(k="txt", t=t, x=X(c, n), y=y, h=0.55, at=at, c=col)
S.add("add", "Add in binary", "1011 + 110 = ?", "1011 + 110 = 10001", "2.2", "Binary Addition With One Rule #shorts", "Every pair moves to the left.",
 [*[D(t, 3 - i, 2.2, "0.1", None) for i, t in enumerate("1011")], *[D(t, 2 - i, 0.85, "0.1", None) for i, t in enumerate("110")], dict(k="plate", y=0.1, w=7.0, h=0.07, at="0.1", c="soft"), D("1", 0, -0.7, "1.1"), D("0", 1, -0.7, "1.2"), small("1", 2, 3.2, "1.2"), D("0", 2, -0.7, "1.3"), small("1", 3, 3.2, "1.3"), D("0", 3, -0.7, "1.4"), small("1", 4, 3.2, "1.4"), D("1", 4, -0.7, "2.1"), dict(k="txt", x=-3.4, y=0.85, h=0.9, t="+", at="0.1"),
  dict(k="arrow", a=[3.2, -1.75], b=[-3.2, -1.75], at="1.1", c="dec"), dict(k="txt", y=-2.55, h=0.66, v=[["1 + 0 = 1", "1.1"], ["1 + 1: a pair. 0, carry 1", "1.2"], ["0 + 1 + 1: a pair again", "1.3"], ["1 + 1: a pair again", "1.4"], ["the last carry", "2.1"], ["16 + 1 = 17 = 11 + 6", "3.1", "bin"]])],
 "|Eleven plus six, in binary. You need only one rule: every pair moves to the left.",
 "Start on the right side. |One and zero: one. |Next column: one and one, a pair. Write zero, and carry one. |Zero, one, and the carry. A pair again. |One, and the carry. Again a pair.",
 "|And the last carry stands alone: one. |One zero zero zero one.",
 "Check it. |Sixteen plus one is seventeen. And eleven plus six? Seventeen. Correct!", tags=T, acc="dec")
S.add("pac", "The last level of Pac-Man", "8 bits: 255 + 1 = ?", "255 + 1 = 0", "2.1", "Why Pac-Man Breaks at Level 256 #shorts", "Eight bits, and the ninth one has no place.",
 [dict(k="set", y=1.1, s=0.72, at="0", off="0.2", set=dict(type="ghostgame", solo=1, st=[{"at": "0", "m": "hunt"}])),
  dict(k="tiles", t="11111111", y=2.2, at="0.2", w=0.8, off="1.2", lit=["0.2"] * 8), dict(k="tiles", t="00000000", y=2.2, at="1.2", w=0.8, gap=0, off="3.1"), dict(k="tiles", t="1", x=-3.3, y=3.25, at="1.3", w=0.8, colors=["red"], off="2.1"), dict(k="txt", y=0.8, h=0.68, v=[["the level, in 8 bits: 255", "0.2", "soft"], ["+ 1", "1.1", "dec"], ["pair, pair, pair … 8 times", "1.2"], ["the ninth bit: no place!", "1.3", "red"], ["the game reads 0", "2.1", "red"], ["", "3.1"]]),
  dict(k="num", y=-0.6, size=1.6, v=[["255", "0.2", "dec"], ["256 ?", "1.1", "dec"], ["0", "2.1", "red"]], off="3.1"), dict(k="set", y=1.1, s=0.72, at="3.1", set=dict(type="ghostgame", solo=1, st=[{"at": "3.1", "m": "fear"}])),
  dict(k="balls", x=1.2, y=3.1, cols=12, r=0.09, v=[[256, "3.2", "red"]]), dict(k="txt", y=-2.0, h=0.66, v=[["should draw: 7 fruits", "3.1", "soft"], ["draws: 256 fruits", "3.2", "red"]])],
 "The old Pac-Man game |has no end. But in level two hundred fifty six, half of the screen breaks. Why? |The game keeps its level in eight bits.",
 "It counts from zero, so now there are eight ones. Then a small part of the program |adds one. |A pair, and a carry. A pair, and a carry. Eight times. |And the last carry? There's no ninth place. It's lost!",
 "|So two hundred fifty five plus one is zero.",
 "And with this zero, the part that draws the small fruits |goes crazy. |It draws two hundred fifty six of them, over the right half of the screen. One lost bit, and nobody can finish the game.", tags=("pac-man", "overflow", *T), acc="red")
S.add("minus1", "Minus one, in one second", "101000 − 1 = ?", "101000 − 1 = 100111", "2.1", "Subtract 1 in Binary Without Borrowing #shorts", "The last 1 becomes 0, and all zeros after it become 1.",
 [dict(k="tiles", t="101000", y=2.3, at="0.1", w=1.05, colors=[None, None, None, None, None, None]), dict(k="tiles", t="100111", y=0.2, at="1.2", w=1.05, colors=["soft", "soft", "red", "dec", "dec", "dec"]), dict(k="arrow", a=[3.1, 1.25], b=[-0.55, 1.25], at="1.1", c="dec"),
  dict(k="txt", y=-1.1, h=0.66, v=[["from the right: find the first 1", "1.1", "soft"], ["1 → 0,   and 000 → 111", "1.2", "dec"], ["32 + 8 − 1 = 39", "2.1", "bin"], ["like 5,000 − 1 = 4,999", "2.2", "soft"]]), dict(k="rows", y=-2.05, gap=0.8, h=0.62, items=[dict(t="1000 − 1 = 111", at="3.1", c="oct"), dict(t="1100 − 1 = 1011", at="3.2", c="oct")])],
 "|Minus one. In the book, you borrow, and borrow, and borrow. Let me show you a way without any borrowing.",
 "Go from the right to the left, |until you meet the first one. |This one becomes zero, and all the zeros behind it become ones. Everything else stays.",
 "Finished! |Forty minus one is thirty nine. |It's the same as five thousand minus one: four, nine, nine, nine.",
 "Two more. |One zero zero zero, minus one: one one one. |One one zero zero, minus one: one zero one one. Now it takes you one second.", tags=T, acc="dec")
S.add("trick", "Never borrow again", "10000 − 1011 = ?", "10000 − 1011 = 101", "2.3", "Binary Subtraction Without Borrowing #shorts", "Take one from both numbers. The difference stays the same.",
 [dict(k="tiles", t="10000", y=2.5, at="0.1", w=1.1, off="1.3"), dict(k="tiles", t="1011", x=0.62, y=1.2, at="0.1", w=1.1, off="1.3"), dict(k="tiles", t="1111", x=0.62, y=2.5, at="1.3", w=1.1, colors=["dec"] * 4, gap=0), dict(k="tiles", t="1010", x=0.62, y=1.2, at="1.3", w=1.1, colors=["dec"] * 4, gap=0), dict(k="txt", x=-3.4, y=1.2, h=0.9, t="−", at="0.1"),
  dict(k="plate", y=0.4, w=6.6, h=0.07, at="0.1", c="soft"), dict(k="tiles", t="0101", x=0.62, y=-0.4, at="2.1", w=1.1, colors=["bin"] * 4), dict(k="txt", y=-1.65, h=0.66, v=[["zeros on top: a long borrow", "0.2", "red"], ["8 − 3 = 5,   and 7 − 2 = 5", "1.2", "soft"], ["take 1 from both", "1.3", "dec"], ["1 − 0 = 1,   1 − 1 = 0", "2.1"], ["0101 = 5", "2.3", "bin"], ["16 − 11 = 5", "3.1", "bin"]])],
 "|Sixteen minus eleven. So many zeros on the top! |That means borrowing, again and again. Or you use this trick.",
 "Think of |two towers. |Eight minus three is five. Take one block away from both: seven minus two, still five. |So take one from both numbers. Now there are only ones on the top!",
 "|And from a one, you can always take away. |One, zero, one, zero below becomes zero, one, zero, one. |Five!",
 "|Sixteen minus eleven is five. Correct. And look: the answer is the lower number, with each bit turned around. That's how a computer does it too.", tags=T, acc="dec")
S.add("three", "One plus one plus one", "1 + 1 + 1 = ?", "1 + 1 + 1 = 11", "2.1", "1 + 1 + 1 = 11 ? #shorts", "Two balls go to the left, one ball stays.",
 [dict(k="balls", x=1.9, y=1.6, cols=3, r=0.4, v=[[1, "0.1", "dec"], [2, "0.2", "dec"], [3, "0.3", "dec"]], off="1.2"), dict(k="balls", x=1.9, y=1.6, cols=1, r=0.4, v=[[1, "1.2", "bin"]]), dict(k="balls", x=-1.9, y=1.6, cols=1, r=0.62, v=[[1, "1.2", "bin"]]), dict(k="plate", x=1.9, y=0.95, w=3.3, h=0.12, at="0.1", c="soft"), dict(k="plate", x=-1.9, y=0.95, w=3.3, h=0.12, at="0.1", c="soft"),
  dict(k="txt", x=1.9, y=0.35, h=0.5, t="worth 1", at="0.1", c="soft"), dict(k="txt", x=-1.9, y=0.35, h=0.5, t="worth 2", at="0.1", c="soft"), dict(k="tiles", t="1", x=1.9, y=-0.95, at="1.3", w=1.4, colors=["dec"]), dict(k="tiles", t="1", x=-1.9, y=-0.95, at="1.3", w=1.4, colors=["dec"]),
  dict(k="txt", y=-2.4, h=0.66, v=[["a digit “3” doesn't exist", "0.3", "red"], ["two small = one big", "1.1", "soft"], ["write 1, carry 1", "1.3", "bin"], ["2 + 1 = 3", "2.1", "bin"], ["4 ones: 100", "3.1", "oct"]])],
 "|One, |plus one, |plus one. In binary, there's no three. So what do you write?",
 "Put the balls on the trays. |Two small balls are worth the same as one big ball. |So this pair goes to the left, and one small ball stays. |One, and one.",
 "|One one. Two plus one, that's three. In the book, they say: write one, carry one.",
 "And if there are four ones? |Two pairs, then one pair of pairs: one zero zero. You never need a table for this. Just count the pairs.", tags=T, acc="dec")
S.save()
