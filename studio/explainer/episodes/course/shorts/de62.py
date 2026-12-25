from tallkit import *
S = Shorts(__file__, "de62_four_variable_k_map"); T = ("karnaugh map", "k map", "four variables",)
S.add("snake", "What shape is the world of the snake?", "Out on the right, in on the left …", "a donut!", "2.1", "The World of the Snake Game Is a Donut #shorts", "And your Karnaugh map lives on the same donut.",
 [pic("62", "hook", {}, ask="0.1", steps=["1.1", "1.2", "1.2"], donut="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["a ball? No!", "0.1", "red"], ["glue top to bottom: a tube", "1.1", "dec"], ["glue left to right …", "1.2", "dec"], ["a donut!", "2.1", "bin"], ["K-map: the same donut", "3.1", "oct"], ["the 4 corners touch each other", "3.2", "bin"], ["one ring: B̅ · D̅", "3.3", "bin"]])],
 "The old snake game: go out on the right, and you come in on the left. Go out at the top, and you come in at the bottom. |What shape does this world have? Most people say, a ball.",
 "That's wrong! |Glue the top to the bottom, and you get a tube. |Now glue the left end to the right end.",
 "|It's a donut!",
 "|And a Karnaugh map with four letters lives on the same donut. |So its four corners touch each other! |If there's a one in every corner, you put one ring around all four of them. Now you know why.", tags=("snake game", "topology", "exam", *T), acc="bin", letterA="gate")
S.save()
