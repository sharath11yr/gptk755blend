from tallkit import *
S = Shorts(__file__, "de29_parity"); T = ("parity", "parity bit")
S.add("trick", "A card trick that's pure logic", "You flip one card. Which one?", "row + column = the place", "2.2", "The Card Trick That Always Works #shorts", "Two dimensional parity, with cards on a table.",
 [pic("29", "grid", {"0.1": "0.2", "0.2": "1.1", "0.3": "1.2", "1.1": "2.1", "1.2": "2.2"}, drop=("lines",), s=0.6, y=1.0, x=0), dict(k="txt", y=-1.8, h=0.68, v=[["16 cards, from your friend", "0.1", "soft"], ["+ 9 cards, from you", "0.2", "dec"], ["one card is flipped", "1.1", "red"], ["which row is odd?", "1.2", "dec"], ["which column is odd?", "2.1", "dec"], ["here it is!", "2.2", "bin"], ["always an even number of orange", "3.1", "oct"]])],
 "Your friend puts |sixteen cards on a table, orange or blue. |You add some more, only to make it harder, you say.",
 "Now you turn around, and |your friend flips one card. |You look down the rows. In every row, the number of orange cards must be even. In this one, it's odd!",
 "|The same with the columns. This one's odd. |And where the row and the column meet, there's the card!",
 "The secret? |With your extra cards, you made all rows and columns even. Memory chips and data centers use the same trick, all day long.", tags=("card trick", "magic", "2d parity", *T), acc="dec")
S.add("vote", "4,096 votes too many", "Why exactly 4,096?", "one flipped bit: 2¹²", "2.1", "One Bit Gave a Candidate 4,096 Extra Votes #shorts", "Belgium 2003: a bit in the memory flipped by itself.",
 [pic("29", "vote", {"0.1": "0", "0.2": "1.1", "0.3": "1.2"}, drop=("lines",)), dict(k="txt", y=-1.6, h=0.7, v=[["Belgium, 2003", "0.1", "soft"], ["4,096 votes too many", "0.2", "red"], ["let's say: 300 votes", "1.1", "soft"], ["one 0 becomes a 1", "1.2", "red"], ["this place is worth 4,096", "2.1", "dec"], ["2¹² = 4,096", "2.2", "bin"], ["maybe a particle from space", "3.1", "oct"]])],
 "In the year two thousand three, |there was an election with computers in Belgium. One candidate had |four thousand ninety six votes too many. Why exactly this number?",
 "|Let's say the counter stood at three hundred. |Then one single bit flipped by itself. A zero became a one.",
 "|And this place is worth exactly four thousand ninety six. |It's a power of two, so the experts knew: this was one bit.",
 "|Maybe it was hit by a tiny particle from space. The computer noticed nothing. With one parity bit, it would have seen it at once.", tags=("bit flip", "cosmic ray", "election", *T), acc="red")
S.add("plane", "The speed on the display", "250 becomes 240. Who notices?", "the parity bit does", "2.2", "How a Plane Notices One Wrong Bit #shorts", "Odd parity in a word with 32 bits.",
 [pic("29", "plane", {"0.1": "0", "0.2": "0.1", "0.3": "0.2", "0.4": "1.1", "1.1": "1.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["one word: 32 bits", "0.1", "soft"], ["2, 5, 0: the speed", "0.2", "dec"], ["7 ones: odd. Good!", "1.1", "bin"], ["one bit flips: 5 → 4", "1.2", "red"], ["6 ones: not odd!", "2.1", "red"], ["don't use this word", "2.2", "bin"], ["two flipped bits? it stays odd!", "3.1", "oct"]])],
 "In many planes, the computers send their numbers in |words of thirty two bits. |Here's the speed: two hundred fifty.",
 "|The first bit is the parity bit. Now there are seven ones, and seven is odd. So everything's fine. |But then one bit flips, and the five becomes a four.",
 "Two hundred forty is a normal speed. No pilot would notice it. |But now there are six ones, and six isn't odd. |So the display knows: don't use this word!",
 "|And when two bits flip? Then the number is odd again, and parity sees nothing. For that, you need a better code.", tags=("aviation", "arinc 429", *T), acc="oct")
S.add("disk", "A disk is dead", "1, ?, 1 and parity 0", "nobody is alone: it was 0", "1.3", "How a Dead Hard Disk Comes Back #shorts", "Three disks with data, and one with parity.",
 [pic("29", "raid", {"0.1": "0.1", "0.2": "0.2", "1.1": "1.1"}, speed=60), dict(k="txt", y=-1.7, h=0.68, v=[["disk 4 = parity of every row", "0.1", "dec"], ["disk 2 is dead!", "0.2", "red"], ["count the ones in the row", "1.1", "soft"], ["two ones: a pair", "1.2", "bin"], ["so here was a 0", "1.3", "bin"], ["one is alone: here was a 1", "2.1", "oct"], ["every bit is back", "2.2", "bin"], ["two dead disks? all is lost", "3.1", "red"]])],
 "Three disks hold your photos, and |a fourth disk holds the parity of every row. |Now disk two dies. Is everything lost?",
 "No! Put in a new disk, and go down, |row by row. |Two ones are a pair, and nobody's alone. |So here was a zero.",
 "In the next row, |one is alone. So its partner was here: a one. |Row by row, the whole disk comes back.",
 "This is called RAID five, and it's in many data centers. |But when a second disk dies too early, the data is lost. So change the broken disk quickly.", tags=("raid 5", "hard disk", "data center", *T), acc="bin")
S.add("alone", "One question is enough", "1000011: parity bit = ?", "somebody is alone: 1", "1.3", "The Parity Bit in 30 Seconds #shorts", "Every one looks for a partner.",
 [pic("29", "pair", {"0.1": "1.1", "0.2": "1.2", "1.1": "1.3"}, show="0"), dict(k="txt", y=-1.6, h=0.7, v=[["the letter C, 7 bits", "0.1", "soft"], ["every 1 is a person", "1.1", "dec"], ["one is alone", "1.2", "red"], ["so the parity bit is 1", "1.3", "bin"], ["S = 1010011: 4 ones", "2.1", "soft"], ["two pairs: parity 0", "2.2", "bin"], ["odd parity: the opposite", "3.1", "oct"]])],
 "Here's |the letter C, with seven bits. Which parity bit does it need?",
 "Imagine |every one is a person, and everybody looks for a partner. |Two are a pair, but one is alone. |So the parity bit comes as the partner: a one!",
 "Now you. |The letter S has four ones. |Two pairs, and nobody's alone. So the parity bit is zero.",
 "That's even parity. |Odd parity is only the opposite. Never count far, and never learn a table. Just ask: is somebody alone?", tags=("even parity", "odd parity", *T), acc="bin")
S.save()
