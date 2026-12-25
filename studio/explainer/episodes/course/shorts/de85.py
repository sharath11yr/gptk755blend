from tallkit import *
S = Shorts(__file__, "de85_encoder"); T = ("encoder", "digital electronics",)
S.add("gear", "How the display knows the gear", "Fourth gear: which bits?", "1 0 0", "2.1", "How Your Motorbike Knows Its Gear #shorts", "One of seven wires comes in, and a number comes out.",
 [pic("85", "hook", {}, box="1.2", st=[{"at": "+0.0", "g": 1}, {"at": "0.1", "g": 3}, {"at": "2.1", "g": 4}, {"at": "2.2", "g": 5}]), dict(k="txt", y=-1.6, h=0.7, v=[["an arm turns with the gears", "0.1", "soft"], ["7 points, 7 wires", "1.1", "dec"], ["encoder: wire → number", "1.2", "oct"], ["fourth gear: 100", "2.1", "bin"], ["fifth gear: 101", "2.2", "bin"], ["Y₂ = 4 + 5 + 6", "3.1", "dec"], ["8 wires in: 3 bits out", "3.2", "bin"]])],
 "You ride a motorbike, and a small display shows the gear. How does it know? Deep in the engine, |a metal arm turns with the gears.",
 "|It touches one of seven points, and every point has its own wire. |But the display needs a number in binary. So in between, there's an encoder.",
 "|Fourth gear: one zero zero. |Fifth gear: one zero one. One wire comes in, and its number comes out.",
 "How do you build it? Ask, which wires need the first bit? |Four, five and six. So put these three into one OR gate. |Three OR gates, and the encoder is finished.", tags=("motorbike", "bike", "exam", *T), acc="dec")
S.save()
