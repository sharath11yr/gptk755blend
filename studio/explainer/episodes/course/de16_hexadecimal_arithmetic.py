from lesson import Lesson
L = Lesson(__file__, "de16", "Hexadecimal Arithmetic", {})
L.ep["letterA"] = True
L.scene("hook", "", dict(type="emoji", acc="hex", letters="IN", show="0.1", nums="1.1"),
  "You send |the flag of India to a friend. But your phone does not send a picture. It does not send orange, white and green.",
  "It sends |two numbers. Only these two. And your friend sees the flag. Where do these numbers come from? One short addition. But it is an addition in hexadecimal.")
L.scene("title", "", dict(type="title", n=16, text="Hexadecimal Arithmetic", size=1.0),
  "Welcome back to Get Your Roots. This is lesson sixteen. |Add, subtract, multiply and divide with hexadecimal numbers. You know the method from the last lesson. Now a carry is worth sixteen.")
L.scene("idea", "Fill up to sixteen", dict(type="fill16", acc="hex", a=9, b=13, show="0.1", give="1.1", full="1.2", res="1.3"),
  "Nine plus D. That looks strange, a number plus a letter. But the letter is only a short name. |D means thirteen. So here are nine balls, and here are thirteen. Every tray has sixteen places.",
  ("Now fill up the right tray. It needs three more. |So the nine gives three. |Now the right tray is full. Sixteen, that is one carry. And six are left. |One six. You did not need any table. Fill up to sixteen, and look at what is left.", "Reach 16 → carry 1"))
L.scene("ex1", "Example 1: 5A + BF", dict(type="column", acc="hex", op="+", base=16, easy=True, rows=["5A", "BF"], show="0.1", steps=["1.1", "1.2", "1.3"], check="2.1", dec=True),
  "Now with digits. |Five A, plus B F. We start on the right side. And we use the same easy way as before. Add in normal numbers. Then ask, is there a sixteen inside?",
  "|A is ten, F is fifteen. Together twenty five. That is one sixteen, and nine is left. Write nine, carry one. |Five, plus eleven, plus the carry, is seventeen. One sixteen, and one is left. Write one, carry one. |And the last carry is one.",
  ("One one nine. |In decimal, ninety plus one hundred and ninety one, is two hundred and eighty one. Correct.", "Add normally, then take out the 16"))
L.scene("ex2", "Example 2: ABC + 2A9", dict(type="column", acc="hex", op="+", base=16, easy=True, rows=["ABC", "2A9"], show="0.1", steps=["0.2", "0.3", "1.1"], check="1.2", dec=True),
  "A bigger one. |A B C, plus two A nine. |Twelve plus nine is twenty one. One sixteen, and five. |Eleven, plus ten, plus one, is twenty two. One sixteen, and six.",
  ("And now be careful. |Ten, plus two, plus one, is thirteen. Thirteen is smaller than sixteen, so there is no carry. But we also do not write one three. We write D. |The answer is D six five.", "10 to 15: write the letter"))
L.scene("ex3", "Example 3: BC5 − 1DA", dict(type="column", acc="hex", op="-", base=16, easy=True, rows=["BC5", "1DA"], show="0.1", steps=["1.1", "1.2", "1.3"], check="2.1", dec=True),
  "Taking away. |B C five, minus one D A. A borrow is one from the next place. And now you know, how much it is worth here. Sixteen.",
  "|Five minus ten does not work. So we borrow. Sixteen plus five is twenty one. Minus ten, is eleven. That is B. |The C was twelve, but it gave one away. So eleven. Minus thirteen does not work. Borrow again. Sixteen plus eleven is twenty seven. Minus thirteen, is fourteen. That is E. |And the B is now a ten. Ten minus one, nine.",
  ("Nine E B. |Three thousand and thirteen, minus four hundred and seventy four. It fits.", "Borrow 1 = 16"))
