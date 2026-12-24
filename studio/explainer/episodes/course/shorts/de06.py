from tallkit import Shorts
S = Shorts(__file__, "de06_binary_and_hexadecimal"); T = ("binary to hexadecimal", "hexadecimal")
S.add("four", "Binary to hex", "11111010 = ?", "11111010 = FA", "2.3", "Binary to Hex in Your Head #shorts", "Four bits are one hex digit.",
 [dict(k="tiles", t="11111010", y=2.1, at="0.1", group=4, groupAt="1.1", w=0.82), dict(k="txt", y=0.45, h=0.68, v=[["four bits together", "1.1", "soft"], ["1010  =  8 + 2  =  10  =  A", "1.2"], ["1111  =  8 + 4 + 2 + 1  =  15", "2.1"], ["15  =  F", "2.2"]]),
  dict(k="tiles", t="A", x=1.95, y=-1.2, at="1.3", w=1.4, colors=["dec"]), dict(k="tiles", t="F", x=-1.95, y=-1.2, at="2.3", w=1.4, colors=["dec"]), dict(k="txt", y=-2.75, h=0.56, v=[["A 10   B 11   C 12   D 13   E 14   F 15", "3.1", "soft"]])],
 "|Eight bits. Nobody can remember them. How do you write them with only two signs?",
 "Take |four bits together, from the right side. |One zero one zero: eight, plus two. Ten. |In hex, ten is the letter A.",
 "And the other four: |one one one one. Eight, four, two, one: fifteen. |Fifteen is the letter F, |so the byte is F A.",
 "|A is ten, B is eleven, and so on, up to F, fifteen. One byte is always exactly two signs. That's why programmers love hex.", tags=T, acc="dec", letterA=True)
S.add("back", "Hex to binary", "3C = ? in binary", "3C = 0011 1100", "2.3", "Hex to Binary: One Digit at a Time #shorts", "Every digit becomes four bits. Don't forget the zeros in front.",
 [dict(k="tiles", t="3C", y=2.7, at="0.1", w=1.35, ptr=["1.1", "2.1"], ptrOff="3.1"), dict(k="txt", y=1.05, h=0.7, v=[["3  =  2 + 1", "1.1"], ["always four places!", "1.3", "dec"], ["C  =  12  =  8 + 4", "2.1"], ["2 bits lost = a wrong number", "3.1", "red"]]),
  dict(k="tiles", t="0011", x=-2.05, y=-0.5, at="1.2", w=0.82, colors=["dec", "dec", None, None]), dict(k="tiles", t="1100", x=2.05, y=-0.5, at="2.2", w=0.82), dict(k="txt", y=-2.0, h=0.62, v=[["11 1100  →  read as 3C", "3.2", "soft"], ["C3 without zeros: 1100 11  →  33!", "3.3", "red"]])],
 "The hex number |three C. How does it look in binary?",
 "One digit after the other. |Three is two plus one. |Zero zero one one. |And always write all four places!",
 "|C is twelve. Eight, plus four. |One one zero zero. |So we have zero zero one one, one one zero zero.",
 "Why are the zeros so important? |If you forget them |at the very front, nothing happens. |But in the middle, everything moves, and you get a completely different number.", tags=("hex to binary", *T), acc="dec", letterA=True)
S.add("photo", "How does a computer know?", "Is this file a photo?", "FF D8 = a photo", "2.1", "Every JPEG Photo Starts With the Same 2 Bytes #shorts", "Not the name of the file decides, but its first bytes.",
 [dict(k="txt", y=2.85, h=0.7, v=[["holiday.txt", "0.1", "dec"]]), dict(k="tiles", t=["FF", "D8", "FF", "E0"], y=1.35, at="1.1", w=1.3, colors=["dec", "dec", None, None]),
  dict(k="txt", y=-0.1, h=0.62, v=[["the name says: a text?", "0.2", "red"], ["the first bytes of the file", "1.1", "soft"], ["1111 1111   1101 1000", "1.2"], ["every JPEG starts like this", "2.1", "bin"]]), dict(k="rows", y=-1.35, gap=0.85, h=0.62, items=[dict(t="89 50 4E 47  =  PNG picture", at="3.1", c="oct"), dict(t="25 50 44 46  =  PDF", at="3.2", c="hex")])],
 "Somebody sends you |a file, and calls it text. |But is it really a text? Your computer isn't fooled by the name.",
 "It looks inside, at the first bytes. |F F, D eight. |Sixteen bits, always the same.",
 "|Every JPEG photo in the world starts with F F, D eight. So it's a photo, whatever the name says.",
 "Every kind of file has such a sign. |Eighty nine, fifty, four E, forty seven: a PNG picture. |Twenty five, fifty, forty four, forty six: a PDF. And now you can read them!", tags=("file signature", "magic bytes", *T), acc="dec", letterA=True)
