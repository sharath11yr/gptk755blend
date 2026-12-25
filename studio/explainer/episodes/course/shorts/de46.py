from tallkit import *
S = Shorts(__file__, "de46_cmos_nand_nor"); T = ("cmos", "nand gate", "vlsi")
S.add("build", "Draw every CMOS gate", "CMOS NAND: how do you start?", "when must Y be 0?", "0.2", "Draw Any CMOS Gate With One Question #shorts", "AND is in a row, OR is side by side, and the top is the mirror.",
 [pic("46", "build", {}, steps=["1.1", "2.1"], lines=[]), dict(k="txt", y=-1.75, h=0.7, v=[["when must Y be 0?", "0.2", "dec"], ["if A AND B are 1", "1.1", "oct"], ["AND = one behind the other", "1.2", "oct"], ["the top is the mirror", "2.1", "dec"], ["side by side, with P switches", "2.2", "dec"], ["4 switches: finished!", "2.3", "bin"], ["NOR: OR = side by side", "3.1", "hex"], ["and the top in a row", "3.2", "hex"]])],
 "|Exams love this drawing, and students learn it by heart. Don't! Ask only one question: |when must the output be zero?",
 "|For a NAND: if A and B are one. |And means, one behind the other. So put two N switches in a row, down to ground.",
 "|Now the top. It's always the mirror. |In a row becomes side by side, with two P switches. |Four switches, and the NAND is finished!",
 "Try the NOR. |When is it zero? If A or B is one. Or means side by side. |So at the top, they're in a row. You can draw every gate like this.", tags=("exam", "cmos nand", "drawing", *T), acc="oct", letterA="gate")
S.add("rain", "Build it: a rain alarm", "10 MΩ and 1 MΩ at 5 V = ?", "0.45 V: a clear 0", "2.1", "This Gate Saves Your Washing From the Rain #shorts", "One drop of water, one NAND gate, and it calls you.",
 [pic("46", "rain", {}, steps=["1.1", "1.3", "2.1"], lines=[]), dict(k="txt", y=-1.6, h=0.7, v=[["two copper lines", "1.1", "dec"], ["they don't touch: input = 1", "1.2", "soft"], ["the first drop falls", "1.3", "oct"], ["5 × 1 ÷ (10 + 1) = 0.45 V", "2.1", "bin"], ["a 0 goes in: alarm!", "2.2", "red"], ["the input takes no current", "3.1", "bin"]]) ],
 "Your washing hangs on the terrace, and you're inside. How do you know when it begins to rain?",
 "Build this. |A sensor is only two thin copper lines, very close together. |They don't touch each other, so a big resistor holds the input at one. |And now the first drop falls!",
 "The water connects the two lines, with about one million ohms. |The input falls to zero point four five volts. That's a clear zero. |And a NAND with a zero at one input says one: alarm!",
 "It only works, because |a CMOS input takes almost no current. Not even ten million ohms are too much for it.", tags=("rain alarm", "project", "sensor", *T), acc="oct")
S.add("trap", "A trap for thieves in a chip", "The copy is perfect, and it's dead. Why?", "6 fake switches", "2.1", "The Trap Inside the Famous Z80 Chip #shorts", "They look like normal transistors. They aren't.",
 [pic("46", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["he copies it, line by line", "0.1", "red"], ["red crosses green: a switch", "1.1", "dec"], ["a perfect copy … and dead", "1.2", "red"], ["6 traps in the Z80 chip", "2.1", "bin"], ["they only look normal", "2.2", "dec"], ["it cost them half a year", "3.1", "oct"]])],
 "Somebody wants to steal a chip. He puts it under the microscope, |and copies it, line by line.",
 "|Wherever a red line crosses a green one, there's a switch. So it's easy, right? The copy looks perfect. |But it doesn't work!",
 "|In the famous Z eighty chip, the designers hid six traps. |Switches that look completely normal, but behave in a different way. The picture can't show, what was done to the silicon below.",
 "Later, an engineer of a company that had copied the chip told the designer: |your traps cost us half a year!", tags=("z80", "chip design", "computer history", *T), acc="red")
S.save()
