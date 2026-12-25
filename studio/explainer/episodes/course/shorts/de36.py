from tallkit import *
S = Shorts(__file__, "de36_nand_gate"); T = ("nand gate", "logic gates")
S.add("flash", "Read it on your memory card", "NAND flash: what does it mean?", "all ones give a zero", "2.1", "Why Your Memory Card Is Called NAND #shorts", "The cells hang in a string, and the string is a NAND gate.",
 [pic("36", "flash", {}, st=[{"at": "1.2", "v": "111011"}, {"at": "2.1", "v": "111111"}]), dict(k="txt", y=-1.6, h=0.7, v=[["NAND = NOT AND", "0.1", "dec"], ["cells in a long string", "1.1", "soft"], ["one is open: the wire stays 1", "1.2", "red"], ["all closed: the wire falls to 0", "2.1", "bin"], ["all ones → zero: a NAND", "2.2", "dec"], ["less wire, more photos", "3.1", "oct"]])],
 "On a memory card, or in the data sheet of your phone, you find |two strange words: NAND flash. What do they mean?",
 "Inside, |the memory cells hang in a long string, one behind the other. Every cell is a special transistor. |If only one of them is open, the wire at the top stays at one.",
 "|Only if all of them are closed, the wire falls to zero. |All ones give a zero. That's exactly the table of a NAND gate!",
 "And why a string? |The cells don't need their own wire, so they take very little space. That's why thousands of photos fit on such a tiny card.", tags=("memory card", "ssd", "flash memory", *T), acc="dec")
S.add("thief", "The thief cuts the wire", "A cut wire = alarm, or silence?", "alarm: no 1 comes any more", "2.2", "Why Cutting the Alarm Wire Doesn't Help the Thief #shorts", "A closed door sends a one. A cut wire sends nothing.",
 [pic("36", "door", {}, st=[{"at": "1.2", "v": "101"}, {"at": "1.3", "v": "111"}, {"at": "2.1", "v": "011", "cut": 0}]), dict(k="txt", y=-1.6, h=0.7, v=[["a museum at night", "0.1", "soft"], ["closed door = 1", "1.1", "bin"], ["one door opens: alarm!", "1.2", "red"], ["closed again: quiet", "1.3", "bin"], ["he cuts the wire", "2.1", "red"], ["no 1 any more: alarm!", "2.2", "red"], ["1 = “everything is fine”", "3.1", "dec"], ["not all of them are 1: NAND", "3.2", "bin"]])],
 "|A museum at night. A thief knows about the alarm on the doors. So he wants to cut the wire. Good idea?",
 "|Every closed door sends a one. |One door opens, and the one is gone: alarm! |The door is closed again, and it's quiet.",
 "|Now the thief cuts the wire. |But a cut wire can't send a one any more. For the gate, it looks like an open door. Alarm!",
 "That's the trick: |the one means, everything is fine. And silence is always bad. |Are not all of them one? Then shout. That's a NAND gate.", tags=("burglar alarm", "security", "fail safe", *T), acc="red")
S.add("tetris", "One gate, and then a whole game", "From one NAND to a computer?", "yes, students do it", "1.4", "From One NAND Gate to a Whole Game #shorts", "Every other gate, an adder, a computer, a game.",
 [pic("36", "game", {}, steps=["1.1", "1.2", "1.3", "1.4"]), dict(k="txt", y=-1.6, h=0.7, v=[["you get only NAND gates", "0.1", "soft"], ["all other gates", "1.1", "dec"], ["then an adder", "1.2", "oct"], ["then a computer", "1.3", "hex"], ["then a game runs on it!", "1.4", "bin"], ["NOT = NAND with joined inputs", "2.1", "dec"], ["AND = NAND + NOT", "2.2", "dec"], ["“From Nand to Tetris”", "3.1", "oct"]])],
 "Imagine, somebody gives you |only one kind of part: a NAND gate. Could you build a computer?",
 "|First, you build all the other gates. |Then a circuit that adds numbers. |Then a complete computer. |And at the end, you play a game on it!",
 "It starts with one small step. |Connect both inputs of a NAND, and you've got a NOT. |Put this NOT behind another NAND, and it's an AND.",
 "This is a real course, |it's called From Nand to Tetris, and you can do it at home, in a simulator. Everything is made of one single gate.", tags=("nand to tetris", "computer science", *T), acc="hex")
S.save()
