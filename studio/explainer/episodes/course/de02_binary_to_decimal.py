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
L.scene("fast", "The easy way: double and add", dict(type="doubling", bits="110101", show="0.1", way="0.2", steps=["1.1", "1.2", "1.3", "1.4", "1.5", "1.6"]),
  "Now let me show you a much easier way. No weights at all. Take |one one zero one zero one. And please look at the direction. When we wrote the weights, we started from the right side. Here, it is the opposite. We start from the |left side, from the M S B, and we move to the right, one bit at a time. We use real balls. And there is only one rule. Double what you have, and add the next bit.",
  "The first bit from the left is |one. So, one ball. Move one place to the right. The next bit is one. |Double it, two balls, and add one. Three. Next is zero. |Double it. Six, and nothing to add. Next is one. |Double, twelve, and one more. Thirteen. Then zero. |Just double. Twenty six. And the last bit is one. |Double, fifty two, and one more. We have reached the right end, the L S B, so we stop. Fifty three balls. That is the answer.",
  ("Why does it work? Because when a new bit comes, every old bit moves one place to the left. And moving one place left means double. You can do this in your head, and you never have to remember a weight.", "One place to the left = double"))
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
L.doubts(
  ("do extra zeros change the number?", dict(type="count", rows=[dict(t="0011", n=3, at="0.1", balls="0.2"), dict(t="110", n=6, at="1.1", balls="1.2", color="oct")]),
    "Now let me clear the doubts that students usually have here. The first one. |Zero zero one one. There are two zeros at the front. They have big weights, but we take nothing from them. So it is |still three balls.",
    "Now put a zero |at the end. One one zero. Every bit has moved one place to the left, so everything became double. |Six balls. So a zero at the front changes nothing, and a zero at the end doubles the number."),
  ("is every number with 1 and 0 binary?", dict(type="tilerows", rows=[dict(t=["1", "0", "1", "1"], color="bin", at="0.1", ok=True, okAt="0.2"), dict(t=["1", "0", "2", "1"], color="bin", colors=[None, None, "red", None], at="1.1", ok=False, okAt="1.2")]),
    "The second doubt. How do you know that a number is binary? |Check every digit. Only zero and one are allowed. So this one |can be binary.",
    "And |this one? Look at the third digit. It is a two. |So it can never be binary. This is a favourite trick in exams. They ask you to convert it, and the correct answer is, this number is not valid."),
  ("odd or even, without converting", dict(type="count", rows=[dict(t="1101", n=13, at="0.1", balls="0.2", pair=True, alone="0.3", mark=[3]), dict(t="1100", n=12, at="1.1", balls="1.2", pair=True, color="oct", mark=[3])], alone="0.3"),
    "The third one saves you time. Is this number odd or even? |One one zero one. |Put the balls in pairs. |One ball is alone. So it is odd. And look, the last bit is one.",
    "Now |the last bit is zero. |Every ball has a partner. So it is even. The reason is simple. Eight, four, and two are always pairs. Only the last weight is a single one. So you only look at the last bit."),
  ("what if all the bits are one?", dict(type="stackup", n=4, name="0.1", steps=["0.2", "0.2", "0.2", "0.2"], full="1.1", gap="1.2", res="1.3", line="11111111  =  256 − 1  =  255", lineAt="2.1"),
    "And the last doubt. What if every bit is a one? |One one one one. You could |stack all the weights. Eight, four, two, and one.",
    "But look at |the next weight, sixteen. Our tower is almost as high. |Only one small block is missing. So |sixteen minus one. Fifteen. You do not have to add anything.",
    "It always works. |Eight ones. The next weight is two hundred and fifty six. Minus one, two hundred and fifty five. That is why two hundred and fifty five is everywhere in computers."))
L.scene("recap", "The whole lesson in one picture", dict(type="weights", acc="bin", digits="1011.1", base=2, show="0.1", weights="0.2", take=["0.3", "0.3", "0.3", "0.3", "0.3"], products=["8", "", "2", "1", "0.5"], sum="8 + 2 + 1 + 0.5", sumAt="0.4", total="11.5", totalAt="0.4"),
  "Let us see the whole lesson once more, on |one number. |Write the weights. To the left they double, and after the point they become half. |Take only the weights where you see a one. |And add them. Eleven and a half. That is everything.")
L.scene("home", "Your turn", dict(type="home", items=[dict(t="10011", color="bin", to="dec", label="decimal", at="0.1"), dict(t="1110001", color="bin", to="dec", label="decimal", at="0.2"), dict(t="11.01", color="bin", to="dec", label="decimal", at="0.3")]),
  "Now it is your turn. |One zero zero one one. |One one one zero zero zero one. And |one one, point, zero one. Write all three answers in the comments..")
L.scene("end", "", dict(type="end"), ("In the next lesson, we go the other way. Decimal to binary. And you will see why everyone tells you to read the remainders from bottom to top, but nobody tells you why. This is Get Your Roots. See you there.", "Next: Decimal to Binary"))
L.opening(early=["ex1", "ex2", "ex3", "point", "fast", "recap"], pre=dict(ip=dict(type="wifi", router="+4.5")))
L.save()
