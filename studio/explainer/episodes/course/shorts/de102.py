from tallkit import *
S = Shorts(__file__, "de102_d_flip_flop"); T = ("d flip flop", "flip flop", "clock",)
S.add("jump", "You press, and nothing happens. Yet!", "When does the hero jump?", "with the next picture", "1.2", "Why Your Game Misses a Very Short Tap #shorts", "Look, copy, hold: a D flip-flop.",
 [pic("102", "hook", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["60 pictures in a second", "0.1", "soft"], ["you press between two", "1.1", "dec"], ["the next picture: jump!", "1.2", "bin"], ["a tap between two looks: lost", "2.1", "red"], ["look, copy, hold", "3.1", "dec"], ["Q takes D, once per clock", "3.2", "bin"]])],
 "Many games draw |sixty pictures in a second. And they look at your button only once for every picture.",
 "|You press jump between two pictures. Nothing happens, not yet! |Only with the next picture, the game looks at your thumb, and the hero jumps.",
 "|And a very, very short tap between two looks? Nobody sees it. You press, and it's lost.",
 "Look, copy, and hold it until the next look. |That's a D flip-flop. |At every beat of the clock, it takes the bit from its input, and keeps it. There are millions of them in your phone.", tags=("gaming", "input lag", *T), acc="red")
S.save()
