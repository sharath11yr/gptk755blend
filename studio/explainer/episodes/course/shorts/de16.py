from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de16_hexadecimal_arithmetic"); T = ("hexadecimal addition", "hexadecimal")
S.add("add", "Add in hex", "8E + 4B = ?", "8E + 4B = D9", "2.1", "Hex Addition With Letters #shorts", "Add as always, then take out the sixteens.",
 [*num("8E", 2.2, "0.1", n=2), *num("4B", 0.85, "0.1", n=2), dict(k="txt", x=-2.1, y=0.85, h=0.9, t="+", at="0.1"), line(0.1, w=5.0), D("9", 0, -0.7, "1.3", "dec", 2), small("1", 1, 3.2, "1.3", n=2), D("D", 1, -0.7, "1.5", "dec", 2), dict(k="arrow", a=[1.4, -1.65], b=[-1.4, -1.65], at="1.1", c="dec"),
  dict(k="txt", y=-2.5, h=0.68, v=[["E = 14,  B = 11:  25", "1.1"], ["25 = one 16, and 9", "1.2", "dec"], ["write 9, carry 1", "1.3"], ["8 + 4 + 1 = 13", "1.4"], ["13 = D, no carry", "1.5", "dec"], ["142 + 75 = 217", "3.1", "bin"]])],
 "|Eight E, plus four B. How do you add letters?",
 "Letters are only short names. |E is fourteen, B is eleven. Together twenty five. |Is there a sixteen inside? Yes, one, and nine is left. |Write nine, carry one. |Eight plus four plus one is thirteen. |That's smaller than sixteen, so no carry. Thirteen is D.",
 "|D nine. Finished!",
 "Check it: |one hundred forty two plus seventy five is two hundred seventeen. And D nine is thirteen times sixteen, plus nine: two hundred seventeen. Correct.", tags=T, acc="dec", letterA=True)
S.add("flag", "How your phone sends a flag", "the flag of India = ?", "1F1EE and 1F1F3", "2.3", "The Flag of India Is Two Hex Numbers #shorts", "The letters I and N, and one small addition.",
 [dict(k="set", y=0.75, s=0.5, at="0.1", set=dict(type="emoji", letters="IN", show="0.1", open="0.2", nums="0.2", alpha="1.1", first="1.2", second="2.1")),
  dict(k="txt", y=-1.6, h=0.68, v=[["two letters, two numbers", "0.2", "soft"], ["flag letter A = 1F1E6", "1.1", "bin"], ["8 steps from A to I", "1.2", "dec"], ["E6 + 8 = EE", "1.3", "dec"], ["13 steps from A to N", "2.1", "oct"], ["6 + 13 = 19 = one 16, and 3", "2.2"], ["E6 + D = F3", "2.3", "oct"]])],
 "You send |the flag of India to a friend. |But your phone doesn't send a picture. It only sends two numbers. Which ones?",
 "Every country has two letters. India is I N. |And there's a special row of flag letters. Its A has this number. |From A to I, there are eight steps. |E six plus eight: six plus eight is fourteen, E. So E E.",
 "|From A to N, there are thirteen steps. |Six plus thirteen is nineteen. One sixteen, and three is left. |So F three.",
 "Two numbers, and your friend's phone draws the flag. Now find another country: take its two letters, count the steps from A, and add. One small addition in hex.", tags=("emoji", "unicode", *T), acc="dec", letterA=True)
S.add("array", "A question for C programmers", "int a[8] at 0x1000: a[5] = ?", "a[5] is at 0x1014", "2.2", "Where Is a[5] in Memory? #shorts", "Start, plus index times size.",
 [dict(k="strip", y=2.75, u=0.29, h=0.95, parts=[[4, "0.1", "bin", "a[0]"], [4, "0.1", "oct", "a[1]"], [4, "0.1", "bin", "a[2]"], [4, "0.1", "oct", "a[3]"], [4, "0.1", "bin", "a[4]"], [4, "0.1", "dec", "a[5]"]]), dict(k="rows", y=1.55, gap=0.72, h=0.58, items=[dict(t="a[0]:   0x1000", at="0.1", c="soft"), dict(t="a[1]:   0x1004", at="1.1", c="soft"), dict(t="a[2]:   0x1008", at="1.2", c="soft"), dict(t="a[3]:   0x100C", at="1.3", c="dec")]), dict(k="txt", y=-1.35, h=0.72, v=[["one int = 4 bytes", "1.1", "soft"], ["8 + 4 = 12 = C", "1.3", "dec"], ["5 × 4 = 20 = 14 hex", "2.1"], ["0x1000 + 0x14 = 0x1014", "2.2", "bin"], ["a[8] = 0x1020: not yours!", "3.1", "red"]]), dict(k="num", y=-2.4, size=1.15, v=[["0x1014", "2.2", "bin"]])],
 "In C, your array of integers begins |at the address one zero zero zero, in hex. Where's the number with the index five?",
 "One integer needs |four bytes. So the next one is at one zero zero four. |Then one zero zero eight. |And then? Not one zero one two! Eight plus four is twelve, and twelve is C.",
 "|Five times four is twenty. In hex, twenty is one four. |Start plus one four: one zero one four.",
 "And that's why counting starts with zero: a zero is simply the start. |And the number with the index eight? That's already behind the array. C doesn't warn you, and there the strangest errors begin.", tags=("c array", "pointer", "memory address", *T), acc="bin", letterA=False)
