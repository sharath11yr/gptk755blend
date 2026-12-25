from tallkit import *
S = Shorts(__file__, "de45_cmos_inverter"); T = ("cmos", "transistor", "inverter")
S.add("potato", "A clock that runs on potatoes", "2 potatoes, no battery. How?", "never an open way to ground", "2.3", "Why This Clock Runs on Two Potatoes #shorts", "CMOS: one of the two switches is always open.",
 [pic("45", "hook", {}, steps=["0.1", "1.1"], off="2.1"), pic("45", "never", {}, at="2.1", st=[{"at": "2.1", "v": "0"}, {"at": "2.2", "v": "1"}], lines=[]), dict(k="txt", y=-1.6, h=0.7, v=[["no battery!", "0.1", "dec"], ["some millionths of an ampere", "1.1", "red"], ["it's enough!", "1.2", "bin"], ["A = 0: only the top is closed", "2.1", "bin"], ["A = 1: only the bottom", "2.2", "dec"], ["never both!", "2.3", "bin"], ["C = complementary", "3.1", "oct"], ["like day and night", "3.2", "soft"]])],
 "This isn't a joke. This clock |has no battery. It runs on two potatoes!",
 "A potato with two metals gives you |only some millionths of an ampere. |But for this clock, it's enough. How can that be?",
 "Look at one gate. There are two switches. |If A is zero, only the top one is closed. |If A is one, only the bottom one. |Never both! So there's never an open way from the voltage to ground, and almost no current flows.",
 "That's CMOS. |The C means complementary: two parts that complete each other, |like day and night. And every chip in your phone works like that.", tags=("potato clock", "low power", *T), acc="dec", letterA="gate")
S.add("heat", "Why your phone gets hot in a game", "10 × faster, 1.5 × the voltage = ?", "22.5 × the heat", "2.2", "Why Your Phone Gets So Hot in a Game #shorts", "The voltage counts twice.",
 [pic("45", "phone", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["every switching costs charge", "0.1", "dec"], ["reading: slow, low voltage", "1.1", "bin"], ["a game: 10 × faster", "1.2", "red"], ["and 1.5 × the voltage", "1.3", "red"], ["the voltage counts twice", "2.1", "dec"], ["10 × 1.5 × 1.5 = 22.5", "2.2", "red"], ["half the voltage = ¼ of the heat", "3.1", "bin"]])],
 "A chip needs almost no current, when nothing changes. So why does your phone get hot? Because |every switching costs a small portion of charge.",
 "|You are reading a text: the chip switches slowly, and with a low voltage. |Now you start a game. Ten times faster! |And to be so fast, it also needs one and a half times the voltage.",
 "|In the formula, the voltage counts twice. |Ten, times one point five, times one point five. It's more than twenty two times the heat!",
 "And that's how your phone saves its battery. |Half the voltage, and only one quarter of the heat. So it goes down with the speed and the voltage, whenever it can.", tags=("smartphone", "battery", "gaming", *T), acc="red")
S.add("spark", "The spark that you don't feel", "A door handle: how many volts?", "3,000 V and more", "1.1", "Why Chips Come in Silver Bags #shorts", "For you, it's nothing. For a transistor, it's a bomb.",
 [pic("45", "spark", {}, steps=["1.1", "2.1", "3.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a small shock", "0.1", "soft"], ["3,000 volts, or more!", "1.1", "red"], ["for you, it's nothing", "1.2", "soft"], ["the glass in a chip: very thin", "2.1", "oct"], ["a hole: the chip is dead", "2.2", "red"], ["touch grounded metal first", "3.1", "bin"], ["hold the body, not the legs", "3.2", "bin"]])],
 "Have you ever got |a small shock from a door handle?",
 "|That was three thousand volts, or even more. |For you, it's nothing, because the current is tiny and very short.",
 "But inside of every transistor, there's a very thin layer of glass. |For this glass, your spark is a bomb. |It burns a hole, and the chip is dead. Often you don't even feel it.",
 "That's why chips come in silver bags. Before you take one out, |touch some grounded metal. |And hold the chip at its body, not at the legs. Your next project will thank you.", tags=("esd", "antistatic", "electronics tips", *T), acc="dec")
S.save()
