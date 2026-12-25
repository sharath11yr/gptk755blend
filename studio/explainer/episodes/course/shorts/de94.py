from tallkit import *
S = Shorts(__file__, "de94_arithmetic_logic_unit"); T = ("alu", "bitwise and or", "cpu",)
S.add("arrow", "Two commands cut out the arrow", "Black box around it. How to remove it?", "first AND, then OR", "1.1", "How Your Mouse Arrow Loses Its Black Box #shorts", "One AND and one OR, and no scissors.",
 [pic("94", "hook", {}, st=[{"at": "+0.0", "m": 0}, {"at": "0.1", "m": 1}, {"at": "2.1", "m": 3}]), dict(k="txt", y=-1.6, h=0.7, v=[["a square picture!", "0.1", "red"], ["two commands", "1.1", "dec"], ["AND: makes a black hole", "1.2", "dec"], ["OR: puts the arrow into it", "1.3", "oct"], ["no box any more", "2.1", "bin"], ["AND, OR, XOR, + and −", "3.1", "oct"], ["all in one part: the ALU", "3.2", "bin"]])],
 "Move the mouse, and an arrow flies over your screen. But in the memory, |this arrow is a small square picture, with an ugly black box around it.",
 "You've never seen this box, because the computer uses |two commands. |An AND makes a black hole in the background, with the shape of the arrow. |And an OR puts the arrow into this hole.",
 "|Finished! The arrow is cut out, without any scissors.",
 "And who does this? |One part of the processor can do AND, OR, XOR, plus and minus. |It's called the A L U, and a few bits tell it what to do.", tags=("mouse cursor", "graphics", "computer", *T), acc="red")
S.save()
