from tallkit import *
S = Shorts(__file__, "de77_bcd_adder"); T = ("bcd adder", "binary coded decimal",)
S.add("six", "The chip adds six. Why?", "8 + 6 on a cricket board = ?", "1110 + 0110 = 4, carry 1", "2.2", "Why a Scoreboard Chip Adds 6 to Your 6 #shorts", "38 runs, a six, and a strange little trick.",
 [pic("77", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["38, and a six!", "0.1", "dec"], ["8 + 6 = 1110", "1.1", "soft"], ["no digit for 14!", "1.2", "red"], ["add 6 more", "2.1", "dec"], ["= 1 0100:  4, carry 1", "2.2", "bin"], ["44!", "2.3", "bin"], ["4 bits: 16 numbers", "3.1", "oct"], ["10 used, so jump over 6", "3.2", "oct"]])],
 "Thirty eight runs are on the board. |And the batter hits a six! So the chip must add eight and six.",
 "|The adder says: one one one zero. That's fourteen. |But there's no such digit! A digit can only go up to nine.",
 "So the chip does something strange. |It adds six more. |And out comes a four, and a one for the neighbor. |Forty four. Right!",
 "Why six? |Four bits can count to sixteen. |But we use only ten of these numbers. So six are never used, and if you add six, you jump over them.", tags=("cricket", "scoreboard", "exam", *T), acc="dec")
S.save()
