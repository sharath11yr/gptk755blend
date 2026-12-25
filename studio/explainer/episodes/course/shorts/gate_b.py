from gatekit import *
def fl(b, y, at, off=None):  # 32 bits in 3 rows: sign, exponent, fraction (first 8 bits)
    return [t("sign", y, at, "red", 0.5, -3.0, off), tl(b[0], y, at, "red", 0.62, -1.75, off, colors=["red"]), t("exponent", y - 0.95, at, "dec", 0.5, -3.0, off), tl(b[1:9], y - 0.95, at, "dec", 0.62, 1.0, off, colors=["dec"] * 8), t("fraction", y - 1.9, at, "oct", 0.5, -3.0, off), tl(b[9:17], y - 1.9, at, "oct", 0.62, 1.0, off, colors=["oct"] * 8)]
F = lambda h: f"{int(h, 16):032b}"
G(19, "formula", "When is A + B an overflow?", "same signs in, other sign out", "2.1", "Find an Overflow with 3 Bits", "A7 B7 S7' + A7' B7' S7: read it like a sentence.",
 [tl("01100100", 2.9, "0", w=0.7, x=0.4, colors=["dec"]), t("+", 1.75, "0", "white", 0.7, -3.25), tl("00110010", 1.75, "0", w=0.7, x=0.4, colors=["dec"]), dict(k="plate", x=0, y=1.0, w=7, h=0.07, at="0", c="soft"), tl("10010110", 0.25, "1.1", w=0.7, x=0.4, colors=["red"]), seq(-1.0, 0.75, ["100 + 50 = −106 ?!", "1.2", "red"], ["plus + plus = minus", "2.1", "red"], ["minus + minus = plus", "2.2", "red"]), t("the carry alone tells you nothing", -2.4, "3.1", "dec", 0.52)],
 "One hundred plus fifty, with eight bits. Can you find an overflow, without calculating in decimal?",
 "|Add the bits. The result begins with a one, |so the computer reads minus one hundred six. That's nonsense!",
 "Look only at the first bits. |Plus and plus gave a minus. That's an overflow. |The same for minus and minus, if a plus comes out.",
 "The long formula in the exam says only this one sentence. And be careful: |a carry that falls out at the left is no proof. Minus five plus minus three has a carry, and it's correct.", tags=("overflow",), acc="red")
G(20, "exact", "Which one fits: 0.875 or 12.1?", "0.875 fits, 12.1 never", "2.2", "Why a Computer Can't Store 12.1", "3 places behind the point: multiply by 8.",
 [tl("bbbbb.bbb", 2.8, "0", w=0.7), t("steps of ⅛", 1.6, "1.1", "dec", 0.75), t("0.875 × 8 = 7", 0.4, "1.2", "bin", 0.85, -0.5), mk(1, 3.4, 0.4, "1.2"), t("12.1 × 8 = 96.8", -0.8, "2.1", "red", 0.85, -0.5), mk(0, 3.4, -0.8, "2.1"), t("whole number = it fits", -2.3, "3.1", "white", 0.65)],
 "Eight bits: five in front of the point, three behind it. Which number can be stored exactly: zero point eight seven five, or twelve point one?",
 "Behind the point are a half, a quarter, and an eighth. |So everything goes in steps of one eighth. |Zero point eight seven five is exactly seven of these steps. It fits!",
 "|But twelve point one is ninety six point eight steps. |There's no such step, so it lies in a gap.",
 "In the exam, just multiply by eight. |If a whole number comes out, it fits. For one more place, multiply by sixteen.", tags=("fixed point",))
G(21, "range", "i bits . f bits: the range?", "0 to 2ⁱ − 2⁻ᶠ", "3.1", "Letters in the Question? Do This", "Take small numbers instead of the letters.",
 [seq(2.9, 0.7, ["i = 2,   f = 2", "0.1", "white"]), tl("00.00", 1.6, "1.1", w=0.95, off="2.1"), t("smallest: 0", 0.3, "1.1", "bin", 0.8), tl("11.11", 1.6, "2.1", w=0.95), t("biggest: 3.75", -0.7, "2.1", "dec", 0.8), t("= 4 − ¼", -1.7, "2.2", "dec", 0.85), t("4 = 2ⁱ,   ¼ = 2⁻ᶠ", -2.8, "3.1", "white", 0.65)],
 "i bits in front of the point, f bits behind. What's the range? Only letters! |So let's choose: two bits in front, and two behind.",
 "|The smallest number: all bits off. That's zero, and not a quarter!",
 "|And the biggest: two, plus one, plus a half, plus a quarter. Three point seven five. |That's four, minus one last step.",
 "Now put the letters back. |Four is two to the power of i, and the quarter is two to the minus f. Small numbers show you the way, in every question with letters.", tags=("fixed point range",))
