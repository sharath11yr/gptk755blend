from tallkit import *
S = Shorts(__file__, "de152_transmission_impairment"); T = ("transmission impairment", "communication", "history of technology",)
S.add("cable", "98 words in 16 hours", "1858, one message to America: how long?", "16 hours", "2.1", "The First Message Under the Atlantic Took 16 Hours #shorts", "Sharp pulses go in, and sleepy hills come out.",
 [pic("152", "hook", {}, steps=["0.1", "0.2", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["3,000 km through the ocean", "0.1", "soft"], ["short, sharp pulses go in", "0.2", "bin"], ["only a sleepy hill comes out", "1.1", "red"], ["98 words = 16 hours", "2.1", "red"], ["10 minutes for one word", "2.2", "dec"], ["every cable: weaker, wider", "3.1", "oct"], ["today: every bit is made new", "3.2", "bin"]])],
 "August eighteen fifty eight. For the first time, |a wire lies on the floor of the Atlantic ocean. The Queen sends a message to the president. |Short and sharp pulses go in.",
 "But three thousand kilometers later, |only a soft, sleepy hill comes out. If you send faster, all hills become one.",
 "So they had to send terribly slowly. |Ninety eight words took sixteen hours! |That's ten minutes for one single word.",
 "The sea did nothing, it was the cable itself. |Every cable makes a bit weaker, and wider. |Today, stations on the way look at every bit, and send a new, clean one. That's the best thing about digital: you can repair it.", tags=("atlantic cable", "history", "telegraph", *T), acc="red")
S.save()
