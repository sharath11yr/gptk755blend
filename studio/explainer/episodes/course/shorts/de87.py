from tallkit import *
S = Shorts(__file__, "de87_keyboard_encoder"); T = ("keyboard", "encoder", "digital electronics",)
S.add("keys", "100 keys, and no 100 wires", "100 keys: how many wires?", "only 20", "2.1", "Your Keyboard Doesn't Have 100 Wires #shorts", "10 lines this way, 10 lines that way.",
 [pic("87", "hook", {}, st=[{"at": "0.1", "k": [2, 4]}], wires="0.2", grid="1.1"), dict(k="txt", y=-1.6, h=0.7, v=[["one key, one letter", "0.1", "soft"], ["100 wires inside?", "0.2", "red"], ["lines across, lines down", "1.1", "dec"], ["a key joins two of them", "1.2", "dec"], ["10 + 10 = 20 wires", "2.1", "bin"], ["10 × 10 = 100 keys", "2.2", "bin"], ["one row at a time …", "3.1", "oct"], ["… very, very fast", "3.2", "oct"]])],
 "|You press one key, and the letter is there. A keyboard has about one hundred keys. |So are there one hundred wires inside?",
 "No! |Take the caps off, and you see only a few lines: from left to right, and from top to bottom. |Every key joins one of these with one of those.",
 "|Ten lines and ten lines are only twenty wires. |But they cross each other at one hundred places!",
 "And how does it find your key? |It puts power on one row, and looks at the columns. Then the next row. |It goes through all of them many times in a second, and it's always faster than your fingers.", tags=("keyboard matrix", "how it works", *T), acc="dec")
S.save()
