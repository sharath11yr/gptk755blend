from tallkit import *
S = Shorts(__file__, "de119_counters"); T = ("counter", "digital electronics", "rolling code",)
S.add("thief", "The thief has your key signal", "He plays it again. Does it open?", "no: the number is too old", "2.1", "Why a Recorded Car Key Doesn't Open Your Car #shorts", "There's a counter in your key, and one in your car.",
 [pic("119", "hook", {}, st=[{"at": "0.1", "op": "rec"}, {"at": "1.1", "op": "play"}]), dict(k="txt", y=-1.6, h=0.7, v=[["he records your signal", "0.1", "red"], ["at night, he plays it", "1.1", "red"], ["the door stays closed!", "1.2", "bin"], ["58 was used already", "2.1", "dec"], ["a counter in the key", "3.1", "oct"], ["a counter in the car", "3.2", "oct"], ["only a bigger number opens", "3.3", "bin"]])],
 "You press your car key, and somewhere near you, |there's a thief with a radio, who records the signal.",
 "|At night, the thief comes back, and plays it. The signal is one hundred percent right. |But the door stays closed! Why?",
 "|Because there's a number in the signal, and the car has already seen this number. It's too old.",
 "Every time you press, |a counter in your key goes one step further. |The car has a counter, too. |It only opens if your number is bigger than the last one. And the number is sent in a secret code, so the thief can't make the next one.", tags=("car hacking", "security", "car key", *T), acc="red")
S.save()
