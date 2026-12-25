from tallkit import *
S = Shorts(__file__, "de91_binary_bcd_converter"); T = ("code converter", "digital electronics",)
S.add("excel", "The famous Excel mistake", "850 × 77.1 = ?", "65,535, but it showed 100,000", "1.2", "Excel Calculated Correctly and Showed It Wrong #shorts", "A bug in 2007, in the step from binary to digits.",
 [pic("91", "hook", {}, steps=["0.1", "1.1", "1.2", "", "", ""]), dict(k="txt", y=-1.6, h=0.7, v=[["850 × 77.1", "0.1", "dec"], ["it says: 100,000", "1.1", "red"], ["right: 65,535", "1.2", "bin"], ["inside: calculated correctly!", "2.1", "bin"], ["wrong: binary → digits", "2.2", "red"], ["a code converter", "3.1", "oct"], ["repaired after some days", "3.2", "bin"]])],
 "In the year two thousand seven, somebody typed this into Excel. |Eight hundred fifty, times seventy seven point one.",
 "|The program answered: one hundred thousand! |But the right answer is sixty five thousand, five hundred thirty five.",
 "And now the strange part. |The computer had calculated correctly! |Only the last step was wrong: from the bits in the memory to the digits on the screen.",
 "This step is called |a code converter. It translates one code into another one, and it's in every calculator, clock and display. |The bug was repaired after some days.", tags=("excel", "bug", "microsoft", *T), acc="red")
S.save()
