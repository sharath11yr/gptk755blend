from tallkit import *
S = Shorts(__file__, "de37_nor_gate"); T = ("nor gate", "logic gates")
S.add("moon", "The computer that went to the Moon", "How many kinds of gates?", "only one: NOR", "0.2", "The Moon Computer Used Only One Kind of Gate #shorts", "Thousands of gates, and all of them the same.",
 [pic("37", "hook", {}, steps=["0.2"], off="2.1"), pic("37", "three", {}, at="2.1", st=[{"at": "2.2", "v": "000"}, {"at": "2.3", "v": "010"}]), dict(k="txt", y=-1.6, h=0.7, v=[["1969: people on the Moon", "0.1", "soft"], ["one single kind of gate!", "0.2", "bin"], ["buy one, test one", "1.1", "dec"], ["NOR with 3 inputs", "2.1", "soft"], ["none is 1: out comes 1", "2.2", "bin"], ["there is a 1: out comes 0", "2.3", "red"], ["it can build all the others", "3.1", "oct"]])],
 "|In nineteen sixty nine, a small computer helped people to land on the Moon. It had thousands of gates, |and all of them were the same!",
 "Why? This way, |the engineers had to buy, test and trust only one part. For a flight to the Moon, that's a big thing.",
 "|It was a NOR gate with three inputs. |If none of them is one, out comes a one. |If there's a one somewhere, out comes a zero.",
 "And that's enough. |Out of NOR gates, you can build every other gate, every adder, and the whole computer. They really did it.", tags=("apollo", "moon landing", "nasa", *T), acc="dec")
S.add("room", "The light goes off by itself", "Three desks. When is it off?", "none of them is there", "1.3", "How an Office Knows That It's Empty #shorts", "None is there: that's a NOR gate.",
 [pic("37", "room", {}, st=[{"at": "1.1", "v": "101"}, {"at": "1.2", "v": "100"}, {"at": "1.3", "v": "000"}]), dict(k="txt", y=-1.6, h=0.7, v=[["a sensor at every desk", "0.1", "soft"], ["one goes home: light on", "1.1", "dec"], ["two are gone: light on", "1.2", "dec"], ["none! light off", "1.3", "bin"], ["1, 1, 1 → 0", "2.1", "soft"], ["1, 0, 0 → 0", "2.2", "soft"], ["0, 0, 0 → 1", "2.3", "bin"], ["one word: none", "3.1", "bin"]])],
 "An office has three desks, and |each desk has a small sensor. Somebody is there: one. Nobody: zero.",
 "|The first person goes home. The light stays on. |The second one leaves, too, and the light still stays on. |And now the last one goes. None! The room switches everything off.",
 "Look at the numbers. |Three ones give a zero. |One single one also gives a zero. |Only if all three are zero, you get the one that says: switch it off.",
 "For a NOR gate, you need only |one word: none. And your office saves energy every night.", tags=("smart home", "energy saving", *T), acc="dec")
S.add("zero", "Game over: how does it know?", "0 lives left. Who sees it?", "a NOR looks at all bits", "1.3", "Game Over: One Gate Sees It #shorts", "The same gate is in every processor, for the zero flag.",
 [pic("37", "lives", {}, st=[{"at": "1.1", "v": "10"}, {"at": "1.2", "v": "01"}, {"at": "1.3", "v": "00"}]), dict(k="txt", y=-1.6, h=0.7, v=[["3 lives = 11", "0.1", "soft"], ["2 lives = 10", "1.1", "dec"], ["1 life = 01", "1.2", "dec"], ["0 lives = 00:  NOR says 1", "1.3", "red"], ["processor: is the result 0?", "2.1", "soft"], ["the zero flag = 1", "2.2", "bin"], ["if (a == b)  →  a − b = 0 ?", "3.1", "oct"]])],
 "In a game, you've got |three lives. In bits, that's one one.",
 "|You lose one: one zero. |Another one: zero one. |And the last one: zero zero. Now none of the bits is one, and the NOR gate shouts: game over!",
 "The same thing is in every processor. |After a calculation, it looks at all bits of the result at once. Is none of them one? |Then the result is zero, and it raises a small flag.",
 "And you use this flag every day. |When a program asks, are A and B equal? it subtracts them, and looks at the flag. Zero means: equal!", tags=("zero flag", "cpu", "game", *T), acc="red", letterA="gate")
S.add("pinout", "The trap in the lab", "7402: which leg is leg 1?", "it's the output!", "1.2", "The 7402 Trap: Leg One Is the Output #shorts", "On the other chips, the inputs come first. Not here.",
 [pic("37", "chip", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.7, h=0.7, v=[["4 NOR gates inside", "0.1", "soft"], ["start at the notch", "1.1", "dec"], ["leg 1 is the output!", "1.2", "red"], ["legs 2 and 3: the inputs", "1.3", "bin"], ["14: 5 volts,  7: ground", "2.1", "oct"], ["7400: 1, 2 in, 3 out", "3.1", "soft"], ["7402: 2, 3 in, 1 out", "3.2", "red"]])],
 "This chip is called seventy four, zero two, with |four NOR gates inside. And it has a trap, that costs students an hour in the lab.",
 "|Start at the notch, and count the legs. Leg one must be an input, right? |No! Leg one is the output. |Legs two and three are the inputs.",
 "|The power is the same as always: five volts at fourteen, and ground at seven.",
 "So compare them. |In the NAND chip, one and two go in, and three comes out. |In the NOR chip, two and three go in, and one comes out. Look at the data sheet first, always!", tags=("7402", "ic", "breadboard", "lab", *T), acc="dec")
S.save()
