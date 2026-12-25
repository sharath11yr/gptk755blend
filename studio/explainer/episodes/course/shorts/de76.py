from tallkit import *
S = Shorts(__file__, "de76_serial_adder"); T = ("serial adder", "shift register",)
S.add("zip", "The zip of your jacket can add", "100 teeth: how many sliders?", "only one", "1.2", "Your Zip Works Like a Serial Adder #shorts", "One full adder, pair after pair.",
 [pic("76", "hook", {}, go="0.1", tag="2.1", D=950), dict(k="txt", y=-1.6, h=0.7, v=[["one from the top, one from below", "0.1", "dec"], ["then the next pair", "1.1", "soft"], ["long or short: one slider", "1.2", "bin"], ["slider = one full adder", "2.1", "bin"], ["8 bits: 8 steps", "3.1", "dec"], ["64 bits: 64 steps", "3.2", "red"], ["small, but slow", "3.3", "oct"]])],
 "Look at the zip of your jacket. Two rows of teeth, and only one small slider. |It takes one tooth from the top, and one from below.",
 "|It joins them, and goes on to the next pair. |A short zip or a long one, it's always the same slider!",
 "Now write a number on every row. |Then the slider is a full adder. It adds one pair of bits, remembers the carry, and goes on.",
 "|Eight bits need eight steps. |Sixty four bits need sixty four steps, but still only one adder! |So it's very small, but slow. That's called a serial adder, and very small chips love it.", tags=("everyday engineering", *T), acc="dec")
S.save()
