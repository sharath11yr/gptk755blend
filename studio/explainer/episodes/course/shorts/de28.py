from tallkit import *
S = Shorts(__file__, "de28_code_conversion"); T = ("code conversion", "bcd")
S.add("scale", "39 grams, and it shows 27", "What's wrong with this scale?", "100111 = 39, or “27” in hex", "2.2", "Why Does This Scale Show 27 Instead of 39? #shorts", "Nothing is broken. The display speaks another language.",
 [pic("28", "hook", {"0.1": "0", "0.2": "0.1", "0.3": "1.1", "1.1": "0.2", "1.2": "3.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["39 g of bread", "0.1", "soft"], ["the display says 27 !", "0.2", "red"], ["32 + 4 + 2 + 1 = 39", "1.1", "dec"], ["the display cuts: 10 | 0111", "2.1", "red"], ["2, and 7", "2.2", "red"], ["it wants BCD: 0011 1001", "3.1", "bin"]])],
 "On this kitchen scale lies |a piece of bread, thirty nine grams. |But the display shows twenty seven! What's wrong?",
 "The chip inside knows the right number: |one zero zero, one one one. That's thirty nine.",
 "But the display always takes four bits for one digit. |It cuts one zero, and zero one one one. |Two, and seven!",
 "Nothing is broken. They only speak two languages. |The display wants B C D: zero zero one one, one zero zero one. So the chip needs a small translator.", tags=("display", "binary to bcd", *T), acc="red")
S.add("dabble", "Dividing without dividing", "How does a chip find 3 and 9?", "shift, and add 3", "2.4", "Double Dabble: Binary to BCD Without Division #shorts", "Is the digit five or more? Then add three before the push.",
 [pic("28", "dab", {"0.1": "0", "0.2": "1.1", "0.3": "1.2", "1.1": "2.1", "1.2": "2.2", "1.3": "2.3", "1.4": "2.4"}), dict(k="txt", y=-1.7, h=0.68, v=[["100111, but no division", "0.1", "soft"], ["push the bits: 1, 2, 4", "1.1", "dec"], ["push: 9", "1.2", "dec"], ["9 is 5 or more: + 3 = 12", "2.1", "red"], ["push: 1 and 9", "2.2", "dec"], ["9 again: + 3", "2.3", "red"], ["push: 3 and 9!", "2.4", "bin"], ["+3, then doubled: +6", "3.1", "oct"]])],
 "A chip has thirty nine in binary, and |it needs the digits three and nine. But it can't divide. What now?",
 "|It pushes the bits into a box, one after the other. One, two, four, |nine.",
 "Before each push, it asks: is a digit five or more? |Nine, yes, so add three. |Push: one and nine. |Nine again, add three. |Push: three and nine. Finished!",
 "Why three? |The push makes it double, so it becomes six. And six is exactly the jump over the forbidden codes. This trick is called shift and add three.", tags=("double dabble", "fpga", *T), acc="oct")
S.add("qr", "Every bit is expensive", "3 digits in how many bits?", "a QR code needs only 10", "2.2", "How a QR Code Saves Two Bits Every Time #shorts", "Three digits together, as one binary number.",
 [pic("28", "qr", {"0.1": "0", "1.1": "1.1", "1.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["973 from a ticket", "0.1", "soft"], ["BCD: 4 bits for a digit", "1.1", "soft"], ["3 × 4 = 12 bits", "1.2", "red"], ["one number up to 999", "2.1", "dec"], ["2¹⁰ = 1,024: 10 bits!", "2.2", "bin"], ["biggest QR code: 7,089 digits", "3.1", "oct"]])],
 "A QR code should store |the digits nine, seven, three. How many bits does it need?",
 "In B C D, |each digit has four bits. |Three digits: twelve bits.",
 "But a QR code takes |all three together, as one number. It's never bigger than nine hundred ninety nine. |And ten bits can count to one thousand twenty three. So ten bits are enough!",
 "Two bits saved, again and again. |So the biggest QR code can store more than seven thousand digits. Look at your next train ticket.", tags=("qr code", *T), acc="oct")
S.add("trip", "An exam question without a table", "Excess-3 1000 0101 → Gray?", "101110", "2.2", "Excess-3 to Gray in Three Small Steps #shorts", "Four houses, three bridges. You just walk.",
 [pic("28", "trip", {"0.1": "1.1", "1.1": "1.2", "1.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["four codes, three bridges", "0.1", "soft"], ["8 and 5, − 3 each: 5 and 2", "1.1", "dec"], ["52 = 32 + 16 + 4 = 110100", "1.2", "bin"], ["same = 0, different = 1", "2.1", "soft"], ["101110", "2.2", "oct"], ["and back: the same bridges", "3.1", "bin"]])],
 "Convert this Excess three number to Gray code. |Many students look for a big table. You just walk over three bridges.",
 "|The first bridge: eight and five, take three away from each digit. Five and two. |The second bridge: fifty two in binary, one one zero, one zero zero.",
 "|The third bridge: look at the neighbours. Copy the one. The same, different, different, different, the same: |one zero one, one one zero.",
 "|And the way back uses the same bridges in the other direction. Three small steps, and you never need a table.", tags=("excess 3 to gray", *T), acc="red")
S.save()
