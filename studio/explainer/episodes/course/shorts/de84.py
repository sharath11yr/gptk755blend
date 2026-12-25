from tallkit import *
S = Shorts(__file__, "de84_circuits_using_a_decoder"); T = ("decoder", "truth table", "rom",)
S.add("cutter", "Programming with a cutter", "How do you write a 0?", "cut the diode out", "1.2", "They Wrote Programs With a Cutter #shorts", "512 diodes on a board: a diode is a one, a hole is a zero.",
 [pic("84", "hook", {}, steps=["1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["512 diodes on one board", "0.1", "dec"], ["every diode = 1", "1.1", "bin"], ["cut it out = 0", "1.2", "red"], ["a decoder reads line by line", "2.1", "dec"], ["the computer wakes up!", "2.2", "bin"], ["any truth table works", "3.1", "oct"], ["one mistake? a new diode", "3.2", "red"]])],
 "This is a memory from the nineteen seventies, with |five hundred twelve diodes on one board. How did people write a program into it?",
 "With a cutter! |Every diode is a one. |Cut it out, and it's a zero.",
 "|Then a decoder chooses line after line. |And the computer wakes up, with exactly these bits.",
 "It looks crazy, but it shows you something great. |With a decoder, and with diodes at the right places, you can build any truth table, without simplifying anything. |And if you made a mistake? Well, then you needed a new diode.", tags=("diode matrix", "retro computer", "history", *T), acc="dec")
S.save()
