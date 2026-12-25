from tallkit import *
S = Shorts(__file__, "de127_sequence_detector"); T = ("sequence detector", "state machine", "game",)
S.add("code", "The most famous code of all games", "10 buttons. How does it notice?", "it remembers one number", "2.1", "How a Game Notices the Secret Code #shorts", "A sequence detector from 1988, on millions of T-shirts.",
 [pic("127", "hook", {}, go="0.1"), dict(k="txt", y=-1.6, h=0.7, v=[["and you have 30 lives!", "0.2", "bin"], ["thousands of buttons …", "1.1", "soft"], ["it can't remember them all", "1.2", "red"], ["how much is already right?", "2.1", "dec"], ["right button: one step on", "2.2", "bin"], ["wrong one: back", "2.3", "red"], ["10 steps = 4 flip-flops", "3.1", "oct"]])],
 "A very hard game, from nineteen eighty eight. |Up, up, down, down, left, right, left, right, B, A. |And suddenly, you have thirty lives!",
 "But how does the game notice it? |You press thousands of buttons. |It can't remember all of them!",
 "And it doesn't have to. |It only remembers one small number: how much of the code is already right. |The right button: one step further. |A wrong one: back.",
 "|Ten steps fit into four flip-flops. That's a sequence detector, the favorite question of every exam. Your phone uses the same idea, when it waits for the start of a message.", tags=("konami code", "cheat code", "gaming", *T), acc="dec")
S.save()
