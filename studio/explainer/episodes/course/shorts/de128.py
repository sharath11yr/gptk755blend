from tallkit import *
S = Shorts(__file__, "de128_state_reduction"); T = ("state reduction", "state machine",)
S.add("tic", "Tic tac toe has only three beginnings", "9 places for the first X. Really 9?", "only 3", "1.3", "Tic Tac Toe Has Only Three Beginnings #shorts", "Throw away twins, and your circuit gets smaller.",
 [pic("128", "hook", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["9 places, 9 beginnings?", "0.1", "soft"], ["turn the board: the same game!", "1.1", "dec"], ["4 corners, 4 sides, 1 middle", "1.2", "dec"], ["only 3 real ones", "1.3", "bin"], ["5,478 boards → 765", "2.1", "bin"], ["the same answers = twins", "3.1", "oct"], ["5 circles → 4: 2 flip-flops", "3.2", "bin"]])],
 "Tic tac toe. The first cross can go to nine places. |So there are nine different beginnings, right?",
 "No! |Turn the board a little. This corner, and this corner, are the same game. |All corners are twins, all sides are twins, and the middle stands alone. |Only three beginnings are real.",
 "|For the whole game, there are five thousand, four hundred seventy eight boards. Only seven hundred sixty five are really different.",
 "In a state machine, we do the same. |Two circles that always give the same answers are twins, so throw one away. |A smaller machine needs fewer flip-flops and fewer gates, and nobody outside can see a difference.", tags=("tic tac toe", "game theory", "exam", *T), acc="dec")
S.save()
