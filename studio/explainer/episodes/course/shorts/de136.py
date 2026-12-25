from tallkit import *
S = Shorts(__file__, "de136_ram_and_rom"); T = ("rom", "memory", "apollo",)
S.add("rope", "The program that was woven by hand", "1969: where was the Moon program?", "in a rope of wire and rings", "1.2", "The Moon Program Was Woven by Hand #shorts", "Through the ring: 1. Around it: 0.",
 [pic("136", "hook", {}, steps=["0.1", "1.1", "1.2"], rds=[{"at": "3.1", "w": 0}]), dict(k="txt", y=-1.6, h=0.7, v=[["with needle and wire!", "0.1", "dec"], ["through the ring: 1", "1.1", "bin"], ["around the ring: 0", "1.2", "soft"], ["one program: many weeks", "2.1", "red"], ["one wrong stitch = one wrong bit", "2.2", "red"], ["no power cut can delete it", "3.1", "bin"], ["= a ROM: only for reading", "3.2", "oct"]])],
 "This is the program that flew to the Moon. No joke! In nineteen sixty nine, software was woven by hand, |with needle and wire.",
 "|If the wire goes through a ring, that's a one. |If it goes around, that's a zero.",
 "|Women in a factory wove for weeks, for one single program. |Every wrong stitch was a wrong bit.",
 "But this memory couldn't forget. |No lightning, and no power cut could delete it. You'd have to cut it apart with scissors. |A memory that you can only read is called a ROM. There's one in your washing machine, but nobody weaves it any more.", tags=("moon landing", "nasa", "space", *T), acc="dec")
S.save()
