from tallkit import Shorts
S = Shorts(__file__, "de04_binary_and_octal"); T = ("binary to octal", "octal number")
S.add("three", "Binary to octal", "110101 = ? in octal", "110101 = 65", "2.3", "Binary to Octal in 5 Seconds #shorts", "Three bits are one octal digit. Start on the right side.",
 [dict(k="tiles", t="110101", y=2.0, at="0.1", group=3, groupAt="1.1", way="l", wayAt="1.1", wayY=-0.1, w=1.05),
  dict(k="txt", y=-0.75, h=0.66, v=[["always three bits together", "1.1", "soft"], ["101  =  4 + 0 + 1", "1.2"], ["110  =  4 + 2 + 0", "2.1"], ["read it from left to right", "2.3", "bin"]]),
  dict(k="tiles", t="5", x=1.95, y=-2.1, at="1.3", w=1.3, colors=["dec"]), dict(k="tiles", t="6", x=-1.95, y=-2.1, at="2.2", w=1.3, colors=["dec"])],
 "Six bits: |one one zero, one zero one. How do you write that in octal? You don't need any division.",
 "|Start on the right side, and always take three bits together. |One zero one: four, plus one. |That's five.",
 "Next group. |One one zero: four, plus two. |That's six. |So the answer is sixty five in octal. Six, five.",
 "Why three? Because three bits can count from zero to seven. And these are exactly the eight digits of octal.", tags=T, acc="dec")
S.add("pad", "The last group is too short", "1011110 = ? in octal", "1011110 = 136", "2.3", "What If the Last Group Has Only One Bit? #shorts", "Fill the left side with zeros. Zeros in front change nothing.",
 [dict(k="tiles", t="1011110", y=2.0, at="0.1", group=3, groupAt="0.2", w=0.95, off="1.1"), dict(k="tiles", t="001011110", y=2.0, at="1.1", group=3, groupAt="1.1", w=0.74, gap=0, colors=["dec", "dec"] + [None] * 7),
  dict(k="txt", y=0.2, h=0.62, v=[["only one bit is left", "0.3", "red"], ["put two zeros in front", "1.1", "dec"], ["007 rupees = 7 rupees", "1.2", "soft"], ["001  =  1", "2.1"], ["011  =  2 + 1  =  3", "2.2"], ["110  =  4 + 2  =  6", "2.3"]]),
  dict(k="tiles", t="1", x=-2.75, y=-1.75, at="2.1", w=1.25, colors=["dec"]), dict(k="tiles", t="3", x=0, y=-1.75, at="2.2", w=1.25, colors=["dec"]), dict(k="tiles", t="6", x=2.75, y=-1.75, at="2.3", w=1.25, colors=["dec"])],
 "Seven bits, |and you want octal. |Make groups of three from the right side, |and look: the last group has only one bit. What now?",
 "|Put two zeros in front. Is that allowed? |Zero zero seven rupees are still seven rupees. Zeros in front change nothing.",
 "Now it's easy. |Zero zero one: one. |Zero one one: three. |One one zero: six. One, three, six.",
 "But never put zeros on the right side. Seven hundred rupees are not seven rupees!", tags=T, acc="dec")
S.add("chmod", "A real Linux command", "chmod 754 = ?", "754 = rwx r-x r--", "3.1", "What Does chmod 754 Mean? #shorts", "Three octal digits, nine bits, nine small switches.",
 [dict(k="tiles", t="754", y=2.6, at="0.1", w=1.25, ptr=["1.1", "2.1", "2.3"], ptrOff="3.1"),
  dict(k="rows", y=0.95, gap=1.05, h=0.68, items=[dict(t="you:     7 = 111 = rwx", at="1.3", c="bin"), dict(t="your team:     5 = 101 = r-x", at="2.2", c="dec"), dict(t="everybody:     4 = 100 = r--", at="2.4", c="oct")]),
  dict(k="txt", y=-2.4, h=0.62, v=[["r = read,  w = write,  x = run", "1.2", "soft"]])],
 "You see this in every Linux course: |change mode, seven five four. What do the three numbers mean?",
 "They're octal! One digit is three bits, and three bits are three switches. The first digit is for you. |Seven is one one one. |Read, write, and run: |all three are on.",
 "The second is for your team. |Five is one zero one. |Read, and run, but no writing. The third is for everybody else. |Four is one zero zero. |Only read.",
 "|So nine switches fit into three digits. That's why octal is still alive.", tags=("chmod", "linux permissions", *T), acc="bin")
S.add("zero", "A trap in C and Java", "int x = 010;  x = ?", "010 = 8, not 10!", "2.2", "Why 010 Is Not 10 in C #shorts", "A zero in front means octal in C, C++ and Java.",
 [dict(k="num", y=2.2, size=1.9, v=[["010", "0.1", "dec"]]), dict(k="mark", ok=False, x=2.9, y=2.2, at="0.3", off="1.1"), dict(k="txt", y=0.6, h=0.72, v=[["10 ?", "0.2", "soft"], ["0 in front  =  octal", "1.1", "red"], ["1 × 8  +  0 × 1", "2.1"], ["8", "2.2", "bin"], ["phone 0824… as a number?", "3.1", "red"]]),
  dict(k="balls", y=-0.95, cols=4, r=0.4, v=[[8, "2.2", "bin"]], off="3.1"), dict(k="txt", y=-1.2, h=0.66, v=[["8 isn't an octal digit: error!", "3.2", "red"], ["store it as text", "3.3", "bin"]])],
 "In your program, you write |zero one zero. What number is that? |Ten? |No!",
 "In C, C plus plus and Java, |a zero in front has a secret meaning: this number is octal.",
 "So the one isn't worth ten. |It's worth eight. One times eight, plus zero. |Your variable is eight, and the compiler doesn't even warn you.",
 "Now think of a |phone number that starts with zero eight. |Eight isn't an octal digit, so you get an error. |Phone numbers are text, not numbers!", tags=("octal literal", "c programming", *T), acc="red")
S.add("squawk", "The code of every aeroplane", "Why never 8 or 9?", "3 bits: only 0 to 7", "2.1", "Why Aeroplane Codes Never Have an 8 #shorts", "Four octal digits, twelve bits, 4,096 codes.",
 [dict(k="tiles", t="7700", y=2.4, at="0.1", w=1.35), dict(k="txt", y=0.95, h=0.6, v=[["7700 = emergency", "0.2", "red"], ["every digit = 3 bits", "1.1", "soft"], ["111 = 7: the end", "2.1", "bin"], ["8 × 8 × 8 × 8 = 4,096 codes", "3.1", "dec"]]),
  dict(k="tiles", t="111111000000", y=-0.4, at="1.1", w=0.56, group=3, groupAt="1.1"), dict(k="txt", y=-1.9, h=0.6, v=[["12 pulses go down to the tower", "1.2", "soft"], ["8 would need a fourth bit: 1000", "2.2", "red"]])],
 "Every aeroplane sends |a code with four digits to the tower. |Seven seven zero zero means emergency. But no pilot in the world has a code with an eight or a nine. Why?",
 "Because |the code is sent as twelve pulses, three for each digit. |A pulse is there, or it's not there.",
 "|With three bits, seven is the end: one one one. |An eight would need a fourth bit. So all these codes are octal.",
 "And how many are there? |Eight times eight, times eight, times eight. Four thousand ninety six codes for the whole sky.", tags=("squawk code", "transponder", *T), acc="oct")
S.save()
