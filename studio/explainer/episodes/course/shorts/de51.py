from tallkit import *
S = Shorts(__file__, "de51_consensus_theorem"); T = ("consensus theorem", "boolean algebra",)
S.add("treasure", "Which rule can you throw away?", "3 rules. One is useless. Which?", "rule 3", "2.1", "One of These Three Rules Is Useless #shorts", "The consensus theorem, with a treasure and two guards.",
 [pic("51", "hook", {}, st=[{"at": "0.2", "v": "110"}, {"at": "0.3", "v": "011"}, {"at": "1.1", "v": "111"}], steps=["0.2", "0.3", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["never leave it alone!", "0.1", "red"], ["1: day, and Bob", "0.2", "dec"], ["2: night, and Carl", "0.3", "oct"], ["3: Bob and Carl", "1.1", "soft"], ["is it day? then rule 1", "1.2", "dec"], ["is it night? then rule 2", "1.3", "oct"], ["rule 3 is never needed", "2.1", "bin"], ["D·B + D̅·C + B·C = D·B + D̅·C", "3.1", "bin"]])],
 "A treasure must |never be alone. |Rule one: it's day, and Bob is here. |Rule two: it's night, and Carl is here.",
 "|Now the boss adds rule three: Bob and Carl are both here. Sounds safe. But think about it! |If it's day, Bob is here, so rule one is enough. |If it's night, Carl is here, so rule two is enough.",
 "|And it's always day or night! So you can throw rule three away, and nothing changes.",
 "|In the exam, it looks like this, and it's called the consensus theorem. Don't learn the formula. Think of the two guards.", tags=("exam", "puzzle", *T), acc="dec")
S.save()
