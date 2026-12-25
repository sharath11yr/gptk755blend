from tallkit import *
S = Shorts(__file__, "de66_quine_mccluskey"); T = ("quine mccluskey", "digital logic",)
S.add("quine", "A typewriter without a question mark", "Who needs no question mark?", "someone who never guesses", "1.2", "He Removed the Question Mark From His Typewriter #shorts", "And he gave us a method without any guessing.",
 [pic("66", "hook", {}, typ="0.1", steps=["0.2", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["Willard Quine", "0.1", "dec"], ["he took out the “?”", "0.2", "red"], ["a sign of logic instead", "1.1", "oct"], ["“I deal in certainties”", "1.2", "bin"], ["0100 and 0110 → 01−0", "2.1", "dec"], ["one bit differs: put a dash", "2.2", "bin"], ["even a computer can do it", "3.1", "oct"]])],
 "This was the typewriter of |the famous thinker Willard Quine. |He had the key with the question mark taken out!",
 "|He put a sign of logic in its place. People asked him, how he could live without a question mark. |His answer was, that he deals in certainties.",
 "And he gave us a method where you never have to guess. |Take two numbers. Is only one bit different? |Then put a dash there, and write them as one. Do it again and again, until nothing fits any more.",
 "With a Karnaugh map, you need good eyes. |This way needs only patience. So even a computer can do it, with many more letters.", tags=("philosophy", "history", "exam", *T), acc="red")
S.save()
