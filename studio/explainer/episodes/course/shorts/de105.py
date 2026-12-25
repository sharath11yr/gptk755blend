from tallkit import *
S = Shorts(__file__, "de105_master_slave_jk_flip_flop"); T = ("master slave flip flop", "flip flop",)
S.add("heart", "The flip-flop in your chest", "Two doors. Can both be open?", "never both", "1.2", "Your Heart Works Like a Flip-Flop #shorts", "Two doors, never open together: master and slave.",
 [pic("105", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["door 1 opens: blood comes in", "0.1", "red"], ["door 1 shuts, door 2 opens", "1.1", "dec"], ["never both!", "1.2", "bin"], ["100,000 times a day", "2.1", "dec"], ["clock 1: the first latch looks", "3.1", "oct"], ["clock 0: the second one shows it", "3.2", "bin"], ["nothing runs through", "3.3", "bin"]])],
 "Put your hand on your heart. There's a pump with two doors. |Door one opens, and the room fills with blood. Door two is shut.",
 "|Then door one shuts, door two opens, and the blood goes out. |Never both at the same time!",
 "|It does this about seventy times in a minute, one hundred thousand times a day. If a door doesn't shut, the blood runs back.",
 "A flip-flop has two doors, too. |The clock is one: the first latch looks at the input. |The clock is zero: the first one shuts, and the second one shows the bit. |So nothing can run through. It's called master and slave.", tags=("heart", "biology", *T), acc="red")
S.save()
