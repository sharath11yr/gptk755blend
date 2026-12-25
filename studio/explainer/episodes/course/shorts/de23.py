from tallkit import *
S = Shorts(__file__, "de23_bcd_8421_code"); T = ("bcd", "8421 code")
S.add("year", "1 January 2010", "Why did phones say 2016?", "10 was read as 16", "2.2", "Why Phones Jumped to 2016 in One Night #shorts", "The bits were right. The reader used the wrong list.",
 [pic("23", "hook", {"0.1": "0", "0.2": "0.2", "1.1": "1.1", "1.2": "1.2", "1.3": "2.1"}), dict(k="txt", y=-1.5, h=0.7, v=[["happy new year!", "0.1", "soft"], ["a message from the future", "0.2", "red"], ["the year, in 8 bits", "1.1", "soft"], ["1 and 0: the year 10", "1.2", "bin"], ["one binary number: 16", "2.1", "red"], ["right bits, wrong reader", "2.2", "dec"], ["2009: both ways 9", "3.1", "soft"], ["bank cards stopped, too", "3.2", "red"]])],
 "It's |the first of January, twenty ten. But some phones say: |the year is twenty sixteen. What happened?",
 "Most likely, the year was saved in |these eight bits. Every four bits are one digit. |One, and zero. So it's the year ten. Correct!",
 "But a part of the program read them |as one normal binary number. And that's sixteen. |The bits were right. The reader used the wrong list.",
 "|One day earlier, nobody saw it. Zero nine is nine in both ways. |In the same week, thirty million bank cards in Germany stopped working.", tags=("y2k", "software bug", *T), acc="red")
S.add("six", "The famous plus six", "8 + 5 in BCD = ?", "0001 0011 = 13", "2.2", "Why Do You Add 6 in BCD? #shorts", "Sixteen boxes, and six of them are forbidden.",
 [pic("23", "add1", {"0.1": "0.1", "0.2": "1.1", "1.1": "2.1", "1.2": "2.2"}, drop=("lines",)), dict(k="txt", y=-1.5, h=0.7, v=[["green: 0 to 9.  red: forbidden", "0.2", "soft"], ["start on 8, jump 5 times", "1.1", "dec"], ["13 is a red box!", "1.2", "red"], ["6 red boxes: jump 6 more", "2.1", "hex"], ["3, and a carry", "2.2", "bin"], ["7 + 6 = 13 → + 6 = 19 − 16 = 3", "3.1", "soft"], ["red box, or carry: + 6", "3.2", "dec"]])],
 "|Eight plus five, in B C D. |Four bits have sixteen boxes, but only ten of them are allowed.",
 "|Start on eight, and jump five times. |You land on thirteen. That's a red box: forbidden!",
 "There are six red boxes in the way. |So jump six more. Over the end, and back to the start. |You stand on three, and there's a carry. One, three. Thirteen!",
 "|Seven plus six? Thirteen again, so plus six. Three, and a carry. |Remember only this: on a red box, or with a carry, jump over the six.", tags=("bcd addition", *T), acc="red")
S.add("sim", "Inside your SIM card", "Phone number 12 34 …", "saved as 21 43 …", "1.3", "Your SIM Card Saves Numbers the Wrong Way Round #shorts", "Two digits in one byte, and they change places.",
 [pic("23", "sim", {"0.1": "0", "0.2": "1.1", "0.3": "1.2", "1.1": "2.1"}), dict(k="txt", y=-1.5, h=0.7, v=[["a number, digit by digit", "0.1", "soft"], ["two digits in one byte", "1.1", "dec"], ["then they change places", "1.2", "red"], ["12 → 21,   34 → 43", "1.3", "bin"], ["911: one half is empty", "2.1", "soft"], ["fill it with 1111", "2.2", "red"], ["1111 is no digit: the end!", "3.1", "bin"]])],
 "Save a friend's number |on your SIM card. How does it look in there?",
 "Each digit is four bits. So |two digits go into one byte. |And now the funny part: in every byte, the two digits change places. |One two becomes two one.",
 "And a number with three digits? |Like nine one one. Then one half stays empty, |and it's filled with one one one one.",
 "In B C D, this pattern is forbidden. |So it can never be a digit, and the phone knows: here's the end. A forbidden code, and it's useful!", tags=("sim card", "phone", *T), acc="oct")
S.add("clock", "A mistake of many students", "45 minutes, printed: 69?", "0100 0101 = 4 and 5", "2.1", "Your Arduino Clock Shows 69 Minutes? #shorts", "The clock chip counts in BCD.",
 [pic("23", "clock", {"0.1": "0", "0.2": "0.2", "1.1": "1.1", "1.2": "2.1"}), dict(k="txt", y=-1.5, h=0.7, v=[["69 minutes ???", "0.1", "red"], ["a clock chip, with a battery", "0.2", "soft"], ["the byte: 0100 0101", "1.1", "dec"], ["64 + 4 + 1 = 69", "1.2", "red"], ["it's BCD: 4, and 5", "2.1", "bin"], ["4 × 10 + 5 = 45", "2.2", "bin"], ["high half × 10 + low half", "3.1", "dec"]])],
 "You build a clock with an Arduino, and it says |sixty nine minutes. That's impossible! |Is the clock chip broken?",
 "No. Here's the byte for the minutes: |zero one zero zero, zero one zero one. |Your program reads it as one binary number. Sixty four, plus four, plus one: sixty nine.",
 "But the chip counts in B C D. |Every four bits are one digit. Four, and five. |So it's forty five minutes.",
 "Here's the repair, in one line. |The upper half times ten, plus the lower half. Now your clock is right.", tags=("arduino", "ds1307", "rtc", *T), acc="red")
S.add("digits", "No long division", "73 in BCD = ?", "0111 0011", "1.3", "Decimal to BCD in Five Seconds #shorts", "Write every digit alone, with four bits.",
 [pic("23", "idea", {"0.2": "1.1", "0.3": "1.2", "1.1": "2.1"}, dgts="73", show="0.1", steps=["1.1", "1.2"], plain="1001001", plainT="7 bits"), dict(k="txt", y=-1.5, h=0.7, v=[["digit by digit", "0.2", "soft"], ["7 = 4 + 2 + 1", "1.1", "dec"], ["3 = 2 + 1", "1.2", "dec"], ["8 bits, no calculation", "1.3", "bin"], ["normal binary: 64 + 8 + 1", "2.1", "soft"], ["7 bits, but you must calculate", "2.2", "soft"], ["604 = 0110 0000 0100", "3.1", "oct"]])],
 "|Seventy three in B C D. You don't have to divide anything. |Take digit by digit.",
 "|Seven is four, plus two, plus one: zero one one one. |Three is two plus one: zero zero one one. |Finished!",
 "|In normal binary, it's another pattern: sixty four, plus eight, plus one. |It needs fewer bits, but more calculating.",
 "And six hundred four? |Zero one one zero, zero zero zero zero, zero one zero zero. Never leave out the zeros in the middle. They keep the place!", tags=("decimal to bcd", *T), acc="bin")
S.save()
