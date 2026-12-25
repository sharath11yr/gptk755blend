from tallkit import *
S = Shorts(__file__, "de104_race_around_condition"); T = ("race around condition", "jk flip flop",)
S.add("bell", "The school bell that never decides", "You let go. Where does the arm stop?", "nobody knows", "2.1", "Why an Old School Bell Rings by Itself #shorts", "Its own answer comes back, again and again: a race.",
 [pic("104", "hook", {}, steps=["0.1", "1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a magnet pulls: bang!", "0.1", "dec"], ["the arm opens its own contact", "1.1", "red"], ["it falls back: again!", "1.2", "dec"], ["it ends anywhere", "2.1", "red"], ["J = K = 1, and the clock is long", "3.1", "oct"], ["0 1 0 1 0 1 …: a race", "3.2", "red"], ["the repair: use only the edge", "3.3", "bin"]])],
 "You press the button of this old school bell, only once. |The current makes a magnet, and the magnet pulls the arm. Bang!",
 "|But the arm has opened its own contact! No current, no magnet. |So it falls back, closes the contact, and everything starts again.",
 "You let go. And where does the arm stop? |Nobody knows it before. For a bell, that's perfect. For a memory, it's a disaster!",
 "A J K memory can do the same. |If J and K are one, it flips, |and it flips again, as long as the clock is up. That's called a race. |So we let it look only at the edge of the clock.", tags=("electric bell", "exam", *T), acc="red", letterA=False)
S.save()
