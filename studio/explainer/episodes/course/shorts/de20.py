from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de20_signed_arithmetic_and_overflow"); T = ("overflow", "signed numbers")
S.add("seven", "Seven plus one", "7 + 1 = ? (4 bits, signed)", "7 + 1 = −8 !", "2.1", "Why 7 + 1 = −8 for a Computer #shorts", "The answer crosses the border between plus and minus.",
 [*[{**b, "off": "2.1"} for b in [*num("0111", 2.4, "0.1", n=4), *num("0001", 1.05, "0.1", n=4), line(0.3, w=5.8), *num("1000", -0.5, "1.1", n=4, col="dec")]],
  dict(k="set", y=1.0, s=0.5, at="2.1", set=dict(type="round", show="2.1", turn="2.1", cut="2.2", walk=[{"at": "2.2", "from": 7, "n": 1}], lines=[dict(at="2.1", t="4 bits:", c="soft", h=0.8, y=3.3), dict(at="2.1", t="−8 … +7", c="white", h=0.9, y=2.1), dict(at="2.2", t="7 + 1 → −8", c="red", h=0.9, y=0.7)])),
  dict(k="txt", y=-1.75, h=0.68, v=[["pair, pair, pair: 1000", "1.1"], ["the first bit is a 1: minus", "1.2", "red"], ["after 7 comes −8", "2.2", "red"], ["plus + plus = minus?  overflow!", "3.1", "dec"]])],
 "|Seven plus one, with four signed bits. A small child knows the answer. But the computer says something else!",
 "Add from the right side: a pair, a pair, a pair. |One zero zero zero. |The first bit is a one. So this is a negative number!",
 "|With four signed bits, the biggest number is plus seven. |After it, there's no eight. The next place on the round is minus eight.",
 "It's called an overflow, and you can see it in one second: |plus and plus gave a minus. That's impossible, so the answer is wrong. Always look at the signs.", tags=T, acc="red")
S.add("signs", "Overflow or not?", "0110 0100 + 0110 0100: ok?", "0 + 0 → 1: overflow!", "2.1", "Find an Overflow in One Second #shorts", "Look only at the three sign bits.",
 [dict(k="tiles", t="01100100", y=2.4, at="0.1", w=0.82, colors=["dec"] + [None] * 7), dict(k="tiles", t="01100100", y=1.3, at="0.1", w=0.82, colors=["dec"] + [None] * 7), line(0.65, w=7.6), dict(k="tiles", t="11001000", y=-0.05, at="1.1", w=0.82, colors=["red"] + [None] * 7), dict(k="txt", y=-1.2, h=0.66, v=[["100 + 100", "0.2", "soft"], ["200 fits into 8 bits … or not?", "1.1", "soft"], ["with a sign, it reads −56", "1.2", "red"], ["plus + plus = minus", "2.1", "red"]]),
  dict(k="rows", y=-2.0, gap=0.8, h=0.6, items=[dict(t="minus + minus = plus:  overflow", at="3.1", c="red"), dict(t="plus + minus:  never", at="3.2", c="bin")])],
 "|One hundred plus one hundred, |with eight signed bits. Is the answer correct?",
 "|Add: one one zero zero, one zero zero zero. As a normal number, it's two hundred. |But with a sign, it's minus fifty six.",
 "You don't have to calculate that. Only look at the first bits. |Plus and plus, and a minus comes out. Overflow!",
 "The same for |minus and minus: if a plus comes out, it's an overflow. |And plus and minus together? Never. You walk back in the direction of zero, so you can't fall off the end. Your processor checks exactly this after each addition.", tags=T, acc="red")
