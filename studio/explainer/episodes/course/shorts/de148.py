from tallkit import *
S = Shorts(__file__, "de148_sequential_verilog"); T = ("verilog", "counter", "sequential circuit",)
S.add("card", "A musician made of two counters", "No phone inside. How does it play?", "a memory and 2 counters", "2.2", "How a Birthday Card Plays Music #shorts", "High notes count fast, low notes count slowly.",
 [pic("148", "hook", {}, steps=["0.1", "1.1", "1.2", "2.1", "2.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["you open it: a melody!", "0.1", "dec"], ["a chip under a black drop", "1.1", "soft"], ["64 notes in a memory", "1.2", "oct"], ["counter 1: the pitch", "2.1", "bin"], ["counter 2: how long", "2.2", "dec"], ["12 MHz ÷ 440 = 27,273", "3.1", "bin"], ["count to it: an A", "3.2", "bin"]])],
 "A birthday card. |You open it, and it plays a melody! There's no phone in it, only a thin metal disc.",
 "And |a black drop, as small as a pea. Inside sits a chip that costs a few cents. |It has a small memory with sixty four notes.",
 "|One counter divides the clock, and makes the pitch: high notes count fast, low notes count slowly. |And a second counter decides, how long each note sounds.",
 "You can build it yourself. |Your board has twelve million ticks in a second, and the note needs four hundred forty. Divide them. |So count to about twenty seven thousand, again and again, and you hear the note.", tags=("beethoven", "fur elise", "fpga project", *T), acc="dec")
S.save()
