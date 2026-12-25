from tallkit import *
S = Shorts(__file__, "de40_nand_universal"); T = ("nand gate", "universal gate", "logic gates")
S.add("list", "The list for your exam", "NOT, AND, OR, NOR from NANDs = ?", "1, 2, 3, 4 gates", "1.4", "NAND Is Universal: Remember 1, 2, 3, 4 #shorts", "NOT one, AND two, OR three, NOR four.",
 [pic("40", "count", {}, steps=["1.1", "1.2", "1.3", "1.4"], off="2.1"), pic("40", "not", {}, at="2.1", off="2.3", st=[{"at": "2.1", "v": "0"}, {"at": "2.2", "v": "1"}]), pic("40", "and", {}, at="2.3", st=[{"at": "2.3", "v": "11"}]), dict(k="txt", y=-1.75, h=0.7, v=[["build everything from NANDs", "0.1", "soft"], ["NOT: 1", "1.1", "bin"], ["AND: 2", "1.2", "bin"], ["OR: 3", "1.3", "bin"], ["NOR: 4", "1.4", "bin"], ["both inputs joined: 0 → 1", "2.1", "dec"], ["1 → 0: that's a NOT", "2.2", "dec"], ["NAND + NOT = AND", "2.3", "oct"], ["1, 2, 3, 4!", "3.1", "bin"]])],
 "You can build every gate |out of NAND gates. But how many do you need? Here's the easiest list in the world.",
 "|A NOT needs one. |An AND needs two. |An OR needs three. |And a NOR needs four. One, two, three, four!",
 "Why? |Join both inputs of a NAND: zero goes in, one comes out. |And one goes in, zero comes out. That's a NOT. |Put it behind a NAND, and the answer is turned around twice. So it's an AND.",
 "The OR turns both inputs around first, so it's three. |And with one more NOT behind it, you've got the NOR. Four!", tags=("exam", *T), acc="dec", letterA=False)
S.add("sunday", "Sunday, 10 pm: the shops are closed", "OR gate from a NAND chip?", "yes: with 3 of its 4 gates", "2.1", "No OR Gate at Home? Use This Chip #shorts", "A 7400 has four NAND gates. Three of them make an OR.",
 [pic("40", "hook", {}, steps=["0.1", "0.2"], off="1.1"), pic("40", "wire", {}, at="1.1", steps=["1.1", "1.2", "1.3", "2.1"], st=[{"at": "2.2", "v": "10"}, {"at": "2.3", "v": "00"}]), dict(k="txt", y=-1.75, h=0.7, v=[["you need an OR gate", "0.1", "soft"], ["only a 7400 at home", "0.2", "red"], ["A → legs 1 and 2", "1.1", "dec"], ["B → legs 4 and 5", "1.2", "dec"], ["3 → 10,   6 → 9", "1.3", "oct"], ["leg 8: your OR!", "2.1", "bin"], ["press A: on", "2.2", "bin"], ["release it: off", "2.3", "soft"], ["one gate is still free", "3.1", "oct"]])],
 "It's Sunday evening, and your project |needs an OR gate. But in your drawer, there's only |one chip: a seventy four hundred, with four NANDs.",
 "No problem! |Wire A goes to legs one and two. |Wire B goes to legs four and five. |Then connect leg three with ten, and leg six with nine.",
 "|And at leg eight, there's your OR gate. |Press the button, and the lamp is on. |Release it, and it's off.",
 "|You've used three NANDs, and the fourth one is still free. One kind of chip is enough for everything.", tags=("7400", "breadboard", "project", *T), acc="dec")
S.add("ruler", "How big is a chip?", "Not in mm. In what?", "in NAND gates", "1.1", "Engineers Measure Chips in NAND Gates #shorts", "The NAND is the ruler of the whole industry.",
 [pic("40", "size", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["mm² tells you only a little", "0.1", "soft"], ["one small NAND = 1", "1.1", "dec"], ["XOR ≈ 2", "1.2", "dec"], ["“one million gates”", "2.1", "bin"], ["= the size of 1,000,000 NANDs", "2.2", "bin"], ["ask: how many gates?", "3.1", "oct"]])],
 "How big is a chip? You could measure it in |square millimetres. But next year, the switches are smaller, and this number tells you nothing.",
 "So engineers have another ruler: the NAND gate! |One small NAND is one. |An XOR is about as big as two of them.",
 "Now you can read their language. |This chip has one million gates. |It means, it's as big as one million NANDs. It doesn't mean that only NANDs are inside.",
 "So in an interview for a chip job, |when they ask, how many gates does your design have? They mean your size, counted in NANDs.", tags=("vlsi", "chip design", "gate count", *T), acc="bin")
S.add("sofa", "The fastest computer had a sofa", "1976: 230,000 gates of … ?", "almost only NANDs", "2.1", "The Fastest Computer in the World Had a Sofa #shorts", "Cray one: one simple gate, used in a very clever way.",
 [pic("40", "cray", {}, steps=["1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["Cray-1, 1976", "0.1", "soft"], ["the power is under the seats", "1.1", "dec"], ["230,000 gates", "1.2", "oct"], ["almost all in one kind of chip", "2.1", "bin"], ["with NAND gates inside", "2.2", "bin"], ["simple parts, clever plan", "3.1", "dec"]])],
 "This was the fastest computer in the world, |in nineteen seventy six. And yes, it had a round sofa!",
 "It wasn't there for a coffee break. |The power supplies were hidden under the seats. |The processor had two hundred thirty thousand gates.",
 "And now the surprise. |Almost all of them were in one single kind of chip, |with NAND gates inside.",
 "|You don't need special parts to build something great. You need a simple part, and a very clever plan.", tags=("cray 1", "supercomputer", "computer history", *T), acc="dec")
S.save()
