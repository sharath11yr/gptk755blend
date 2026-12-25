from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de17_ones_and_twos_complement"); T = ("2's complement", "1's complement")
S.add("fast", "2's complement in 3 seconds", "01011000 → ?", "01011000 → 10101000", "2.1", "2's Complement in 3 Seconds #shorts", "Copy until the first 1, flip the rest.",
 [dict(k="tiles", t="01011000", y=2.4, at="0.1", w=0.82), dict(k="arrow", a=[3.3, 1.35], b=[0.6, 1.35], at="1.1", c="bin"), dict(k="arrow", a=[0.1, 1.35], b=[-3.4, 1.35], at="1.3", c="dec"), dict(k="txt", x=1.9, y=0.95, h=0.5, t="copy", at="1.1", c="bin"), dict(k="txt", x=-1.7, y=0.95, h=0.5, t="flip", at="1.3", c="dec"),
  dict(k="tiles", t="1000", x=1.855, y=-0.05, at="1.2", w=0.82, colors=["bin"] * 4), dict(k="tiles", t="1010", x=-1.855, y=-0.05, at="1.3", w=0.82, colors=["dec"] * 4), dict(k="txt", y=-1.6, h=0.68, v=[["from the right side!", "1.1", "soft"], ["the first 1 is copied, too", "1.2", "bin"], ["88 + 168 = 256: one full round", "3.1", "bin"]])],
 "|The two's complement of this number. The book says: flip everything, then add one, with a long carry. There's a faster way.",
 "Start on the right side. |Copy the zeros, zero, zero, zero, |and copy the first one, too. |And now flip everything that's left: one zero one zero.",
 "|Finished. No adding, no carry.",
 "Check it. |Eighty eight, plus one hundred sixty eight, is two hundred fifty six. That's one full round for eight bits. So it's the right partner. Always.", tags=T, acc="bin")
S.add("minus", "Minus without minus", "9 − 4, only by adding", "1001 + 1100 = 1 0101", "2.2", "How a Computer Subtracts by Adding #shorts", "Add the partner, and throw the last carry away.",
 [*num("1001", 2.4, "0.1", n=5), *num("0100", 1.05, "0.1", n=5, off="1.2"), *num("1100", 1.05, "1.2", n=5, col="dec"), dict(k="txt", x=-3.3, y=1.05, h=0.75, v=[["−", "0.1", "red"], ["+", "1.2", "bin"]]), line(0.3), *num("0101", -0.5, "2.1", n=5, col="bin"), D("1", 4, -0.5, "2.1", "red", 5, "2.3"),
  dict(k="txt", y=-1.9, h=0.68, v=[["this chip can only add", "0.2", "soft"], ["partner of 4:  16 − 4 = 12", "1.1", "soft"], ["1100 = 12", "1.2", "dec"], ["9 + 12 = 21", "2.1"], ["one round too much: 16", "2.2", "red"], ["0101 = 5", "2.3", "bin"], ["one adder for + and −", "3.1", "dec"]])],
 "|Nine minus four. But this chip has no part that can take away. |It can only add! What now?",
 "Four bits are like a clock with sixteen hours. |Four steps back is the same as twelve steps forward. So the partner of four is twelve. |Flip and add one: one one zero zero.",
 "|Add them. One, zero one zero one. |This carry is one full round, sixteen. We don't need it. |Throw it away, and there's the five!",
 "So your processor needs |only one circuit for plus and minus. That saves space, and that's the reason why all computers use the two's complement.", tags=("binary subtraction", *T), acc="bin")
