from lesson import Lesson
L = Lesson(__file__, "de15", "Octal Arithmetic", {})
L.scene("hook", "", dict(type="coins8", acc="oct", op="+", a=[3, 5], b=[2, 6], big="+0.0", cut="0.1", show="1.1", second="1.2", gather="1.3"),
  "Three hundred years ago, sailors and pirates paid with this silver coin. One coin had the value of eight small ones. That is why people called it a piece of eight. And if they needed change, some of them simply |cut it into eight parts.",
  "Now a pirate has |three coins and five pieces. And he finds |two coins and six pieces more. |How much does he have now? He probably did not know it, but he had to calculate in octal.")
L.scene("title", "", dict(type="title", n=15, text="Octal Arithmetic", size=1.15),
  "Welcome back to Get Your Roots. This is lesson fifteen. |Add, subtract, multiply and divide with octal numbers. You already know the method. Only one number is different.")
L.scene("idea", "Eight pieces make one coin", dict(type="coins8", acc="oct", op="+", a=[3, 5], b=[2, 6], show="+0.0", gather="0.1", make="1.1", res="1.2"),
  "Let us help the pirate. First, |put everything together. We have five coins, and eleven pieces.",
  ("But eleven pieces are too many. |Eight of them make one full coin. So now there are six coins, and three pieces stay. |In octal, three five, plus two six, is six three. That is the whole secret. In decimal, you carry when you reach ten. In octal, you carry when you reach eight.", "Reach 8 → carry 1"))
L.scene("ex1", "Example 1: 315 + 222", dict(type="column", acc="oct", op="+", base=8, easy=True, rows=["315", "222"], show="0.1", steps=["0.2", "0.3", "0.4"], check="1.1", dec=True),
  "First an easy one. |Three one five, plus two two two. We start on the right side. |Five plus two, seven. Seven is still smaller than eight, so we write it. |One plus two, three. |Three plus two, five.",
  ("Five three seven. No column reached eight, so there was no carry. And |the check in decimal is correct, too.", "Smaller than 8: just write it"))
L.scene("ex2", "Example 2: 372 + 716", dict(type="column", acc="oct", op="+", base=8, easy=True, rows=["372", "716"], show="0.1", steps=["1.1", "1.2", "1.3", "1.4"], check="2.1", dec=True),
  "Now with a carry. |Three seven two, plus seven one six. And here is my easy way. Add as you always do, in normal numbers. Then ask only one question. Is there an eight inside?",
  "|Two plus six is eight. That is one eight, and nothing is left. Write zero, carry one. |Seven, plus one, plus the carry, is nine. One eight, and one is left. Write one, carry one. |Three, plus seven, plus the carry, is eleven. One eight, and three. |And the last carry is one.",
  ("One three one zero. |In decimal, it is two hundred and fifty, plus four hundred and sixty two. Seven hundred and twelve. It fits.", "Add normally, then take out the 8"))
L.scene("break", "Taking away: open a coin", dict(type="coins8", acc="oct", op="-", a=[4, 2], b=[1, 5], show="0.1", want="0.2", open="1.1", takeP="1.2", takeC="1.3", res="1.4"),
  "Now the pirate has to pay. He has |four coins and two pieces. And he must give away |one coin and five pieces. But he has only two pieces. So what does he do?",
  ("He |opens one coin, and gets eight pieces. Eight, plus the two that he had, that is ten. |Take five away. Five stay. |Then one coin goes. And two coins stay. |Two five. So a borrow in octal is always worth eight.", "Borrow 1 = 8 pieces"))
L.scene("ex3", "Example 3: 317 − 125", dict(type="column", acc="oct", op="-", base=8, easy=True, rows=["317", "125"], show="0.1", steps=["1.1", "1.2", "1.3"], check="2.1", dec=True),
  "The same with digits. |Three one seven, minus one two five.",
  "|Seven minus five, two. Next column. |One minus two does not work. So we open one from the left. Eight, plus the one, is nine. And nine minus two is seven. In the last column, the three is now |a two. Two minus one, one.",
  ("One seven two. |Two hundred and seven, minus eighty five, is one hundred and twenty two. Correct.", "8 + 1 = 9,   9 − 2 = 7"))
