from lesson import Lesson
L = Lesson(__file__, "de14", "Binary Multiplication and Division", {})
L.scene("hook", "", dict(type="faulty", acc="red", show="0.1", ask="0.2", right="0.3", wrong="1.1", cost="1.2"),
  "In the year 1994, |this was one of the most modern processors in the world. Somebody gave it |a simple division. The correct answer |begins with one point three three three, eight two.",
  "But the chip said |one point three three three, seven three. Wrong. The company had to replace the chips, and this one mistake cost |four hundred and seventy five million dollars. So how does a chip divide? And why did this one fail? Let us find out.")
L.scene("title", "", dict(type="title", n=14, text="Binary Multiplication and Division", size=0.9),
  "Welcome back to Get Your Roots. This is lesson fourteen. |Multiplication and division. And there is good news. In binary, both are easier than in decimal.")
L.scene("times", "What does times mean?", dict(type="ballrows", acc="bin", a=5, steps=["0.1", "0.2", "0.3"], res="0.4", bin="101 × 11 = 1111", binAt="1.1"),
  "What does five times three mean? |Five balls. |And again five. |And again five. So it means, the same thing again and again. |Fifteen.",
  "In binary, it is |one zero one, times one one. But nobody wants to add the same number a hundred times. So we need a better way.")
L.scene("stamp", "Times one, times zero", dict(type="stamp", acc="bin", n="1011", show="0.1", one="0.2", zero="0.3"),
  ("In decimal, you had to learn a big table. Seven times eight, nine times six. In binary, there is no table, because there are only two digits. Take |any number. |Times one, you get a copy. |Times zero, you get nothing. That is all. There is nothing more to learn.", "× 1 = copy,   × 0 = nothing"))
L.scene("shift", "Times two: one step to the left", dict(type="slide", acc="bin", n="101", show="0.1", places=6, moves=[dict(at="1.1", d=1, t="× 2"), dict(at="1.2", d=1, t="× 2")]),
  "And now the second small idea. Here is |the number five. Four, and one. What happens, if we move every ball one place to the left?",
  ("|The four becomes an eight. The one becomes a two. So everything is doubled. Ten. |Once more. Twenty. So in binary, times two means, move everything one step to the left, and write a zero at the end. In decimal, you do the same thing with times ten.", "One step to the left = × 2"))
L.scene("ex1", "Example 1: 1101 × 11", dict(type="mult", acc="bin", a="1101", b="11", show="0.1", steps=["1.1", "1.2"], add="2.1", check="2.2"),
  "With these two ideas, you can multiply everything. |Thirteen times three. We look at the lower number, and we start on the right side.",
  "|The first digit is a one. So we write a copy of the upper number. |The next digit is also a one. So again, a copy. But this one stands in the place of two. So the copy moves one step to the left.",
  ("Now |add the two rows, as you learned it in the last lesson. One zero zero one one one. |Thirteen times three is thirty nine. Correct.", "Copy, move, add"))
L.scene("ex2", "Example 2: 11011 × 110", dict(type="mult", acc="bin", a="11011", b="110", show="0.1", steps=["1.1", "1.2", "1.3"], add="2.1", check="2.2"),
  "Now with a zero inside. |Twenty seven times six.",
  "Again from the right. |Zero. We write nothing, only zeros. Many people leave this row out. |Next, a one. A copy, one step to the left. |And another one. A copy, two steps to the left.",
  ("|Add them. And we get |one hundred and sixty two. So look, what a multiplication really is. Copies, steps to the left, and one addition.", "A zero gives an empty row"))
L.scene("ex3", "Example 3: with a point", dict(type="mult", acc="bin", a="101.01", b="110", show="0.1", away="0.2", steps=["1.1", "1.2", "1.3"], add="1.4", point="2.1", check="2.2"),
  "And with a point? |Five and a quarter, times six. The trick is, |forget the point. Only remember, how many digits stand behind it. Here, two.",
  "Now multiply as before. |Nothing. |A copy, one step. |A copy, two steps. |And add.",
  ("In the end, count |two digits from the right, and put the point back. One one one one one, point one zero. |Thirty one and a half. If both numbers have a point, you count the digits of both.", "Count the digits after the point"))
L.scene("fit", "Dividing: does it fit?", dict(type="div", acc="oct", a="110011", b="11", show="0.1", guess="0.2", yesno="0.3", steps=["1.1", "1.2", "1.3", "1.4", "1.5"], res="2.1"),
  "Now division. |Fifty one, divided by three. In decimal, |you have to guess at every step. Does it fit six times? Seven times? In binary, there is only one question. |Does it fit, yes or no? And now we start on the left side, with the biggest places.",
  ("|One one in one one? Yes. Write a one, and take it away. Nothing is left. |Bring down the next digit, a zero. Does it fit? No. Write a zero. |Next digit, again a zero. No. Zero. |Next digit, a one. Still too small. Zero. |And the last digit. One one. Yes. Write a one, and take it away.", "Yes = 1,   no = 0"),
  "One zero zero zero one. |Fifty one, divided by three, is seventeen. And nothing is left.")
L.scene("ex5", "Example 5: 101101 ÷ 110", dict(type="div", acc="oct", a="101101", b="110", show="0.1", steps=["1.1", "1.2", "2.1", "2.2"], res="3.1"),
  "Let us do a harder one. |Forty five, divided by six. The six has three digits, so we begin with the first three digits.",
  "|One one zero in one zero one? No. It is too small. Write a zero. |Take one more digit. One zero one one. Yes, now it fits. Write a one, and subtract. Eleven minus six, five is left.",
  "|Bring down the zero. One zero one zero. It fits. Write a one, and subtract. Four is left. |Bring down the one. One zero zero one. It fits again. Write a one, and subtract.",
  ("No more digits. So |the answer is seven, and three is left. We call it the remainder. And you can check it. Seven times six is forty two, plus three, is forty five.", "Bring down, ask, subtract, repeat"))
