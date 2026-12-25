from tallkit import *
S = Shorts(__file__, "de142_types_of_ics"); T = ("integrated circuit", "history of technology",)
S.add("holiday", "He was alone in the lab, and won the Nobel Prize", "Everybody on holiday. What did he do?", "the first chip", "2.1", "He Had No Holidays, So He Invented the Chip #shorts", "Why solder thousands of parts together?",
 [pic("142", "hook", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["July 1958: he's alone", "0.1", "soft"], ["all parts out of one piece!", "1.1", "bin"], ["gold wires, by hand", "1.2", "dec"], ["a wave! It works", "2.1", "bin"], ["42 years later: Nobel Prize", "2.2", "dec"], ["then: some parts", "3.1", "soft"], ["your phone: billions", "3.2", "bin"]])],
 "July nineteen fifty eight. The whole company is on holiday, only one new engineer isn't. He has no holidays yet, |so he sits alone in the lab.",
 "And he thinks: why do we solder thousands of parts together? Why not |make all of them out of one piece? |In September, he takes a small bar of germanium, and connects it with gold wires, by hand.",
 "|He switches it on, and a wave runs over the screen! |Forty two years later, Jack Kilby got the Nobel Prize for it.",
 "|His first chip had only a handful of parts. |The one in your phone has billions. All that, because somebody had no holidays.", tags=("jack kilby", "nobel prize", "texas instruments", *T), acc="dec")
S.save()
