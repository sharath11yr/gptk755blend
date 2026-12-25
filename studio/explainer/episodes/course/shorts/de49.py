from tallkit import *
S = Shorts(__file__, "de49_laws_of_boolean_algebra"); T = ("boolean algebra", "absorption law",)
S.add("balloon", "What's wrong with this sign?", "Children + children with a balloon = ?", "just: children", "2.1", "What's Wrong With This Museum Sign? #shorts", "A + A·B = A. You can throw away the second line.",
 [pic("49", "hook", {}, steps=["0.1", "0.2", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["free: children", "0.1", "bin"], ["free: children with a balloon", "0.2", "dec"], ["it's a child already!", "1.1", "red"], ["the second line is useless", "1.2", "red"], ["A + A · B = A", "2.1", "bin"], ["one gate less, or two", "2.2", "oct"], ["if (rain || rain && wind)", "3.1", "soft"], ["= if (rain)", "3.2", "bin"]])],
 "Look at the sign of this museum. Free entry for |children, |and for children with a red balloon. What's wrong here?",
 "|A child with a red balloon is a child! |So you can throw away the whole second line, and nothing changes.",
 "And you've just used a law of Boolean algebra. |A, or A and B, is only A. |In a circuit, you save two gates, and nobody notices.",
 "Programmers write lines like that every day. |If it rains, or if it rains and there's wind. |You don't need the wind. Look at your own code tonight: maybe there's a red balloon in it, too.", tags=("museum", "programming", "simplify", *T), acc="red", letterA="gate")
S.save()
