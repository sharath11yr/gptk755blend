from tallkit import *
S = Shorts(__file__, "de107_flip_flop_conversion"); T = ("flip flop conversion", "flip flop",)
S.add("adapter", "Your charger doesn't fit!", "You have a D, you need a T. Now?", "build an adapter", "1.2", "Turn One Flip-Flop Into Another #shorts", "Like a travel adapter, but made of gates.",
 [pic("107", "hook", {}, steps=["0.1", "1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["the wall is different!", "0.1", "red"], ["a small adapter", "1.1", "dec"], ["wall and charger stay the same", "1.2", "bin"], ["when must Q change?", "2.1", "soft"], ["only if T = 1", "2.2", "dec"], ["D = T ⊕ Q", "2.3", "bin"], ["one XOR gate. Finished!", "3.1", "bin"]])],
 "You land in another country, your phone has one percent, and |your charger doesn't fit! Do you buy a new phone? Of course not.",
 "|You take a small adapter, and put it between the two. |The wall is the same, the charger is the same, and it works.",
 "You can do exactly this with flip-flops. You have a D, but you need a T. |Ask: when must the bit change? |Only if T is one. |So D is T, XOR the old bit.",
 "|One XOR gate in front of it, and your D is a T! In an exam, that's a question for ten marks, and you've done it in thirty seconds.", tags=("travel adapter", "exam", *T), acc="dec")
S.save()
