from lesson import Lesson
L = Lesson(__file__, "de13", "Binary Addition and Subtraction", {})
L.scene("hook", "", dict(type="arcade", acc="dec", level="0.2", breaks="1.1"),
  "This old game has |no end. You finish a level, and the next one comes. |Two hundred and fifty five levels, and everything is fine.",
  "But in level two hundred and fifty six, |half of the screen breaks. Nobody planned this. The reason is one very small addition. Something, plus one. Today you will learn this addition. And then you will find the mistake yourself.")
L.scene("title", "", dict(type="title", n=13, text="Binary Addition and Subtraction", size=0.95),
  "Welcome back to Get Your Roots. This is lesson thirteen. |How does a machine add and subtract, with only ones and zeros?")
L.scene("idea", "Adding means putting together", dict(type="trays", acc="bin", show="0.1", places=["4", "2", "1"], start=[0, 0, 0],
    ev=[dict(at="0.2", do="add", i=2), dict(at="0.3", do="add", i=2), dict(at="1.2", do="fuse", i=2)], note="1 + 1 = 10", noteAt="1.3"),
  "Forget the rules for a moment. We only use balls. |Here are three trays. A ball in the right tray is worth one. In the middle, two. On the left, four. Now put |one ball into the right tray. And |one more.",
  ("Two balls. But the digit below shows red, because in binary, a two |does not exist. So what can we do? |Two balls of one are the same as one ball of two. So they become one ball, and it moves one tray to the left. Now read the digits. |One, zero. So one plus one is one zero. This is the number two. And you did not have to learn anything by heart.", "Two of the same → one in the next place"))
L.scene("three", "One, plus one, plus one", dict(type="trays", acc="bin", show="0.1", places=["4", "2", "1"], start=[0, 0, 0],
    ev=[dict(at="0.2", do="add", i=2, n=3), dict(at="0.3", do="fuse", i=2)], note="1 + 1 + 1 = 11", noteAt="0.4"),
  ("And if |there are three? |One, two, three balls. |Two of them go together, and move to the left. And one ball stays. |One, one. That is three. The ball that moves to the left has a name. It is called the carry.", "Carry = what moves to the next place"))
L.scene("rules", "All rules on one picture", dict(type="sums4", acc="bin", steps=["0.1", "0.2", "0.3", "0.4"], tip="1.1"),
  "In your book, you find these rules in a table. |Nothing plus nothing is zero. |Zero plus one is one. And one plus zero is the same. |One plus one is zero, carry one. And |three ones are one, carry one.",
  ("But you need only one sentence. |Every pair moves to the left, and what is left, you write down.", "Every pair moves left, the rest you write"))
L.scene("ex1", "Example 1: 1101 + 1110", dict(type="column", acc="bin", op="+", rows=["1101", "1110"], show="0.1", steps=["1.1", "1.2", "1.3", "1.4", "1.5"], check="2.1", dec=True),
  "Now with bigger numbers. |One one zero one, plus one one one zero. We write them exactly below each other. And we start on the right side, with the smallest place, and we go to the left.",
  "First column. |One and zero. One. Second column. |Zero and one. One. Third column. |One and one. That is a pair. So we write zero, and the carry goes to the next column. Fourth column. |One, and one, and the carry. Three ones. We write one, and again one carry goes to the left. There, |it is alone. So we write one.",
  ("Is it correct? |Thirteen plus fourteen is twenty seven. And one one zero one one is also twenty seven.", "Start on the right, go to the left"))
L.scene("ex2", "Example 2: different lengths", dict(type="column", acc="bin", op="+", rows=["1010", "11011"], show="0.1", steps=["1.1", "1.2", "1.3", "1.4", "1.5", "1.6"], check="2.1", dec=True),
  "What if one number is longer? |One zero one zero, plus one one zero one one. Nothing changes. Only the right side has to be in one line. The empty place on the left is a zero.",
  "|Zero and one is one. |One and one, a pair. Zero, carry one. |Only the carry. One. |One and one, a pair. Zero, carry one. |One and the carry, again a pair. Zero, carry one. |And the last carry is one.",
  ("|Ten plus twenty seven is thirty seven. Correct.", "Line up the right side"))
L.scene("ex3", "Example 3: with a point", dict(type="column", acc="bin", op="+", rows=["10.1", "1.11"], show="0.1", steps=["1.1", "1.2", "1.3", "1.4", "1.5"], check="2.1", dec=True),
  "And with a point? |One zero point one, plus one point one one. Now the points have to be in one line. If a place at the end is empty, write a zero. Then everything is the same as before.",
  "|Zero and one. One. |One and one, a pair. Zero, carry one. The carry jumps over the point, and nothing special happens. |Zero, one, and the carry. A pair. Zero, carry one. |One and the carry. Zero, carry one. |One.",
  ("Two and a half, plus one and three quarters, |is four and a quarter. It fits.", "Line up the points"))
