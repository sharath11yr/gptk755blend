from tallkit import *
S = Shorts(__file__, "de147_combinational_verilog"); T = ("verilog", "game of life", "combinational circuit",)
S.add("life", "It looks alive, and it's one line", "3 neighbors: what happens?", "a new dot is born", "1.1", "The Game of Life in One Line of Verilog #shorts", "Ten thousand dots decide at the same moment.",
 [pic("147", "hook", {}, steps=["0.1", "1.1", "1.2", "1.3", "3.1"]), dict(k="txt", y=-1.75, h=0.66, v=[["8 neighbors", "0.1", "soft"], ["3 living ones: born", "1.1", "bin"], ["2 or 3: it lives on", "1.2", "dec"], ["else: it dies", "1.3", "red"], ["processor: one by one", "2.1", "red"], ["circuit: all at once", "2.2", "bin"], ["n == 3 | (alive & n == 2)", "3.1", "oct"]])],
 "These dots crawl, they grow, they die. It looks alive! But every dot looks only at |its eight neighbors.",
 "|Three living neighbors: a new dot is born. |Two or three: a living dot lives on. |Everything else: it dies, alone, or because it's too crowded.",
 "|A processor must go through all dots, one after the other. |But in a circuit, every dot is its own small group of gates. Ten thousand dots decide at the same moment!",
 "And you need only one line of Verilog. |Three neighbors, or alive and two neighbors. That's the whole world in one line! A mathematician invented it in nineteen seventy, and people still play with it.", tags=("conway", "fpga", "cellular automaton", *T), acc="bin")
S.save()
