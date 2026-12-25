from tallkit import *
S = Shorts(__file__, "de90_parity_generator"); T = ("parity", "logic puzzle",)
S.add("hats", "Six people know their own hat", "One word saves six. Which one?", "“odd”", "1.1", "One Word, and Six People Know Their Own Hat #shorts", "The famous hat puzzle is a parity bit.",
 [pic("90", "hook", {}, st=[{"at": "1.1", "k": 0, "say": "odd!", "see": 1}], all="2.2"), dict(k="txt", y=-1.6, h=0.7, v=[["you see only the hats in front", "0.1", "soft"], ["he counts the white hats: odd", "1.1", "dec"], ["I see an even number …", "2.1", "oct"], ["… so mine is white!", "2.2", "bin"], ["everybody listens and counts", "2.3", "bin"], ["one extra bit = parity bit", "3.1", "dec"], ["all bits in XOR gates", "3.2", "oct"]])],
 "Seven people stand in a row, with black or white hats. |Everybody sees only the hats in front of them. Can they find out their own color?",
 "|The last one counts the white hats that he sees, and says one word: odd.",
 "Now the next one looks. |I see an even number of white hats. |So my own one must be white! |The others listen, count, and they all know their own hat.",
 "It's a famous puzzle, and it's also in your computer. |One extra bit says: odd, or even. It's called a parity bit. |XOR gates calculate it, and it finds a broken bit in a memory or on a cable.", tags=("puzzle", "riddle", "interview question", *T), acc="bin")
S.save()
