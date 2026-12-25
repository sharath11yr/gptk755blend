from tallkit import *
S = Shorts(__file__, "de74_adder_subtractor"); T = ("adder subtractor", "twos complement",)
S.add("curta", "Plus and minus with the same turn", "A machine that can only add: 6 − 3?", "it adds another number", "1.2", "This Little Machine Can Only Add, and Still Subtracts #shorts", "The Curta did it in 1948. Your phone does it now.",
 [pic("74", "hook", {}, steps=["0.2", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["no battery, only a crank", "0.1", "soft"], ["one turn: 6 + 3 = 9", "0.2", "bin"], ["pull it up, turn: 6 − 3 = 3", "1.1", "red"], ["it adds the partner of 3", "1.2", "dec"], ["6 + 7 = 13 → 3", "1.3", "bin"], ["binary: flip all bits, add 1", "2.1", "oct"], ["one XOR for every bit", "3.1", "oct"], ["M = 0: plus,   M = 1: minus", "3.2", "bin"]])],
 "This is the Curta, |a calculator for one hand. |Turn the crank once: six plus three is nine.",
 "|Now pull the crank up a little, and turn again. Six minus three is three! But inside, this machine can only add. |For minus three, it adds the partner, seven. |Thirteen, and without the one in front, it's three!",
 "Your phone does the same. |For minus, it turns all bits around, and adds one.",
 "|So there's one XOR for every bit, in front of the adder. |One wire decides: zero is plus, one is minus. One machine for both.", tags=("curta", "calculator", "history", *T), acc="red")
S.save()
