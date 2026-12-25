from tallkit import *
S = Shorts(__file__, "de22_binary_codes"); T = ("binary codes", "codes")
S.add("dots", "Read with your finger", "011110 = which letter?", "011110 = T", "2.2", "Six Dots, Six Bits: How Braille Works #shorts", "A dot or no dot: a boy made this code in 1824.",
 [pic("22", "hook", {"0.1": "0", "1.1": "1.1"}, cells=[{"at": "0", "d": "111000", "t": "L"}, {"at": "2.1", "d": "011110", "t": "T"}]), dict(k="txt", y=-1.5, h=0.7, v=[["small dots, in every lift", "0.1", "soft"], ["dot = 1,  no dot = 0", "1.1", "dec"], ["111000 = L", "1.3", "bin"], ["another button …", "2.1", "soft"], ["011110 = T", "2.2", "bin"], ["6 places: 2 × 2 × 2 × 2 × 2 × 2 = 64", "3.1", "oct"], ["Louis Braille, 15 years old", "3.2", "dec"]])],
 "Look at the buttons in a lift. You find |small dots, made for the finger. Can you read them?",
 "|A dot is a one, and no dot is a zero. |Go down on the left side, then down on the right side. |One one one, zero zero zero. This is the letter L.",
 "Now you. |Zero one one, one one zero. |That's the letter T.",
 "|Six places are six bits, so sixty four patterns. |Louis Braille made this code in eighteen twenty four, when he was fifteen years old. A hundred years before the first computer.", tags=("braille", *T), acc="dec")
S.add("secret", "A word is hiding here", "Can you see the word?", "it says HI", "2.3", "A Secret Message in a Normal Word #shorts", "Thin letters and thick letters: Francis Bacon's code from 1605.",
 [pic("22", "hidden", {"0.1": "0.1", "0.2": "1.1", "1.1": "2.1"}), dict(k="txt", y=-1.5, h=0.7, v=[["look at the letters …", "0.2", "soft"], ["thin = 0,  thick = 1", "1.1", "dec"], ["five bits are one letter", "1.2", "soft"], ["00111 = 7 → H", "2.1", "bin"], ["01000 = 8 → I", "2.2", "bin"], ["two bells, two lights …", "3.1", "oct"], ["anything with two states", "3.2", "oct"]])],
 "|This is only our name. But a secret word is hiding in it. |Do you see it?",
 "Look closely. |Some letters are thin, and some are thick. Thin is a zero, and thick is a one. |Now read five bits at a time.",
 "|Zero zero one one one is seven. Count from A, and start with zero: H. |Zero one zero zero zero is eight: I. |Hi!",
 "Francis Bacon had this idea more than four hundred years ago. |Two bells, or two lights would also work. |Everything with two states can carry a message.", tags=("secret code", "steganography", "bacon cipher", *T), acc="dec")
S.add("dna", "The code inside you", "How many bits is one word?", "3 letters = 6 bits", "2.2", "Your Body Runs on a Code: DNA in Bits #shorts", "Four letters are two bits, and three letters are one word.",
 [pic("22", "dna", {"0.1": "0.2", "1.1": "2.1", "1.2": "3.2"}, drop=("lines",)), dict(k="txt", y=-1.5, h=0.7, v=[["a very long message", "0.1", "soft"], ["only 4 letters: T C G A", "0.2", "dec"], ["2 patterns, 1 bit", "1.1", "soft"], ["4 patterns, 2 bits", "1.2", "dec"], ["3 letters are one word", "2.1", "soft"], ["3 × 2 = 6 bits", "2.2", "bin"], ["4 × 4 × 4 = 64 words", "3.1", "oct"], ["one = start, some = stop", "3.2", "bin"]])],
 "In almost every cell of your body, there's |a very long message. It's written with |only four letters. How many bits is that?",
 "|One bit has two patterns. |For four letters, you need two bits.",
 "And your body always reads |three letters together. That's one word. |Three times two: six bits.",
 "|So there are sixty four different words. |One of them means start, and three of them mean stop. It's a program, and it's much older than any computer.", tags=("dna", "genetic code", *T), acc="bin")
S.add("vote", "Repair a wrong bit", "101 came in. What was sent?", "two against one: 1", "2.2", "Repair a Broken Bit With a Vote #shorts", "Say it three times, and let the bits vote.",
 [pic("22", "correct", {"0.1": "1.1", "0.2": "1.2", "0.3": "2.1", "0.4": "2.2"}), dict(k="txt", y=-1.5, h=0.7, v=[["a cable, and noise", "0.1", "soft"], ["send it three times: 1 1 1", "1.1", "dec"], ["the noise flips one bit", "1.2", "red"], ["1 0 1: now they vote", "2.1", "soft"], ["two against one", "2.2", "bin"], ["two wrong bits? the vote is wrong", "3.1", "red"], ["space computers: 3 at once", "3.2", "oct"]])],
 "You send a one through |a long cable. There's noise, and the bit flips. How can the other side repair it?",
 "Here's the easiest way in the world. |Say it three times: one, one, one. |Now the noise flips one of them.",
 "One, zero, one comes in. |Now they vote. |Two against one, so it was a one. Repaired, and nobody had to send it again!",
 "|But when two bits flip, the vote is wrong. |In space, some machines do the same with three whole computers. They all calculate, and then they vote.", tags=("error correction", "repetition code", *T), acc="bin")
S.add("flip", "A code with a trick", "9 − 3, only by flipping?", "0011 → 1100 = 6", "1.3", "Subtract From 9 by Flipping Bits #shorts", "The strange weights 2 4 2 1 have a reason.",
 [pic("22", "self", {"0.1": "0.1", "0.2": "1.2", "1.1": "2.1", "1.2": "2.2"}, drop=("lines",), x=1.4), dict(k="txt", y=-1.5, h=0.7, v=[["weights:  2  4  2  1", "0.1", "dec"], ["3 = 0011", "1.1", "bin"], ["flip every bit: 1100", "1.2", "dec"], ["2 + 4 = 6 = 9 − 3", "1.3", "bin"], ["2 + 4 + 2 + 1 = 9", "2.1", "oct"], ["used + not used = 9: always", "2.2", "oct"], ["7 = 1101 → 0010 = 2", "3.1", "bin"]])],
 "Why would anybody count with the weights |two, four, two, one? Here's the trick.",
 "|Three is zero zero one one: two and one. |Now flip every bit. One one zero zero. |That's two plus four: six. And nine minus three is six!",
 "|All four together are nine. |So what you use, and what you don't use, always make nine.",
 "Try it. |Seven is one one zero one. Flip it: zero zero one zero. Two! So a machine can subtract from nine without calculating anything.", tags=("2421 code", "self complementing code", *T), acc="dec")
S.save()
