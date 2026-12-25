from tallkit import *
S = Shorts(__file__, "de139_pla"); T = ("pla", "programmable logic array", "commodore 64",)
S.add("home", "One small chip, and the screen is black", "Processor fine, memory fine. What's dead?", "the PLA", "1.1", "One Small Chip Killed Millions of Home Computers #shorts", "It calculates nothing. It only says who may talk.",
 [pic("139", "hook", {}, dead="0.1", fix="1.2"), dict(k="txt", y=-1.6, h=0.7, v=[["one day: a black screen", "0.1", "red"], ["one chip: the PLA", "1.1", "dec"], ["pull it out, a new one: alive!", "1.2", "bin"], ["it calculates nothing …", "2.1", "soft"], ["… it says who may talk", "2.2", "oct"], ["16 inputs, 8 answers", "2.3", "dec"], ["all wrong: nobody hears", "3.1", "red"]])],
 "Nineteen eighty two. Millions of families buy this computer, and children learn to program on it. |And then, one day, the screen stays black.",
 "The processor is fine, the memory is fine. Repair shops knew the reason very often: |one single chip, the P L A. |They put in a new one, and the computer lived again!",
 "|This chip doesn't calculate anything. |But it decides who may talk: the memory, the picture, or the sound. |It looks at sixteen inputs, and gives eight answers, only with AND and OR.",
 "|If it answers wrong, all of them talk at the same time, or nobody does. Some small jobs are the most important ones.", tags=("c64", "retro computer", "repair", *T), acc="red", letterA="gate")
S.save()
