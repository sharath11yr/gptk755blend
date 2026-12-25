from tallkit import *
S = Shorts(__file__, "de67_variable_entrant_map"); T = ("karnaugh map", "variable entrant map",)
S.add("depends", "Do we play on Saturday?", "Not yes, not no. What then?", "it depends on the rain", "1.1", "Yes, No, or It Depends: a Smarter Truth Table #shorts", "In this map, a letter can live in a room.",
 [pic("67", "hook", {}, steps=["0.1", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["Monday yes, Tuesday no", "0.1", "soft"], ["Saturday: only without rain", "1.1", "dec"], ["not 1, not 0: write R̅", "1.2", "dec"], ["C = 0 → 0,   C = 1 → 1", "2.1", "soft"], ["two lines become: C", "2.2", "bin"], ["8 lines → 4 rooms", "2.3", "bin"], ["half the work in an exam", "3.1", "oct"]])],
 "On which days do we play football? |Monday yes, Tuesday no, Wednesday yes. That's easy. And on Saturday?",
 "|It depends on the rain! So you don't write yes, and you don't write no. |You write: only if there's no rain.",
 "You can do the same with a truth table. Look at two lines that belong together. |C is zero, the answer is zero. C is one, the answer is one. |So the answer is C! Write this letter into one room. |Now eight lines fit into four rooms.",
 "|The table is half as big, and in an exam, you save half of the time.", tags=("exam trick", "football", *T), acc="dec")
S.save()
