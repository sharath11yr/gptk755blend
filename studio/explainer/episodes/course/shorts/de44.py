from tallkit import *
S = Shorts(__file__, "de44_diode_gates"); T = ("diode", "logic gates")
S.add("clock", "The plug was out for a week", "Why is the time still right?", "2 diodes and a coin cell", "1.3", "Why Your PC Still Knows the Time #shorts", "Two diodes are an OR gate, and it chooses the power.",
 [pic("44", "clock", {}, steps=["1.1"], st=[{"at": "1.3", "v": "0"}, {"at": "2.1", "v": "1"}]), dict(k="txt", y=-1.6, h=0.7, v=[["and the time is correct!", "0.1", "dec"], ["two diodes, one wire", "1.1", "soft"], ["the higher voltage wins", "1.2", "bin"], ["no plug: the coin cell", "1.3", "dec"], ["plug in: the cell sleeps", "2.1", "bin"], ["it lives for years", "2.2", "bin"], ["wrong time? change the cell!", "3.1", "red"]])],
 "You pull out the plug of your computer for a whole week. Then you switch it on again, |and the time is still correct! How?",
 "There's a small coin cell inside. |And two diodes lead to the same wire. |The higher voltage wins, so the power supply does the work, and the coin cell rests. |Pull the plug, and the other door opens. The coin cell takes over!",
 "|Plug it in again, and the cell sleeps. |That's why it lives for many years.",
 "|So when your computer shows the wrong date every morning, you don't need a new one. You only need a new coin cell.", tags=("cmos battery", "motherboard", "pc repair", *T), acc="bin")
S.add("volts", "The number every exam wants", "5 V into a diode OR = ? V", "4.3 V", "1.2", "Why It's 4.3 Volts and Not 5 #shorts", "The door has a spring, and it costs 0.7 volts.",
 [pic("44", "spring", {"0.1": "1.1", "0.2": "1.3"}, lines=[], off="2.1"), pic("44", "loss", {}, at="2.1", steps=["2.1", "2.2", "2.3"]), dict(k="txt", y=-1.6, h=0.7, v=[["a diode = a door", "0.1", "soft"], ["the spring costs 0.7 V", "1.1", "dec"], ["5 − 0.7 = 4.3 V", "1.2", "bin"], ["from the other side: shut", "1.3", "red"], ["4.3 … 3.6 … 2.9 … 2.2", "2.1", "dec"], ["a safe 1 needs 2 V", "2.2", "soft"], ["fifth gate: 1.5 V. Dead!", "2.3", "red"], ["so chips use transistors", "3.1", "bin"]])],
 "A diode is |a door that opens only to one side. Five volts push it open. How many volts come out?",
 "The door has a small spring, |and to push it open costs you zero point seven volts. |So only four point three are left. |And from the other side, it stays shut.",
 "Now put five of these gates in a row. |Four point three, three point six, two point nine, two point two. |A safe one needs at least two volts. |After the fifth gate, our one is dead!",
 "|That's why nobody builds a big computer only out of diodes. You need a transistor, that makes the signal strong again.", tags=("0.7 v", "exam", "diode or gate", *T), acc="red")
S.add("baby", "The father of all your photos", "The first digital photo: how big?", "176 × 176 pixels", "2.1", "One of the First Digital Photos Was a Baby #shorts", "A computer with ten thousand diodes scanned it.",
 [pic("44", "seac", {}, steps=["1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["1950: SEAC", "0.1", "soft"], ["10,500 diodes for the logic", "1.1", "dec"], ["tubes make it strong again", "1.2", "oct"], ["176 × 176 pixels", "2.1", "bin"], ["= 30,976 pixels", "2.2", "bin"], ["your phone: 50,000,000", "3.1", "dec"], ["about 1,600 times more", "3.2", "bin"]])],
 "In nineteen fifty, in America, |a computer was built with the name SEAC.",
 "It was a strange machine. |More than ten thousand diodes did all of its logic. |And vacuum tubes made the signals strong again.",
 "A few years later, an engineer scanned a photo of his little son with it. |One hundred seventy six by one hundred seventy six pixels. |That's about thirty one thousand.",
 "|Your phone takes fifty million. |That's sixteen hundred times more. And every one of your photos goes back to this baby.", tags=("computer history", "digital photo", *T), acc="dec")
S.save()
