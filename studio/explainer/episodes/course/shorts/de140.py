from tallkit import *
S = Shorts(__file__, "de140_pal"); T = ("pal", "programmable array logic", "macintosh",)
S.add("mac", "Six empty chips in the first Macintosh", "Too many chips! What did they do?", "six programmable ones", "1.1", "How Six Empty Chips Saved the First Macintosh #shorts", "They're called PALs, and they were programmed once.",
 [pic("140", "hook", {}, steps=["1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["small, quiet and cheap!", "0.1", "dec"], ["throw them out!", "1.1", "red"], ["6 PALs do the job", "1.2", "bin"], ["one makes the timing", "2.1", "oct"], ["two say who may talk", "2.2", "dec"], ["one counts through the picture", "2.3", "bin"], ["AND: you choose. OR: fixed", "3.1", "oct"], ["simpler, faster, cheaper", "3.2", "bin"]])],
 "Nineteen eighty four, the first Macintosh. The boss wants a computer that's |small, quiet and cheap. But there are too many chips! They don't fit on the board.",
 "|So a young engineer throws them out, |and takes six programmable chips instead.",
 "|One makes the timing. |Two decide who may talk. |And one counts through the picture on the screen.",
 "They're called P A L. |You choose the connections of the AND gates, and the OR gates are fixed. |That's not as free as a P L A, but it's simpler, faster and cheaper. And it was enough for a computer that changed the world.", tags=("apple", "steve jobs", "history", *T), acc="dec", letterA="gate")
S.save()
