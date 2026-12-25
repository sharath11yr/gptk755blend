from tallkit import *
S = Shorts(__file__, "de71_half_subtractor"); T = ("half subtractor", "binary subtraction",)
S.add("coin", "0 − 1, explained with a coin", "0 − 1 = ?", "1, and a debt of 2", "2.1", "Zero Minus One Is One? Yes! #shorts", "A friend, a coin of two, and a small note.",
 [pic("71", "hook", {}, steps=["1.1", "1.2", "1.3", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["empty purse, tea costs 1", "0.1", "red"], ["borrow a coin of 2", "1.1", "dec"], ["change it: 1 + 1", "1.2", "dec"], ["pay 1, and 1 is left", "1.3", "bin"], ["0 − 1 = 1, borrow 1", "2.1", "bin"], ["difference: XOR", "3.1", "oct"], ["borrow: A̅ · B", "3.2", "oct"]])],
 "Zero minus one. |Your purse is empty, but the tea costs one rupee. What now?",
 "|A friend gives you a coin of two. |You change it into two single coins. |You pay one, and one is left for you!",
 "But there's a small note: |you owe your friend two. So zero minus one is one, and a borrow.",
 "And that's already the whole machine. |The difference is one, if A and B are different: an XOR. |And you borrow only in one case: A is zero, and B is one. Finished, that's a half subtractor!", tags=("money", "exam", *T), acc="dec", letterA="gate")
S.save()
