from tallkit import *
S = Shorts(__file__, "de112_siso_shift_register"); T = ("shift register", "siso", "memory",)
S.add("apple", "The screen of the first Apple", "RAM was too expensive. Where was the text?", "it ran in a circle", "1.1", "On the First Apple, the Text Ran in a Circle #shorts", "A shift register with one door in and one door out.",
 [pic("112", "hook", {}), dict(k="txt", y=-1.6, h=0.7, v=[["Apple, 1976", "0.1", "soft"], ["the letters run in a circle!", "1.1", "dec"], ["one passes: the screen draws it", "1.2", "bin"], ["stop it: the text is gone", "2.1", "red"], ["one door in, one door out", "3.1", "oct"], ["1,000 places: 1,000 beats", "3.2", "dec"], ["slow, but very cheap", "3.3", "bin"]])],
 "This is the first computer from Apple, |from nineteen seventy six. A RAM was very expensive then. So where do the letters of the screen live?",
 "Look at the left side. |They run in a circle, all the time! |And always when a letter comes by at the reading place, the screen draws it.",
 "|Stop the running, and the text is gone.",
 "The part that runs is a shift register, |with one door in, and one door out. |If you want the last letter, you have to wait until all the others have walked past. |That's slow, but it was cheap, and for a screen, it's perfect.", tags=("apple 1", "retro computer", "history", *T), acc="dec")
S.save()
