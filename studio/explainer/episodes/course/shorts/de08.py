from tallkit import Shorts
S = Shorts(__file__, "de08_octal_and_hexadecimal"); T = ("octal to hexadecimal", "octal", "hexadecimal")
S.add("regroup", "Octal to hex", "57 octal = ? in hex", "57 octal = 2F hex", "2.3", "Octal to Hex: Only the Groups Change #shorts", "Open into bits, make new groups of four.",
 [dict(k="tiles", t="57", y=3.0, at="0.1", w=1.05), dict(k="tiles", t="101111", y=1.2, at="1.1", w=0.95, group=3, groupAt="1.1", off="2.1"), dict(k="tiles", t="00101111", y=1.2, at="2.1", w=0.8, group=4, groupAt="2.1", gap=0, colors=["dec", "dec"] + [None] * 6),
  dict(k="txt", y=-0.25, h=0.66, v=[["one octal digit = 3 bits", "1.1", "soft"], ["the bits don't change!", "1.2", "dec"], ["one hex digit = 4 bits", "2.1", "soft"], ["1111 = F", "2.2"], ["0010 = 2", "2.3"]]), dict(k="tiles", t="2", x=-1.9, y=-1.85, at="2.3", w=1.3, colors=["dec"]), dict(k="tiles", t="F", x=1.9, y=-1.85, at="2.2", w=1.3, colors=["dec"])],
 "|Five seven in octal. How do you write it in hex? There's no direct way. But there's a bridge!",
 "The bridge is binary. |Five is one zero one, seven is one one one. |And now the trick: don't touch the bits!",
 "Only make new groups. |Four at a time, from the right side. |One one one one: that's F. |And zero zero one zero: that's two. Two F!",
 "Three bits for octal, four bits for hex. The bits stay the same, only the walls between them move.", tags=T, acc="dec", letterA=True)
S.add("backward", "Hex to octal", "1F hex = ? in octal", "1F hex = 37 octal", "2.2", "Hex to Octal in Two Steps #shorts", "Four bits each, then groups of three.",
 [dict(k="tiles", t="1F", y=3.0, at="0.1", w=1.05), dict(k="tiles", t="00011111", y=1.2, at="1.1", w=0.8, group=4, groupAt="1.1", off="2.1"), dict(k="tiles", t="00011111", y=1.2, at="2.1", w=0.8, group=3, groupAt="2.1", gap=0, colors=["soft", "soft"] + [None] * 6),
  dict(k="txt", y=-0.25, h=0.66, v=[["four bits for each sign", "1.1", "soft"], ["now three at a time", "2.1", "soft"], ["111 = 7,   011 = 3", "2.2"], ["1 × 16 + 15 = 31", "3.1"], ["3 × 8 + 7 = 31", "3.2", "bin"]]), dict(k="tiles", t="37", y=-1.85, at="2.2", w=1.3, colors=["dec", "dec"])],
 "And now the way back. |One F in hex. What is it in octal?",
 "Open every sign |into four bits. One is zero zero zero one. F is one one one one.",
 "Now walk from the right side, |three bits at a time. |One one one: seven. Zero one one: three. The zeros in front don't matter. Three seven!",
 "Check it. |In hex: sixteen plus fifteen, thirty one. |In octal: three times eight, plus seven, thirty one. Two dresses, one number.", tags=("hex to octal", *T), acc="dec", letterA=True)
S.add("last1", "Here most students lose a mark", "0.F hex = ? in octal", "0.F hex = 0.74 octal", "2.2", "The Last Group After the Point #shorts", "After the point, fill the zeros on the right side.",
 [dict(k="tiles", t="1111", y=2.3, at="1.1", w=1.15, off="1.2"), dict(k="tiles", t="1111", y=2.3, at="1.2", w=1.15, gap=0, group=3, groupAt="1.2", left=True, off="2.1"), dict(k="tiles", t="111100", y=2.3, at="2.1", w=1.05, gap=0, group=3, groupAt="2.1", left=True, colors=[None] * 4 + ["dec", "dec"]),
  dict(k="num", y=2.3, size=1.8, v=[["0.F", "0.1", "dec"]], off="1.1"), dict(k="txt", y=0.4, h=0.72, v=[["F = 1111", "1.1"], ["111 and a single 1", "1.2"], ["0.71 ?  wrong!", "1.3", "red"], ["fill the right side", "2.1", "dec"], ["111 = 7,   100 = 4", "2.2", "bin"], ["15 ÷ 16 = 0.9375", "3.1"], ["7 ÷ 8 + 4 ÷ 64 = 0.9375", "3.2", "bin"]]), dict(k="mark", ok=False, y=-1.4, at="1.3", off="2.1", big=1.3), dict(k="mark", ok=True, y=-1.4, at="3.2", big=1.3)],
 "|Zero point F in hex. Write it in octal. It looks so easy!",
 "|F is one one one one. |Groups of three, from the point to the right: one one one, and a single one. So zero point seven one? |No!",
 "After the point, you fill the zeros |on the right side. |One one one is seven, and one zero zero is four. Zero point seven four.",
 "Check. |Fifteen sixteenths. |Seven eighths, plus four sixty fourths. Exactly the same. Before the point, fill the left side. After the point, the right side.", tags=T, acc="red", letterA=True)
S.add("cafe", "A strange file name", "\\303 = ? in hex", "\\303 octal = C3 hex", "2.2", "Why Git Shows Strange Numbers for é #shorts", "The same byte, once in octal and once in hex.",
 [dict(k="txt", y=3.0, h=0.62, v=[["café  →  caf\\303\\251", "0.1", "dec"], ["café  →  caf%C3%A9", "0.2", "oct"]]), dict(k="tiles", t="11000011", y=1.35, at="1.1", w=0.78, group=3, groupAt="1.1", off="2.1"), dict(k="tiles", t="11000011", y=1.35, at="2.1", w=0.78, gap=0, group=4, groupAt="2.1"),
  dict(k="txt", y=-0.15, h=0.68, v=[["3 | 0 | 3", "1.1"], ["a byte has only 8 bits", "1.2", "soft"], ["1100 | 0011", "2.1"], ["12 = C,   3 = 3", "2.2", "bin"], ["251 octal = A9 hex", "3.1", "dec"]]), dict(k="tiles", t="C3", y=-1.8, at="2.2", w=1.3, colors=["dec", "dec"])],
 "You name a file café, and git, a tool for programmers, shows |three zero three, two five one. Your browser shows |C three, A nine. Who's right?",
 "Both! Open the octal number. |Three is one one, zero is zero zero zero, three is zero one one. |Eight bits, one byte.",
 "Now make groups of four. |One one zero zero, and zero zero one one. |Twelve and three: C three!",
 "|The second byte works in the same way: two five one is A nine. An e with a mark needs two bytes. Git writes them in octal, the browser in hex. And now you can translate between them.", tags=("git", "utf-8", *T), acc="dec", letterA=True)
S.save()
