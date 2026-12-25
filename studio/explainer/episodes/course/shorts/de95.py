from tallkit import *
S = Shorts(__file__, "de95_hazards"); T = ("hazard", "glitch", "digital circuits",)
S.add("trapeze", "For one moment, nobody holds him", "1 before, 1 after. In between?", "a short 0: a glitch", "2.1", "The Gap in Your Circuit That Nobody Sees #shorts", "It's called a hazard, and one more gate repairs it.",
 [pic("95", "hook", {}, steps=["0.1", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["he lets go!", "0.1", "red"], ["he catches the other swing", "1.1", "bin"], ["before: held. After: held", "1.2", "soft"], ["the gate lets go too early", "2.1", "red"], ["the NOT gate comes later", "2.2", "dec"], ["a third hand holds both", "3.1", "bin"], ["A̅·B + A·C + B·C", "3.2", "bin"]])],
 "An artist in the circus swings high in the air, and must change from one swing to the other. |He lets go! And for one moment, nobody holds him.",
 "|Then he catches the other swing, and everything is fine. |Before: held. After: held. But in between, there's a gap.",
 "Your circuit does the same. |One gate lets go, |and the other one is a little late, because its signal went through a NOT gate. So the output falls to zero, for some nanoseconds!",
 "How do you repair it? |With a third hand, that holds during the change. |One more AND gate, and the gap is gone. Now you know why a circuit can be bigger, and still be better.", tags=("circus", "exam", *T), acc="red")
S.save()
