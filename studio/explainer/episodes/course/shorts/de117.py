from tallkit import *
S = Shorts(__file__, "de117_universal_shift_register"); T = ("universal shift register", "stepper motor",)
S.add("motor", "A motor that never simply runs", "4 coils, 4 commands. How does it turn?", "one coil after the other", "1.1", "Why This Motor Can Stop Exactly There #shorts", "A 1 walks through a register, and the motor follows it.",
 [pic("117", "hook", {}, st=[{"at": "+0.0", "m": "11"}, {"at": "1.1", "m": "01"}, {"at": "1.2", "m": "00"}, {"at": "2.1", "m": "10"}, {"at": "2.2", "m": "00"}]), dict(k="txt", y=-1.6, h=0.7, v=[["four coils", "0.1", "soft"], ["the 1 walks right", "1.1", "bin"], ["hold: exactly there!", "1.2", "dec"], ["the 1 walks left", "2.1", "oct"], ["hold", "2.2", "dec"], ["00 hold   01 right", "3.1", "bin"], ["10 left   11 load", "3.2", "bin"]])],
 "In a printer, a small motor moves the head. But this motor doesn't simply run. It has |four coils, and you must switch them on in the right order.",
 "|One coil after the other: it turns to the right. |Stop, and it holds exactly there.",
 "|The other order, and it turns to the left. |And hold again.",
 "Behind it is one single chip: a register that can do everything. |With two bits, you tell it: hold, or walk right. |Walk left, or load new bits. Printers and three D printers move like that, step by step.", tags=("3d printer", "robotics", *T), acc="dec")
S.save()