S.add("below", "Below zero", "3 − 5 in 4 bits = ?", "no carry: it's −2", "2.2", "When the Answer Is Below Zero #shorts", "No carry means: take the partner again, and write a minus.",
 [*num("0011", 2.4, "0.1", n=5), *num("0101", 1.05, "0.1", n=5, off="1.1"), *num("1011", 1.05, "1.1", n=5, col="dec"), dict(k="txt", x=-3.3, y=1.05, h=0.75, v=[["−", "0.1", "red"], ["+", "1.1", "bin"]]), line(0.3), *num("1110", -0.5, "1.2", n=5, off="2.2"), *num("0010", -0.5, "2.2", n=5, col="bin"), dict(k="txt", x=-3.1, y=-0.5, h=0.9, t="−", at="2.2", c="red"),
  dict(k="txt", y=-1.9, h=0.68, v=[["partner of 5: 1011", "1.1", "dec"], ["3 + 11 = 14", "1.2"], ["no carry: below zero", "2.1", "red"], ["partner of 1110: 0010 = 2", "2.2", "bin"], ["carry: +      no carry: −", "3.1", "dec"]])],
 "|Three minus five. The answer is below zero. How does a chip notice that?",
 "Do the same as always. |The partner of five: flip, and add one. One zero one one. |And add. One one one zero.",
 "Look at the left side: |no carry comes out. So the round isn't full, and we're below zero! |Take the partner once more: zero zero one zero. That's two. So the answer is minus two.",
 "Remember it like this. |A carry comes out: throw it away, the answer is plus. No carry: take the partner, and write a minus.", tags=("binary subtraction", *T), acc="red")
S.add("clock", "Can you go back by going forward?", "5 o'clock − 3 h = 5 + ?", "5 + 9 = 2 o'clock", "2.1", "Subtract by Going Forward #shorts", "On a clock, 3 back is the same as 9 forward.",
 [dict(k="set", y=1.05, s=0.5, at="0.1", set=dict(type="clock12", n=3, show="0.1", back="1.1", again="1.2", fwd="1.3", res="2.1", **{"from": 5})),
  dict(k="txt", y=-1.35, h=0.68, v=[["3 back:  2 o'clock", "1.1", "dec"], ["the hand only turns forward", "1.2", "red"], ["9 forward", "1.3", "bin"], ["2 o'clock again!", "2.1", "bin"], ["3 + 9 = 12: one full round", "2.2", "dec"], ["4 bits: the round is 16", "3.1", "oct"], ["partner of 3: 13", "3.2", "oct"]])],
 "It's |five o'clock. Take away three hours.",
 "Easy: |turn the hand back, two o'clock. |But now the hand can't go back. It only turns forward. Can you still do it? |Yes! Go nine hours forward.",
 "|Six, seven, eight, nine, ten, eleven, twelve, one, two. The same place! |Because three and nine together are one full round.",
 "A computer can only add, so it does exactly this. |With four bits, the round is sixteen. |So the partner of three is thirteen. This partner is called the two's complement, and now you've understood it.", tags=("modulo", *T), acc="dec")
S.add("xray", "Black becomes white", "a point with 200, turned around = ?", "255 − 200 = 55", "2.1", "How a Computer Inverts a Photo #shorts", "Flip every bit. That's the one's complement.",
 [dict(k="set", y=1.05, s=0.5, at="0.1", set=dict(type="xray", show="0.1", pixel="0.1", flip="1.1", res="1.2")),
  dict(k="txt", y=-1.35, h=0.68, v=[["0 = black,  255 = white", "0.2", "soft"], ["flip every bit", "1.1", "dec"], ["32 + 16 + 4 + 2 + 1 = 55", "1.2"], ["200 + 55 = 255: always!", "2.1", "bin"], ["black 0  ↔  white 255", "3.1", "oct"]])],
 "In an X-ray picture, every point is a number. This one is |two hundred, quite bright. |Zero is black, two hundred fifty five is white. How do you turn the picture around?",
 "|Flip every bit. Each one becomes a zero, and each zero becomes a one. |Thirty two, sixteen, four, two, one: fifty five. Quite dark!",
 "|And look: two hundred plus fifty five is two hundred fifty five. This works for every number.",
 "|So black becomes white, and white becomes black. Doctors do this to see small things better, and your phone does it, when you invert the colors. It's called the one's complement.", tags=("invert image", *T), acc="dec")
S.save()