L.scene("half", "The fast way: divide by two", dict(type="slide", acc="oct", n="11011", show="0.1", places=6, moves=[dict(at="0.2", d=-1, t="÷ 2")], rest="1 is left", restAt="1.1"),
  "And if you divide by two, you do not have to calculate at all. |Twenty seven. Times two was one step to the left. So divided by two is |one step to the right.",
  ("Thirteen. And |the ball that falls out is the remainder. Divided by four? Two steps. Divided by eight? Three steps. A chip can do this in one moment, and this is why programmers love the numbers two, four, eight, and sixteen.", "One step to the right = ÷ 2"))
L.scene("egypt", "Real example 1: the old trick from Egypt", dict(type="scribe", acc="dec", b=24, show="0.1", steps=["1.1", "1.2", "1.3", "1.4"], use=[0, 2, 3], mark="2.1", sum="2.2", bits="3.1"),
  "Now something that surprised me, too. |More than three thousand five hundred years ago, people in Egypt had to multiply. They did not learn any table. They could only do one thing. Double.",
  "Let us do thirteen times twenty four, their way. |One times twenty four. |Double both sides. Two, forty eight. |Double. Four, ninety six. |Double. Eight, one hundred and ninety two.",
  "And now they looked, which numbers on the left make thirteen. |Eight, four, and one. So they took only these rows, and added the right side. |Three hundred and twelve. Correct.",
  ("But look at the rows. |Taken, taken, not taken, taken. One one zero one. This is thirteen in binary. So these people used the same method as the chip in your phone. They only did not have a name for it.", "13 = 1101: the same method as a chip"))
L.scene("night", "Real example 2: a photo in the dark", dict(type="night", acc="bin", first="0.1", all="1.1", sum="1.2", div="2.1"),
  "You take a photo at night. |And it looks like this. Every point is a little bit wrong, sometimes too bright, sometimes too dark. But your phone has a night mode, and then the photo is clean. How?",
  "It takes |many photos, one after the other. Let us say eight. In every photo, the mistakes are at other places. Now the phone |adds the same point of all eight photos. Eight hundred.",
  ("And then it needs the average. So it divides by eight. |Three steps to the right, and the last three digits are gone. One hundred. Too bright and too dark cancel each other, and the picture is clean. Real phones also move the photos first, because your hand is never still.", "Add 8 photos, then 3 steps to the right"))
L.scene("why", "Real example 3: why this chip failed", dict(type="faulty", acc="red", show="+0.0", slow="0.1", fast="0.2", table="1.1", holes2="1.2", cost="1.3"),
  "Now back to the expensive mistake. Our method finds |one digit at every step. Yes or no. This is safe, but it needs many steps. So the engineers wanted to be faster. Their chip finds |two digits at once.",
  ("For this, it does not calculate. It looks into |a big table inside the chip. One thousand and sixty six places with ready answers. And |five of them were empty. Most divisions never touched these five places. That is why nobody saw it at first. But if a division came to one of them, the answer was wrong. Five empty places, |and four hundred and seventy five million dollars.", "Fast, but 5 answers were missing"))
L.doubts(
  ("why does every row move one step to the left?", dict(type="slide", acc="dec", n="1101", show="+0.0", places=6, moves=[dict(at="0.1", d=1, t="× 2,  because this 1 stands in the place of 2")]),
    ("Now the doubts. Take thirteen times three again. Three is two plus one. So we need thirteen one time, and thirteen two times. The first copy is thirteen, one time. That is easy. And |the second copy must be thirteen times two. And times two means, one step to the left. So the step is not only a rule for writing. It makes the row two times bigger.", "The step makes the row 2 times bigger")),
  ("why can I not divide by zero?", dict(type="nozero", acc="dec", take=["0.1", "0.2", "0.3"], zero="1.1"),
    "To divide means, how often can I take it away? Six divided by two. Take two away. |One time. |Two times. |Three times. Now nothing is left. So the answer is three.",
    ("And now divide by zero. |Take zero away. Still six. Again. Still six. You can do this for the rest of your life, and it never ends. So there is no answer. This is why a computer stops, and shows an error.", "It never ends, so there is no answer")),
  ("how many places does the answer need?", dict(type="room", acc="dec", a="1111", prod="11100001", da="15 × 15", dp="225", dec="0.1", res="0.2", boxes="0.3"),
    ("Take the biggest numbers with four places. |Fifteen times fifteen. |Two hundred and twenty five. And this needs eight places. So the rule is simple. |Four places, plus four places, is eight places. If you multiply two numbers with eight bits, you need sixteen bits for the answer. If you forget this, the big digits get lost, like in the old game.", "Places of the answer = places of both together")))
L.scene("home", "Your turn", dict(type="week", acc="dec", steps=["0.1", "0.2", "0.3"], jump="0.4"),
  ("Your turn. |Number one. One zero one one, times one one zero. |Number two. One zero zero zero one one, divided by one zero one. And |number three. Today is Monday. Which day is it |in one hundred days? Here is a hint. A week has seven days, and you only need the remainder. Write your answers in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("In the next lesson, we calculate with octal numbers. And you will see, you know the method already. This is Get Your Roots. See you there.", "Next: Octal Arithmetic"))
L.opening(early=["hook", "times", "stamp", "shift", "ex1", "ex2", "ex3", "fit", "ex5", "half", "egypt", "night"])
L.save()
