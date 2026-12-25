from tallkit import *
S = Shorts(__file__, "de151_baseband_broadband"); T = ("baseband", "broadband", "communication",)
S.add("wires", "A phone call and a film on two wires", "Why don't you hear the film?", "voice is low, internet is high", "2.1", "How the Phone and the Internet Share Two Wires #shorts", "One small white box keeps two worlds apart.",
 [pic("151", "hook", {}, steps=["0.1", "0.2", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["you talk to your grandmother", "0.1", "soft"], ["and somebody loads a film!", "0.2", "red"], ["this little box knows a secret", "1.1", "dec"], ["your voice: below 4 kHz", "2.1", "bin"], ["the internet: above 25 kHz", "2.2", "oct"], ["one signal: baseband", "3.1", "bin"], ["many side by side: broadband", "3.2", "oct"]])],
 "Two thin copper wires, fifty years old, made only for the telephone. |Now you talk to your grandmother. |And at the same moment, your brother downloads a film, through the very same two wires!",
 "Why don't you hear his film as a terrible noise? |Because of this little white box on the wall. It knows a secret.",
 "|Your voice is low, below four thousand waves in a second. |The internet is high, far above it. The box lets only the low part go to the telephone.",
 "|One signal alone on the wire is called baseband. |Many signals side by side, each one at its own height, that's broadband. So two worlds live in one wire, and they never meet.", tags=("dsl", "internet", "telephone", *T), acc="dec")
S.save()
