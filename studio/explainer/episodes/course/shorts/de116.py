from tallkit import *
S = Shorts(__file__, "de116_bidirectional_shift_register"); T = ("shift register", "lfsr", "bidirectional shift register",)
S.add("jungle", "255 rooms in one byte", "The game stores no rooms. How?", "it calculates them", "2.1", "How a Game Fit 255 Rooms Into One Byte #shorts", "Go right: shift. Go left: shift back.",
 [pic("116", "hook", {}, st=[{"at": "0.1", "op": "r"}, {"at": "1.1", "op": "r"}, {"at": "1.2", "op": "r"}, {"at": "2.2", "op": "l"}, {"at": "2.3", "op": "l"}]), dict(k="txt", y=-1.6, h=0.7, v=[["go right: a new room", "0.1", "dec"], ["another one", "1.1", "dec"], ["with crocodiles!", "1.2", "red"], ["1 byte decides the room", "2.1", "bin"], ["turn around …", "2.2", "soft"], ["… the same room as before!", "2.3", "bin"], ["right: shift, XOR for the new bit", "3.1", "oct"], ["left: shift back", "3.2", "oct"]])],
 "In the eighties, there was a jungle game with two hundred fifty five rooms. But there was no place to store them! |You go to the right, and there's a new room.",
 "|And another one. |And another one, with crocodiles.",
 "The trick: |only one byte is stored, and its bits tell what's in the room. |Now turn around, and go back. |The same room as before!",
 "The byte sits in a shift register that can walk in both directions. |To the right: one shift, and some XOR gates make the new bit. |To the left: exactly the same way back. So the whole jungle fits into eight bits.", tags=("pitfall", "atari 2600", "retro gaming", *T), acc="dec")
S.save()
