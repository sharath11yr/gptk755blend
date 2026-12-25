from tallkit import *
S = Shorts(__file__, "de115_pipo_shift_register"); T = ("register", "pipo", "real time clock",)
S.add("hour", "One whole hour wrong!", "9:59:59 → read → 9:00. Why?", "the clock jumped in between", "1.2", "The Clock Was Right, and the Time Was Wrong #shorts", "Read all bits at the same moment, or you get nonsense.",
 [pic("115", "hook", {}, rh="0.2", jump="1.1", rm="1.2", res="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["1 second before 10", "0.1", "soft"], ["it reads the hours: 9", "0.2", "dec"], ["now it jumps to 10!", "1.1", "red"], ["it reads the minutes: 00", "1.2", "dec"], ["it believes: 9:00", "2.1", "red"], ["first copy everything at once", "3.1", "bin"], ["then read the copy, slowly", "3.2", "bin"]])],
 "A small computer wants to know the time. |It's one second before ten. |First, it reads the hours: nine.",
 "|And exactly now, the clock jumps to ten! |Then it reads the minutes: zero, zero.",
 "|So it believes, it's nine o'clock. One whole hour wrong! And nobody made a mistake. The clock was right, and the program was right, too.",
 "The solution is a register. |In one single moment, it copies the hours, the minutes and the seconds. |Then the computer can read the copy as slowly as it wants. Good clock chips have it inside.", tags=("rtc", "arduino clock", "bug", *T), acc="red")
S.save()
