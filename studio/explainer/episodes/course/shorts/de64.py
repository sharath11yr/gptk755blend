from tallkit import *
S = Shorts(__file__, "de64_five_variable_k_map"); T = ("karnaugh map", "five variables",)
S.add("flyover", "Take the exit … which exit?", "On the blue line, and still wrong?", "you're under the flyover", "1.1", "Why Your Navigation Is Wrong Under a Flyover #shorts", "The city has two floors, and the map has only one.",
 [pic("64", "hook", {}, steps=["0.1", "1.1", "0.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["you're on the blue line", "0.1", "soft"], ["“take the exit.” Where?", "0.2", "red"], ["two roads, one place", "1.1", "bin"], ["5 letters = 32 rooms", "2.1", "dec"], ["two floors with 16 rooms", "2.2", "dec"], ["same place, other floor", "3.1", "oct"], ["= neighbors!", "3.2", "bin"]])],
 "Your phone shows that you're |exactly on the blue line. Then it says: |take the exit on the left. But there's no exit! What's wrong?",
 "|The blue line is the flyover, and you're under it. On a flat map, both roads are the same place. But the city has two floors!",
 "A Karnaugh map with five letters has the same problem. |It needs thirty two rooms. |So we build two floors with sixteen rooms each.",
 "|And what about two rooms at the same place, one above the other? |They're neighbors, too! Only the letter for the floor is different. Look up, before you draw your rings.", tags=("navigation", "gps", "exam", *T), acc="oct")
S.save()
