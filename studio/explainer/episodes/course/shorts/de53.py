from tallkit import *
S = Shorts(__file__, "de53_simplifying"); T = ("simplify", "boolean algebra", "digital circuits",)
S.add("breakout", "The game that needed 100 chips", "Same game, fewer chips. How many?", "44", "2.1", "He Built the Game With 44 Chips Instead of 100 #shorts", "Four nights without sleep, one year before the first Apple.",
 [pic("53", "hook", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["Atari, 1975", "0.1", "soft"], ["no program, only chips!", "1.1", "dec"], ["a bonus for every chip saved", "1.2", "oct"], ["only 44 chips!", "2.1", "bin"], ["four nights", "2.2", "dec"], ["Steve Wozniak", "3.1", "bin"], ["same result, fewer parts", "3.2", "bin"]])],
 "In nineteen seventy five, |the company Atari plans a new game: a ball, a paddle, and a wall of bricks.",
 "|In those days, there's no program inside. A game is a board full of chips, for example one hundred. |Every chip costs money, so there's a bonus for each one that you save.",
 "A young engineer does it |with only forty four! |It takes four nights.",
 "|The name was Steve Wozniak, and one year later came the first Apple computer. |Same result, fewer parts. That's exactly what you learn, when you simplify Boolean functions.", tags=("atari", "breakout", "apple", "computer history", *T), acc="dec")
S.save()
