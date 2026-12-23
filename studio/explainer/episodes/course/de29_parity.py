from lesson import Lesson
L = Lesson(__file__, "de29", "Parity and Error Detection", {})
L.ep["letterA"] = False
G = dict(type="cardgrid", cells=["1011", "0110", "1101", "0010"], fc=[1, 2])
L.scene("hook", "", dict(**G, acc="dec", gx=-2.3, lay="0.1", extra="0.2", flip="0.3", found="1.1"),
  "|Sixteen cards on a table, orange or blue. |I add a few more cards, only to make it harder, I say. Now I turn around, and you flip |one card. Only one.",
  "I look at the table again. |It was this one! This is no magic, and I did not learn the cards by heart. Memory chips, aeroplanes and big data centres use the same trick, all day long. At the end of this lesson, you can do it too.")
L.scene("title", "", dict(type="title", n=29, text="Parity", size=1.3),
  "Welcome back to Get Your Roots. This is lesson twenty nine. |Parity. One extra bit, that can tell you, stop, here is a mistake.")
L.scene("vote", "What one flipped bit can do", dict(type="votebit", acc="red", before=300, show="0.1", bitsAt="0.2", hit="0.3", lines=[dict(at="0.1", t="(300 is our example number)", c="soft", h=0.4)]),
  "|In two thousand three, Belgium had an election with computers. Let us say, the counter of one candidate stands at three hundred. |Inside, this is a row of bits. |And then, one single bit changed by itself. A zero became a one, and the candidate had four thousand and ninety six votes too many.",
  ("People only noticed it, because the number was impossibly high. The computer itself noticed nothing. The experts said, one bit in the memory had flipped by itself, maybe hit by a tiny particle from space. So here is the question of today. How can a computer see, that one bit is wrong?", "1 flipped bit = 4,096 votes too many"))
L.scene("pair", "The idea: nobody stays alone", dict(type="pairbits", acc="bin", dgts="1000011", steps=["0.1", "0.2", "1.1"]),
  "The idea is very simple. Here is the letter C from the ASCII code, seven bits. |Imagine, every one is a person. This letter has three. |And everybody looks for a partner. Two of them are a pair, but one is alone.",
  ("|So we add one more bit, and it comes as the partner. Now nobody is alone. This extra bit is called the parity bit. And because the number of ones is now even, we call it even parity.", "Even parity: nobody stays alone"))
L.scene("pair0", "When everybody has a partner", dict(type="pairbits", acc="bin", dgts="1010011", steps=["0.1", "0.2", "0.3"]),
  ("The next letter is an S. |Four ones. |Two pairs, and nobody is alone. |So the parity bit has nothing to do. It is zero. And that is all, you don't need a formula. Somebody is alone, one. Nobody is alone, zero.", "Somebody alone: 1     nobody alone: 0"))
L.scene("send", "The receiver counts again", dict(type="paritysend", acc="bin", dgts="10111", go="0.1", count="0.2"),
  ("Now we send a word. Four bits, and at the end the parity bit. |They travel through the cable, from the left to the right. |And the receiver does the same as we did, it counts the ones. Four, everybody has a partner. The word is fine.", "Both sides count"))
L.scene("send2", "One bit breaks on the way", dict(type="paritysend", acc="red", dgts="10111", flips=[1], go="0.1", count="0.2"),
  ("The same word again. |But this time, a motor next to the cable disturbs the signal, and one bit flips. |The receiver counts. Five ones, somebody is alone. Error! It does not use this word. It can ask the sender, please, once again.", "Odd number of ones: something broke"))
L.scene("odd", "Odd parity", dict(type="pairbits", acc="oct", dgts="1010011", oddp=True, steps=["0.1", "0.2", "0.3"]),
  ("There is also the opposite, odd parity. Now the number of ones must be odd. |So at the end, exactly one person must stay alone. Here is our letter S again. |Two pairs. |So the parity bit is one, and it stays alone. In odd parity, this is correct.", "Odd parity: exactly one stays alone"))
L.scene("table", "The table in your book", dict(type="partable", acc="dec", steps=["0.1", "0.2"]),
  ("This table is in every book, and please, don't learn it. |Go down, line by line, and ask only, is somebody alone? Zero, one, one, zero. One, zero, zero, one. |And odd parity is always the opposite. One, zero, zero, one. Zero, one, one, zero.", "Don't learn it. Ask: is somebody alone?"))
L.scene("lamp", "How a chip does it", dict(type="lamprun", acc="dec", dgts="1101011", go="0.1", speed=28),
  "A chip does not even count. It works like a lamp with one button, and the lamp is off at the start. We go from the left to the right, and every one presses the button. |On. Off. A zero does nothing. On. Again nothing. Off. And on.",
  ("The lamp is on, so somebody is still alone, and the parity bit is one. No counting, no numbers, only on and off. In the lessons about gates, we build exactly this.", "Every 1 presses the button"))
L.scene("two", "Two mistakes in one word", dict(type="paritysend", acc="red", dgts="10111", flips=[1, 3], go="0.1", count="0.2"),
  ("But what happens, if two bits flip in the same word? |Look, a zero becomes a one, and a one becomes a zero. |Four ones, everybody has a partner. It looks fine, but the word is wrong! So parity finds one mistake, or three, or five. Two or four, it cannot see.", "Two mistakes hide each other"))