L.scene("ex4", "Example 4: 1000 − 246, without a borrow", dict(type="column", acc="oct", op="-", base=8, easy=True, rows=["777", "245"], head="1000 − 246", headAt="0.1", show="0.2", steps=["1.1", "1.2", "1.3"], check="1.4", dec=True),
  "And do you remember the trick from lesson thirteen? |One zero zero zero, minus two four six. So many zeros. So take one away from both numbers. The number before one thousand is, in octal, seven seven seven. |So we write seven seven seven, minus two four five.",
  ("|Seven minus five, two. |Seven minus four, three. |Seven minus two, five. No borrow at all. |Five three two. This trick works in every number system.", "1000 − 246 = 777 − 245"))
L.scene("ex5", "Example 5: 375 × 5", dict(type="digmult", acc="oct", base=8, a="375", b="5", show="0.1", steps=["1.1", "1.2", "1.3"], check="2.1"),
  "Now multiply. |Three seven five, times five. Again, we calculate in normal numbers, and then we take out the eights. Only now, there can be more than one eight inside.",
  "|Five times five is twenty five. How many eights are inside? Three. And one is left. Write one, carry three. |Seven times five is thirty five, plus three, is thirty eight. Four eights are thirty two, and six is left. Write six, carry four. |Three times five is fifteen, plus four, is nineteen. Two eights, and three is left. Write three. And the two goes to the front.",
  ("Two three six one. |In decimal, two hundred and fifty three, times five. It fits.", "Write what is left, carry the eights"))
L.scene("ex6", "Example 6: 624 × 25", dict(type="mult", acc="oct", base=8, a="624", b="25", show="0.1", steps=["1.1", "1.2"], add="1.3", check="1.4"),
  "With two digits, it is the same as in decimal. |Six two four, times two five. One row for every digit, and every new row moves one step to the left.",
  ("First |times five. Three seven six four. Then |times two, one step to the left. One four five zero. |Add both rows in octal. Two zero four four four. |In decimal, four hundred and four, times twenty one. Correct.", "One row for every digit"))
L.scene("ex7", "Example 7: 1275 ÷ 3", dict(type="div", acc="oct", base=8, a="1275", b="3", show="0.1", steps=["0.2", "1.1", "1.2", "1.3"], res="2.1"),
  "And divide. |One two seven five, divided by three. We start on the left side. |Three does not fit into one. So we take one more digit.",
  "|One two in octal is ten. Three fits three times, that is nine. One is left. |Bring down the seven. One seven in octal is fifteen. Three fits exactly five times. Nothing is left. |Bring down the five. It fits one time. Two is left.",
  ("Three five one, |and the remainder is two. The only thing that you must not forget. One two is not twelve here. It is ten.", "12 in octal is ten"))
L.scene("via", "The way of the machine: through binary", dict(type="via", acc="bin", base=8, op="+", a="75", b="14", show="0.1", conv="0.2", calc="1.1", back="1.2"),
  "But how does a computer do it? It does not know the digit seven. Take |seven five, plus one four. Every octal digit is |exactly three bits. This is what you learned in lesson four.",
  ("Now |add in binary, as always. One, zero, zero, one, zero, zero, one. And then |make groups of three again, from the right. One one one. That is the answer. You can also use this way in the exam, for every operation. It is longer, but you need only zeros and ones.", "Octal → binary → calculate → octal"))
L.scene("shares", "Real example 1: two hundred years of eighths", dict(type="prices", acc="dec", show="0.1", dollar="0.2", years="0.3", a1="1.1", b1="1.2", res="1.3", octal="2.1"),
  "The silver coin did something, that nobody expected. When |the stock exchange in New York began, people knew this coin very well. So they gave the prices in |eighths of a dollar. And they did it for |two hundred years, until 1997.",
  "One share cost |three dollars and five eighths. Another one |two dollars and six eighths. Together, eleven eighths. So eight of them become a dollar. |Six dollars and three eighths.",
  ("Do you see it? It is exactly the calculation of our pirate. |And with a point, it is octal. Three point five, plus two point six, is six point three.", "The digit after the point counts eighths"))