G(22, "half", "0.5 as a float: the exponent?", "exponent −1", "2.2", "How One Half Looks in Your Phone", "0.5 = 1.0 × 2 to the −1. The 1 in front is hidden.",
 [t("0.5  =  0.1 in binary", 2.9, "0", "white", 0.75), seq(1.6, 0.95, ["0.1", "1.1", "red"], ["1.0 × 2⁻¹", "1.2", "bin"]), *fl(F("3F000000"), 0.2, "2.1"), t("126 = −1 + 127", -2.8, "2.2", "dec", 0.7)],
 "How does your phone store one half? Which exponent, and which fraction?",
 "|A computer always wants a one in front of the point. |So move the point one step: one point zero, times two to the power of minus one.",
 "|The one in front is hidden, so the fraction is empty. All zeros! |The exponent is minus one. In the memory you see one hundred twenty six, because the computer always adds one hundred twenty seven.",
 "Every power of two looks like this: an empty fraction, and only the exponent is different.", tags=("floating point", "ieee 754"))
G(23, "read", "1 | 10000001 | 1111000… = ?", "−7.75", "3.1", "Read a Float in 30 Seconds", "Sign, exponent minus 127, and 1.fraction.",
 [*fl("1" + "10000001" + "1111" + "0" * 19, 3.0, "0"), t("minus", -0.2, "1.1", "red", 0.75, -2.6), t("129 − 127 = 2", -0.2, "1.2", "dec", 0.7, 1.4), seq(-1.4, 0.95, ["1.1111", "2.1", "oct"], ["111.11", "2.2", "bin"]), t("4 + 2 + 1 + ½ + ¼", -2.6, "3.1", "white", 0.75)],
 "Three parts, and one number. Can you read this float?",
 "|The sign is one: minus. |The exponent field is one hundred twenty nine. Take away one hundred twenty seven: two.",
 "Now the fraction. |Put the hidden one in front: one point one one one one. |And move the point two places.",
 "|Four, two, one, a half, and a quarter. That's seven point seven five, with a minus. Most people forget the hidden one in front. Now you don't.", tags=("floating point", "ieee 754"), acc="dec")
G(24, "hexfloat", "C2710000 as a decimal number?", "−60.25", "3.1", "This Code Is a Normal Number", "Open into bits, cut 1 | 8 | 23, move the point.",
 [tl("C271", 3.0, "0", "hex", 0.85), *fl(F("C2710000"), 1.6, "1.1"), t("132 − 127 = 5", -1.4, "2.1", "dec", 0.75), seq(-2.5, 0.85, ["1.1110001", "2.2", "oct"], ["111100.01", "2.3", "bin"], ["60 + ¼, with minus", "3.1", "bin"])],
 "C, two, seven, one, and four zeros. That's a floating point number. Which one?",
 "|Open every digit into four bits. Then cut: one bit for the sign, eight for the exponent, and the rest is the fraction.",
 "|The exponent is five. |Write a one, a point, and the fraction. |Then move the point five places.",
 "|Sixty, and a quarter, with a minus. Be careful: the cut goes right through the digits. C isn't the sign, only its first bit is!", tags=("floating point", "ieee 754"), acc="hex")
G(25, "window", "0.145 or 0.227?", "0.227", "3.1", "Don't Calculate! Look at the Window", "The exponent gives the window, the first bit gives the half.",
 [*fl("00111110011011010000000000000000", 3.0, "0"), t("124 − 127 = −3", 0.1, "1.1", "dec", 0.75), t("between ⅛ and ¼", -0.9, "1.2", "white", 0.75), brd([dict(k="nline", a=0.125, b=0.25, step=0.0625, x=0, y=0, w=13, at="1.2", h=0.01, zone=[[0.1875, 0.25, "bin", "2.1"]], marks=[[0.145, "0.145", "red", "1.2"], [0.227, "0.227", "bin", "1.2"]])], -2.7, 0.55)],
 "Which value is closest to this float? Zero point one four five, or zero point two two seven? You can see it without calculating.",
 "|The exponent is minus three. |So the number lies between one eighth and one quarter. Both answers are in this window.",
 "Now look at the first bit of the fraction. It's a one. |That means: the upper half!",
 "|Only zero point two two seven is there. If a question says closest, find the window first. You often need only ten bits.", tags=("floating point", "ieee 754"), acc="oct")
