from tallkit import *
S = Shorts(__file__, "de100_latch_vs_flip_flop"); T = ("latch vs flip flop", "latch", "flip flop",)
S.add("doors", "Latch or flip-flop?", "One door, or two: which is which?", "two doors = flip-flop", "2.2", "Latch vs Flip-Flop: One Door or Two #shorts", "The question every student gets, explained with a thief.",
 [pic("100", "hook", {}, steps=["0.1", "1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["one door: he runs through", "0.1", "red"], ["two doors: go in, and stop", "1.1", "dec"], ["never open together", "1.2", "bin"], ["one door = latch", "2.1", "red"], ["two doors = flip-flop", "2.2", "bin"], ["two latches in a row", "3.1", "oct"], ["one step for every clock", "3.2", "bin"]])],
 "This shop has expensive stones, and one door. |While the door is open, a thief simply runs through. Gone!",
 "So some banks build two doors, with a small room between them. |You go in, and stop. |The first door shuts, and only then the second one opens. They're never open together.",
 "And that's already the answer to the famous question. |One door is a latch: while it's open, everything runs through. |Two doors are a flip-flop.",
 "Inside, a flip-flop is really |two latches in a row. One opens when the clock is low, the other one when it's high. |So a bit can only go one step for every beat of the clock.", tags=("interview question", "exam", "bank", *T), acc="red")
S.save()
