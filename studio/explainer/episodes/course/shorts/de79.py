from tallkit import *
S = Shorts(__file__, "de79_bigger_multiplexers"); T = ("multiplexer tree", "mux",)
S.add("cup", "Eight players, one cup", "8 players: how many matches?", "always 7", "2.1", "How Many Matches Does a Cup With 8 Players Need? #shorts", "Everybody loses once, except the winner. Same for a big MUX.",
 [pic("79", "hook", {}, steps=["1.1", "1.2", "1.3"], end="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["2 play in one match", "0.1", "soft"], ["round 1: 4 matches", "1.1", "dec"], ["round 2: 2 matches", "1.2", "dec"], ["the final: 1", "1.3", "dec"], ["4 + 2 + 1 = 7", "2.1", "bin"], ["everybody loses once: 8 − 1", "2.2", "oct"], ["8-to-1 MUX = 7 small ones", "3.1", "bin"], ["16-to-1 = 15", "3.2", "bin"]])],
 "Eight players, and one cup. |But in one match, only two can play. How many matches do you need?",
 "|First round: four matches. |Second round: two. |And the final: one.",
 "|Together seven. And you don't even have to count! |Every match throws out one player, and seven players must go. So it's always one less.",
 "With exactly the same idea, small multiplexers become a big one. |Eight inputs need seven small ones. |And sixteen inputs? Fifteen! Now you can answer this exam question in one second.", tags=("sports", "tournament", "exam", *T), acc="dec")
S.save()