S.add("port", "One line in a real program", "PORT = 0xB4: which LEDs?", "B4 = 1011 0100", "2.2", "Read Any LED Port in Hex #shorts", "Two hex digits switch eight LEDs.",
 [dict(k="tiles", t="B4", y=2.8, at="0.1", w=1.2, ptr=["1.1", "2.1"], ptrOff="3.1"), dict(k="txt", y=1.35, h=0.66, v=[["one digit = four LEDs", "0.2", "soft"], ["B  =  11  =  8 + 2 + 1", "1.1"], ["4  =  4", "2.1"], ["LEDs 7, 5, 4 and 2", "3.1", "bin"]]),
  dict(k="tiles", t="10110100", y=0.1, at="1.2", w=0.8, lit=["1.2", "1.2", "1.2", "1.2", "2.2", "2.2", "2.2", "2.2"], dim=True, under=[[str(7 - i), "3.1", "soft"] for i in range(8)]),
  *[dict(k="lamp", x=-3.17 + i * 0.905, y=-1.95, r=0.32, c="#ff5a4d", v=1 if b == "1" else 0, at="0.1", on="1.3" if i < 4 else "2.3") for i, b in enumerate("10110100")]],
 "A microcontroller has eight LEDs, and in the program stands |only this: B four. |Which LEDs are on?",
 "Take the first digit. |B is eleven: eight, plus two, plus one. |One zero one one. |So these three are on.",
 "The second digit. |Four is just four. |Zero one zero zero. |One more light.",
 "Now count from the right side, and begin with zero. |Two, four, five and seven are on. You can read this faster than the computer writes it!", tags=("microcontroller port", "embedded c", *T), acc="red", letterA=True)
S.add("color", "The colour of a website", "#FF8800 = ?", "#FF8800 = orange", "3.1", "Read a Colour Code Like #FF8800 #shorts", "Two digits red, two digits green, two digits blue.",
 [dict(k="tiles", t="FF8800", y=2.5, at="0.1", group=2, groupAt="1.1", w=1.0, colors=["red", "red", "bin", "bin", "oct", "oct"]), dict(k="txt", y=1.0, h=0.62, v=[["three bytes: red, green, blue", "1.1", "soft"], ["FF = 255: everything", "2.1", "red"], ["88 = 136: about half", "2.2", "bin"], ["00 = nothing", "2.3", "oct"], ["orange!", "3.1", "dec"]]),
  dict(k="lamp", x=-2.4, y=-0.6, r=0.65, c="#ff2a1f", v=1, at="1.1", on="2.1"), dict(k="lamp", x=0, y=-0.6, r=0.65, c="#22d05a", v=0.53, at="1.1", on="2.2"), dict(k="lamp", x=2.4, y=-0.6, r=0.65, c="#2f7bff", v=0, at="1.1", on="2.3"), dict(k="lamp", x=0, y=-2.35, r=0.75, c="#ff8800", v=1, at="3.1", on="3.1")],
 "In every website, there are |codes like this one. Which colour is it? Try to guess.",
 "It's three bytes. |The first two digits are red, the next two green, and the last two blue.",
 "Red: |F F. That's two hundred fifty five, all of it. Green: |eighty eight in hex. Eight times sixteen, plus eight: one hundred thirty six, about one half. Blue: |nothing.",
 "Full red, and half green: |that's orange! And now you can read each colour code in the world.", tags=("hex color code", "html color", *T), acc="dec", letterA=True)
S.save()
