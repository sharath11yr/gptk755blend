from tallkit import *
S = Shorts(__file__, "de61_three_variable_k_map"); T = ("karnaugh map", "k map", "three variables",)
S.add("world", "America and Russia are neighbors", "Left end and right end: far away?", "only 4 km!", "1.3", "Only 4 km Between America and Russia #shorts", "The map is cut open. So is your Karnaugh map.",
 [pic("61", "hook", {}, steps=["0.1", "1.1", "1.2", "1.3"]), dict(k="txt", y=-1.6, h=0.7, v=[["left end, right end", "0.1", "soft"], ["somebody cut it open", "1.1", "red"], ["close it, and turn it", "1.2", "dec"], ["two islands, less than 4 km!", "1.3", "bin"], ["K-map: 00  01  11  10", "2.1", "dec"], ["00 and 10 are neighbors", "2.2", "bin"], ["only one bit is different", "2.3", "bin"], ["forget it = lose marks", "3.1", "red"]])],
 "|America is at the left end of this map, and Russia at the right end. They can't be farther away from each other, right?",
 "But the world isn't flat. |Somebody has cut it open to put it on paper. |Close it again, and turn it around. |There they are! Two small islands, one is Russian, one is American, with less than four kilometers between them.",
 "Your Karnaugh map has the same secret. |The columns are zero zero, zero one, one one, one zero. |The first and the last one are neighbors, |because only one bit is different.",
 "|So always look around the corner. A pair at the two ends is the thing that most students forget.", tags=("geography", "world map", "exam", *T), acc="dec")
S.save()
