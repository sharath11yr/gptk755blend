from tallkit import *
S = Shorts(__file__, "de32_logic_gates"); T = ("logic gates",)
S.add("words", "Never learn seven tables", "7 gates = ?", "7 words", "1.7", "Seven Logic Gates in Seven Words #shorts", "All, at least one, the opposite, not all, none, different, the same.",
 [pic("32", "words", {f"0.{i}": f"1.{i}" for i in range(1, 8)}, off="2.1"), pic("32", "play", {}, at="2.1", st=[{"at": "2.1", "v": "10"}, {"at": "3.1", "v": "11"}]), dict(k="txt", y=-1.75, h=0.75, v=[["7 gates, 7 tables?", "0.1", "red"], ["AND: all", "1.1", "bin"], ["OR: at least one", "1.2", "bin"], ["NOT: the opposite", "1.3", "bin"], ["NAND: not all", "1.4", "dec"], ["NOR: none", "1.5", "dec"], ["XOR: different", "1.6", "oct"], ["XNOR: the same", "1.7", "oct"], ["A = 1, B = 0", "2.1", "soft"], ["OR, NAND, XOR are on", "2.2", "bin"], ["1 and 1: which ones?", "3.1", "dec"], ["AND, OR, XNOR", "3.2", "bin"]])],
 "Most students learn seven tables by heart. |You need only seven words!",
 "|AND: all. |OR: at least one. |NOT: the opposite. |NAND: not all. |NOR: none. |XOR: different. |And XNOR: the same.",
 "Now let's test it. |One and zero. |At least one, not all, and different. So three lamps are on.",
 "And you: |one and one. Which lamps are on? |All, at least one, and the same. You didn't learn any table. You only read the words.", tags=("and or not", "nand nor", "truth table", *T), acc="dec")
S.add("beep", "The car beeps at a bag", "Seat full, belt open = ?", "beep!", "1.3", "Why Your Car Beeps at a Shopping Bag #shorts", "The car knows only two bits and one rule.",
 [pic("32", "hook", {"0.1": "0", "0.2": "2.1", "1.1": "1.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["only a bag!", "0.1", "red"], ["bit 1: something heavy", "1.1", "dec"], ["bit 2: the belt is open", "1.2", "dec"], ["both: beep!", "1.3", "red"], ["belt closed: quiet", "2.1", "bin"], ["all of them = AND", "3.1", "bin"]])],
 "You put |a heavy bag on the front seat, and your car begins to beep. Does it think that the bag is a person?",
 "No. The car knows only two bits. |Is there something heavy on the seat? |Is the belt open? |If both are true, it beeps.",
 "|Now close the belt around the bag, and it's quiet again.",
 "It doesn't know what a bag is, or a person. It has one rule: |all of them must be there. That's an AND gate, and billions of them are in your phone.", tags=("car", "seat belt", "and gate", *T), acc="red")
S.add("crabs", "A computer made of crabs", "Can 40 crabs be a gate?", "yes: an OR gate", "2.2", "Scientists Built a Logic Gate With Living Crabs #shorts", "Japan, 2011. The rule is the same, only the material is alive.",
 [pic("32", "crab", {}, st=[{"at": "1.1", "v": "10"}, {"at": "2.1", "v": "11"}], d=150), dict(k="txt", y=-1.6, h=0.7, v=[["soldier crabs walk in groups", "0.1", "soft"], ["a group from A", "1.1", "dec"], ["a group arrives: 1", "1.2", "bin"], ["two groups, A and B", "2.1", "dec"], ["at least one: OR", "2.2", "bin"], ["metal, dominoes, crabs …", "3.1", "oct"], ["a gate is only a rule", "3.2", "bin"]])],
 "This is the strangest gate in the world. Scientists in Japan |used soldier crabs. They like to walk in big groups.",
 "They made small corridors. |One group of about forty crabs comes from A. |And at the end, a group arrives. That's a one.",
 "|Now two groups come, from A and from B. They meet, become one big group, and arrive. |At least one is enough. It's an OR gate!",
 "|A gate can be made of metal, of dominoes, or of crabs. |It's only a rule. We take transistors, because they're tiny and very fast.", tags=("crabs", "science", "or gate", *T), acc="oct", letterA="gate")
S.add("table", "A truth table is only counting", "10 inputs = ? lines", "1,024 lines", "2.2", "How Many Lines Does a Truth Table Have? #shorts", "Every new input makes it twice as long.",
 [pic("32", "table", {"0.1": "1.1", "0.2": "1.2", "0.3": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["all possible cases", "0.1", "soft"], ["2 inputs: 00, 01, 10, 11", "1.1", "bin"], ["3 inputs: 000 to 111 = 8", "1.2", "dec"], ["one more: twice as long", "2.1", "soft"], ["2¹⁰ = 1,024", "2.2", "bin"], ["the last line: all ones", "3.1", "oct"]])],
 "A truth table is a list of |all possible cases. How many lines does it have with ten inputs?",
 "You don't have to think. Just count in binary, from the top to the bottom. |Two inputs: zero, one, two, three. Four lines. |Three inputs: from zero to seven. Eight lines.",
 "|Every new input makes the table twice as long. |So with ten inputs, it's two to the power ten: one thousand twenty four lines.",
 "And here's a good check for your exam: |the last line must be full of ones. If it isn't, you forgot a line.", tags=("truth table", *T), acc="oct")
S.add("metal", "A computer in a living room, 1938", "Metal sheets. Can they think?", "a pin makes the AND", "2.2", "This AND Gate Is Made of Metal Sheets #shorts", "Konrad Zuse built a computer without a single transistor.",
 [pic("32", "metal", {}, st=[{"at": "1.1", "v": "01"}, {"at": "1.3", "v": "00"}, {"at": "2.1", "v": "10"}, {"at": "2.2", "v": "11"}]), dict(k="txt", y=-1.6, h=0.7, v=[["thousands of metal sheets", "0.1", "soft"], ["B pushes …", "1.1", "dec"], ["the pin is away: nothing", "1.2", "red"], ["A moves the pin down", "2.1", "dec"], ["B takes Y along!", "2.2", "bin"], ["A and B: both must be there", "3.1", "bin"]])],
 "In nineteen thirty eight, in the living room of his parents, Konrad Zuse built a computer out of |thousands of metal sheets.",
 "How can metal calculate? |Sheet B pushes to the side. |But the pin is out of the way, so nothing happens. |B goes back.",
 "|Now sheet A moves the pin down. |B pushes again, and this time, the pin takes Y along!",
 "|A and B, both must be there. It's an AND gate, and you could hear it working. The rule is the same as in your phone.", tags=("konrad zuse", "z1", "history", "and gate", *T), acc="dec", letterA="gate")
S.save()