L.scene("ex4", "Example 4: three numbers at once", dict(type="column", acc="bin", op="+", rows=["101", "11", "110"], show="0.1", steps=["0.2", "0.3", "0.4", "0.5"], check="1.1", dec=True),
  "And you can also add |three numbers in one go. Look for the pairs. |One, one, zero. One pair. Write zero, carry one. |Zero, one, one, and the carry. Three ones. Write one, carry one. |One, one, and the carry. Again three. Write one, carry one. And |the last one.",
  ("|Five, plus three, plus six, is fourteen.", "Count the pairs in every column"))
L.scene("borrow", "Taking away: open a bigger ball", dict(type="trays", acc="oct", show="0.1", places=["4", "2", "1"], start=[0, 1, 0],
    ev=[dict(at="1.1", do="split", i=1), dict(at="1.2", do="take", i=2)], note="10 − 1 = 1", noteAt="1.3"),
  "Now we take away. Here is |the number two again. One ball in the tray of two. And we want to take away one. But look at the right tray. It is empty. So what now?",
  ("We do the same thing backwards. We |open the big ball, and we get two small ones. Now |we can take one away. And |one ball stays. Two minus one is one. In your book, this is called a borrow. But nobody gives anything back. We only change one big ball into two small ones.", "Borrow = 1 big ball becomes 2 small ones"))
L.scene("sub1", "Example 5: 1111 − 101", dict(type="column", acc="oct", op="-", rows=["1111", "101"], show="0.1", steps=["0.2", "0.3", "0.4", "0.5"], check="1.1", dec=True),
  "First an easy one. |Fifteen minus five. Again, we start on the right side. |One minus one, zero. |One minus zero, one. |One minus one, zero. And |one stays one.",
  ("|One zero one zero. That is ten. Correct. And here, we did not have to open anything.", "No borrow needed"))
L.scene("sub2", "Example 6: 1101 − 1011", dict(type="column", acc="oct", op="-", rows=["1101", "1011"], show="0.1", steps=["1.1", "1.2", "1.3", "1.4"], check="2.1", dec=True),
  "And now |one one zero one, minus one zero one one. Thirteen minus eleven.",
  "First column. |One minus one, zero. Second column. |Zero minus one. This does not work. So we go to the left neighbour, and open its ball. The neighbour becomes zero. And here, we have two now. Two minus one is one. Third column. |This one is a zero now, do not forget it. Zero minus zero is zero. And the last column. |One minus one, zero.",
  ("|One zero. That is two. And you can always check it. The answer, plus the number that you took away, must be the first number again.", "Check: 10 + 1011 = 1101"))
L.scene("zeros", "Example 7: when the neighbour is empty too", dict(type="trays", acc="oct", show="0.1", places=["8", "4", "2", "1"], start=[1, 0, 0, 0],
    ev=[dict(at="1.1", do="split", i=0), dict(at="1.2", do="split", i=1), dict(at="1.3", do="split", i=2), dict(at="1.4", do="take", i=3)], note="1000 − 1 = 111", noteAt="1.5"),
  "This is the place, where most students make a mistake. |One zero zero zero, minus one. Eight minus one. The right tray is empty. The neighbour is empty. And the next neighbour is empty too.",
  ("So we walk to the left, until we find a ball. Here it is. |Open the eight. Two fours. |Open one four. Two twos. |Open one two. Two ones. And now |take one away. |One, one, one. That is seven. Do you see it? All the zeros in the middle became ones.", "Walk left to the first 1, then open step by step"))
L.scene("trick", "The easy way: take one from both", dict(type="pairtower", acc="oct", show="0.1", gap="0.2", drop="1.1", same="1.2", result="1.3"),
  "But there is an easier way, and then you do not have to open anything. We want |eight minus three. These are the two towers. And the answer is |the difference between them. Five.",
  ("Now take |one block away from both. The towers are smaller. But the difference |is still five. So instead of one zero zero zero minus one one, you can write one one one minus one zero. And now look at the upper number. It has only ones. So you |never have to borrow. One zero one. Five.", "1000 − 11 = 111 − 10 = 101"))
L.scene("trick2", "Example 8: try it on 10000 − 1011", dict(type="column", acc="oct", op="-", rows=["1111", "1010"], head="10000 − 1011", headAt="0.1", show="0.2", steps=["1.1", "1.2", "1.3", "1.4"], check="1.5", dec=True),
  "Let us try it. |Sixteen minus eleven. That is one, and four zeros. It would be a long walk. So we take one from both. |One one one one, minus one zero one zero.",
  ("|One minus zero, one. |One minus one, zero. |One minus zero, one. |One minus one, zero. |The answer is five. Look at the lower number, and at the answer. Every one became a zero, and every zero became a one. Keep this in your mind. In a few lessons, the computer will use exactly this, to subtract without subtracting.", "10000 − 1011 = 1111 − 1010"))
