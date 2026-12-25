from tallkit import *
S = Shorts(__file__, "de63_dont_care_conditions"); T = ("karnaugh map", "dont care",)
S.add("secret", "105 secret commands", "256 numbers, 151 commands. The rest?", "nobody had planned them", "1.2", "The Chip With 105 Secret Commands #shorts", "An X in a Karnaugh map, and players used it.",
 [pic("63", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["151 commands", "0.1", "dec"], ["8 bits = 256 numbers", "1.1", "soft"], ["105 are left over", "1.2", "red"], ["people tried them: strange!", "2.1", "bin"], ["planned by nobody", "2.2", "red"], ["K-map: X = I don't care", "3.1", "dec"], ["X = 1 if it makes a ring bigger", "3.2", "bin"]])],
 "The chip in many famous old home computers and game consoles understood |one hundred fifty one commands.",
 "But a command was a number with eight bits. |So there are two hundred fifty six numbers. |And the other one hundred and five? Nobody had planned anything for them.",
 "|Then curious people tried them. And the chip did strange new things! |Secret commands, that even the inventors had never written down.",
 "Why? In the design, these places had an X in the map. |It means: I don't care. |And you make it a one, whenever it gives you a bigger ring. So the chip gets smaller, and sometimes a secret is born.", tags=("6502", "retro", "hidden feature", *T), acc="dec")
S.save()