L.scene("chess", "Real example 2: how a computer moves a knight", dict(type="chess", acc="oct", show="0.1", label="0.2", moves=[dict(kind="N", show="1.1", at="1.2", **{"from": 1}, d=17, text="2 rows up, 1 to the right"), dict(kind="R", show="2.1", at="2.2", **{"from": 31}, d=1, bad=True, text="it left the board", textAt="2.3")]),
  "A chess board has |eight rows and eight columns. So many chess programs give every square |an octal number. The first digit is the row, the second digit is the column. We start to count at zero.",
  "|This knight stands on zero one. It jumps two rows up, and one column to the right. For the computer, this is only one addition. |Plus two one. And it lands on two two. The same number works for every knight, on every square.",
  ("And now something nice. |This rook stands on three seven, at the right edge. It wants to go |one step to the right. Three seven, plus one, is four zero. |A carry. And the carry means, it fell off the board, and came back in the next row. So the program knows, this move is not allowed.", "A carry = over the edge"))
L.scene("hands", "Real example 3: people who count in eights", dict(type="hands8", acc="dec", show="0.1", count="1.1", res="1.2"),
  "We count in ten, because we have ten fingers. But the Yuki people in California had another idea. |They did not count the fingers. They counted the gaps between them.",
  ("|One, two, three, four on the first hand. Five, six, seven, eight on the second hand. |And so eight was their round number, as ten is ours. So octal is not a strange idea from computer engineers. It is only another way to look at your hands.", "Fingers: 10.   Gaps: 8."))
L.doubts(
  ("seven plus one is eight. Why do we write one zero?", dict(type="trays", acc="dec", base=8, show="+0.0", places=["64", "8", "1"], start=[0, 0, 7], ev=[dict(at="0.1", do="add", i=2), dict(at="0.2", do="fuse", i=2)], note="7 + 1 = 10", noteAt="0.3"),
    ("Now the doubts. Here are seven balls. |One more. Eight balls. Nobody says, that this is wrong. But the digit eight does not exist in octal. So |these eight balls become one ball in the place of eight. |One, zero. It is still the same quantity. Only the writing is different.", "10 in octal = eight")),
  ("how do I know that my answer is right?", dict(type="sevens", acc="dec", rows=["372", "716", "1310"], show="+0.0", steps=["0.1", "0.2", "0.3"], same="0.4", text="5 + 0 = 5"),
    ("You can calculate again in decimal. But there is a faster check. Add the digits of every number, and throw away every seven. Three plus seven plus two is |twelve. Without the seven, five. The second one is |fourteen. That is two sevens. Nothing stays. And the answer? |Five. |Five plus zero is five. It fits. If it does not fit, there is a mistake for sure. If it fits, your answer is most probably right.", "Octal: throw away sevens")))
L.scene("home", "Your turn", dict(type="quiz", acc="oct", cards=[["56 + 27 = ?", "bin"], ["52 − 25 = ?", "oct"], ["22 + 21 = ?", "dec"]], steps=["0.1", "0.2", "0.3"], chess=True),
  ("Your turn. All numbers are octal. |Number one. Five six, plus two seven. |Number two. Five two, minus two five. And |number three. A knight stands on the square two two. It jumps two rows up, and one column to the right. Where does it land? Write your answers in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("In the next lesson, we do the same with hexadecimal numbers. There, a carry is worth sixteen. This is Get Your Roots. See you there.", "Next: Hexadecimal Arithmetic"))
L.opening(early=["ex1", "ex2", "break", "ex3", "ex4", "ex5", "ex6", "ex7", "via", "shares", "chess", "hands"])
L.save()
