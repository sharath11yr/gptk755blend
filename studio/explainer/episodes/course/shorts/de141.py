from tallkit import *
S = Shorts(__file__, "de141_fpga"); T = ("fpga", "mars", "programmable logic",)
S.add("mars", "A new machine, 200 million km away", "The chip is on Mars. How do you rebuild it?", "send a new file", "2.1", "They Rebuilt a Chip on Mars From Earth #shorts", "An FPGA is a chip that can become another one.",
 [pic("141", "hook", {}, steps=["0", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a signal needs 11 minutes", "0.1", "red"], ["it finds a safe place: landed!", "1.1", "bin"], ["now it has nothing to do …", "1.2", "soft"], ["a new file: a new machine", "2.1", "bin"], ["now it helps to drive", "2.2", "dec"], ["small truth tables in a memory", "3.1", "oct"], ["new bits = new gates", "3.2", "bin"]])],
 "February twenty twenty one. A rover falls towards Mars. |A signal from Earth needs eleven minutes, so nobody can help.",
 "Its camera takes pictures, and a chip compares them with a map. |It lands! |And now, this chip has nothing to do any more. Or has it?",
 "|The engineers send a new file from Earth, and the same chip becomes another machine. |Now it helps the rover to drive around the stones.",
 "How is that possible? In an F P G A, |every gate is a small truth table in a memory. |Write new bits into it, and you've got new gates. You can buy one for a few dollars, and rebuild it a hundred times a day.", tags=("perseverance", "nasa", "space", *T), acc="red", letterA="gate")
S.save()
