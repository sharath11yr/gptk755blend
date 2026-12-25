from tallkit import *
S = Shorts(__file__, "de56_sum_of_products"); T = ("sum of products", "boolean algebra",)
S.add("blood", "Which blood is safe?", "A patient with B−. Is O+ safe?", "no: O− is safe", "2.1", "Your Blood Group Is a Binary Number #shorts", "Three marks, three bits, and one circuit that can save a life.",
 [pic("56", "hook", {}, st=[{"at": "1.2", "d": "001", "r": "010"}, {"at": "2.1", "d": "000", "r": "010"}]), dict(k="txt", y=-1.6, h=0.7, v=[["marks: A, B and Rh", "0.1", "soft"], ["O positive = 0 0 1", "1.1", "dec"], ["Rh is unknown: danger!", "1.2", "red"], ["O negative = 0 0 0: safe", "2.1", "bin"], ["mark there, and unknown = stop", "3.1", "red"], ["O−: safe for all cells", "3.2", "bin"]])],
 "Your blood group is a binary number with three bits. A red blood cell can have |three marks: A, B, and R h.",
 "|O positive has only the last one. Zero, zero, one. Now a patient with B negative needs blood. |The body doesn't know the mark R h, so it would attack this blood. Danger!",
 "|The next bag is O negative. Zero, zero, zero. There's nothing to see, so it's safe.",
 "So the rule is easy. |If a mark is there, and the patient doesn't have it, stop! Do it for all three marks, and you've got the circuit. |And now you know, why hospitals always look for O negative.", tags=("blood group", "medicine", "biology", *T), acc="red", letterA="gate")
S.save()
