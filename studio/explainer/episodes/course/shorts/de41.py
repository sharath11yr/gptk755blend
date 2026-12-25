from tallkit import *
S = Shorts(__file__, "de41_xor_from_nand"); T = ("xor gate", "nand gate", "logic gates")
S.add("four", "XOR out of NANDs", "Five gates? Do it with fewer!", "4 NANDs", "2.2", "XOR From Only Four NAND Gates #shorts", "Don't learn the picture. Say one sentence.",
 [pic("41", "think", {"0.1": "1.1", "0.2": "1.2", "0.3": "2.1"}), dict(k="txt", y=-1.75, h=0.7, v=[["one of them, but not both", "0.1", "dec"], ["NAND says: not both", "1.1", "red"], ["A, but not both", "1.2", "oct"], ["B, but not both", "1.3", "oct"], ["one or the other", "2.1", "bin"], ["one 7400 has exactly 4", "2.2", "bin"], ["XNOR: one more = 5", "3.1", "dec"]])],
 "How do you build an XOR out of NAND gates? The book needs five. But say it in words: |one of them, but not both!",
 "|The first NAND looks at A and B. It says exactly this: not both. |At the top: A, but not both. |At the bottom: B, but not both.",
 "|And the last gate says: one or the other. |Finished, only four gates! And that's exactly one seventy four hundred.",
 "|If you need an XNOR, put one more NAND behind it, as a NOT. Then it's five. Don't learn the picture by heart. Learn the sentence.", tags=("universal gate", "exam", *T), acc="red", letterA="gate")
S.add("ticket", "The secret inside your ticket", "Why can't anyone copy your card?", "the key never leaves it", "2.1", "How the Gate Knows Your Metro Card Is Real #shorts", "A random question, a secret key, and XOR gates.",
 [pic("41", "ask", {}, steps=["1.1", "1.2", "1.3"]), dict(k="txt", y=-1.6, h=0.7, v=[["a chip without a battery", "0.1", "soft"], ["a random question", "1.1", "dec"], ["question XOR key", "1.2", "oct"], ["only the answer goes back", "1.3", "bin"], ["the key stays inside", "2.1", "bin"], ["next time: a new question", "2.2", "dec"], ["2,000 gates for all secrets", "3.1", "oct"]])],
 "In many tickets, there's |a tiny chip without a battery. How does the gate know that your ticket is real?",
 "|It sends a random question to the card, by radio. |The card mixes the question with its secret key, and for this, it uses XOR gates. |Then it sends only the answer back.",
 "|The key itself never leaves the card, so nobody can hear it. |And next time, there's a new question, so the old answer is worth nothing.",
 "Real cards mix many times. |But the chip must be very cheap, so it has only about two thousand gates for its secrets. There, every single gate counts.", tags=("rfid", "metro card", "security", *T), acc="hex")
S.add("zeros", "A cable hates zeros", "0000 0000 … how does it survive?", "mix it with a pattern", "1.2", "Why Cables Mix Your Data With a Fake Pattern #shorts", "Mix it once, and mix it again: your data is back.",
 [pic("41", "scramble", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["no changes: out of step", "0.1", "red"], ["a pattern that looks random", "1.1", "dec"], ["data XOR pattern", "1.2", "oct"], ["the same pattern again", "2.1", "dec"], ["your data is back", "2.2", "bin"], ["0 ⊕ 1 = 1,   1 ⊕ 1 = 0", "3.1", "oct"]])],
 "A receiver needs changes on the cable, or it gets out of step. But your data is often |a long, long row of zeros. What now?",
 "|The sender takes a pattern that looks random. |It mixes both with XOR, and now there are many changes on the cable.",
 "|The receiver knows the same pattern. It uses XOR once more. |And your zeros are back, all of them!",
 "Try it with one bit. |Zero XOR one is one. One XOR one is zero again. It works with every bit, and fast cables do it billions of times a second.", tags=("scrambler", "network", "ethernet", *T), acc="oct")
S.add("selftest", "Your car tests its own brain", "Millions of results: all correct?", "one short number tells it", "1.2", "Your Car Tests Its Own Computer Every Morning #shorts", "XOR gates make a fingerprint of all results.",
 [pic("41", "self", {}, steps=["1.1", "1.2", "1.3", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["you start the engine", "0.1", "soft"], ["test bits through the gates", "1.1", "dec"], ["XOR: one fingerprint", "1.2", "oct"], ["the correct one? healthy!", "1.3", "bin"], ["one gate is broken", "2.1", "red"], ["another number: warning lamp", "2.2", "red"], ["it takes milliseconds", "3.1", "bin"]])],
 "|You start your car, and some lamps go on for a moment. In this moment, many computers in the car test themselves.",
 "|They send many test bits through their own gates. |XOR gates mix all results into one short number, like a fingerprint. |Then it's compared with the correct one. The same? Healthy!",
 "|But if only one gate is broken, the number is a different one. |And the warning lamp stays on.",
 "|All this takes only a few milliseconds. So you don't have to compare millions of results. One number is enough.", tags=("car", "ecu", "self test", *T), acc="oct")
S.save()
