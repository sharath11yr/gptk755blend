from tallkit import *
S = Shorts(__file__, "de81_mux_universal_gate"); T = ("multiplexer", "logic gates", "programming",)
S.add("umbrella", "Every gate is only an if", "if rain: umbrella, else: … ?", "sunglasses. That's a MUX", "1.1", "You Use a Multiplexer Every Morning #shorts", "If, and else. Every logic gate is only this sentence.",
 [pic("81", "hook", {}, steps=["0.1", "0.2", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["if it rains: umbrella", "0.1", "oct"], ["else: sunglasses", "0.2", "dec"], ["rain = the select line", "1.1", "bin"], ["AND: if A then B, else 0", "2.1", "dec"], ["OR: if A then 1, else B", "2.2", "dec"], ["NOT: if A then 0, else 1", "2.3", "dec"], ["one part builds all gates", "3.1", "bin"]])],
 "You leave the house, and look at the sky. |If it rains, you take the umbrella. |Else, you take the sunglasses.",
 "|That's a multiplexer! The rain is the select line, and it chooses one of two things.",
 "And now the surprise. Every gate is such a sentence. |AND: if A, then B, else zero. |OR: if A, then one, else B. |NOT: if A, then zero, else one.",
 "|So with only one kind of part, you can build every gate, and every computer. And when you write if and else in your program, exactly this comes out in a chip.", tags=("if else", "weather", *T), acc="oct", letterA="gate")
S.save()
