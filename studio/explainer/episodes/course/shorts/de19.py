from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de19_signed_numbers"); T = ("signed numbers", "2's complement")
S.add("read", "Read a negative number", "11110110, signed = ?", "11110110 = −10", "2.2", "Read a Negative Binary Number Fast #shorts", "The first bit is a hole, the others fill it.",
 [dict(k="tiles", t="11110110", y=-0.95, w=0.8, at="0.1", colors=["red"] + [None] * 7), dict(k="set", y=1.45, s=0.5, at="0.1", set=dict(type="hole", v="11110110", show="0.1", dig="1.1", steps=["1.3", "1.3", "1.3", "1.4", "1.4"])),
  dict(k="txt", y=-2.0, h=0.72, v=[["a hole:  −128", "1.1", "red"], ["the other bits fill it", "1.2", "soft"], ["64 + 32 + 16 = 112", "1.3", "bin"], ["+ 4 + 2 = 118", "1.4", "bin"], ["118 − 128", "2.1"], ["= −10", "2.2", "dec"], ["11111111 = −1", "3.1", "oct"]])],
 "|Eight bits, and it's a signed number. Which one is it? The book flips and adds. There's a faster way.",
 "The first bit is worth |minus one hundred twenty eight. Think of a deep hole. |All other bits fill it. |Sixty four, thirty two, sixteen: one hundred twelve. |Four and two: one hundred eighteen.",
 "|So one hundred eighteen steps are full, out of one hundred twenty eight. |Ten are missing. Minus ten!",
 "And |eight ones? Everything is full, only one step is missing: minus one. Now you can read every negative number without flipping anything.", tags=T, acc="red")
S.add("write", "Write a negative number", "−20 in 8 bits = ?", "−20 = 11101100", "1.3", "How to Write −20 in Binary #shorts", "Write plus twenty, copy to the first one, flip the rest.",
 [dict(k="num", y=2.6, size=1.4, v=[["−20", "0.1", "red"]]), dict(k="tiles", t="00010100", y=1.05, at="1.1", w=0.82), dict(k="tiles", t="100", x=2.32, y=-0.55, at="1.2", w=0.82, colors=["bin"] * 3), dict(k="tiles", t="11101", x=-1.39, y=-0.55, at="1.3", w=0.82, colors=["dec"] * 5), dict(k="txt", y=-1.9, h=0.66, v=[["+20 = 16 + 4, with all 8 places", "1.1", "soft"], ["copy to the first 1", "1.2", "bin"], ["flip the rest", "1.3", "dec"], ["−128 + 64 + 32 + 8 + 4 = −20", "2.1", "bin"], ["+20 + (−20) = 0", "3.1", "oct"]])],
 "How does a computer write |minus twenty? There's no minus sign in the memory.",
 "|Write plus twenty first, with all eight places. |Now from the right side: copy the zeros, and the first one. |And flip everything that's left.",
 "Is it correct? |Minus one hundred twenty eight, plus sixty four, thirty two, eight and four. Minus twenty!",
 "The best test: |add plus twenty and minus twenty. All eight bits become zero, and the last carry falls out. And this is the reason why engineers chose this way of writing.", tags=T, acc="dec")
S.add("c200", "A bug in C", "signed char c = 200;  c = ?", "c = −56", "2.2", "Why 200 Becomes −56 in C #shorts", "Eight signed bits end at 127.",
 [dict(k="tiles", t="11001000", y=2.3, at="1.1", w=0.82, colors=["red"] + [None] * 7), dict(k="num", y=2.3, size=1.7, v=[["200", "0.1", "dec"]], off="1.1"), dict(k="rows", y=0.8, gap=0.95, h=0.7, items=[dict(t="8 signed bits:  −128 to 127", at="1.2", c="soft"), dict(t="the first bit is a 1:  minus", at="1.3", c="red"), dict(t="64 + 8 − 128 = −56", at="2.1")]), dict(k="txt", y=-2.15, h=0.72, v=[["shorter: 200 − 256 = −56", "2.2", "dec"], ["unsigned char:  0 to 255", "3.1", "bin"]])],
 "In your C program, you store |two hundred in a signed char. Then you print it, and there's a negative number. Why?",
 "Two hundred in bits: |one one zero zero, one zero zero zero. |But with a sign, eight bits only go up to one hundred twenty seven. |And now the first bit means minus!",
 "|Sixty four plus eight, minus one hundred twenty eight: minus fifty six. |Or faster: two hundred, minus one full round of two hundred fifty six.",
 "The bits didn't change at all, only the way you read them. |Take an unsigned char, and everything is fine. This mistake is hidden in thousands of real programs.", tags=("c programming", "signed char", "overflow", *T), acc="red")
S.add("three", "The trick question in exams", "1101 = ?", "−5, −2 or −3!", "2.1", "One Code, Three Answers: 1101 #shorts", "Always ask first: which way of writing?",
 [dict(k="tiles", t="1101", y=2.4, at="0.1", w=1.25, colors=["red", None, None, None]), dict(k="rows", y=0.7, gap=1.15, h=0.72, items=[dict(t="sign and size:  − 101  =  −5", at="1.1", c="dec"), dict(t="1's:  flip to 0010  =  −2", at="1.2", c="oct"), dict(t="2's:  −8 + 4 + 1  =  −3", at="1.3", c="bin")]), dict(k="txt", y=-2.65, h=0.62, v=[["computers use the 2's way", "2.2", "bin"], ["unsigned, it would be 13", "3.1", "soft"]])],
 "|One one zero one. Which number is it? In the exam, this question has a trap.",
 "It begins with a one, so it's minus. But how much? |Sign and size: the last three bits are five. Minus five. |One's complement: flip all bits, zero zero one zero. Minus two. |Two's complement: minus eight, plus four, plus one. Minus three.",
 "|Three correct answers! So the real answer is another question: which way of writing? |If nothing is written, take the two's complement. All computers use it.",
 "And without any sign? |Then it's simply thirteen. Bits don't tell you what they mean. You have to know it.", tags=("1's complement", *T), acc="dec")
S.add("mouse", "How your mouse says “left”", "5 steps left = ?", "5 left = 11111011", "2.1", "What Your Mouse Sends for 5 Steps Left #shorts", "Minus five, in eight bits.",
 [dict(k="set", y=1.05, s=0.48, at="0.1", set=dict(type="mouse", bits="11111011", show="0.1", left="0.1", ask="0.2", send="1.2")),
  dict(k="txt", y=-1.1, h=0.68, v=[["5 to the right:  0000 0101", "1.1", "soft"], ["5 to the left:  1111 1011", "1.2", "dec"], ["123 − 128 = −5", "2.1", "bin"], ["x = 500 + (−5) = 495", "3.1", "oct"]])],
 "You move your mouse |a little to the left, five steps. |But through the cable, only zeros and ones can go. How does it say left?",
 "|Five steps to the right would be zero zero zero zero, zero one zero one. |For the left side, it sends the partner: one one one one, one zero one one.",
 "|That's one hundred twenty three, minus one hundred twenty eight. Minus five!",
 "And your computer? |It simply adds this number to the place of the arrow. It doesn't even ask, left or right. One adder does both directions. That's the beauty of the two's complement.", tags=("usb mouse", *T), acc="dec")
S.save()
