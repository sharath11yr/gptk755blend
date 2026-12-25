from tallkit import *
S = Shorts(__file__, "de55_minterms_and_maxterms"); T = ("minterm", "digital electronics exam",)
S.add("firefly", "She answers only one code", "Light, dark, light = ?", "1 0 1: her code", "1.2", "A Firefly's Brain Has a Logic Gate for One Code #shorts", "Yes to one pattern, no to everything else: a minterm.",
 [pic("55", "hook", {}, st=[{"at": "1.1", "v": "110"}, {"at": "1.2", "v": "101"}]), dict(k="txt", y=-1.6, h=0.7, v=[["every kind has its own code", "0.1", "soft"], ["1 1 0: no answer", "1.1", "red"], ["1 0 1: she answers!", "1.2", "bin"], ["yes to only one pattern", "2.1", "dec"], ["A · B̅ · C", "2.2", "bin"], ["a 0? put a line on it", "2.3", "dec"], ["0 1 1 = A̅ · B · C", "3.1", "oct"]])],
 "It's night, and a firefly is waiting. |Every kind of firefly has its own code of light.",
 "|Light, light, dark. No answer. That's another kind. |Light, dark, light. That's her code, and she answers!",
 "So there must be a circuit in her head that says yes to only one pattern. |You can write it in five seconds. |A, not B, C. |Where the code has a zero, you put a line on the letter.",
 "And zero, one, one? |Not A, B, C. That's called a minterm, and you'll need it in every exam about digital circuits.", tags=("firefly", "nature", "biology", *T), acc="bin", letterA="gate")
S.save()
