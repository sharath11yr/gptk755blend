from tallkit import *
S = Shorts(__file__, "de88_seven_segment_decoder"); T = ("seven segment display", "decoder",)
S.add("hello", "Your calculator says hello", "0.7734, upside down = ?", "hELLO", "1.2", "Type 0.7734 and Turn Your Calculator #shorts", "Seven small lines, and one decoder for each digit.",
 [pic("88", "hook", {}, steps=["0.1", "1.1"], rows=[{"at": "1.2", "t": "hELLO!", "x": 6.0, "y": 1.8, "h": 0.7, "c": "dec"}]), dict(k="txt", y=-1.6, h=0.7, v=[["type 0.7734", "0.1", "dec"], ["now turn it", "1.1", "soft"], ["it says hello!", "1.2", "bin"], ["7 lines for every digit", "2.1", "oct"], ["1 = 2 lines,  7 = 3,  8 = all 7", "2.2", "dec"], ["4 bits in, 7 wires out", "3.1", "bin"], ["a small line: 0 or 1", "3.2", "bin"]])],
 "Take a pocket calculator, and type this number: |zero, point, seven, seven, three, four.",
 "|Now turn it upside down. |It says hello!",
 "Why does it work? |Every digit is made of only seven small lines. |The one needs two of them, the seven needs three, and the eight needs all.",
 "Behind each digit, there's a small circuit. |Four bits come in, and seven wires go out, one for every line. |It's in your microwave, in every lift, and in the pump, where you buy petrol.", tags=("calculator trick", "bcd to 7 segment", *T), acc="red")
S.save()
