from tallkit import *
S = Shorts(__file__, "de86_priority_encoder"); T = ("priority encoder", "digital electronics",)
S.add("alarm", "Three alarms at the same time", "Which one does the screen show?", "the most important one", "2.1", "How a Hospital Monitor Chooses the Right Alarm #shorts", "A priority encoder: the highest input wins.",
 [pic("86", "hook", {}, st=[{"at": "0.1", "on": [0]}, {"at": "1.1", "on": [0, 1]}, {"at": "1.2", "on": [0, 1, 2]}]), dict(k="txt", y=-1.6, h=0.7, v=[["a loose cable: blue", "0.1", "oct"], ["the blood pressure falls: yellow", "1.1", "dec"], ["the heart stops: red!", "1.2", "red"], ["the highest one wins", "2.1", "bin"], ["1 X X → heart", "2.2", "red"], ["0 1 X → blood pressure", "2.3", "dec"], ["a normal encoder: nonsense", "3.1", "soft"]])],
 "A bed in a hospital. A small machine watches the heart. |The cable of the thermometer is loose. It says so, in blue.",
 "|Now the blood pressure falls. That's more important, so it turns yellow. |And now the heart stops! Three alarms at the same time.",
 "|But the screen shows only the most important one. |If the heart is one, it doesn't look at the others at all. |Only if the heart is fine, it looks at the blood pressure.",
 "|A normal encoder would mix the numbers, and show nonsense. This one is called a priority encoder, and it's also in every processor, when many devices call at once.", tags=("hospital", "medicine", "interrupt", *T), acc="red")
S.save()
