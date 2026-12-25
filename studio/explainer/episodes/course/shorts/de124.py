from tallkit import *
S = Shorts(__file__, "de124_johnson_counter"); T = ("johnson counter", "counter", "shift register",)
S.add("beetle", "Outside, and suddenly inside", "4 flip-flops, one twist: how many steps?", "8 instead of 4", "2.2", "Half a Turn Makes the Way Twice as Long #shorts", "A Möbius strip and a Johnson counter are the same trick.",
 [pic("124", "hook", {}, go="0", fast="1.1"), dict(k="txt", y=-1.6, h=0.7, v=[["it stays outside, for ever", "0.1", "soft"], ["cut, half a turn, glue", "1.1", "dec"], ["round 1: the other side!", "1.2", "red"], ["round 2: home again", "1.3", "bin"], ["give back the opposite bit", "2.1", "oct"], ["0000 1000 1100 1110 1111 …", "2.2", "bin"], ["from step to step: only 1 bit", "3.1", "dec"]])],
 "A beetle walks on a paper ring. |It walks outside, and it stays outside, for ever.",
 "|Now cut the ring, turn one end around, and glue it again. |After one round, the beetle is on the other side of the paper! |After the second round, it's home. So the way is twice as long.",
 "We do the same with a ring of flip-flops. |The last one gives back not its bit, but the opposite. |And four flip-flops now make eight steps, not four!",
 "It's called a Johnson counter. |And from step to step, only one bit changes. So you can never read a wrong number in between. All that, with one twist.", tags=("mobius strip", "math", "twisted ring counter", *T), acc="dec")
S.save()
