from tallkit import *
S = Shorts(__file__, "de125_counter_for_any_sequence"); T = ("counter", "state machine", "traffic light",)
S.add("light", "4, 6, 1, 2: what is that?", "4, 6, 1, 2, 4, 6 …", "a traffic light in England", "1.1", "A Traffic Light Is a Strange Counter #shorts", "Red and yellow together: a counter in your own order.",
 [pic("125", "hook", {}, go="1.1", per=60, show="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["a counter, but a strange one", "0.1", "soft"], ["red, red + yellow, green, yellow", "1.1", "dec"], ["red + yellow: get ready!", "1.2", "red"], ["100 = 4,  110 = 6", "2.1", "bin"], ["001 = 1,  010 = 2", "2.2", "bin"], ["write: now → next", "3.1", "oct"], ["the gates do the rest", "3.2", "bin"]])],
 "Four, six, one, two, and four again. |What counts like that?",
 "|A traffic light in England! Red. Then red and yellow, together. Then green, yellow, and red again. |Red and yellow together tell the driver: it's green in a moment, get ready.",
 "Write a one for every lamp that's on. |Red is four, red and yellow is six. |Green is one, and yellow is two.",
 "You can build a counter in any order you want. |Write a table: after this number comes that one. |Then some gates and three flip-flops do the rest. It's a typical exam question, and now you know a real machine that needs it.", tags=("england", "exam", *T), acc="red")
S.save()
