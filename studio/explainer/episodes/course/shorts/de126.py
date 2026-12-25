from tallkit import *
S = Shorts(__file__, "de126_state_machines"); T = ("finite state machine", "state diagram", "game ai",)
S.add("ghost", "Does the ghost have a brain?", "It hunts, it runs away. Who decides?", "4 circles and some arrows", "2.1", "The Ghosts in Pac-Man Don't Think #shorts", "A state machine: always in exactly one circle.",
 [pic("126", "hook", {}, st=[{"at": "1.1", "m": "rest"}, {"at": "1.2", "m": "fear"}, {"at": "1.3", "m": "eyes"}, {"at": "2.1", "m": "hunt"}]), dict(k="txt", y=-1.6, h=0.7, v=[["it hunts you", "0.1", "red"], ["then it goes to its corner", "1.1", "dec"], ["you eat the big point: it runs!", "1.2", "oct"], ["only the eyes fly home", "1.3", "soft"], ["always in exactly one circle", "2.1", "bin"], ["4 circles = 2 flip-flops", "3.1", "dec"], ["lifts and washing machines, too", "3.2", "bin"]])],
 "A game from nineteen eighty. |A ghost hunts you, and it seems to think!",
 "|Then it loses interest, and goes to its corner. |You eat the big point, and it turns blue, and runs away. |You catch it, and only the eyes fly home.",
 "|Is there a small brain inside? No. There are four circles, and some arrows. The ghost is always in exactly one circle.",
 "That's called a state machine. |Four circles need only two flip-flops, and the gates decide which arrow comes next. |Your lift, your washing machine and every traffic light work like this, too.", tags=("pacman", "gaming", *T), acc="red")
S.save()
