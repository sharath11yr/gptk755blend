from tallkit import *
S = Shorts(__file__, "de52_boolean_functions"); T = ("boolean functions", "truth table",)
S.add("shell", "One small table makes this", "8 lines of 0 and 1. What comes out?", "the pattern of a sea shell", "1.1", "This Pattern Grows on Real Sea Shells #shorts", "It's only a truth table with three inputs.",
 [pic("52", "hook", {}, steps=["+0.0", "1.1", "3.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["it never seems to repeat", "0.1", "soft"], ["on a shell from the ocean", "1.1", "dec"], ["left, me, right: 3 bits", "2.1", "oct"], ["= 8 cases, 8 answers", "2.2", "oct"], ["then the next line", "2.3", "bin"], ["on a station in Cambridge", "3.1", "dec"], ["“Rule 30”", "3.2", "bin"]])],
 "This pattern grows, line by line, |and it never seems to repeat. Who has painted it?",
 "Nobody! |You can find almost the same pattern on a real sea shell from the Indian Ocean.",
 "And all of it comes out of one small table. |Every cell looks at three bits: the left one, itself, and the right one. |So there are eight cases, and the table has eight answers. |Then comes the next line, with the same table.",
 "|You can even see it on the walls of a railway station in Cambridge. |Its name is Rule thirty. Eight small answers, and a world that nobody can predict.", tags=("rule 30", "cellular automaton", "nature", *T), acc="dec")
S.save()