G(26, "nan", "Is this the largest float?", "no: it isn't a number!", "2.1", "The Biggest Pattern Is Not a Number", "Exponent 255 means infinity or NaN.",
 [*fl("0" + "1" * 31, 3.0, "0"), seq(0.1, 0.85, ["all ones: the biggest?", "0.1", "white"], ["NaN: not a number", "2.1", "red"]), t("exponent 11111110", -1.1, "2.2", "dec", 0.75), t("fraction all ones", -1.9, "2.2", "oct", 0.75), t("= 3.4 × 10³⁸", -2.9, "3.1", "bin", 0.85)],
 "Ones everywhere. |So this must be the largest floating point number, right?",
 "Bigger exponents give bigger numbers, that's true. But the exponent with only ones isn't used for numbers.",
 "|With a fraction, this pattern means: not a number. The computer writes it, when you divide zero by zero. |So the largest number has seven ones, and a zero at the end.",
 "|It's a thirty four with thirty seven zeros. In the exam, first cross out the exponent with only ones!", tags=("nan", "ieee 754"), acc="red")
G(27, "twins", "C1400000 + 41400000 = ?", "exactly 0", "2.1", "Two Floats That Cancel Out", "Only the first bit is different: the sign.",
 [tl("C1400000", 2.8, "0", "hex", 0.78, colors=["red"]), tl("41400000", 1.5, "0", "hex", 0.78, colors=["red"]), t("C = 1100", 0.2, "1.1", "white", 0.8, -1.9), t("4 = 0100", 0.2, "1.1", "white", 0.8, 1.9), t("only the sign is different", -0.9, "1.2", "dec", 0.68), t("−12 + 12 = 0", -2.0, "2.1", "bin", 0.95), t("3 ↔ B,   4 ↔ C", -3.0, "3.1", "hex", 0.62)],
 "Add these two floats. No calculator, no paper. Just look!",
 "Seven of the eight digits are the same. |And C and four? One one zero zero, and zero one zero zero. |Only the first bit is different, and that's the sign.",
 "|So it's minus twelve plus twelve. Zero! You don't even need to know the twelve.",
 "Remember this pair: |three becomes B, four becomes C, and the number gets a minus. In the exam, compare the patterns first, and then calculate.", tags=("floating point", "ieee 754"))
G(28, "times16", "3F5C2EF4 × (−16) = ?", "C15C2EF4", "3.1", "Multiply an Ugly Float in 10 Seconds", "Times a power of 2: the fraction stays.",
 [tl("3F5C2EF4", 2.8, "0", "hex", 0.78), t("−16 = −1.0 × 2⁴", 1.5, "1.1", "dec", 0.8), t("exponent: 126 + 4 = 130", 0.4, "2.1", "dec", 0.7), t("fraction: stays", -0.6, "2.2", "oct", 0.7), t("sign: minus", -1.5, "2.3", "red", 0.7), tl("C15C2EF4", -2.75, "3.1", "hex", 0.78, colors=["red", "red"])],
 "Multiply this ugly number by minus sixteen. It looks like a lot of work. It isn't!",
 "|Sixteen is a power of two. Two to the four. So its fraction is empty.",
 "|The exponent grows by four. |The fraction doesn't change at all. |And plus times minus is minus.",
 "|Look at the last six digits: exactly the same as before. So in the exam, search for the answer with the same end, and the right sign.", tags=("floating point multiplication", "ieee 754"))
G(29, "align", "1.1 × 2⁻²⁰ + 1.01 × 2⁻²² = ?", "1.1101 × 2⁻²⁰", "2.2", "Adding Floats Is Like Meters and Centimeters", "First the same exponent, then add.",
 [seq(3.0, 0.68, ["5 m + 30 cm = 35 ?", "0.1", "red"], ["5 m + 0.3 m = 5.3 m", "1.1", "bin"]), tl("1.1000", 1.7, "0", w=0.78, x=-0.9), t("× 2⁻²⁰", 1.7, "0", "dec", 0.62, 3.2), tl("1.0100", 0.5, "0", "oct", w=0.78, x=-0.9, off="2.1"), t("× 2⁻²²", 0.5, "0", "red", 0.62, 3.2, "2.1"), tl("0.0101", 0.5, "2.1", "oct", w=0.78, x=-0.9), t("× 2⁻²⁰", 0.5, "2.1", "dec", 0.62, 3.2), dict(k="plate", x=0, y=-0.3, w=7.4, h=0.07, at="2.2", c="soft"), tl("1.1101", -1.1, "2.2", "dec", w=0.78, x=-0.9), t("the hidden 1 moves, too!", -2.6, "3.1", "red", 0.66)],
 "How do you add two floats? |Certainly not like this: five meters plus thirty centimeters is thirty five.",
 "|You need the same unit first. And here, the unit is the exponent.",
 "The smaller number moves. Its exponent is two smaller, so |push it two places to the right. |Now add: one point one one zero one.",
 "And the trap in the exam: |don't push only the fraction. The hidden one in front moves, too. Forget it, and your wrong result is waiting among the answers.", tags=("floating point addition", "ieee 754"))
save()
