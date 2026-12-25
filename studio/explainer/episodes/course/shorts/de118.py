from tallkit import *
S = Shorts(__file__, "de118_uses_of_shift_registers"); T = ("shift register", "lfsr", "xor gate",)
S.add("boom", "How a Game Boy makes an explosion", "A computer without chance: how?", "15 flip-flops and one XOR", "1.2", "How a Game Boy Made Its Explosions #shorts", "It sounds like chance, but it's a shift register.",
 [pic("118", "hook", {}), dict(k="txt", y=-1.6, h=0.7, v=[["noise has no order", "0.1", "red"], ["15 flip-flops in a row", "1.1", "dec"], ["one XOR makes the new bit", "1.2", "bin"], ["0 or 1 → the loudspeaker", "2.1", "oct"], ["the same start: the same noise", "3.1", "red"], ["again after 32,767 steps", "3.2", "dec"]])],
 "An explosion is noise. |It has no order at all. But a computer can only do things in order! So how did the little Game Boy do it, in nineteen eighty nine?",
 "|With fifteen flip-flops in a row, where the bits walk. |And one single XOR gate looks at two of them, and makes the new bit for the front.",
 "|Every bit that falls out goes to the loudspeaker. It jumps in and out, without any order that you could hear. Boom!",
 "But it isn't chance. |With the same start, you get exactly the same noise again. |And after thirty two thousand, seven hundred sixty seven steps, it starts from the beginning. You've never noticed it, have you?", tags=("game boy", "nintendo", "sound chip", *T), acc="red")
S.save()