S.add("size", "How big is this memory?", "0x2000 to 0x2FFF = ? bytes", "4,096 bytes = 4 KB", "2.2", "How Many Bytes From 0x2000 to 0x2FFF? #shorts", "Last minus first, plus one.",
 [dict(k="strip", y=2.7, u=0.5, h=0.95, parts=[[3.4, "0.1", "dec", "2000"], [7.6, "0.1", "#33414f", "all bytes"], [3.4, "0.1", "oct", "2FFF"]]), dict(k="rows", y=1.35, gap=1.0, h=0.8, items=[dict(t="last − first  =  0FFF", at="1.1"), dict(t="plus one  =  1000", at="1.2", c="bin")]),
  *[dict(k="tiles", t=t, x=(i - 1) * 1.7, y=-1.0, at="1.3", w=1.3, off="2.1", colors=["oct"]) for i, t in enumerate("345")], dict(k="txt", y=-1.0, h=1.0, v=[["", "1.3"], ["16 × 16 × 16", "2.1"], ["= 4,096", "2.2", "bin"]]), dict(k="txt", y=-2.3, h=0.72, v=[["pages 3 to 5: 3 pages, not 2", "1.3", "soft"], ["1000 in hex", "2.1", "soft"], ["bytes: 4 KB", "2.2", "bin"], ["= 12 address lines", "3.1", "dec"]])],
 "A memory chip goes |from two zero zero zero to two F F F. How many bytes are in it?",
 "|Last minus first gives F F F. |But then you have to add one: one zero zero zero. |Why? If you read from page three to page five, you read three pages, and not two.",
 "|One zero zero zero in hex is sixteen times sixteen times sixteen. |Four thousand ninety six bytes. Four kilobytes.",
 "And because each hex digit is four bits, three digits move, and |so this chip needs twelve address lines. This question comes in nearly each exam about microprocessors.", tags=("memory map", "address range", *T), acc="dec", letterA=True)
S.add("sub", "So many zeros", "100 − 3D = ? (hex)", "100 − 3D = C3", "2.1", "Hex Subtraction Without Borrowing #shorts", "Take one from both numbers first.",
 [*num("100", 2.4, "0.1", n=3, off="1.1"), *num("3D", 1.05, "0.1", n=3, off="1.1"), *num("FF", 2.4, "1.1", n=3, col="dec"), *num("3C", 1.05, "1.1", n=3, col="dec"), dict(k="txt", x=-2.6, y=1.05, h=0.9, t="−", at="0.1"), line(0.3, w=5.6), D("3", 0, -0.5, "1.2", "bin", 3), D("C", 1, -0.5, "1.3", "bin", 3), dict(k="txt", y=-1.9, h=0.7, v=[["borrow, and borrow again …", "0.2", "red"], ["one less in both", "1.1", "dec"], ["15 − 12 = 3", "1.2"], ["15 − 3 = 12 = C", "1.3"], ["256 − 61 = 195", "3.1", "bin"]])],
 "|One hundred minus three D, in hex. |The zeros mean: borrow, and borrow again. Or you use one small trick.",
 "|Take one away from both numbers. The one before one hundred is F F. And three D becomes three C. The difference stays the same! |Fifteen minus twelve: three. |Fifteen minus three: twelve, that's C.",
 "|C three. And no borrow at all, because nothing is bigger than F.",
 "Check: |two hundred fifty six minus sixty one is one hundred ninety five. C three: twelve times sixteen, plus three. Correct!", tags=("hex subtraction", *T), acc="bin", letterA=True)
S.save()