L.scene("ex4", "Example 4: 1000 − 2A9, without a borrow", dict(type="column", acc="hex", op="-", base=16, easy=True, rows=["FFF", "2A8"], head="1000 − 2A9", headAt="0.1", show="0.2", steps=["1.1", "1.2", "1.3"], check="1.4", dec=True),
  "And our trick for the zeros? It works here, too. |One zero zero zero, minus two A nine. Take one away from both numbers. The number before one thousand is F F F. |So we write F F F, minus two A eight.",
  ("|Fifteen minus eight, seven. |Fifteen minus ten, five. |Fifteen minus two, thirteen, that is D. |D five seven. And no borrow at all. F is the biggest digit, so you can always take something away from it.", "1000 − 2A9 = FFF − 2A8"))
L.scene("ex5", "Example 5: A19 × B", dict(type="digmult", acc="hex", base=16, a="A19", b="B", show="0.1", steps=["1.1", "1.2", "1.3"], check="2.1"),
  "Multiply. |A one nine, times B. B is eleven. So we multiply by eleven, as always, and then we take out the sixteens.",
  "|Nine times eleven is ninety nine. Six sixteens are ninety six. Three is left. Write three, carry six. |One times eleven is eleven, plus six, is seventeen. One sixteen, and one. |Ten times eleven is one hundred and ten, plus one, is one hundred and eleven. Six sixteens again, and fifteen is left. Fifteen is F. And the six goes to the front.",
  ("Six F one three. |In decimal, two thousand five hundred and eighty five, times eleven. Correct.", "Write what is left, carry the sixteens"))
L.scene("ex6", "Example 6: ABC × 29", dict(type="mult", acc="hex", base=16, a="ABC", b="29", show="0.1", steps=["0.2", "1.1"], add="1.2", check="1.3"),
  "And with two digits. |A B C, times two nine. One row for every digit. |First times nine. Six zero nine C.",
  ("Then |times two, one step to the left. One five seven eight. |Add both rows. One B eight one C. |And in decimal, it is two thousand seven hundred and forty eight, times forty one. It fits.", "Every new row: one step to the left"))
L.scene("ex7", "Example 7: 1AC ÷ A", dict(type="div", acc="hex", base=16, a="1AC", b="A", show="0.1", steps=["0.2", "1.1", "1.2"], res="2.1"),
  "Divide. |One A C, divided by A. We start on the left side, and we divide by ten. |Ten does not fit into one. So we take the next digit.",
  "|One A is sixteen plus ten, that is twenty six. Ten fits two times. Six is left. |Bring down the C. Six C is six sixteens, plus twelve. One hundred and eight. Ten fits ten times. And ten times is one digit here. A. Eight is left.",
  ("Two A, |and the remainder is eight. So a digit of the answer can be a letter, too.", "Ten times = one digit: A"))
L.scene("via", "The way of the machine: through binary", dict(type="via", acc="bin", base=16, op="+", a="A5C", b="CCD", show="0.1", conv="0.2", calc="1.1", back="1.2"),
  "And the computer? It does not see any letters. |A five C, plus C C D. Every digit is |exactly four bits.",
  ("|Add in binary. And then |make groups of four, from the right. One, seven, two, nine. If you know the story of Ramanujan and the taxi, be careful. This is not his number. This is hexadecimal. In decimal, it is five thousand nine hundred and twenty nine.", "Hex → binary → calculate → hex"))
L.scene("emoji", "Real example 1: a flag is an addition", dict(type="emoji", acc="hex", letters="IN", show="+0.0", open="+0.2", nums="0.1", alpha="0.2", first="1.1", second="1.2"),
  "Back to the flag. Every country has a short code with two letters. |India is I N. And there is a row of special letters, only for flags. |It starts with A, at the number one F one E six.",
  "Now count. From A to I, there are |eight steps. E six plus eight. Six plus eight is fourteen, that is E. So the first number ends with E E. From A to N, there are |thirteen steps, that is D. Six plus thirteen is nineteen. One sixteen, and three. So the second number ends with F three.",
  "Your friend's phone sees these two numbers together, and draws the flag. If a phone does not know a flag, it shows only the two letters. So the next time you see I N in small boxes, you know why.")
