from tallkit import *
S = Shorts(__file__, "de83_decoder"); T = ("decoder", "digital electronics",)
S.add("nixie", "The glowing numbers from 1960", "4 wires in, 10 out. Who chooses?", "a decoder", "2.1", "How the Numbers Glow in a Nixie Tube Clock #shorts", "Four bits come in, and only one of ten wires gets power.",
 [pic("83", "hook", {}, box="2.1", st=[{"at": "0.1", "n": 5}], auto={"at": "2.2", "D": 11}), dict(k="txt", y=-1.6, h=0.7, v=[["10 numbers out of thin wire", "0.1", "dec"], ["the clock counts: 0101", "1.1", "oct"], ["4 in, 10 out", "1.2", "soft"], ["the decoder: only wire 5", "2.1", "bin"], ["0110: wire 6", "2.2", "bin"], ["wire 5 = A̅₃ · A₂ · A̅₁ · A₀", "3.1", "oct"], ["n bits in, 2ⁿ wires out", "3.2", "dec"]])],
 "In this tube from the nineteen sixties, |ten numbers out of thin wire stand one behind the other. How does the right one glow?",
 "|The clock counts with four bits. |So four wires come in, but ten must go out.",
 "|Between them is a decoder. It reads the number, and only one wire gets power. |The next number comes, and the next wire glows.",
 "Inside, it's simple. |Every wire has one AND gate, that waits for its own pattern. |With n bits, you can choose one of two to the power n wires. No memory in the world works without it.", tags=("nixie tube", "clock", "retro", *T), acc="dec")
S.save()
