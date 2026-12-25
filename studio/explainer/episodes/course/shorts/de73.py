from tallkit import *
S = Shorts(__file__, "de73_parallel_adder"); T = ("ripple carry adder", "binary addition",)
S.add("pascal", "A calculator from 1642", "999999 + 1: why is it slow?", "the last wheel waits for all", "2.1", "A Teenager Built This Calculator in 1642 #shorts", "And computer chips can still have the same problem.",
 [pic("73", "hook", {}, inn="1.1", go="1.2"), dict(k="txt", y=-1.6, h=0.7, v=[["Blaise Pascal, a teenager", "0.1", "dec"], ["9 → 0: a weight falls", "1.1", "soft"], ["add 1: wheel after wheel!", "1.2", "red"], ["the last one waits for all", "2.1", "red"], ["1111 + 1: the same thing", "3.1", "dec"], ["32 bits: 32 × waiting", "3.2", "red"], ["it's called ripple carry", "3.3", "bin"]])],
 "This calculator works without any electricity. |A teenager built it in sixteen forty two, to help his father with the taxes. His name was Blaise Pascal.",
 "In every wheel, he hid a small weight. |When a wheel goes from nine to zero, the weight falls, and pushes the next wheel. |Now add one to this number. Wheel after wheel after wheel!",
 "|The last wheel must wait for all the others.",
 "And a computer chip can have exactly the same problem. |One one one one, plus one: the carry runs through every place. |With thirty two bits, the last one waits for thirty one others. |That's a ripple carry adder: simple, but slow.", tags=("pascaline", "history", "mechanical calculator", *T), acc="dec")
S.save()
