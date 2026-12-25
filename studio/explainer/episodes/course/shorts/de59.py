from tallkit import *
S = Shorts(__file__, "de59_two_level_logic"); T = ("two level logic", "digital circuits",)
S.add("tennis", "More points, and still lost", "14 points against 12. Who wins?", "the one with 12!", "2.1", "He Won More Points and Lost the Match #shorts", "Points make games, and games make a match. Levels can change the result.",
 [pic("59", "hook", {}, steps=["0.1", "0.2", "1.1", "2.1", "3.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["11 hours and 5 minutes", "0.1", "soft"], ["502 points … and lost!", "0.2", "red"], ["blue 14 points, green 12", "1.1", "oct"], ["games: green 3, blue 2", "2.1", "bin"], ["green wins!", "2.2", "bin"], ["level 1: points → game", "3.1", "dec"], ["level 2: games → match", "3.2", "dec"], ["AND gates, then one OR", "3.3", "bin"]])],
 "The longest tennis match in history |took more than eleven hours. |One player won five hundred two points. The other one won fewer, and went home as the winner! How?",
 "Look at five small games. |Blue has fourteen points, and green has only twelve.",
 "|But now count the games. Three for green, and only two for blue. |Green wins!",
 "Tennis has levels. |First, points make a game. |Then games make a match. Circuits do the same: |a first row of AND gates, and then one OR gate. Two levels, and you can build every truth table.", tags=("tennis", "wimbledon", "isner mahut", *T), acc="dec")
S.save()
