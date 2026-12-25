from tallkit import *
S = Shorts(__file__, "de80_functions_with_a_multiplexer"); T = ("multiplexer", "boolean function",)
S.add("boxes", "The legal way to cheat", "8 questions, 8 boxes. Box 101 = ?", "1, without thinking", "1.1", "Build Any Circuit by Cheating #shorts", "Write all the answers into boxes, and open the right one.",
 [pic("80", "hook", {}, steps=["0.1"], st=[{"at": "1.1", "s": 5}, {"at": "1.2", "s": 3}]), dict(k="txt", y=-1.6, h=0.7, v=[["all 8 answers, written before", "0.1", "dec"], ["question 101: open it. 1!", "1.1", "bin"], ["question 011: 0", "1.2", "red"], ["the boxes = a truth table", "2.1", "oct"], ["the hand = a multiplexer", "2.2", "oct"], ["no map, no formula", "2.3", "bin"], ["an FPGA is full of these", "3.1", "dec"]])],
 "Imagine an exam with only eight possible questions. |So you write all eight answers before, and put them into eight boxes.",
 "|Now comes question one zero one. You don't think. You open box one zero one, and the answer is one! |Zero one one? Open the box: zero.",
 "In an exam, this is cheating. In electronics, it's brilliant! |The boxes are the truth table. |And the part that opens exactly one box is a multiplexer. |You need no map, and no formula.",
 "|There are chips full of small boxes like that, and you can write in them what you want. They can become any circuit in the world.", tags=("lookup table", "fpga", *T), acc="dec")
S.save()
