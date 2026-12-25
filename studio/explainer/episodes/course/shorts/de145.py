from tallkit import *
S = Shorts(__file__, "de145_hdl"); T = ("verilog", "hdl", "chip design",)
S.add("knees", "Engineers on their knees over a chip", "A drawing, 6 × 6 meters. And today?", "six lines of text", "2.1", "How Text Becomes a Chip #shorts", "Nobody crawls over the drawing any more. We write.",
 [pic("145", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.75, h=0.66, v=[["on their knees, with pencils", "0.1", "dec"], ["one mistake: a year is lost", "1.1", "red"], ["today: 6 lines = an adder", "2.1", "bin"], ["assign s = a + b;", "2.2", "oct"], ["text → gates → places → chip", "3.1", "dec"], ["not a program: a circuit!", "3.2", "red"]])],
 "About nineteen eighty. On the floor lies the drawing of a chip, six meters wide and six meters long. And engineers crawl over it, |on their knees, with colored pencils.",
 "They check every single line. |If they miss one mistake, the chip is dead, and a year of work is lost.",
 "Today, a chip has a hundred thousand times more transistors, and nobody crawls any more. We write! |These six lines are a complete adder for eight bits. |The most important one says: s is a plus b.",
 "|A tool turns this text into gates, and finds a place for each of them. |But remember, it isn't a program that runs line by line. It's a circuit, and every line works all the time.", tags=("vlsi", "chip", "engineering", *T), acc="oct")
S.save()
