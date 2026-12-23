from lesson import Lesson
L = Lesson(__file__, "de02", "Binary to Decimal", {})
W8 = ["128", "64", "32", "16", "8", "4", "2", "1"]
L.scene("hook", "", dict(type="dip", bits="01000110", set="0.2", acc="dec"),
  "This small red block is called a |dip switch. You will find it on stage lights, on remote controls, and on factory machines. It has eight tiny switches, and somebody has set them |like this.",
  "Those switches are one number. The address of this machine. But it is written in binary. So what is the number? By the end of this lesson, you will read it in five seconds.")
L.scene("title", "", dict(type="title", n=2, text="Binary to Decimal", size=1.1, floats=[["1", "bin"], ["0", "bin"], ["1", "bin"], ["5", "dec"], ["0", "bin"], ["9", "dec"]]),
  "Welcome back to Get Your Roots. Today we learn only one thing, and we learn it completely. |Binary to decimal.")
L.scene("ex1", "Example 1: the only rule", dict(type="weights", digits="1011", base=2, show="0.1", weights="0.2", take=["1.1", "1.2", "1.3", "1.4"], sum="8 + 2 + 1", sumAt="2.1", total="11", totalAt="2.2"),
  "Let us take a small one. |One zero one one. First, we give every place a weight. Start from the right side. The first weight is always |one. And then, you just keep doubling. Two. Four. Eight.",
  ("Now there is only one rule. If you see a one, take the weight. If you see a zero, leave it. So, the |eight has a one. Take it. The |four has a zero. Leave it. The |two has a one. Take it. And the |one also. Take it.", "1 = take the weight,  0 = leave it"),
  "Now add only what you took. |Eight, plus two, plus one. That is |eleven. Finished. That is the whole method. Everything else today is practice.")
L.scene("why", "Why does this work?", dict(type="weights", digits="1011", base=2, show="0", weights="0", powers="0.1", take=["1.1", "1.1", "1.1", "1.1"], products=["1 × 8", "0 × 4", "1 × 2", "1 × 1"], sum="8 + 0 + 2 + 1 = 11", sumAt="1.2"),
  "But why does it work? Remember lesson one. In decimal, each place was ten times bigger, because the base is ten. In binary the base is two, so each place is |two times bigger. Two power zero, two power one, two power two, two power three.",
  ("So we are only multiplying each digit by its place value. |One times eight. Zero times four. One times two. One times one. And |the total is eleven. In your exam, write it in this form, because the marks are for the steps.", "Exam form: digit × weight, then add"))
L.scene("ex2", "Example 2: six bits", dict(type="weights", digits="110010", base=2, show="0.1", weights="0.2", take=["1.1", "1.2", "1.3", "1.3", "1.4", "1.5"], sum="32 + 16 + 2", sumAt="2.1", total="50", totalAt="2.2"),
  "Next one. A little longer. |One one zero zero one zero. Write the weights first, from the right. |One, two, four, eight, sixteen, thirty two.",
  "Thirty two, |take it. Sixteen, |take it. Eight and four are |zero, so leave them both. Two, |take it. And the last one is |zero.",
  "|Thirty two plus sixteen is forty eight. Plus two. |Fifty.")
L.scene("ex3", "Example 3: a full byte", dict(type="weights", digits="10101100", base=2, show="0.1", weights="0.2", slow=5, take=["1.1", None, "1.2", None, "1.3", "1.4", None, None], sum="128 + 32 + 8 + 4", sumAt="1.5", total="172", totalAt="1.6", ends=["2.1", "2.2"]),
  ("Now a full byte. Eight bits. |One zero one zero, one one zero zero. The weights go up to |one hundred and twenty eight. Please pause the video, and try it yourself first.", "Pause and try it first"),
  "Did you try? |One hundred and twenty eight, plus |thirty two, plus |eight, plus |four. |Add them. |One hundred and seventy two. If you have seen an address like one seven two, dot sixteen, on your office network, that one seven two is exactly these eight bits.",
  ("Remember the two exam words. The left one, with the biggest weight, is the |M S B. The right one, with the smallest weight, is the |L S B. That is why we count the weights starting from the L S B."))
