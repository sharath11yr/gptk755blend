from tallkit import *
S = Shorts(__file__, "de75_carry_look_ahead_adder"); T = ("carry look ahead adder", "fast adder",)
S.add("cars", "Why the last car waits so long", "7 cars, green light. Who starts first?", "all at once, if all see the light", "2.1", "Why Traffic Is Slow, and How Chips Fixed It #shorts", "Don't look at the car in front. Look at the light.",
 [pic("75", "hook", {}, steps=["0.1", "2.1"], D=46, off="3.1"), pic("75", "hook", {}, at="3.1", steps=["3.3", "3.3"]), dict(k="txt", y=-1.6, h=0.7, v=[["green! and the last one waits", "0.1", "red"], ["everybody looks at the car in front", "1.1", "soft"], ["= the carry of a slow adder", "1.2", "red"], ["all look at the light: go!", "2.1", "bin"], ["G = A · B:  makes a carry", "3.1", "dec"], ["P = A ⊕ B:  passes it on", "3.2", "oct"], ["all carries at the same time", "3.3", "bin"]])],
 "Seven cars wait at a red light. |Green! But the last car doesn't move. Why?",
 "|The first one starts, then the second one, then the third. Everybody waits for the car in front. |In a slow adder, every column waits for the carry of its neighbor.",
 "|Now imagine that every driver looks at the light, and not at the car in front. All seven start at the same moment!",
 "Fast adders work like that. |Every column says: I make a carry. |Or: I only pass it on. |And from this, one circuit calculates all carries at the same time. It's called carry look ahead.", tags=("traffic", "exam", *T), acc="bin", letterA="gate")
S.save()
