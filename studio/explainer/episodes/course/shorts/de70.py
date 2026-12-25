from tallkit import *
S = Shorts(__file__, "de70_full_adder"); T = ("full adder", "binary addition",)
S.add("game", "A game inside of a game", "Which machine is in the middle?", "an adder", "2.1", "A Computer Inside a Game Runs the Same Game #shorts", "One step in a second, built out of thousands of blocks.",
 [pic("70", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a game runs in the game!", "0.1", "dec"], ["one step in a second", "1.1", "red"], ["built for months", "1.2", "soft"], ["the adder: A + B + carry", "2.1", "bin"], ["1 + 1 + 1 = 11", "2.2", "bin"], ["2 half adders + 1 OR", "3.1", "oct"], ["8 of them add a byte", "3.2", "dec"]])],
 "This computer is built inside of a game, out of thousands of blocks. And on its screen |runs a small version of the same game!",
 "|It makes only one step in a second. |And its builders needed months.",
 "|In the middle, there's a little machine that every computer needs: the full adder. |It adds three bits: A, B, and the carry of the neighbor. One plus one plus one is one one.",
 "And how do you build it? |Two half adders, and one OR gate. |Put eight of them in a row, and you can add two bytes. In a game, or in your phone.", tags=("gaming", "redstone", *T), acc="red", letterA="gate")
S.save()