L.scene("grid", "Now the card trick", dict(**G, acc="dec", lay="+0.0", extra="0.1", flip="0.2", rowsAt="0.3", colsAt="1.1", found="1.2", lines=[dict(at="0.1", t="every row: even", c="dec", h=0.55), dict(at="0.1", t="every column: even", c="dec", h=0.55, off=20), dict(at="1.2", t="row + column", c="red", h=0.7, off=6), dict(at="1.2", t="= the place", c="red", h=0.7, off=14)]),
  "And there is a second problem. Parity tells you, that one bit is wrong, but not which one. For this, we put the words under each other, like our cards. |Every row gets its own parity card, and every column too. These were the cards I added! |You flip one. |Now I go down the rows, and count the orange cards. Four, everybody has a partner. Then only one, and it is alone! So it is in this row.",
  ("|Now the columns, from the left to the right. Two. Two. Three, this column! |And where the row and the column meet, there is your card. In your book, this is called two dimensional parity. And when you know the place, you can even repair it. Just flip it back.", "Two dimensional parity finds the place"))
L.scene("mem", "Real example 1: the ninth chip", dict(type="ninechips", acc="dec", dgts="010100111", fi=3, ninth="0.1", breaks="1.1", stop="1.2"),
  "This is the memory of the first IBM PC, from nineteen eighty one. One byte has eight bits, so it needs eight chips. But count them, there are nine! |The ninth chip keeps the parity bit of every byte.",
  ("|When one chip gives a wrong bit, the number of ones does not fit any more. |And the computer stops, with this message. Parity check one. That is hard, but honest. Better no answer, than a wrong answer.", "8 chips for the data, 1 chip for the parity"))
L.scene("plane", "Real example 2: the speed of an aeroplane", dict(type="planeword", acc="oct", show="0.1", steps=["0.2", "0.3", "0.4", "1.1"]),
  "|In many airliners, the computers send their numbers to the displays in words of thirty two bits. |Here is one of them. |In the middle, you can read the speed, in BCD. Two, five, zero. |And the first one here is the parity bit. They use odd parity. Seven ones, fine.",
  ("|Now one bit flips, and the five becomes a four. Two hundred and forty, a completely normal speed! Nobody would notice it. But now there are six ones, and six is not odd. So the receiver knows, don't trust this word.", "A wrong number that looks right is the most dangerous one"))
L.scene("raid", "Real example 3: a dead disk", dict(type="disks4", acc="bin", par="0.1", dies="0.2", fix="1.1", speed=70),
  "In a big data centre, disks break every day, and still your photos are safe. Look, three disks with data. |And a fourth one, with the parity of every row. |Now, disk two is dead. All its bits are gone.",
  ("|We put in a new disk, and go down, row by row. Two ones, a pair, so here was a zero. Next row, one is alone, so its partner was here, a one. The same in the third row. And three ones in the last row, so again a one. The disk is back, with every bit!", "The missing bit is the missing partner"),
  ("Why can parity repair it now? Because this time, we know the place. We can see, which disk is dead. This is called RAID five. In a real machine, the parity is spread over all the disks, but the trick is the same.", "RAID 5"))
L.doubts(
  ("what if the parity bit itself breaks?", dict(type="paritysend", acc="red", dgts="10111", flips=[4], go="0.1", count="0.2"),
    ("Then the four data bits are fine, |and only the parity bit is wrong. |The receiver counts three ones, and it says error! It cannot know that the data is fine, so it asks once again. You lose a little time, but you never believe something wrong.", "The parity bit is protected too")),
  ("why do we need odd parity at all?", dict(type="deadwire", acc="oct", cut="0.2", steps=["0.3", "0.4"]),
    ("|A word travels through this cable. Now |somebody cuts it, and only zeros arrive. |Even parity says, zero ones, and zero is an even number. Looks fine! |Odd parity says, there must be at least one. Error! So odd parity also finds a dead cable. And remember, both sides must use the same one.", "Odd parity finds a dead cable")),
  ("it misses two mistakes, so is it useless?", dict(type="rare", acc="dec", steps=["0.2"]),
    ("|Let us say, one bit in a million breaks. Then in a word of nine bits, one mistake happens once in one hundred and eleven thousand words. That is one person in a giant cricket stadium. |But two mistakes in the same word happen once in twenty eight billion words. That is one person on more than three Earths! So one small bit catches almost everything.", "Two at once is very rare")))
L.scene("home", "Your turn", dict(type="quiz", acc="dec", cards=[["1101101, even parity bit?", "bin"], ["odd parity, 101100: fine?", "oct"], ["which card did I flip?", "dec"]], steps=["0.1", "0.2", "0.3"], gridq=True),
  ("Your turn. |Number one. What is the even parity bit of this word? |Number two. We use odd parity, and this word arrives. Is it fine, or broken? And |number three. Nine cards, and the parity cards around them. I flipped one card. Which one? Write your answers in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("The cards can find the place of a mistake, but they need many extra bits. In the next lesson, only three extra bits find the exact place, and repair it. The idea came from an engineer, who was very angry with his computer after a weekend. This is Get Your Roots. See you there.", "Next: Hamming Code"))
L.opening(early=["hook", "vote", "pair", "pair0", "send2", "odd", "plane"])
L.save()
