from tallkit import *
S = Shorts(__file__, "de111_shift_registers"); T = ("shift register", "flip flop",)
S.add("buckets", "The people stay, the water walks", "How did they stop a fire before engines?", "a chain of buckets", "1.1", "How People Stopped a Fire Without a Fire Engine #shorts", "A shift register, made of people and buckets.",
 [pic("111", "hook", {}, beats=["1.1", "1.2", "1.3", "2.1", "2.2", "3.1", "3.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["the water is far away", "0.1", "red"], ["now! give it to the next one", "1.1", "dec"], ["now!", "1.2", "dec"], ["now!", "1.3", "dec"], ["the people stay …", "2.1", "soft"], ["… and the water walks", "2.2", "bin"], ["people = flip-flops", "3.1", "oct"], ["buckets = bits", "3.2", "bin"]])],
 "A house is burning, and |the water is far away. Before there were fire engines, people stood in a row, and nobody walked.",
 "|Now! Everybody gives the bucket to the next one. |Now! |Now!",
 "|The people stay where they are, |and the water walks!",
 "|Replace the people by flip-flops, |and the buckets by bits. Then you've got a shift register: at every beat of the clock, every bit goes one place further. That's how your computer sends bits over one single wire.", tags=("fire", "history", *T), acc="red")
S.save()
