from tallkit import *
S = Shorts(__file__, "de138_programmable_logic"); T = ("pld", "programmable logic", "digital electronics",)
S.add("empty", "They sold a chip that can do nothing", "24 chips on a board. How few can it be?", "one", "1.2", "The Chip That Could Do Nothing, and Changed Everything #shorts", "You buy it empty, and tell it what it should be.",
 [pic("138", "hook", {}, steps=["1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["one gate is wrong: a new board!", "0.1", "red"], ["you buy it empty", "1.1", "soft"], ["and tell it what it should be", "1.2", "bin"], ["AND gates, then OR gates", "2.1", "oct"], ["a cross = connected", "2.2", "dec"], ["sum of products!", "2.3", "bin"], ["a mistake? change its mind", "3.1", "bin"]])],
 "Twenty four chips on one board, and you find a mistake. |One gate is wrong. So you need a new board, and some weeks of waiting.",
 "In the seventies, engineers were tired of that. They had a crazy idea: |a chip that can do absolutely nothing! You buy it empty. |And then you tell it, what it should be.",
 "How? |Inside are many AND gates, and behind them OR gates, with wires that cross. |At every crossing, you decide: connected, or not. |And you already know that every truth table can be written like this.",
 "|If there's a mistake, you don't change the board. You change the chip's mind.", tags=("pal", "gal", "history of technology", *T), acc="dec")
S.save()
