from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de18_nines_and_tens_complement"); T = ("10's complement", "9's complement")
S.add("change", "Change without a calculator", "1,000 − 473 = ?", "1,000 − 473 = 527", "2.1", "How Much Change Do You Get? 1 Second #shorts", "All digits to nine, the last one to ten.",
 [dict(k="tiles", t="473", y=2.4, at="0.1", w=1.35, ptr=["1.2", "1.3", "1.4"], ptrOff="2.1"), dict(k="tiles", t="5", x=-1.53, y=-0.35, at="1.2", w=1.35, colors=["dec"]), dict(k="tiles", t="2", x=0, y=-0.35, at="1.3", w=1.35, colors=["dec"]), dict(k="tiles", t="7", x=1.53, y=-0.35, at="1.4", w=1.35, colors=["bin"]),
  dict(k="txt", y=1.0, h=0.6, v=[["+", "1.2", "soft"]]), dict(k="txt", x=-1.53, y=-1.65, h=0.6, t="= 9", at="1.2", c="dec"), dict(k="txt", x=0, y=-1.65, h=0.6, t="= 9", at="1.3", c="dec"), dict(k="txt", x=1.53, y=-1.65, h=0.6, t="= 10", at="1.4", c="bin"), dict(k="txt", y=-2.7, h=0.64, v=[["all to 9, the last one to 10", "1.1", "soft"], ["500 − 126 = 374", "3.1", "oct"]])],
 "You pay with one thousand rupees, and the bill is |four hundred seventy three. How much do you get back? Don't borrow!",
 "Remember one sentence: |all digits to nine, and the last one to ten. |Four needs five. |Seven needs two. |And the last three needs seven, up to ten.",
 "|Five hundred twenty seven. That's your change!",
 "And with a five hundred note? The first digit only goes to four, one less than five. |So five hundred minus one hundred twenty six: three, seven, four. Try it in the next shop.", tags=("mental maths", "vedic maths", *T), acc="dec")
S.add("sub", "Minus, only by adding", "842 − 367, by adding", "842 + 633 = 1|475".replace("|", " "), "2.2", "Subtract by Adding: 10's Complement #shorts", "Add the partner, throw the first one away.",
 [*num("842", 2.4, "0.1", n=4), *num("367", 1.05, "0.1", n=4, off="1.2"), *num("633", 1.05, "1.2", n=4, col="dec"), dict(k="txt", x=-2.9, y=1.05, h=0.75, v=[["−", "0.1", "red"], ["+", "1.2", "bin"]]), line(0.3, w=6), *num("475", -0.5, "2.1", n=4, col="bin"), D("1", 3, -0.5, "2.1", "red", 4, "2.3"),
  dict(k="txt", y=-1.9, h=0.66, v=[["3 → 9: 6,   6 → 9: 3,   7 → 10: 3", "1.1", "dec"], ["the partner: 633", "1.2", "dec"], ["842 + 633 = 1,475", "2.1"], ["1,000 too much: throw it away", "2.2", "red"], ["475", "2.3", "bin"], ["we added 1,000 − 367", "3.1", "soft"]])],
 "|Eight hundred forty two, minus three hundred sixty seven. You'd borrow two times. Or you never borrow again.",
 "Find the partner of the second number. |Three to nine is six, six to nine is three, and seven to ten is three. |The minus becomes a plus.",
 "|Now add. One thousand four hundred seventy five. |The first one is exactly one thousand too much. |Throw it away: four hundred seventy five!",
 "Why does it work? |We didn't take three hundred sixty seven away, we added one thousand minus three hundred sixty seven. So the answer is one thousand too big. That's all.", tags=T, acc="bin")
S.add("fif", "The 15's complement", "3A7 → ? (hex)", "3A7 → C58", "1.4", "15's Complement in 5 Seconds #shorts", "Fill every digit up to F.",
 [dict(k="tiles", t="3A7", y=2.4, at="0.1", w=1.35, ptr=["1.1", "1.2", "1.3"], ptrOff="2.1"), dict(k="tiles", t="C", x=-1.53, y=0.15, at="1.1", w=1.35, colors=["dec"]), dict(k="tiles", t="5", x=0, y=0.15, at="1.2", w=1.35, colors=["dec"]), dict(k="tiles", t="8", x=1.53, y=0.15, at="1.3", w=1.35, colors=["dec"]),
  dict(k="txt", y=-1.2, h=0.66, v=[["the biggest digit is F = 15", "0.2", "soft"], ["15 − 3 = 12 = C", "1.1"], ["15 − 10 = 5", "1.2"], ["15 − 7 = 8", "1.3"], ["3 = 0011   →   1100 = C", "2.1", "bin"], ["base 2: to 1,   base 8: to 7", "3.1", "oct"]])],
 "The fifteen's complement of |three A seven. Does it sound difficult? |It only means: fill every digit up to the biggest one, F.",
 "|Three needs twelve, that's C. |A is ten, it needs five. |Seven needs eight. |C five eight. Finished!",
 "And here's a surprise. |Write the three in bits: zero zero one one. Flip them: one one zero zero. That's C, too! So it's the same as flipping all bits.",
 "|In binary, you fill to one, in octal to seven, in decimal to nine, in hex to fifteen. Four names in your book, but only one idea.", tags=("15's complement", *T), acc="dec", letterA=True)
S.add("neg", "Below zero, without a minus", "45 − 80, by adding", "no carry: −35", "2.2", "What If the Answer Is Negative? #shorts", "No carry: take the partner once more, and write a minus.",
 [*num("45", 2.4, "0.1", n=3), *num("80", 1.05, "0.1", n=3, off="1.2"), *num("20", 1.05, "1.2", n=3, col="dec"), dict(k="txt", x=-2.6, y=1.05, h=0.75, v=[["−", "0.1", "red"], ["+", "1.2", "bin"]]), line(0.3, w=5), *num("65", -0.5, "1.3", n=3, off="2.2"), *num("35", -0.5, "2.2", n=3, col="bin"), dict(k="txt", x=-2.0, y=-0.5, h=0.9, t="−", at="2.2", c="red"),
  dict(k="txt", y=-1.9, h=0.68, v=[["partner of 80: 100 − 80 = 20", "1.1", "dec"], ["45 + 20 = 65", "1.3"], ["no third digit: below zero!", "2.1", "red"], ["100 − 65 = 35", "2.2", "bin"], ["old machines worked like this", "3.1", "soft"]])],
 "|Forty five minus eighty. And the machine can only add. Can it find a number below zero?",
 "|The partner of eighty is twenty, up to one hundred. |So plus twenty. |Sixty five.",
 "Is it finished? No! |There's no carry on the left side, so we didn't reach one hundred. We're below zero. |Take the partner again: thirty five, and write a minus.",
 "|More than one hundred years ago, offices used calculators without any minus key. People subtracted with exactly this trick, all day long. And your computer still does it, only with two digits instead of ten.", tags=T, acc="red")
S.save()
