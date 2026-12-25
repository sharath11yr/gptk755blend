from tallkit import *
S = Shorts(__file__, "de58_canonical_and_standard_forms"); T = ("canonical form", "minterms", "exam",)
S.add("option", "Your answer isn't in the list", "A + A̅·B: is it wrong?", "no: A + B is the same", "2.1", "Your Answer Isn't in the List? Do This #shorts", "Take the fingerprint of both formulas.",
 [pic("58", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["your answer: A + A̅ · B", "0.1", "dec"], ["it isn't in the list!", "0.2", "red"], ["which lines give a 1?", "1.1", "soft"], ["A: lines 2, 3    A̅ · B: line 1", "1.2", "dec"], ["fingerprint: 1, 2, 3", "1.3", "bin"], ["A + B: 1, 2, 3", "2.1", "bin"], ["the same = correct!", "2.2", "bin"], ["it takes 20 seconds", "3.1", "oct"]])],
 "You sit in an exam. |Your answer is A, plus not A and B. |But it isn't in the list! Is everything wrong?",
 "Don't panic. Take its fingerprint. |In which lines of the truth table is it a one? |A gives you lines two and three. Not A and B gives you line one. |So the fingerprint is one, two, three.",
 "|Now take option c, A or B. One, two, three. |It's the same! Your answer was right, it only wore other clothes.",
 "|It takes twenty seconds, and it can save your marks. Two formulas with the same fingerprint are always the same circuit.", tags=("exam tips", "gate exam", *T), acc="bin", letterA="gate")
S.save()
