from tallkit import *
S = Shorts(__file__, "de98_latches"); T = ("sr latch", "memory", "safety",)
S.add("saw", "The saw that stays off", "The power comes back. Does it start?", "no: it forgot “start”", "2.1", "Why a Saw Doesn't Start Again by Itself #shorts", "Start, stop, and a memory that forgets at the right moment.",
 [pic("98", "hook", {}, st=[{"at": "0.1", "e": "cut"}, {"at": "0.2", "e": "hand"}, {"at": "1.1", "e": "back"}]), dict(k="txt", y=-1.6, h=0.7, v=[["the power goes off", "0.1", "soft"], ["your hand is on the saw!", "0.2", "red"], ["the power is back!", "1.1", "red"], ["it stands still: safe", "2.1", "bin"], ["S: start = remember 1", "3.1", "bin"], ["R: stop = remember 0", "3.2", "red"], ["no power = 0", "3.3", "dec"]])],
 "A saw is running in a workshop. |Suddenly, the power goes off, and it stops. |You put your hand on it, to clean it.",
 "|And now the power comes back! What happens?",
 "|Nothing. The saw stands still, and your fingers are safe. Because its little memory has forgotten the start button.",
 "How does it work? |Press start, and it remembers a one. The saw runs, and you can let go of the button. |Press stop, and it remembers a zero. |And without power, it goes back to zero, too. That's an S R latch, and it's in every good machine.", tags=("workshop", "relay", *T), acc="red")
S.save()
