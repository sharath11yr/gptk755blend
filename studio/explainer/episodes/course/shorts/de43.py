from tallkit import *
S = Shorts(__file__, "de43_xor_from_nor"); T = ("xnor gate", "nor gate", "logic gates")
S.add("cake", "Who has eaten the cake?", "Somebody was there. Not A. So … ?", "only B!", "1.3", "This Little Detective Story Is a Logic Gate #shorts", "Not nobody, and not A: only B.",
 [pic("43", "cake", {}, steps=["1.1", "1.2", "1.3"], off="2.1"), pic("43", "think", {"0.1": "2.1", "0.2": "2.2", "0.3": "2.3"}, at="2.1"), dict(k="txt", y=-1.75, h=0.7, v=[["two children, and no cake", "0.1", "soft"], ["it wasn't nobody", "1.1", "dec"], ["it wasn't A", "1.2", "dec"], ["so it was only B!", "1.3", "bin"], ["gate 1: nobody?", "2.1", "red"], ["not A, not nobody: only B", "2.2", "oct"], ["not only A, not only B: same!", "2.3", "bin"], ["4 NOR gates = XNOR", "3.1", "bin"], ["one more = XOR", "3.2", "dec"]])],
 "Two children, A and B, and |the cake is gone. Can you solve this case?",
 "|You know that somebody was in the kitchen, so it wasn't nobody. |And you know that it wasn't A. |So who was it? Only B, of course!",
 "Now build it with NOR gates. |The first one says: nobody. |The next ones say: only B, and only A. |And the last one says: none of these two.",
 "|So both were there, or nobody. The inputs are the same: that's an XNOR, with only four gates! |And one more NOR makes an XOR out of it.", tags=("puzzle", "detective", "exam", *T), acc="dec", letterA="gate")
S.add("germs", "Bacteria that calculate", "A and B together: glow or dark?", "dark: it's an XOR", "2.1", "Living Bacteria Calculated an XOR #shorts", "No wires. A group sends a smell to the next one.",
 [pic("43", "germs", {}, steps=["1.1"], st=[{"at": "1.2", "v": "10"}, {"at": "2.1", "v": "11"}, {"at": "2.2", "v": "01"}]), dict(k="txt", y=-1.6, h=0.7, v=[["these bacteria are alive", "0.1", "soft"], ["every group = one NOR gate", "1.1", "dec"], ["only substance A: it glows", "1.2", "bin"], ["A and B: it stays dark", "2.1", "red"], ["only B: it glows", "2.2", "bin"], ["different = on: XOR", "2.3", "oct"], ["a sensor for illnesses?", "3.1", "dec"]])],
 "These are |living bacteria on a plate. And they can calculate!",
 "There are no wires. A group sends a smell, and the next group feels it. |Every group works like one NOR gate. |Now give them only substance A. After some time, the last group glows.",
 "|Give them A and B: it stays dark! |Only B: it glows. |So it glows only if they're different. That's an XOR gate!",
 "Researchers in San Francisco showed this in twenty ten. |One day, cells like these could look for two signs of an illness, and shine only if the mix is right.", tags=("biology", "bacteria", "science", *T), acc="bin", letterA="gate")
S.add("hall", "Find one of thousands, at once", "Which cable? 1 step or 8,000?", "one step: all compare at once", "2.1", "How a Network Switch Finds You in One Step #shorts", "Don't ask one after the other. Call the number loudly.",
 [pic("43", "hall", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["one after the other: slow", "0.1", "red"], ["call it once, loudly", "1.1", "dec"], ["one person stands up", "1.2", "bin"], ["a switch does the same", "2.1", "dec"], ["one step for all lines", "2.2", "bin"], ["XNOR per bit + AND", "3.1", "oct"]])],
 "A hall is full of people, and you look for one ticket number. |You could ask one after the other. That takes very long.",
 "|Or you call the number only once, loudly! Everybody compares it with their own ticket, all at the same time. |And one person stands up.",
 "|A network switch in your college does exactly this. It has a list with thousands of addresses. |And it finds the right cable in one single step!",
 "How? |Every line of the list has its own compare gates: one XNOR for each bit, and an AND at the end. It costs many gates, but it saves time.", tags=("network switch", "cam", "ethernet", *T), acc="dec")
S.add("signal", "Two computers, one green light", "1 bit is different. Red or green?", "red!", "2.1", "Why a Train Signal Needs Two Computers #shorts", "Better a late train than a wrong green.",
 [pic("43", "check", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a wrong green is deadly", "0.1", "red"], ["both calculate the same", "1.1", "dec"], ["XNOR: is every bit the same?", "1.2", "bin"], ["one bit differs: red!", "2.1", "red"], ["which one is wrong? no idea", "2.2", "soft"], ["the train waits. That's safe", "3.1", "bin"]])],
 "A computer switches the signals for trains. But if one bit is wrong, |a wrong green light can be deadly.",
 "So there are two computers. |Both of them calculate the same thing. |And XNOR gates compare every bit. All the same? Then it may be green.",
 "|But if only one bit is different, the signal goes to red. |Nobody knows which one of the two is wrong. And it doesn't matter!",
 "|The train waits, and somebody repairs the computer. Better a late train than a wrong green. Cars and planes use the same idea.", tags=("railway", "safety", "redundancy", *T), acc="bin")
S.save()