S.add("youtube", "The counter that was too small", "32 signed bits: the end = ?", "2,147,483,647", "2.2", "The Video That Broke YouTube's Counter #shorts", "2 to the power 31, minus one.",
 [dict(k="set", y=1.1, s=0.48, at="0.1", set=dict(type="views", show="0.1", run="1.1", bitsAt="1.2", next="3.1", fix="3.3")),
  dict(k="txt", y=-1.35, h=0.64, v=[["32 bits, one for the sign", "1.1", "soft"], ["31 bits for the number", "1.2"], ["2³¹ − 1", "2.1", "dec"], ["= 2,147,483,647", "2.2", "bin"], ["one more click …", "3.1", "dec"], ["minus 2 billion!", "3.2", "red"], ["64 bits, just in time", "3.3", "bin"]])],
 "In the year two thousand fourteen, |one music video had more than two billion views. And that was nearly a problem for the counter. Why?",
 "The counter had |thirty two bits, and one of them was for the sign. |So thirty one bits were left for the number.",
 "|Two to the power of thirty one, minus one. |That's a little more than two billion, one hundred forty seven million. The end!",
 "|One more click, and it would cross the border: |minus two billion views. But the engineers |saw it in time, and gave the counter sixty four bits. How long is this enough? Longer than anybody can watch.", tags=("youtube", "gangnam style", "integer overflow", *T), acc="red")
S.add("y2038", "A clock that will be full", "when is 32 bits full?", "19 January 2038", "2.2", "Why Old Computers Fear January 2038 #shorts", "Seconds since 1970, in 32 signed bits.",
 [dict(k="set", y=1.0, s=0.52, at="0.1", set=dict(type="wrap2038", show="0.1", run="1.2", last="1.2", next="3.1")),
  dict(k="txt", y=-1.1, h=0.64, v=[["second 0:  1 January 1970", "1.1", "soft"], ["the last one:  2,147,483,647", "1.2", "dec"], ["÷ 60 ÷ 60 ÷ 24 ÷ 365¼", "2.1"], ["68 years, and 18 days", "2.2", "bin"], ["one second later: minus!", "3.1", "red"], ["new systems count with 64 bits", "3.2", "bin"]])],
 "Many computers |don't know a date. They only count seconds. And one day, some of these counters will be full. When?",
 "|Second zero was the first of January, nineteen seventy. |And the biggest number with thirty two signed bits is a little more than two billion.",
 "|How many years is that? Sixty eight, and some days. |So it ends in January, twenty thirty eight.",
 "One second later, |the number becomes negative, and the old machine believes, it's the year nineteen hundred and one. |New computers and phones count with sixty four bits. But small old machines, deep inside of factories? Somebody has to look for them.", tags=("year 2038 problem", "unix time", *T), acc="red")
S.add("plane", "Why must this plane be switched off?", "counter full after ? days", "after 248 days", "2.2", "A Plane That Must Restart Every 248 Days #shorts", "Hundredths of a second in 32 signed bits.",
 [dict(k="set", y=1.0, s=0.5, at="0.1", set=dict(type="plane248", show="0.1", days="2.1", offAt="2.3")),
  dict(k="txt", y=-1.35, h=0.64, v=[["32 signed bits:  2,147,483,647", "1.1", "dec"], ["100 ticks in a second", "1.2", "soft"], ["÷ 100 = 21,474,836 seconds", "1.3"], ["÷ 86,400 seconds a day", "2.1"], ["= 248 days", "2.2", "red"], ["all generators can switch off", "2.3", "red"], ["64 bits: 2.9 billion years", "3.1", "bin"]])],
 "In two thousand fifteen, |the airlines got a warning about a new type of plane. Its power must be switched off sometimes. The reason was one counter. But after how many days?",
 "Take |thirty two signed bits. The end is a little more than two billion. |This counter got one hundred ticks in each second. |So divide by one hundred.",
 "|One day has eighty six thousand, four hundred seconds. |Two hundred and forty eight days! |Then the counter overflows, and all generators can switch off at once.",
 "The number in the warning told everybody what the mistake was. |With sixty four bits, the same counter would run for nearly three billion years. A few more bits cost nothing. A missing bit can cost very much.", tags=("boeing 787", "integer overflow", *T), acc="red")
S.save()
