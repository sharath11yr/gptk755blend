from tallkit import *
S = Shorts(__file__, "de131_sequential_multiplier"); T = ("binary multiplication", "multiplier", "cpu",)
S.add("mul", "133 ticks for one multiplication", "16 × 16 bits: how many ticks?", "133 in 1978, 1 today", "1.2", "From 133 Ticks to Only One #shorts", "How processors multiply, slowly or fast.",
 [pic("131", "hook", {}, its=[{"at": "0.1", "nm": "8086, chip of 1978", "n": 133, "c": "red"}, {"at": "1.2", "nm": "chip of today", "n": 1, "c": "bin"}]), dict(k="txt", y=-1.6, h=0.7, v=[["step by step, like on paper", "1.1", "red"], ["one tick. Done!", "1.2", "bin"], ["is the bit 1? add", "2.1", "dec"], ["then shift by one place", "2.2", "dec"], ["only one adder: very cheap", "3.1", "oct"], ["fast: hundreds of adders", "3.2", "bin"]])],
 "Two numbers with sixteen bits, and one multiplication. |The famous Intel chip from nineteen seventy eight starts.",
 "|It needs up to one hundred thirty three ticks of its clock! |A chip of today? One tick. Done.",
 "What did the old one do for so long? It worked like you on paper. |It looks at one bit. Is it a one? Then add the number. |Shift by one place, and look at the next bit.",
 "And here's the surprise: you can still buy chips that work like that today. |They need only one single adder, so they're tiny and cheap. |The fast way needs hundreds of adders. Speed costs space!", tags=("8086", "intel", "processor", *T), acc="dec")
S.save()
