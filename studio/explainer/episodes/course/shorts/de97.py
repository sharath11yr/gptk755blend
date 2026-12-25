from tallkit import *
S = Shorts(__file__, "de97_one_bit_memory_cell"); T = ("latch", "memory", "flip flop",)
S.add("cards", "How a computer keeps one bit", "One card falls. And two?", "they hold each other", "1.1", "Two Cards Show How a Computer Remembers #shorts", "Two gates hold each other, like two playing cards.",
 [pic("97", "hook", {}, steps=["0.1", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["one card: it falls", "0.1", "red"], ["two cards hold each other", "1.1", "bin"], ["for days!", "1.2", "bin"], ["NOT → 0,  NOT → 1", "2.1", "dec"], ["round and round: it stays", "2.2", "bin"], ["a push from outside: 0 or 1", "3.1", "oct"], ["= a latch, for one bit", "3.2", "bin"]])],
 "Put a playing card on its edge, and let go. |It falls. It can't hold itself.",
 "|Now lean two cards against each other. Each one would fall, but each one is held by the other. |They can stand there for days!",
 "A computer keeps a bit in the same way. |Take two NOT gates in a ring. A one goes in, a zero comes out. The second gate makes a one again, |and gives it back to the first one. So it holds itself!",
 "|Now you only need a small push from outside, to choose zero or one. |That's a latch. It stores one bit, as long as the power is on.", tags=("playing cards", "sram", *T), acc="dec")
S.save()
