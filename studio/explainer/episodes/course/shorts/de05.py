from tallkit import Shorts
S = Shorts(__file__, "de05_octal_and_decimal"); T = ("octal to decimal", "octal number")
S.add("chain", "Octal to decimal", "157 octal = ?", "157 octal = 111", "2.2", "Octal to Decimal Without Any Table #shorts", "Times eight, plus the next digit. From left to right.",
 [dict(k="tiles", t="157", y=2.6, at="0.1", w=1.35, ptr=["1.1", "1.2", "2.1"], ptrOff="3.1", way="r", wayAt="1.1", wayY=-0.1),
  dict(k="txt", y=-0.3, h=0.85, v=[["1", "1.1"], ["1 × 8  +  5", "1.2"], ["13 × 8  +  7", "2.1"], ["64 + 40 + 7 = 111", "3.1", "bin"]]), dict(k="num", y=-1.85, size=1.7, v=[["1", "1.1"], ["13", "1.3"], ["111", "2.2", "bin"]])],
 "|One five seven, in octal. Which number is it for us? You don't need powers of eight.",
 "Go from the left to the right. |Take the one. |Times eight, plus the next digit, five. |That's thirteen.",
 "Again. |Thirteen times eight is one hundred and four. Plus seven: |one hundred and eleven. Finished!",
 "Let's check it with the weights. |One times sixty four, five times eight, and seven. Sixty four, plus forty, plus seven. The same. Times the base, plus the next: this works for every number system.", tags=T, acc="dec")
S.add("div", "Decimal to octal", "100 = ? in octal", "100 = 144 octal", "2.1", "100 in Octal: Divide by 8 #shorts", "Divide by eight, keep the rest, read from the bottom.",
 [dict(k="rows", y=2.6, gap=1.15, h=0.85, w=0.95, rx=2.75, items=[dict(t="100 ÷ 8 = 12", r="4", at="1.1", rat="1.2", rc="dec"), dict(t="12 ÷ 8 = 1", r="4", at="1.3", rat="1.4", rc="dec"), dict(t="1 ÷ 8 = 0", r="1", at="1.5", rat="1.6", rc="dec")]), dict(k="num", y=1.4, size=1.9, v=[["100", "0.1", "dec"]], off="1.1"),
  dict(k="arrow", a=[3.7, 0.0], b=[3.7, 2.9], at="2.1", c="dec"), dict(k="txt", y=-0.9, h=0.5, x=2.9, t="start", at="2.1", c="dec"), dict(k="txt", y=-2.0, h=0.72, v=[["64 + 32 + 4 = 100", "3.1", "bin"]])],
 "How do you write |one hundred in octal?",
 "Divide by eight. |One hundred divided by eight is twelve. Twelve times eight is ninety six, |so four is left. |Twelve divided by eight is one, |and four is left. |And the one: |one is left.",
 "Now read it |from the bottom to the top. One, four, four.",
 "Check: |one times sixty four, four times eight, and four. Sixty four, thirty two, four. Together one hundred!", tags=("decimal to octal", *T), acc="dec")
