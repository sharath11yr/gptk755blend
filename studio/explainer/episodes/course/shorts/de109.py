from tallkit import *
S = Shorts(__file__, "de109_jk_to_d_and_t"); T = ("jk flip flop", "flip flop conversion", "ic",)
S.add("wire", "Change a chip with a piece of wire", "JK chip → T: what do you need?", "one wire", "1.1", "One Wire Turns This Chip Into Another #shorts", "J and K together: T. With a NOT: D.",
 [pic("109", "hook", {}, steps=["1.1", "2.1", "2.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["a JK flip-flop inside", "0.1", "soft"], ["join J and K: it's a T!", "1.1", "bin"], ["00 = hold, 11 = flip", "1.2", "dec"], ["take the wire away", "2.1", "soft"], ["a NOT between them: a D!", "2.2", "bin"], ["10 = write 1, 01 = write 0", "2.3", "dec"], ["one chip, three jobs", "3.1", "oct"]])],
 "This chip has |a J K flip-flop inside. And I'm going to turn it into another chip, with a piece of wire.",
 "|Two legs, one wire, and it's a T! |Why? Both are always the same now. Zero zero means hold, and one one means flip.",
 "|Take the wire away. |Put a NOT in its place, and now it's a D. |Both are always different. So it only writes a one, or a zero.",
 "|One chip, three jobs, and nothing inside has changed. That's why old engineers loved the J K, and why this question comes in so many exams.", tags=("7476", "exam", "breadboard", *T), acc="dec")
S.save()