L.scene("point", "Example 4: after the point", dict(type="weights", digits="101.11", base=2, show="0.1", weights="1.1", powers="1.2", take=["2.1", None, "2.2", "2.3", "2.4"], sum="4 + 1 + 0.5 + 0.25", sumAt="2.5", total="5.75", totalAt="2.6", w=1.45),
  "What if there is a point in the middle? |One zero one, point, one one. Do not panic. The same rule continues.",
  ("Moving left, the weight becomes double. So moving right, it must become |half. After one comes half. Zero point five. And half of that is zero point two five. In powers, that is |two power minus one, and two power minus two.", "Left: × 2     Right: ÷ 2"),
  "So we take |four. We take |one. After the point, we take |zero point five. And |zero point two five. |Add them all. |Five point seven five.")
L.scene("fast", "The fast way: double and add", dict(type="big", items=[
    dict(t="110101", at="0.1", y=3.0, size=1.3, color="bin"),
    dict(t="start: 1", at="1.1", y=1.3, x=-4.8, size=0.75, flat=1), dict(t="1 × 2 + 1 = 3", at="1.2", y=0.2, x=-4.8, size=0.75, flat=1), dict(t="3 × 2 + 0 = 6", at="1.3", y=-0.9, x=-4.8, size=0.75, flat=1),
    dict(t="6 × 2 + 1 = 13", at="1.4", y=1.3, x=3.6, size=0.75, flat=1), dict(t="13 × 2 + 0 = 26", at="1.5", y=0.2, x=3.6, size=0.75, flat=1), dict(t="26 × 2 + 1 = 53", at="1.6", y=-0.9, x=3.6, size=0.75, flat=1, color="dec"),
    dict(t="53", at="1.7", y=-2.3, size=1.1, color="dec")]),
  "Now let me show you a faster way, without writing any weights. Take |one one zero one zero one. This time, start from the left. The rule is, double what you have, and add the next bit.",
  "Start with |one. Double it, and add one. |Three. Double it, add zero. |Six. Double it, add one. |Thirteen. Double, add zero. |Twenty six. Double, add one. |Fifty three. So the answer is |fifty three. You can do this in your head, and also this is how a program does it.",
  ("Why does it work? Because when a new bit comes, every old bit moves one place to the left. And moving one place left, means double.", "One place to the left = double"))
L.scene("dip", "Real example 1: machine address", dict(type="dip", bits="01000110", set="0", weights="0.1", read="0.2", add="1.4", text="64 + 4 + 2 = 70", acc="dec"),
  "Now let us go back to our machine. Write the |weights above the switches. On this one, the biggest is on the left. A switch that is up means one. So |we read zero one zero zero, zero one one zero.",
  "Only three switches are on. |Sixty four. |Four. And |two. So the address is |seventy. Five seconds. And one warning. Some machines put the smallest weight on the left side, so always check the manual.")
L.scene("i2c", "Real example 2: finding an LCD", dict(type="weights", digits="0100111", base=2, lcd=["I2C address?", "0100111"], lcdOut="1", show="0.1", weights="1.1", take=[None, "1.2", None, None, "1.3", "1.4", "1.5"], sum="32 + 4 + 2 + 1", sumAt="1.6", total="39 = 0x27", totalAt="1.7", tcolor="hex"),
  "One more from real life. Many small L C D displays use a chip that answers to a seven bit address. The datasheet writes it in binary. |Zero one zero, zero one one one.",
  "Put the |weights. |Thirty two, |four, |two, and |one. |That is thirty nine. And thirty nine in hex is |two seven. That is the famous zero x two seven, that you copy from the internet without knowing where it came from. Now you know.")
