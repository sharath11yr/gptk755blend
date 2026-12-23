from lesson import Lesson
L = Lesson(__file__, "de27", "The EBCDIC Code", {})
L.ep["letterA"] = True
L.scene("hook", "", dict(type="garbage", acc="red", word="HELLO", odd9="ÈÅÓÓÖ", show="0.1", codesAt="1.1", swap="1.2"),
  "|You get a file from the computer of a big bank. You open it, and you see this. Five strange signs. Is the file broken? Is it a secret language?",
  "No. Nothing is broken. |Here are the bytes in the file. Every one is correct. Your computer only uses the wrong list. |Take the list of the bank, and look. It says, hello!")
L.scene("title", "", dict(type="title", n=27, text="EBCDIC", size=1.3),
  "Welcome back to Get Your Roots. This is lesson twenty seven. |The Extended Binary Coded Decimal Interchange Code. What a long name! Everybody just says EBCDIC. It is the rival of ASCII. And with one old piece of paper, you will understand it in a few minutes.")
L.scene("card", "The secret is a paper card", dict(type="punchcard", acc="dec", t="ABCDEFGHIJKLMNOPQRSTUVWXYZ", keys=[dict(at="0.2"), dict(at="0.3"), dict(at="0.4")], rest="1.1", show="0.1", teamsAt="1.2", placeAt="1.3"),
  "Before there were screens and disks, companies stored their data |on paper cards. A machine punched holes into them. One column is one letter. |This is A. |This is B. |This is C. Look, every letter has exactly two holes.",
  ("|Here is the whole alphabet. Do you see the stairs? |The upper hole is in one of three rows. It tells you the team. |The lower hole is in the rows from one to nine. It tells you the place in the team. That is all. The whole code comes from this card.", "Upper hole = team, lower hole = place"))
L.scene("teams", "Three teams", dict(type="teams", acc="oct", steps=["0.1", "0.2", "0.3"], show="+0.0", free="1.1"),
  "The card has only nine rows for the place. So a team has at most nine letters. |Team C has the letters from A to I. |Team D has the letters from J to R. |And team E has the rest, from S to Z. That is only eight letters. So this team starts at place two.",
  ("The first half of the byte is the team. The second half is the place. A half can count to fifteen, but the card needs only nine places. |So here are empty places, in the middle of the alphabet. Between I and J there is a hole! In ASCII, there is no hole. Remember this picture, we need it soon.", "Between I and J there are empty places"))
L.scene("m1", "Example 1: a big H", dict(type="ebmake", acc="oct", ch="H", show="0.1", steps=["0.2", "0.3", "0.4", "0.5"]),
  ("Now you can write every letter, without a table. |A big H. |Which team? The first one, team C. |Which place? Start on the left, and count. Place eight. |So the code is C, eight. |In binary, one one zero zero, one zero zero zero. Always eight bits.", "Team, then place"))
L.scene("m2", "Example 2: a big M", dict(type="ebmake", acc="bin", ch="M", show="0.1", steps=["0.2", "0.3", "0.4", "0.5"]),
  ("|Now a big M. Try it first. |It is in the second team, team D. |Count. J, K, L, M. Place four. |The code is D, four. |One one zero one, zero one zero zero.", "Team, then place"))
L.scene("m3", "Example 3: a big W, be careful", dict(type="ebmake", acc="hex", ch="W", show="0.1", steps=["0.2", "0.3", "0.4", "0.5"]),
  ("|And a big W. |It is in the last team, team E. |And now be careful. This team starts at two, not at one. S is two, T is three, U is four, V is five, W is six. |E, six. |One one one zero, zero one one zero. Why at two? On the card, place one would be directly under the team row. Two holes that close could tear the paper.", "Team E starts at place 2"))
L.scene("fam", "Small letters and digits", dict(type="families", acc="bin", steps=["0.2", "0.1", "1.1"], mark="0.3"),
  "And the small letters? You already know the trick. |These are the big letters, with C, D and E. |The small letters have the same places, but the teams eight, nine, and A. Look at the bits. |Again, only one bit is different!",
  ("The digits are the easiest. |They all belong to team F. So seven is F, seven. And four is F, four. You just read the digit.", "Digits: F, then the digit"))
L.scene("back", "Example 4: read a name", dict(type="ebread", acc="oct", word="IBM", show="0.1", steps=["0.2", "0.3", "0.4"]),
  ("And now read a name yourself. |Three bytes. C nine. C two. D four. |Team C, place nine. That is I. |Team C, place two. That is B. |Team D, place four. That is M. I, B, M. This is the company that made this code, in the nineteen sixties, for its big computers.", "IBM made this code"))
L.scene("versus", "ASCII against EBCDIC", dict(type="versus", acc="hex", steps=["0.1", "0.2", "1.1", "1.2"]),
  "Your exam will ask you for the difference. |Here are both codes. |ASCII has seven bits, so one hundred and twenty eight places. EBCDIC has eight bits, so two hundred and fifty six. But many of them stay empty.",
  ("And |the order is exactly the opposite. In ASCII, digits come first, then big letters, then small ones. In EBCDIC, small letters come first, then the big ones, and the digits at the end. So the same list of names is sorted in two different ways. |ASCII is in phones and in the internet. EBCDIC is in the big computers of IBM.", "Same letters, opposite order"))
