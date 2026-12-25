from tallkit import *
S = Shorts(__file__, "de133_digital_to_analog"); T = ("digital to analog converter", "dac",)
S.add("plug", "A plug that makes a computer talk", "No chip inside. How can it speak?", "only resistors", "1.2", "This Plug Made Old Computers Talk #shorts", "Eight resistors turn bits into sound.",
 [pic("133", "hook", {}, steps=["1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["1987: only a small beep", "0.1", "soft"], ["a plug for the printer", "1.1", "dec"], ["it talks, it plays music!", "1.2", "bin"], ["big bit: small resistor", "2.1", "oct"], ["double the resistor: half", "2.2", "dec"], ["they add up: a voltage", "2.3", "bin"], ["= a DAC. Build it yourself!", "3.1", "bin"]])],
 "Nineteen eighty seven. The normal office computer can write and print letters. But it can't speak. |Only a small beep.",
 "|Then somebody takes a plug for the printer, and puts nothing inside, but a handful of resistors. |And suddenly, the computer talks, and plays music!",
 "How? Every bit gets its own resistor. |The biggest bit gets the smallest one, so much current can flow. |For the next bit, double the resistor: half the current. |They all flow together, and out of eight bits comes one voltage.",
 "|That's a D A C. Your headphones have one, too. And with a handful of resistors and an Arduino, you can build it today.", tags=("covox", "retro computer", "arduino project", *T), acc="dec", letterA="gate")
S.save()
