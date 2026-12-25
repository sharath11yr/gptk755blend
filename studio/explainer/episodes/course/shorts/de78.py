from tallkit import *
S = Shorts(__file__, "de78_multiplexer"); T = ("multiplexer", "mux",)
S.add("train", "Four trains, one track", "Levers: 1 0. Who may go?", "train 2", "1.1", "Four Trains and One Track: a Multiplexer #shorts", "Two bits choose one of four.",
 [pic("78", "hook", {}, st=[{"at": "1.1", "s": 2}, {"at": "1.2", "s": 1}]), dict(k="txt", y=-1.6, h=0.7, v=[["only one track out", "0.1", "soft"], ["1 0 = 2: train 2 may go", "1.1", "bin"], ["0 1 = 1: train 1", "1.2", "dec"], ["bits on the tracks", "2.1", "oct"], ["= a multiplexer, or MUX", "2.2", "bin"], ["4 inputs: 2 levers", "3.1", "dec"], ["8 inputs: 3,   16 inputs: 4", "3.2", "dec"]])],
 "Four trains want to leave the station. |But there's only one track out. Who may go?",
 "Two levers decide. |One zero: that's the number two, so train two may go. |Zero one: now it's train one. All the others wait.",
 "|Now put bits on the tracks, and not trains. |Then you've got a multiplexer. Many wires go in, one goes out, and a number chooses.",
 "How many levers do you need? |For four inputs, two bits. |For eight inputs three, and for sixteen, four. In your phone, millions of them decide which number goes to the processor.", tags=("train", "digital switch", *T), acc="dec")
S.save()