L.scene("loop", "Real example 1: the alphabet with 41 letters", dict(type="teams", acc="red", steps=["+0.0", "+0.0", "+0.0"], show="+0.0", run="0.1", speed=5),
  "A programmer writes a small program. Start at A, add one, and stop at Z. On a normal computer, it prints twenty six letters. On a big IBM computer, |it runs from A to Z, too. But look what happens at the holes.",
  ("It prints twenty six letters, and fifteen signs that are complete nonsense. Forty one in total! The program was correct for years. Then somebody moved it to another computer, and the holes from an old paper card broke it.", "A to Z: 26 letters + 15 empty places"))
L.scene("court", "Real example 2: two dots before a judge", dict(type="court", acc="red", show="0.1", bank="0.2", judge="1.1", ok="1.2"),
  "This really happened in Belgium. |A customer has a name with two dots on one letter. |The bank always wrote it without the dots. Please correct my name, said the customer. We cannot, said the bank. Our big computer works with EBCDIC, and our program has no such letter.",
  ("They went to court. |And in twenty nineteen, the judges decided for the customer. Everybody has the right to a correct name. |So a bank must change its computer, because of two small dots. A code from the time of paper cards, before a judge!", "Court in Brussels, 2019: the customer was right"))
L.scene("eighty", "Real example 3: why screens had 80 letters", dict(type="eighty", acc="dec", show="0.1", count="0.2", screen="0.3"),
  ("|This is the card from nineteen twenty eight. |It has exactly eighty columns, so one card is eighty letters. Later came the first screens. And how wide did they make them? |Eighty letters! One line on the screen was one card. Even today, many programmers write no line longer than eighty letters. And most of them don't know, that they follow a piece of paper.", "1 card = 80 columns = 1 line"))
L.scene("pay", "Real example 4: when you pay with a card", dict(type="paycode", acc="oct", amount9="1250", show="0.1", codesAt="0.2", go="0.3", ok="1.1"),
  "You pay in a shop. |One thousand two hundred and fifty. The shop sends a message to the network of the card company. Many of these networks were built with big IBM computers. |So the digits travel as F one, F two, F five, F zero, |even today.",
  ("|And two seconds later, it is paid. So maybe you used EBCDIC this morning, and you did not know it.", "1250 = F1 F2 F5 F0"))
L.doubts(
  ("why did IBM not simply take ASCII?", dict(type="oldcards", acc="dec", show="+0.0", go="0.1"),
    ("Good question, because IBM even helped to make ASCII! But in nineteen sixty four, the new big computers had to be ready. The customers had millions of old cards, and the machines for the cards could not speak ASCII yet. |With EBCDIC, the old cards just worked. So it was not a stupid decision. It was a decision for the customers.", "EBCDIC: the old cards still worked")),
  ("how can my phone talk to such a computer?", dict(type="translate", acc="hex", word="BANK", show="+0.0", lets=[dict(at="0.1"), dict(at="0.2"), dict(at="0.3"), dict(at="0.4")]),
    ("Between them, there is a small program with a table. |Four two goes in, C two comes out. |Four one, C one. |Four E, D five. |Four B, D two. It changes only the codes, never the text. This is called code conversion, and it is our next lesson.", "A table changes every byte")),
  ("is EBCDIC the same as BCD?", dict(type="signnum", acc="bin", rowsIn=[dict(at="+0.0", t="7 in BCD", dgts="0111", c="bin"), dict(at="0.1", t="7 in EBCDIC", dgts="11110111", c="bin", f=4), dict(at="0.2", t="G in EBCDIC", dgts="11000111", n="G", c="oct", f=4)]),
    ("No, but they are family. This is seven in BCD, four bits. |In EBCDIC, there is an F in front. So the last four bits are still the BCD digit. That is why the long name has the words binary coded decimal in it. But BCD can only write digits. |EBCDIC can also write letters.", "Last 4 bits of a digit = BCD")))
L.scene("home", "Your turn", dict(type="quiz", acc="dec", cards=[["a big K in EBCDIC", "oct"], ["E3 = which letter?", "hex"], ["which word is on the card?", "red"]], steps=["0.1", "0.2", "0.3"], cardq="DOG"),
  ("Your turn. |Number one. Write a big K in EBCDIC. |Number two. Which letter is E, three? And |number three. Here is a paper card with three letters. Find the team, find the place, and tell me the word. Write your answers in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("Now you know binary, BCD, Excess three, Gray, ASCII and EBCDIC. In the next lesson, we put all of them on one map, and we travel from every code to every other code. You will see, you only need three small tricks. This is Get Your Roots. See you there.", "Next: Code Conversion"))
L.opening(early=["hook", "card", "m1", "m2", "m3", "fam", "back", "versus", "court", "eighty", "pay"])
L.save()
