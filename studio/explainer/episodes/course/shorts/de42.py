from tallkit import *
S = Shorts(__file__, "de42_nor_universal"); T = ("nor gate", "universal gate", "logic gates")
S.add("torch", "A computer inside of a game", "Which gate is a torch?", "a NOR gate", "2.1", "They Built a Real Computer Out of Torches #shorts", "In a game made of cubes, every torch is a NOR gate.",
 [pic("42", "hook", {}, steps=["0.1"], off="1.1"), pic("42", "torch", {}, at="1.1", st=[{"at": "1.2", "v": "10"}, {"at": "1.3", "v": "01"}, {"at": "1.4", "v": "00"}], steps=["2.1"], off="3.1"), pic("42", "big", {}, at="3.1", steps=["3.1", "3.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a computer, not a house!", "0.1", "dec"], ["two wires, one torch", "1.1", "soft"], ["A has power: it goes out", "1.2", "red"], ["B has power: it goes out", "1.3", "red"], ["none of them: it burns", "1.4", "bin"], ["none = NOR", "2.1", "bin"], ["NOR can build every gate", "2.2", "oct"], ["0.1 s for every switch: slow!", "3.1", "red"], ["but it calculates correctly", "3.2", "bin"]])],
 "In this game, everything is built out of cubes. Most players build a house. |Some of them built a computer!",
 "How? |There are two wires, and one torch. |If wire A has power, the torch goes out. |If B has power, it goes out, too. |Only if none of them has power, the torch burns.",
 "|None of them! That's a NOR gate. |And out of NOR gates, you can build every other gate.",
 "|One team used more than eight hundred thousand cubes. It's very slow, because every torch needs a tenth of a second. |But it calculates correctly!", tags=("game", "redstone", "computer", *T), acc="dec", letterA="gate")
S.add("mirror", "Learn one side, get the other free", "OR from NORs = ? gates", "2 (and the AND needs 3)", "1.2", "NAND and NOR Are a Mirror #shorts", "Only AND and OR change their places.",
 [pic("42", "mirror", {}, steps=["1.1", "2.1", "2.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["top: NAND,  bottom: NOR", "0.1", "soft"], ["NOT: 1 and 1", "0.2", "dec"], ["2 gates", "1.1", "soft"], ["NAND → AND,   NOR → OR", "1.2", "bin"], ["NAND → OR,   NOR → AND", "2.1", "oct"], ["NAND → NOR,   NOR → NAND", "2.2", "hex"], ["swap AND and OR: finished", "3.1", "bin"]])],
 "In exams, you need two lists: |what can you build from NANDs, and what from NORs? Don't learn both! |A NOT needs one gate, in both worlds.",
 "|Now two gates. |The NAND makes an AND, and the NOR makes an OR.",
 "|Three gates: the NAND makes an OR, and the NOR makes an AND. |Four gates: a NOR from NANDs, and a NAND from NORs.",
 "Can you see it? It's a mirror. |Everything stays the same, only AND and OR change their places. So learn only one side, and you get the other one for free.", tags=("exam", *T), acc="dec")
S.add("command", "How a chip understands a command", "10101001 = ?", "“load”: only one gate says 1", "1.3", "How a Processor Understands One Command #shorts", "130 gates look at it, and only one of them says yes.",
 [pic("42", "decode", {}, st=[{"at": "1.1", "v": "10101001"}, {"at": "2.1", "v": "01101001"}]), dict(k="txt", y=-1.6, h=0.7, v=[["8 bits come in", "0.1", "soft"], ["past all gates, at once", "1.1", "dec"], ["one bit is wrong? 0", "1.2", "red"], ["none is wrong? 1: load!", "1.3", "bin"], ["another command …", "2.1", "dec"], ["… another gate: add!", "2.2", "bin"], ["none wrong = a NOR gate", "3.1", "oct"], ["130 gates, one step", "3.2", "bin"]])],
 "This is from the chip of the famous Apple two computer. |Eight bits come in. How does the chip know what they mean?",
 "|The bits run past many gates, all at the same time. Every gate looks for wrong bits. |If only one bit is wrong, it says zero. |If none is wrong, it says one: this is, load!",
 "|With another command, |another gate says one: add!",
 "|None is wrong: these are the words of a NOR gate. |The real chip has one hundred thirty of them, and they find the command in one single step.", tags=("6502", "apple ii", "cpu", "decoder", *T), acc="dec")
S.save()
