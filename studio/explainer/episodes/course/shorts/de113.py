from tallkit import *
S = Shorts(__file__, "de113_sipo_shift_register"); T = ("shift register", "sipo", "74hc595",)
S.add("bus", "The sign of the bus", "Hundreds of lamps. How many wires?", "only a few", "1.1", "Hundreds of Lamps on Only a Few Wires #shorts", "Serial in, parallel out: bits walk in one by one.",
 [pic("113", "hook", {}), dict(k="txt", y=-1.6, h=0.7, v=[["every lamp: on or off", "0.1", "soft"], ["behind it: a few thin wires!", "1.1", "bin"], ["one bit after the other", "2.1", "dec"], ["until everyone is at its place", "2.2", "dec"], ["show! all at the same moment", "2.3", "bin"], ["Arduino: 3 pins, 8 LEDs", "3.1", "oct"], ["two chips: 16. Still 3 pins!", "3.2", "bin"]])],
 "This bus sign has hundreds of small lamps, and |every one of them can be on or off. Does every lamp have its own wire? The cable would be thicker than your arm!",
 "|Open it, and you find only a few thin wires. How?",
 "The bits walk in, |one after the other, |until everyone is at its place. |Then one signal says: show! And all lamps change at the same moment.",
 "You can build it, too. |With a small chip and three pins of your Arduino, you control eight L E D lamps. |With two chips, sixteen, and it's still only three pins!", tags=("arduino", "led matrix", "project", *T), acc="dec")
S.save()
