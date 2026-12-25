from tallkit import *
S = Shorts(__file__, "de114_piso_shift_register"); T = ("shift register", "piso",)
S.add("pad", "Eight buttons, one wire", "Right and A at once. One wire. How?", "a photo, then bit by bit", "2.1", "How Eight Buttons Talk Over One Wire #shorts", "The controller of a famous console from the eighties.",
 [pic("114", "hook", {}, st=[{"at": "+0.0", "op": "press", "keys": "A,RIGHT"}, {"at": "1.1", "op": "load"}, {"at": "2.1", "op": "run"}]), dict(k="txt", y=-1.6, h=0.7, v=[["run and jump: two buttons", "0.1", "dec"], ["one photo of all 8", "1.1", "dec"], ["then they walk out, one by one", "2.1", "bin"], ["1 0 0 0 0 0 0 1", "2.2", "bin"], ["A first, right at the end", "2.3", "oct"], ["60 times in a second", "3.1", "dec"], ["parallel in, serial out", "3.2", "oct"]])],
 "This is the controller of a famous game console. It has eight buttons, and you can press |two together: run, and jump. But in the cable, there's only one wire for the answer!",
 "|First, all eight buttons are photographed at the same moment.",
 "|And then the bits walk out, one after the other. |A one, six zeros, and a one. |So the game knows: A is pressed, and right is pressed.",
 "|This happens sixty times in a second, and you never notice it. |Parallel in, serial out: one chip in the controller, and a cable that costs almost nothing.", tags=("nes", "game controller", "gaming", *T), acc="red")
S.save()
