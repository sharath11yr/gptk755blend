from tallkit import *
S = Shorts(__file__, "de93_bcd_excess3_converter"); T = ("excess 3 code", "code converter",)
S.add("caesar", "Caesar's secret letters", "L FDPH = ?", "I CAME", "1.2", "Can You Read Caesar's Secret Letter? #shorts", "Move three. Old computers did the same with digits.",
 [pic("93", "hook", {}, go="1.2", strip="1.1"), dict(k="txt", y=-1.6, h=0.7, v=[["nobody could read it", "0.1", "soft"], ["3 steps back in the alphabet", "1.1", "dec"], ["L → I,   F → C", "1.2", "bin"], ["it says: I CAME", "1.3", "bin"], ["old computers: digit + 3", "2.1", "oct"], ["5 → 8 = 1000", "2.2", "oct"], ["flip it: 0111 = 4 = 9 − 5", "3.1", "bin"]])],
 "Two thousand years ago, Julius Caesar wrote secret letters. They looked like this, |and his enemies couldn't read them. Can you?",
 "The trick was very small. |Go three steps back in the alphabet. |L becomes I, and F becomes C. |I came!",
 "And the same trick works inside of old computers, only with digits. |They added three to every digit. |So five is stored as eight: one zero zero zero.",
 "Why? |Flip all the bits, and you get zero one one one. That's the code for four. And five plus four is nine! So for minus, the machine only had to flip bits.", tags=("caesar cipher", "secret code", "history", *T), acc="red")
S.save()
