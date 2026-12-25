from tallkit import *
S = Shorts(__file__, "de146_verilog_data_types"); T = ("verilog", "overflow", "counter",)
S.add("train", "The train that suddenly disappears", "8 bits: axle 255, and one more = ?", "0: track free!", "1.2", "Why No Swiss Train May Have 256 Axles #shorts", "A counter with 8 bits, and a real rule for trains.",
 [pic("146", "hook", {}, steps=["0.1", "0.2", "1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["a sensor counts every axle", "0.1", "soft"], ["254 … 255 …", "0.2", "dec"], ["and the next one: 0!", "1.1", "red"], ["“track free”. But it's there!", "1.2", "red"], ["the rule: never exactly 256", "2.1", "dec"], ["Verilog: reg [7:0] = 8 bits", "3.1", "oct"], ["reg [8:0]: up to 511", "3.2", "bin"]])],
 "A freight train rolls through the night, and |a sensor counts every axle. As long as the counter isn't zero, the signal stays red. |Two hundred fifty four, two hundred fifty five.",
 "|And the next axle makes it zero! |Track free, says the signal. But the train is still there!",
 "|In Switzerland, there's really a rule for that: no train with exactly two hundred fifty six axles. All that, because a counter was too narrow.",
 "When you build a chip with Verilog, you decide how wide every number is. |Seven to zero means eight bits. |With one bit more, you can count up to five hundred eleven. So think, before your train disappears.", tags=("switzerland", "railway", "bug", *T), acc="red")
S.save()