L.scene("upload", "Real example 2: is this program correct?", dict(type="upload", acc="dec", show="0.1", lineUp="0.2", sumUp="1.1", err="2.1", again="2.2"),
  "You wrote a program for |a small board, and you want to bring it into the chip. On the way, it is often saved in a file with hexadecimal numbers. |This is one line of such a file. The last number in the line does nothing in your program. It is there only for one job. It checks the others.",
  "|Add all numbers of the line. Zero three, plus thirty, plus zero two, and so on. Look only at the last two digits. |Zero zero. This is always so, in every correct line. The last number was chosen, so that it comes out.",
  ("Now |one digit is wrong. Three three became three seven. Nobody would see that. |But add again. Zero four. Not zero zero. So the computer knows, this line is broken, and it does not use it. One small addition protects your program.", "Correct line: the sum ends with 00"))
L.scene("bag", "Real example 3: where is your sword?", dict(type="bag", acc="oct", show="0.1", count="0.2", begin="1.1", need="1.2", jump="2.1", res="2.2"),
  "In a game, you carry |a bag with things. A shield, a potion, a key, a sword. For the game, these are only places in the memory. And it |counts them, beginning with zero. So the sword is number three.",
  "The bag begins at the address |two zero zero zero. And every thing needs |one eight bytes, in hexadecimal. That is twenty four.",
  ("So where is the sword? |Three times one eight. Three times eight is twenty four. One sixteen, and eight. So four eight. |Plus two thousand, is two zero four eight. The game does not search. It calculates, and jumps directly to the place. That is why the bag opens at once, no matter how much is in it.", "Start + number × size"))
L.doubts(
  ("do I need a new multiplication table?", dict(type="digmult", acc="dec", base=16, a="D", b="7", show="+0.0", steps=["0.1"], check="0.4"),
    ("Now the doubts. D times seven. Many students think, that they must learn a new table with sixteen rows. No. You already know everything. |Thirteen times seven is ninety one. How many sixteens are inside? Five, that is eighty. And eleven is left. Eleven is B. So |five B. The old table, and one question. That is enough. |Always the same way. |Ninety one.", "Your normal table is enough")),
  ("is A the same as one zero?", dict(type="trays", acc="dec", base=16, show="+0.0", places=["256", "16", "1"], start=[0, 0, 10], ev=[dict(at="0.2", do="add", i=2, n=6), dict(at="0.3", do="fuse", i=2)], note="A = ten,   10 = sixteen", noteAt="0.4"),
    ("Look at the balls. Here are |ten. We have one digit for them, A. Now |six more. Sixteen balls. There is no digit for that. So |they become one ball in the next place. One, zero. |So A is ten. And one zero, in hexadecimal, is sixteen. Read it as one zero, not as ten. Then you will never mix them.", "Read it: one, zero")),
  ("how can I check my answer fast?", dict(type="sevens", acc="dec", base=16, rows=["5A", "BF", "119"], show="+0.0", steps=["0.1", "0.2", "0.3"], same="0.4", text="0 + 11 = 11"),
    ("In octal, you threw away every seven. Here, throw away every fifteen. |Five plus ten is fifteen. Nothing stays. |Eleven plus fifteen is twenty six. Without the fifteen, eleven. And the answer? |One, one, nine. Eleven. |Zero plus eleven is eleven. It fits. If it does not fit, there is a mistake for sure. If it fits, your answer is most probably right.", "Hexadecimal: throw away fifteens")))
L.scene("home", "Your turn", dict(type="quiz", acc="hex", cards=[["3E + 2B = ?", "bin"], ["A29 ÷ 5 = ?", "oct"], ["J = 1F1E6 + ?", "dec"]], steps=["0.1", "0.2", "0.3"], flag=True),
  ("Your turn. All numbers are hexadecimal. |Number one. Three E, plus two B. |Number two. A two nine, divided by five. And |number three. The flag of Japan has the letters J and P. The A has the number one F one E six. What are the two numbers of this flag? Write them in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("In the next lesson, something surprising. A computer can take away, by adding. This is Get Your Roots. See you there.", "Next: 1's and 2's Complement"))
L.opening(early=["idea", "ex1", "ex2", "ex3", "ex4", "ex5", "ex6", "ex7", "via", "upload", "bag"])
L.save()
