from tallkit import *
S = Shorts(__file__, "de96_sequential_circuit"); T = ("sequential circuit", "flip flop", "memory",)
S.add("pen", "Your pen has a memory", "Push = out or in?", "it depends on before", "1.1", "Your Pen Is a Flip-Flop #shorts", "The same push, and two different answers.",
 [pic("96", "hook", {}, presses=["0.1", "0.2", "0.3"]), dict(k="txt", y=-1.6, h=0.7, v=[["push: out", "0.1", "bin"], ["push again: in", "0.2", "red"], ["and out again", "0.3", "bin"], ["it remembers: out or in", "1.1", "dec"], ["input + memory → output", "2.1", "oct"], ["a calculator: “+” needs before", "2.2", "soft"], ["= a sequential circuit", "2.3", "bin"], ["push by push: 0, 1, 0, 1", "3.1", "dec"]])],
 "Take a pen. |Push: the tip comes out. |Push again: the tip goes in. |And again, out. You did the same thing three times, but the answer wasn't the same!",
 "|So the pen remembers something. Inside, a small part stands in one of two places: out, or in.",
 "|The answer comes from your push, and from the memory together. |A light switch in a hotel, a power button, a traffic light: they all know what was before. |That's called a sequential circuit.",
 "And a pen that changes with every push? |Zero, one, zero, one. In electronics, this is a flip-flop. You've had one in your hand since school.", tags=("everyday engineering", "pen", *T), acc="dec")
S.save()
