from tallkit import *
S = Shorts(__file__, "de129_asm_charts"); T = ("asm chart", "state machine", "digital electronics",)
S.add("cuff", "The machine that measures you alone", "One button. How does it know the plan?", "3 kinds of boxes", "2.1", "How a Blood Pressure Meter Knows What to Do #shorts", "Do, ask, and do something extra: that's an ASM chart.",
 [pic("129", "hook", {}, go="0.1"), dict(k="txt", y=-1.6, h=0.7, v=[["you press only one button", "0.1", "soft"], ["pump, until no blood can pass", "1.1", "red"], ["let the air out, feel the beats", "1.2", "dec"], ["stop, and show both numbers", "1.3", "bin"], ["box: do something", "2.1", "bin"], ["diamond: ask a question", "2.2", "dec"], ["round box: only if yes", "2.3", "oct"], ["one box per clock", "3.1", "bin"]])],
 "A blood pressure meter. |You press one button, and lean back.",
 "|First, it pumps up the sleeve, until no blood can pass. |Then it lets the air out, very slowly, and feels every beat of your heart. |At the end it stops, and shows you two numbers.",
 "Nobody tells it what comes next. There's a plan inside, with only three kinds of boxes. |A box: do something. |A diamond: ask a question. |A round box: do something extra, but only if the answer was right.",
 "|With every tick of the clock, the machine goes one box further. It's called an A S M chart, and everyone can read it, like a story.", tags=("blood pressure", "medical device", *T), acc="red", letterA="gate")
S.save()
