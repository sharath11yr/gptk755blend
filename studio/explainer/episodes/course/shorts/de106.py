from tallkit import *
S = Shorts(__file__, "de106_t_flip_flop"); T = ("t flip flop", "flip flop",)
S.add("cd", "How a laser writes a CD", "A pit = 1? Wrong! What's the 1?", "the edge", "1.3", "How a Laser Writes Bits on a CD #shorts", "Hold with a zero, flip with a one: a T flip-flop.",
 [pic("106", "hook", {}, go="1.1", run=190), dict(k="txt", y=-1.6, h=0.7, v=[["a long track with small pits", "0.1", "soft"], ["0: it simply goes on", "1.1", "dec"], ["1: it flips the laser", "1.2", "bin"], ["the 1s are the edges!", "1.3", "bin"], ["T = 0: hold", "2.1", "dec"], ["T = 1: flip", "2.2", "bin"], ["always T = 1: half the speed", "3.1", "oct"]])],
 "Under a microscope, a C D has |a long track with small pits. Everybody thinks: a pit is a one, and no pit is a zero. That's wrong!",
 "Watch the laser that writes it. |A zero comes, and it simply goes on. |A one comes, and it flips: on, or off. |So the ones are the edges!",
 "And this is the smallest flip-flop of the family, T. |T is zero: hold. |T is one: flip.",
 "Now try this: |keep T at one, all the time. Then it flips at every beat of the clock, and out comes a clock with half the speed. Every watch does it, fifteen times in a row.", tags=("cd", "laser", *T), acc="dec")
S.save()