S.add("moon", "1969, close to the Moon", "Alarm 1202 = ?", "1202 octal = 642", "2.4", "The 1202 Alarm of Apollo 11 #shorts", "The number on the display was octal. Only a few people knew what it meant.",
 [dict(k="tiles", t="1202", y=2.5, at="0.1", w=1.35, colors=["dec"] * 4, over=[["512", "2.1", "soft"], ["64", "2.1", "soft"], ["8", "2.1", "soft"], ["1", "2.1", "soft"]]),
  dict(k="txt", y=0.6, h=0.62, v=[["1202 octal, on the display", "0.2", "soft"], ["with + or −:  decimal", "1.1", "soft"], ["no sign:  octal!", "1.2", "dec"]], off="2.1"),
  dict(k="rows", y=0.65, gap=0.95, h=0.8, items=[dict(t="1 × 512 = 512", at="2.2"), dict(t="2 × 64 = 128", at="2.3"), dict(t="2 × 1 = 2", at="2.4")]), dict(k="txt", y=-2.45, h=0.66, v=[["“too much to do”", "3.1", "red"], ["and they landed", "3.2", "bin"]])],
 "The first people fly down to the Moon, and suddenly |a number appears: |twelve zero two. Alarm! What does it mean?",
 "Nobody on board knew it. And it wasn't even twelve hundred and two. |A number with a plus or a minus on this display was decimal. |But without a sign, it was octal!",
 "So let's translate it. The places are worth |five hundred twelve, sixty four, eight, and one. |Five hundred twelve, |plus one hundred twenty eight, |plus two. Six hundred forty two.",
 "And the meaning? |Too much work at once. The computer threw away the unimportant jobs, went on, |and they landed.", tags=("apollo 11", "1202 alarm", *T), acc="red")
S.add("last", "The biggest one", "777 octal = ?", "777 octal = 511", "2.1", "777 in Octal: You Know It Already #shorts", "One before the wheel turns over: 8 × 8 × 8 − 1.",
 [dict(k="tiles", t="777", y=2.3, at="0.1", w=1.4, off="1.2", gap=0), dict(k="tiles", t="1000", y=2.3, at="1.2", w=1.4, gap=0, colors=["dec", None, None, None]),
  dict(k="txt", y=0.6, h=0.72, v=[["7 is the last digit", "0.2", "soft"], ["one more: all wheels turn", "1.1", "dec"], ["8 × 8 × 8 = 512", "1.3"], ["512 − 1 = 511", "2.1", "bin"]]), dict(k="rows", y=-0.9, gap=0.9, h=0.7, items=[dict(t="999 = 1,000 − 1", at="3.1"), dict(t="1111 binary = 16 − 1", at="3.2"), dict(t="FF hex = 256 − 1", at="3.3")])],
 "|Seven seven seven in octal. |Seven is the last digit there. Do you want to calculate three multiplications? You don't have to!",
 "Just count |one further. All wheels turn over, |and you get one zero zero zero. |That's eight times eight times eight: five hundred twelve.",
 "So our number is |one less. Five hundred eleven.",
 "This works everywhere. |Nine nine nine is one before a thousand. |Four ones in binary: one before sixteen. |F F: one before two hundred fifty six.", tags=T, acc="dec")
S.add("point", "Octal after the point", "0.625 = ? in octal", "0.625 = 0.5 octal", "1.2", "Decimal Fraction to Octal in One Step #shorts", "After the point, multiply by eight.",
 [dict(k="num", y=2.2, size=1.7, v=[["0.625", "0.1", "dec"]]), dict(k="rows", y=0.5, gap=1.2, h=0.8, w=0.95, x=-0.9, rx=2.8, items=[dict(t="0.625 × 8 = 5.0", r="5", at="1.1", rat="1.2", rc="dec"), dict(t="0.1 × 8 = 0.8", r="0", at="2.1", rc="dec"), dict(t="0.8 × 8 = 6.4", r="6", at="2.2", rc="dec"), dict(t="0.4 × 8 = 3.2", r="3", at="2.3", rc="dec")]), dict(k="txt", y=-1.1, h=0.62, v=[["5 ÷ 8 = 0.625", "1.3", "bin"]], off="2.1")],
 "|Zero point six two five. How do you write that in octal?",
 "After the point, you don't divide. You multiply |by eight. That gives exactly five. |The number before the point is your digit: zero point five. |Check: five eighths of a cake. Correct!",
 "And zero point one? |Times eight: zero. |Again: six. |Again: three. And so on, it never ends. Like one third in our own numbers.",
 "So an easy number for us can be endless for a computer. And the other way around? Never!", tags=("decimal fraction to octal", *T), acc="dec")
S.save()
