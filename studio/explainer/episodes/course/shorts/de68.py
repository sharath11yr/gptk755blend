from tallkit import *
S = Shorts(__file__, "de68_combinational_circuit"); T = ("combinational circuit", "sequential circuit",)
S.add("lock", "Your phone remembers, this doesn't", "7251, typed in another order?", "bike lock: open. Phone: wrong!", "2.1", "The Big Difference Between a Bike Lock and Your Phone #shorts", "One of them has a memory. That's the whole secret.",
 [pic("68", "hook", {}, steps=["0.1", "0.2", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["third wheel, first, last …", "0.1", "dec"], ["it opens!", "0.2", "bin"], ["the phone: 7 2 5 1, open", "1.1", "bin"], ["another order: wrong!", "2.1", "red"], ["the lock remembers nothing", "3.1", "oct"], ["combinational", "3.2", "oct"], ["sequential = with memory", "3.3", "dec"]])],
 "This lock opens with seven, two, five, one. Look how I turn the wheels. |First the third one, then the first, then the last, then the second. |And it opens! The order doesn't matter.",
 "Now your phone. |The same number, and it opens.",
 "|But the same four digits in another order? Wrong! Why?",
 "The phone remembers what you typed before. |The lock remembers nothing, it only looks at the wheels now. |That's a combinational circuit. |And a circuit with a memory is called sequential. That's the biggest difference in digital electronics.", tags=("password", "exam", *T), acc="oct")
S.save()
