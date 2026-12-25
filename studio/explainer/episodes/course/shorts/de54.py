from tallkit import *
S = Shorts(__file__, "de54_functional_completeness"); T = ("functional completeness", "logic gates",)
S.add("balls", "A computer made of rolling balls", "Ball A and ball B: what comes out?", "an AND gate", "2.1", "These Rolling Balls Are a Computer #shorts", "Two balls hit each other, and that's a logic gate.",
 [pic("54", "hook", {}, show="2.1", st=[{"at": "0.1", "v": "10"}, {"at": "1.1", "v": "01"}, {"at": "1.2", "v": "11"}]), dict(k="txt", y=-1.6, h=0.7, v=[["ball A alone: straight", "0.1", "dec"], ["ball B alone: straight", "1.1", "oct"], ["both: they hit each other!", "1.2", "red"], ["new holes, only for A AND B", "2.1", "bin"], ["1982: two scientists", "3.1", "soft"], ["AND + NOT = everything", "3.2", "bin"]])],
 "Can you calculate with balls? Look. |Ball A rolls alone. It goes straight, into this hole.",
 "|Ball B rolls alone. Straight, too. |Now both of them. They hit each other, and they fall into two other holes!",
 "|A ball gets into these holes only if both were rolling. A and B: that's an AND gate!",
 "|In nineteen eighty two, two scientists showed that you can calculate everything in this way. |If you can build AND and NOT, you can build every computer. It doesn't matter if it's made of balls, water or transistors.", tags=("billiard ball computer", "physics", *T), acc="bin", letterA="gate")
S.save()