L.scene("ip", "Real example 3: your WiFi router", dict(type="ip", acc="dec", octets=[192, 168, 1, 1], show="0.1", bits="0.2", read=["1.1", "1.3", "1.5", "1.5"], sums=["128 + 64", "128 + 32 + 8", "1", "1"]),
  "The third example is inside your phone. Open the WiFi details, and you will find the address of your router. In many homes it is |one nine two, dot, one six eight, dot, one, dot, one. But the router does not store any dots. It stores |thirty two bits, in four groups of eight. The dots are only there to help you.",
  "Let us read them, with today's method. The first group is |one, one, and then six zeros. One hundred and twenty eight, plus sixty four. That is |one hundred and ninety two. The second group is |one zero one zero, one zero zero zero. One hundred and twenty eight, plus thirty two, plus eight. That is |one hundred and sixty eight. And the last two groups are |simply one, and one.",
  ("And this explains something. No part of this kind of address can ever be more than two hundred and fifty five. Because eight bits cannot hold anything bigger. So if somebody gives you an address with three hundred inside it, you know immediately that it is wrong.", "8 bits: never more than 255"))
L.scene("doubts", "Clearing common doubts", dict(type="doubt", acc="dec", items=[
    dict(h="Zeros at the front, zeros at the end", a="0011 = 11", lines=["both are 3", "but 110 is 6"], at=["0.2", "0.3"]),
    dict(h="Is it a binary number?", a="only 0 and 1", color="dec", lines=["1021 is not binary"]),
    dict(h="Odd or even, at a glance", a="last bit", lines=["ends with 1: odd", "ends with 0: even"]),
    dict(h="When all the bits are 1", a="next weight − 1", lines=["1111 = 16 − 1 = 15", "11111111 = 256 − 1 = 255"], at=["3.3", "3.4"])]),
  "Now let me clear a few doubts that students usually get in this topic. |First, zeros. |A zero at the front changes nothing. Zero zero one one is still three. |But a zero at the end does change it. One one zero is six.",
  "|Next, how to recognise a binary number. |Only zero and one are allowed. So one zero two one is not binary, because it has a two. This is a favourite trick in exams.",
  "|You can also see at a glance if a number is odd or even. Just look at |the last bit. Every other weight is an even number. Only the last weight is one. So if it ends with one, it is odd.",
  "|And when all the bits are one, you do not have to add anything. |Take the next weight, and subtract one. |Four ones. The next weight is sixteen. So fifteen. |Eight ones. Two hundred and fifty six, minus one. Two hundred and fifty five.")
L.scene("recap", "Recap", dict(type="cards", items=[dict(big="1 2 4", color="soft", at="0.1", size=0.9, lines=["write weights", "from the right"]), dict(big="1", color="bin", at="0.2", size=1.3, lines=["take the weight", "0 = leave it"]), dict(big="+", color="dec", at="0.3", size=1.3, lines=["add them", "that is your answer"]), dict(big="0.5", color="hex", at="0.4", size=1.0, lines=["after the point:", "0.5, 0.25, 0.125"])]),
  "So, three steps. |Write the weights from the right, doubling each time. |Take the weights where you see a one. |And add. After the point, |the weights become half, and half again.")
L.scene("home", "Your turn", dict(type="home", items=[dict(t="10011", color="bin", to="dec", label="decimal", at="0.1"), dict(t="1110001", color="bin", to="dec", label="decimal", at="0.2"), dict(t="11.01", color="bin", to="dec", label="decimal", at="0.3")]),
  "Now it is your turn. |One zero zero one one. |One one one zero zero zero one. And |one one, point, zero one. Write all three answers in the comments..")
L.scene("end", "", dict(type="end"), ("In the next lesson, we go the other way. Decimal to binary. And you will see why everyone tells you to read the remainders from bottom to top, but nobody tells you why. This is Get Your Roots. See you there.", "Next: Decimal to Binary"))
L.save()
