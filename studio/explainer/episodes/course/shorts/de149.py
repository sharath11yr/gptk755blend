from tallkit import *
S = Shorts(__file__, "de149_line_coding"); T = ("line coding", "manchester code", "remote control",)
S.add("remote", "Your phone can see this secret light", "What flies from the remote to the TV?", "14 bits of light", "1.2", "Look at Your Remote With Your Phone Camera #shorts", "Why every bit is a jump: Manchester code.",
 [pic("149", "hook", {}, steps=["0.1", "1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["you see nothing …", "0.1", "soft"], ["… but your camera does!", "1.1", "hex"], ["3 start + 5 TV + 6 command", "1.2", "dec"], ["00000000: how many?", "2.1", "red"], ["every bit is a jump", "3.1", "bin"], ["up = 1,  down = 0", "3.2", "bin"], ["so both clocks stay together", "3.3", "oct"]])],
 "|You press a button, and the TV gets louder. What did fly through the room? You saw nothing!",
 "Take your phone, open the camera, and look at the front of the remote. |It's flashing, in violet! |These are fourteen bits: three for the start, five for the TV, and six for the command.",
 "Now think: if a one were simply light on, and a zero light off, |then many zeros would be one long darkness. How many were that? Seven, or eight? Nobody knows.",
 "So the engineers made |every bit a jump. |Up is a one, and down is a zero. |There's a jump in every bit, so the TV never loses the beat. It's called Manchester code.", tags=("tv remote", "infrared", "life hack", *T), acc="hex")
S.save()
