from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de14_binary_multiplication_and_division"); T = ("binary multiplication", "binary division")
S.add("mul", "Multiply in binary", "110 × 101 = ?", "110 × 101 = 11110", "2.2", "Binary Multiplication: Only Copies #shorts", "Times one is a copy, times zero is nothing.",
 [*num("110", 3.0, "0.1"), *num("101", 1.75, "0.1"), line(1.05), *num("110", 0.35, "1.1", col="dec"), *num("110", -0.9, "1.3", sh=2, col="oct"), line(-1.6, "2.1"), *num("11110", -2.25, "2.1", col="bin"), dict(k="txt", x=-3.3, y=1.75, h=0.7, t="×", at="0.1", c="soft"),
  dict(k="txt", x=2.35, y=-0.9, h=0.6, v=[["a copy", "1.1", "dec"], ["nothing", "1.2", "soft"], ["← 2 steps", "1.3", "oct"], ["6 × 5 = 30", "3.1", "bin"]])],
 "|Six times five, in binary. Do you have to learn a new table? No. You only need copies.",
 "Look at the lower number, from the right side. |A one: write a copy of the upper number. |A zero: write nothing. |Again a one: a copy. But this one stands in the third place, so it moves two steps to the left.",
 "|Now add the two copies: one one one one zero. |Finished.",
 "|Sixteen, eight, four, two: that's thirty. Six times five is thirty. Your processor does it in the same way: copy, move, and add.", tags=T, acc="dec")
S.add("shift", "Times eight in one second", "1101 × 8 = ?", "1101 × 8 = 1101000", "2.1", "Multiply by 8 Without Calculating #shorts", "Times 2 is one step to the left.",
 [dict(k="tiles", t="1101", x=0, y=2.2, at="0.1", w=1.0, off="1.1"), dict(k="tiles", t="11010", y=2.2, at="1.1", w=1.0, gap=0, off="1.2", colors=[None] * 4 + ["dec"]), dict(k="tiles", t="110100", y=2.2, at="1.2", w=1.0, gap=0, off="1.3", colors=[None] * 4 + ["dec"] * 2), dict(k="tiles", t="1101000", y=2.2, at="1.3", w=0.95, gap=0, colors=[None] * 4 + ["dec"] * 3),
  dict(k="num", y=0.3, size=1.7, v=[["13", "0.2", "soft"], ["26", "1.1", "dec"], ["52", "1.2", "dec"], ["104", "1.3", "bin"]]), dict(k="txt", y=-1.1, h=0.66, v=[["one step left = times 2", "1.1", "soft"], ["8 = 2 × 2 × 2", "2.1", "bin"]]), dict(k="rows", y=-2.0, gap=0.8, h=0.62, items=[dict(t="in C:  x << 3", at="3.1", c="oct"), dict(t="back again:  x >> 3", at="3.2", c="oct")])],
 "|One one zero one, times eight. |That's thirteen times eight. You can write the answer in one second.",
 "|One step to the left, and a zero at the end: that's times two. Twenty six. |Again: fifty two. |And again: one hundred and four.",
 "|Eight is two times two times two. So it's three steps, and three zeros.",
 "In the language C, you write it like this: |x, two arrows to the left, three. |And with the arrows to the right, you divide by eight. For a chip, this is much easier than a real multiplication.", tags=("bit shift", "left shift", *T), acc="dec")
