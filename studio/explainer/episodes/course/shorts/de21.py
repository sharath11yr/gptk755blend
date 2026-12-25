from tallkit import *
S = Shorts(__file__, "de21_floating_point"); T = ("floating point", "float", "ieee 754")
S.add("sum", "Ask Python or JavaScript", "0.1 + 0.2 = ?", "0.30000000000000004", "2.2", "Why 0.1 + 0.2 Is Not 0.3 in a Computer #shorts", "One tenth never ends in binary, so the computer cuts it.",
 [dict(k="num", y=2.3, size=1.5, v=[["0.1 + 0.2", "0.1", "dec"], ["not 0.3!", "2.2", "red"]]), dict(k="strip", y=0.55, u=5.8, h=0.75, parts=[[0.3333, "1.1", "bin", "⅓"], [0.6667, "1.1", "#33414f", ""]], off="1.2"),
  *[dict(k="tiles", t="0.00011", x=0, y=0.55, at="1.2", w=0.86, off="3.1")], dict(k="tiles", t="00110011", y=-0.65, at="1.3", w=0.8, colors=["oct"] * 4 + ["dec"] * 4, off="3.1"),
  dict(k="txt", y=-1.8, h=0.68, v=[["one third = 0.333333 …", "1.1", "bin"], ["one tenth, in binary:", "1.2", "soft"], ["0011 again and again: no end", "1.3", "dec"], ["cut it: a little too big", "2.1", "red"], ["the 17th digit is wrong", "2.2", "red"], ["", "3.1"]]),
  dict(k="rows", y=0.6, gap=1.0, h=0.7, items=[dict(t="money: count in cents", at="3.1", c="bin"), dict(t="10 + 20 = 30, exactly", at="3.2", c="bin")])],
 "|Zero point one, plus zero point two. The computer says, it's not zero point three. Is it broken?",
 "No. You know |one third: zero point three three three, it never ends. |In binary, one tenth is like that. |Zero zero one one, again and again, without an end.",
 "But the computer has only a fixed number of bits. |So it must cut, and round. |And at the seventeenth digit, you see a small mistake.",
 "That's why a good program never saves money like this. |It counts in cents, with whole numbers. |Ten plus twenty is thirty. Exactly.", tags=("0.1+0.2", "programming", *T), acc="dec")
S.add("minus", "One number, 32 bits", "−53.5 as a float = ?", "= C2560000", "2.3", "How a Computer Saves −53.5 #shorts", "The sign, the hops, and the digits behind the point.",
 [pic("21", "ex2", {"0.1": "0.1", "0.2": "1.1", "0.3": "1.2", "0.4": "1.3", "0.5": "1.4", "1.1": "2.1", "1.2": "2.1", "1.3": "2.2", "1.4": "2.3"}, pace=12), dict(k="txt", y=-1.4, h=0.68, v=[["53.5 = 110101.1", "0.1", "soft"], ["the point hops 5 times", "1.1", "dec"], ["minus: the sign is 1", "1.2", "red"], ["5 + 127 = 132", "1.3", "dec"], ["10000100", "1.4", "dec"], ["leave out the first 1", "2.1", "bin"], ["zeros until the end", "2.2", "soft"], ["C2560000 in hex", "2.3", "bin"], ["plus 53.5: only 1 bit changes", "3.1", "oct"]])],
 "|Minus fifty three point five. How does it fit in thirty two bits?",
 "|Let the point hop to the left, until one digit is in front of it. Five hops. |Minus: the sign is a one. |Five hops, plus one hundred twenty seven, is one hundred thirty two. |Write it in the next eight bits.",
 "Now the digits. |Every number begins with a one, so leave it out, and copy the rest. |Then only zeros. |In hex: C two five six, and four zeros.",
 "|And plus fifty three point five? Change only the first bit. That's all.", tags=T, acc="red", letterA=True)
S.add("inf", "Divide by zero", "1.0 ÷ 0 = ?", "= infinity", "1.3", "What Happens When a Float Is Divided by Zero? #shorts", "Special bit patterns: infinity, and not a number.",
 [pic("21", "special", {"0.1": "1.1", "0.2": "1.2", "0.3": "2.1"}, steps=["1.1", "1.2", "2.2"]), dict(k="txt", y=-1.5, h=0.7, v=[["whole numbers: error!", "0.1", "red"], ["all bits 0:  zero", "1.1", "soft"], ["exponent full of ones:", "1.2", "dec"], ["infinity", "1.3", "bin"], ["0 ÷ 0 = ?", "2.1", "soft"], ["NaN: not a number", "2.2", "red"], ["NaN is not equal to NaN!", "3.1", "oct"]])],
 "Divide a whole number by zero, and |many programs crash. But divide a float by zero, and there's an answer!",
 "|All bits zero, this is the number zero. |But when the eight bits of the exponent are full of ones, and behind them only zeros, |it means infinity.",
 "|And zero divided by zero? Nobody knows the answer. |Then there's something behind the ones, and it means: not a number. In a program, you see the word nan.",
 "And here's a funny question for your friends. |This nan is the only value that isn't equal to itself.", tags=("nan", "infinity", *T), acc="red")
S.add("game", "Walk 1,000 km in a game", "Why does your player shake?", "one step = 6 cm", "2.1", "Why Games Shake Far Away From the Start #shorts", "A float has only about seven digits.",
 [pic("21", "world", {"0.2": "1.2", "0.3": "2.1", "1.1": "3.1"}, y=1.2), dict(k="txt", y=-1.4, h=0.68, v=[["every place is a float", "0.1", "soft"], ["only 7 good digits", "1.1", "dec"], ["8 km: steps of 1 mm", "1.2", "bin"], ["1,000 km: steps of 6 cm", "2.1", "red"], ["hand, foot, head: each one jumps", "2.2", "red"], ["the player stays at 0", "3.1", "bin"], ["the world moves!", "3.2", "bin"]])],
 "In a very big game world, walk one thousand kilometers from the start. Your player |begins to shake. Why?",
 "The place of the player is a float, and it has |only about seven good digits. |After eight kilometers, one step is one millimeter. You can't see it.",
 "|But after one thousand kilometers, one step is six centimeters. |The hand, the foot and the head, each one jumps to its nearest step.",
 "And how do they repair it? |The player always stays near zero. |You press forward, and in truth, the whole world moves to you.", tags=("game development", *T), acc="bin")
S.add("gps", "A robot car that jumps", "78.486712° in a float = ?", "steps of 80 cm!", "2.1", "Why This GPS Car Jumps on the Map #shorts", "Seven digits aren't enough for a place on the earth.",
 [pic("21", "gps", {"0.2": "0.2", "1.2": "3.1"}, y=1.1, drop=("lines",)), dict(k="txt", y=-1.4, h=0.68, v=[["longitude 78.486712°", "0.1", "soft"], ["stop … jump … stop … jump", "0.2", "red"], ["about 7 digits in a float", "1.1", "dec"], ["2 of them for the 78", "1.2", "dec"], ["5 left: steps of 80 cm", "2.1", "red"], ["784867120: a whole number", "3.1", "bin"], ["steps of 1 cm", "3.2", "bin"]])],
 "|A student builds a car that drives with GPS. |But on the map, it stands still, and then it jumps. Why?",
 "The place is saved in a float, and |a float has only about seven good digits. |Two of them are used for the seventy eight.",
 "|So only five are left behind the point. On the ground, that's a step of about eighty centimeters!",
 "The repair is simple. Multiply by ten million, and |save a whole number. |Now one step is about one centimeter. Many GPS modules send it exactly like this.", tags=("gps", "arduino", *T), acc="dec")
S.save()
