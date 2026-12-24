from tallkit import Shorts
S = Shorts(__file__, "de07_hexadecimal_and_decimal"); T = ("hexadecimal to decimal", "hex number")
S.add("two", "Hex to decimal", "2F = ?", "2F = 47", "1.3", "Hex to Decimal in 5 Seconds #shorts", "First digit times 16, plus the second digit.",
 [dict(k="tiles", t="2F", y=2.0, at="0.1", w=1.5, over=[["16", "0.2", "soft"], ["1", "0.2", "soft"]], ptr=["1.1", "1.2"], ptrOff="1.3"), dict(k="txt", y=0.35, h=0.85, v=[["2 × 16 = 32", "1.1"], ["F = 15", "1.2"], ["32 + 15 = 47", "1.3", "bin"], ["", "2.1"]]),
  dict(k="rows", y=0.4, gap=1.1, h=0.8, items=[dict(t="A0  =  10 × 16  =  160", at="2.1"), dict(t="7B  =  7 × 16 + 11  =  123", at="2.2"), dict(t="FF  =  15 × 16 + 15  =  255", at="2.3")])],
 "The hex number |two F. Which number is it for us? |The left place is worth sixteen, the right one is worth one.",
 "|Two times sixteen is thirty two. |F is fifteen. |Together: forty seven. That's all!",
 "Three more, try to be faster than me. |A zero: ten times sixteen, one hundred sixty. |Seven B: one hundred twelve plus eleven, one hundred twenty three. |F F: two hundred forty plus fifteen, two hundred fifty five. The biggest byte.",
 "Remember only one thing: the left digit counts the sixteens, the right one counts what's left over.", tags=T, acc="dec", letterA=True)
S.add("stack", "Decimal to hex, with balls", "200 = ? in hex", "200 = C8", "2.2", "200 in Hex: Just Count the Rows #shorts", "Rows of sixteen, and what is left.",
 [dict(k="balls", y=3.0, cols=16, r=0.185, v=[[192, "0.2", "bin"], [200, "1.2", "dec"]]), dict(k="txt", y=-2.6, h=0.75, v=[["200 balls", "0.1", "soft"], ["16 in every row", "1.1", "soft"], ["12 full rows, 8 left", "1.3"], ["12 = C", "2.1", "dec"], ["C and 8: C8", "2.2", "bin"], ["12 × 16 + 8 = 200", "3.1", "bin"]])],
 "How do you write |two hundred in hex? Take two hundred balls, |and put them in rows.",
 "|Sixteen balls in every row, because hex counts with sixteen. |And at the end, a few are left. Count: |twelve full rows, and eight balls.",
 "Now write it. Twelve must be one single sign: |C. And the rest, eight. |C eight. Finished!",
 "Check: |twelve times sixteen is one hundred ninety two, plus eight, two hundred. That's what division by sixteen really is: making rows.", tags=("decimal to hex", *T), acc="dec")
S.add("rpm", "Your car speaks hex", "1A F8 = ? turns a minute", "1A F8 = 1,726 rpm", "2.3", "Read the Engine Speed From Hex Bytes #shorts", "Two bytes, one number, divided by four.",
 [dict(k="tiles", t="1AF8", y=2.4, at="0.1", w=1.25, over=[["4096", "1.1", "soft"], ["256", "1.1", "soft"], ["16", "1.1", "soft"], ["1", "1.1", "soft"]], group=2, groupAt="0.1"),
  dict(k="rows", y=0.6, gap=0.85, h=0.66, items=[dict(t="1 × 4,096 = 4,096", at="1.2"), dict(t="10 × 256 = 2,560", at="1.3"), dict(t="15 × 16 + 8 = 248", at="1.4"), dict(t="together: 6,904", at="2.1", c="dec"), dict(t="6,904 ÷ 4 = 1,726", at="2.3", c="bin")])],
 "A mechanic connects a small device to a car, and the engine computer answers: |one A, F eight. How fast is the engine turning?",
 "Four digits, |four places. |One time four thousand ninety six. |A is ten: ten times two hundred fifty six. |And F eight is two hundred forty eight.",
 "|Together: six thousand nine hundred four. But that's not the answer yet! |The car counts in quarters of a turn. |So divide by four: one thousand seven hundred twenty six turns a minute.",
 "Why quarters? Because so the engine speed can be sent more exactly, without any point. And the same two bytes are in nearly every car.", tags=("obd", "car hacking", *T), acc="dec", letterA=True)
S.add("space", "You see this every day", "%20 = ?", "%20 = an empty space", "2.1", "What Is %20 in a Web Address? #shorts", "20 in hex is 32, and character 32 is the space.",
 [dict(k="txt", y=3.15, h=0.62, v=[["digital%20electronics", "0.1", "dec"]]), dict(k="tiles", t="20", y=0.8, at="1.1", w=1.4, over=[["16", "1.1", "soft"], ["1", "1.1", "soft"]]), dict(k="txt", y=-0.75, h=0.75, v=[["2 × 16 + 0 = 32", "1.2"], ["character 32 = space", "2.1", "bin"]]),
  dict(k="rows", y=-1.75, gap=0.8, h=0.66, items=[dict(t="%21  =  33  =  !", at="3.1", c="oct"), dict(t="%3F  =  63  =  ?", at="3.2", c="hex")])],
 "You copy a web address, and suddenly there's |a percent two zero in the middle. What is it?",
 "The two digits after the percent sign |are a hex number. |Two times sixteen, plus zero: thirty two. Not twenty!",
 "And in the big list of characters, number thirty two is |the empty space. A web address may not contain a space, so the browser writes its number.",
 "Two more. |Percent two one: thirty three, the exclamation mark. |Percent three F: sixty three, the question mark. Now you can read them all.", tags=("url encoding", "%20", *T), acc="dec")
S.add("temp", "A real sensor", "190 hex = ? °C", "190 hex = 25 °C", "2.2", "A Sensor Says 190. How Warm Is It? #shorts", "Hex to a number, then times the step of the sensor.",
 [dict(k="tiles", t="190", y=2.5, at="0.1", w=1.4, over=[["256", "1.1", "soft"], ["16", "1.1", "soft"], ["1", "1.1", "soft"]]), dict(k="txt", y=0.55, h=0.72, v=[["190 °C?  no!", "0.2", "red"], ["256 + 9 × 16", "1.2"], ["256 + 144 = 400", "1.3"], ["one step = 0.0625 °C", "2.1", "soft"], ["400 ÷ 16 = 25 °C", "2.2", "bin"], ["191 hex = 25.0625 °C", "3.1", "dec"]]), dict(k="num", y=-1.3, size=1.7, v=[["400", "1.3", "dec"], ["25 °C", "2.2", "bin"]])],
 "A tiny thermometer chip sends the number |one nine zero. |Is it burning in here?",
 "No, it's hex! |The places are worth two hundred fifty six, sixteen, and one. |Two hundred fifty six, plus nine times sixteen. |That's four hundred.",
 "And in the data sheet stands: |one step is a sixteenth of a degree. |So divide by sixteen: exactly twenty five degrees.",
 "One step more would be |one nine one. That's the smallest difference this chip can feel. Hex first, then the data sheet. That's the way with every sensor.", tags=("temperature sensor", "i2c", *T), acc="dec")
S.save()