S.add("egypt", "Without any table", "11 × 23 = ?", "11 × 23 = 253", "2.3", "Multiply Like Ancient Egypt #shorts", "Only double, and pick the right rows.",
 [dict(k="set", y=0.95, x=0.25, s=0.5, at="0.1", set=dict(type="scribe", b=23, show="0.1", steps=["1.1", "1.2", "1.3", "1.4"], use=[0, 1, 3], mark="2.1", sum="2.3", bits="3.1")),
  dict(k="txt", y=-1.6, h=0.68, v=[["only double, again and again", "1.2", "soft"], ["11 = 8 + 2 + 1", "2.1", "dec"], ["not the 4", "2.2", "red"], ["184 + 46 + 23 = 253", "2.3", "bin"], ["11 = 1011: it's binary!", "3.1", "oct"]])],
 "More than three thousand five hundred years ago, |people in Egypt multiplied without any table. They could only double. Eleven times twenty three?",
 "|One times twenty three. |Double it: two, forty six. |Four, ninety two. |Eight, one hundred eighty four. Stop, sixteen is too much.",
 "Now make eleven from the left side. |Eight, plus two, plus one. |We don't need the four. |Add the three partners: two hundred fifty three!",
 "And now look: |yes, yes, no, yes. That's one zero one one, eleven in binary! They used the method of our computers, thousands of years before the first computer.", tags=("egyptian multiplication", *T), acc="dec")
S.add("div", "Divide in binary", "1111 ÷ 11 = ?", "1111 ÷ 11 = 101", "2.1", "Binary Division: Does It Fit? #shorts", "Only one question at every step: yes or no.",
 [dict(k="tiles", t="1111", y=2.4, at="0.1", w=1.25, ptr=["1.1", "1.2", "1.3", "1.4"], ptrOff="2.1", way="r", wayAt="1.1", wayY=-0.1), dict(k="txt", y=-0.05, h=0.7, v=[["1:  does 11 fit?  no", "1.1", "red"], ["11:  yes!  nothing left", "1.2", "bin"], ["1:  no", "1.3", "red"], ["11:  yes!", "1.4", "bin"], ["0101 = 5", "2.1", "bin"], ["15 ÷ 3 = 5", "3.1", "bin"]]),
  *[dict(k="tiles", t=t, x=-2.12 + i * 1.4125, y=-1.6, at=f"1.{i + 1}", w=1.25, colors=["dec" if t == "1" else "soft"]) for i, t in enumerate("0101")]],
 "|Fifteen divided by three, in binary. In decimal, you have to guess: does it fit six times, or seven? Here, you never guess.",
 "Start on the left side. |One. Does one one fit into it? No: zero. |Take the next digit. One one. Yes: one, and nothing is left. |The next digit, one. No: zero. |And the last one. One one. Yes: one.",
 "|Zero one zero one. That's five!",
 "|Fifteen divided by three is five. Only one question at each step: does it fit, yes or no? That's why a chip can divide.", tags=T, acc="dec")
S.add("by4", "Look only at the end", "724 ÷ 4: is anything left?", "two zeros at the end: no", "2.1", "Is It Divisible by 4? Look at 2 Bits #shorts", "The last bits are the remainder.",
 [dict(k="tiles", t="1011010100", y=2.2, at="0.1", w=0.66, lit=["0.1"] * 10, colors=[None] * 8 + ["dec", "dec"]), dict(k="txt", y=0.9, h=0.66, v=[["724 in binary", "0.1", "soft"], ["512 … 8, 4: a 4 is inside", "1.1", "soft"], ["only 2 and 1 don't", "1.2", "dec"], ["00: nothing left", "2.1", "bin"]]),
  dict(k="rows", y=-0.4, gap=1.0, h=0.72, items=[dict(t="last bit 0:  ÷ 2 works", at="3.1", c="oct"), dict(t="last two 00:  ÷ 4 works", at="3.2", c="dec"), dict(t="last three 000:  ÷ 8 works", at="3.3", c="hex")])],
 "|Seven hundred twenty four. Can you divide it by four, without a rest? A computer sees it at once.",
 "Look at the places. |Five hundred twelve, two hundred fifty six, down to eight and four: you can divide all of them by four. |Only the last two places, two and one, are too small.",
 "|And these two are zero. So nothing is left!",
 "The same trick for others. |The last bit is zero: the number is even. |Two zeros: you can divide by four. |Three zeros: by eight. Programs use this to check, if an address in the memory is correct.", tags=("divisibility", "alignment", *T), acc="dec")
S.save()
