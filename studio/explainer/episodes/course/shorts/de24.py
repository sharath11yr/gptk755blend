from tallkit import *
S = Shorts(__file__, "de24_excess_3_code"); T = ("excess 3", "xs3")
S.add("engine", "How hot is the engine?", "the car says 130 = ? °C", "130 − 40 = 90 °C", "2.2", "Your Car Never Sends a Minus Sign #shorts", "Excess 40: move the whole scale, and the minus is gone.",
 [pic("24", "car", {"0.1": "0", "0.2": "1.1", "1.1": "1.2", "1.2": "2.1"}), dict(k="txt", y=-1.5, h=0.7, v=[["one byte: 0 to 255", "0.2", "soft"], ["0 means −40°", "1.1", "oct"], ["30 − 40 = −10°", "1.2", "oct"], ["130 − 40", "2.1", "soft"], ["= 90°: a warm engine", "2.2", "dec"], ["the lowest: −40°", "3.1", "oct"], ["the highest: 215°", "3.2", "red"]])],
 "The computer in your car sends |the temperature of the engine. It's one byte, |and it says one hundred thirty. How hot is that?",
 "In winter, the engine can be colder than zero, but a byte has no minus. So they move the whole scale: |zero means minus forty. |A byte of thirty is minus ten degrees.",
 "|So one hundred thirty, minus forty. |Ninety degrees. That's a warm engine.",
 "|So this byte goes from minus forty |up to two hundred fifteen degrees. And your phone can read it, with a small plug under the steering wheel.", tags=("obd2", "car", *T), acc="dec")
S.add("cut", "Is it a zero, or a broken cable?", "0000 came in. What now?", "in Excess-3: broken!", "2.1", "How a Machine Knows That Its Cable Is Broken #shorts", "In Excess-3, no digit is all zeros.",
 [pic("24", "cut", {"0.1": "0", "1.1": "0.2", "1.2": "2.1"}), dict(k="txt", y=-1.5, h=0.7, v=[["the digit 5, on four wires", "0.1", "soft"], ["cut! no voltage", "0.2", "red"], ["BCD: 0000 is the digit 0", "1.1", "dec"], ["it goes on, with a wrong number", "1.2", "red"], ["Excess-3: 0 is 0011", "2.1", "bin"], ["0000 can't be a digit", "2.2", "bin"], ["1111 can't be one, either", "3.1", "oct"]])],
 "A machine sends |the digit five over four wires. |Then somebody cuts the cable, and four zeros come in.",
 "In B C D, |four zeros are the digit zero. |So the machine believes it, and goes on with a wrong number. That's dangerous!",
 "In Excess three, |the digit zero is written zero zero one one. |Four zeros can't be a digit. So the machine knows: the cable is broken.",
 "|And when all wires touch the plus side, you get four ones. That can't be a digit, either. It's a code that watches its own cable.", tags=("cable", "error detection", *T), acc="red")
S.add("mirror", "Subtract without subtracting", "9 − 4 in Excess-3 = ?", "flip 0111 → 1000 = 5", "1.3", "Excess-3: Flip the Bits and You Have 9 Minus #shorts", "The ten digits stand in the middle, so both sides are the same.",
 [pic("24", "mirror", {"0.1": "0", "0.2": "1.1", "0.3": "1.2", "1.1": "2.1", "1.2": "2.2"}), dict(k="txt", y=-1.5, h=0.7, v=[["4 + 3 = 7:  0111", "0.2", "soft"], ["fold it in the middle", "1.1", "dec"], ["4 lands on 5", "1.2", "bin"], ["flip 0111: 1000", "1.3", "bin"], ["1 lands on 8", "2.1", "bin"], ["0 lands on 9", "2.2", "bin"], ["3 free, 10 digits, 3 free", "3.1", "oct"]])],
 "Here are |all sixteen patterns of four bits. In Excess three, every digit is written three higher. |So the four is zero one one one.",
 "Now fold the row |in the middle, like a sheet of paper. |The four lands on the five. |And look at the bits: every one is flipped!",
 "|The one lands on the eight. |The zero lands on the nine. Together, it's always nine.",
 "And that's the reason for the three. |Three free places on the left, ten digits, three free places on the right. The digits are exactly in the middle.", tags=("complement", *T), acc="dec")
S.add("three", "A rule you never have to learn", "8 + 5 in Excess-3 = ?", "carry, and + 3", "2.3", "Excess-3 Addition: Why Plus 3? #shorts", "Count the extra blocks, and the rule comes by itself.",
 [pic("24", "extra2", {"0.1": "1.1", "0.2": "1.2", "0.3": "2.1", "1.1": "2.3"}, drop=("lines",)), dict(k="txt", y=-1.6, h=0.7, v=[["8 + 3 extra,  5 + 3 extra", "1.1", "red"], ["13 + 6 extra = 19 blocks", "1.2", "dec"], ["16 go out: the carry", "2.1", "red"], ["3 are left, without extra", "2.2", "dec"], ["so give them 3", "2.3", "bin"], ["2 + 5: 7 + 6 extra = 13", "3.1", "soft"], ["one extra 3 too many: − 3", "3.2", "oct"]])],
 "In Excess three, sometimes you add three, and sometimes you take three away. Don't learn that. Count!",
 "|Eight blocks with three extra, and five blocks with three extra. |Together, that's nineteen blocks.",
 "|Sixteen of them go out as a carry. |Three are left, and they have no extra now. |So give them three. Finished: one, and three.",
 "And without a carry? |Two plus five is seven blocks, with six extra. |But one digit should only have three. So take three away. You see? There's nothing to memorize.", tags=("excess 3 addition", *T), acc="dec")
S.add("vote", "The first computer on TV, 1952", "Why did it write 0 as 0011?", "every digit + 3", "2.1", "The First Computer Star on TV Counted Strangely #shorts", "UNIVAC wrote every digit three too big, on purpose.",
 [pic("24", "hook", {"0.1": "0", "0.2": "0.2", "0.3": "1.1", "1.1": "1.2"}), dict(k="txt", y=-1.5, h=0.7, v=[["who is the next president?", "0.1", "soft"], ["100 to 1: Eisenhower", "0.2", "dec"], ["nobody believed it", "1.1", "red"], ["0 = 0011,  1 = 0100", "1.2", "soft"], ["every digit is 3 too big", "2.1", "dec"], ["minus = only flip the bits", "2.2", "bin"], ["one adder does everything", "3.1", "oct"]])],
 "It's the year nineteen fifty two. On television, |a computer says who will be the next president. |One hundred to one: Eisenhower.",
 "Nobody believed it, so |they didn't show it. A few hours later, everybody knew: the machine was right. But inside, |it wrote the zero as zero zero one one.",
 "|Every digit was three too big, and that was no mistake. |With this trick, nine minus a digit is only a flip of the bits.",
 "|So the same adding machine could also subtract. In those days, every part was big and expensive. A good code saved a whole cabinet.", tags=("univac", "history", *T), acc="dec")
S.save()
