from tallkit import *
S = Shorts(__file__, "de144_cpu_architecture"); T = ("microprocessor", "8085", "cpu",)
S.add("rover", "The boring chip that drove on Mars", "Which chip was in the rover of 1997?", "an 8085", "1.1", "The Chip From Your College Lab Drove on Mars #shorts", "Fetch, decode, execute: from 1976 up to your phone.",
 [pic("144", "hook", {}, steps=["0", "0", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["it finds its way around stones", "0.1", "soft"], ["the 8085 from your college!", "1.1", "bin"], ["100,000 commands a second", "1.2", "dec"], ["1. fetch the command", "2.1", "dec"], ["2. decode: what does it mean?", "2.2", "oct"], ["3. execute: do it", "2.3", "bin"], ["your phone: the same 3 steps", "3.1", "bin"]])],
 "Nineteen ninety seven. A small rover, not bigger than a microwave oven, rolls over Mars. |It finds its way around stones, and talks to Earth.",
 "And its brain? No supercomputer! |It's the eighty eighty five, the same processor that you learn in college. |It did about one hundred thousand commands in a second.",
 "How can such a simple chip do that? Every processor does the same three steps. |It gets the command from the memory. |It finds out what it means. |And it does it.",
 "|Your phone does exactly the same, only thousands of times faster. So the old and boring chip isn't boring at all: it's the easiest way to understand all of them.", tags=("sojourner", "nasa", "space", *T), acc="red")
S.save()