L.scene("game", "Real example 1: the last level of the game", dict(type="column", acc="red", op="+", rows=["11111111", "00000001"], show="0.1", ripple="1.1", pace=17, limit=8, lost="no 9th place", lostAt="1.2", quiet=True, noeq=True),
  "Now back to the game. It keeps its level in |eight bits. The game starts to count at zero. So in level two hundred and fifty six, the number inside is two hundred and fifty five. Eight ones. And one small part of the program, the part that draws the little fruits at the bottom, adds one.",
  ("Watch what happens. |One plus one, a pair. Zero, carry one. The next column gets the carry. Again a pair. And again. The carry runs through all eight places. And then |there is no place left. The carry is lost. So two hundred and fifty five, plus one, is zero.", "255 + 1 = 0, with 8 bits"))
L.scene("game2", "Real example 1: the last level of the game", dict(type="arcade", acc="red", level="+0.0", breaks="0.1"),
  ("The program did not expect a zero. It should draw seven fruits, at the most. But now |it draws two hundred and fifty six. And they cover half of the screen, with letters and colours. One lost carry, and nobody can finish this level. Remember it. A machine has only so many places, as we gave it.", "One lost carry breaks the game"))
L.scene("mixer", "Real example 2: three sounds, one speaker", dict(type="mixer", acc="bin", w=["0.1", "0.2", "0.3"], pick="1.1", sum="1.2", play="1.3"),
  "The second one is in your ear every day. In a song, you hear |a guitar, |a drum, and |a voice, all at the same time. But there is only one speaker, and it can only make one movement. So how do all of them come out of it?",
  ("The computer in the studio adds. Take one moment. |The guitar says forty. The drum says twenty five. The voice says ten. |Together, seventy five. This is the only number that goes to the speaker. And it does this forty four thousand times in one second. |Your ear takes the sum apart again. So behind every song, there is a lot of binary addition.", "Mixing sounds = adding numbers"))
L.scene("guard", "Real example 3: a camera that sees a thief", dict(type="guard", acc="oct", a1="0.1", b1="0.2", diff="1.1", same="1.2", other="1.3", alarm="2.1"),
  "And here is one for subtraction. A camera looks at a room, the whole night. |This is one picture. And |this is the next one. The camera does not know what a human is. So how does it see that somebody is there?",
  "It |subtracts the two pictures. Every point is only a number for its brightness. Look at the wall. |The same number in both pictures. So the difference is zero, and zero is black. But here, |the number changed. One hundred and twenty nine, minus twenty four. That is one hundred and five. A bright point.",
  ("So everything that did not move is gone. And only |the person stays. If enough points are bright, the alarm goes on. Two pictures, and one subtraction.", "Same − same = 0. Only the change is left."))
L.doubts(
  ("why do we start on the right side? We read from the left.", dict(type="leftfirst", acc="dec", left="0.1", right="0.2", clash="0.3"),
    ("Now the doubts. Let us simply try it from the left. Three plus one. |The left column first. One and zero, that is one. We write it down. Now |the right column. One and one, a pair. Zero, and a carry goes to the left. But there, we have already written something. |So we have to go back, and correct it. If we start on the right, this can never happen, because a carry only goes to the left.", "The carry goes left, so we go left too")),
  ("one zero plus one zero, is that twenty?", dict(type="trays", acc="dec", show="+0.0", places=["4", "2", "1"], start=[0, 1, 0], ev=[dict(at="0.1", do="add", i=1), dict(at="0.2", do="fuse", i=1)], note="10 + 10 = 100", noteAt="0.3"),
    ("In decimal, yes. But this is binary, so let us look at the balls. One ball in the tray of two. And |one more. Now there are two balls in one tray, and the digit two does not exist. So |they become one ball of four. |One, zero, zero. Two plus two is four. Do not read the digits, look at the balls.", "There is no digit 2 in binary")),
  ("what if the second number is bigger?", dict(type="holes", acc="dec", holes="0.1", fill="0.2", missing="0.3"),
    ("For example, five minus nine. We have five balls. But |nine places want a ball. We |fill them. And |four places stay empty. So the answer is minus four. Four are missing. But how do you write a minus, if you only have ones and zeros? This is a very good question, and it gets its own lesson, very soon.", "5 − 9: four are missing")))
L.scene("home", "Your turn", dict(type="watch", acc="dec", steps=["0.1", "0.2", "0.3"], walk="0.4"),
  ("Your turn. |Number one. One zero one one, plus one one zero. |Number two. One zero zero one zero, minus one one one. And |number three. A very cheap step counter has only eight bits. It shows two hundred and fifty. Now you walk |ten more steps. What does it show? Write your answers in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("In the next lesson, we multiply and divide. And you will see, in binary, this is easier than in decimal. This is Get Your Roots. See you there.", "Next: Binary Multiplication and Division"))
L.opening(early=["idea", "three", "rules", "ex1", "ex2", "ex3", "ex4", "borrow", "sub1", "sub2", "zeros", "trick", "trick2", "game", "mixer", "guard"])
L.save()
