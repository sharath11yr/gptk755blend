from tallkit import *
S = Shorts(__file__, "de150_scrambling"); T = ("scrambling", "line coding", "xor gate",)
S.add("probe", "They destroy the photo on purpose", "Thousands of zeros. What does the antenna hear?", "nothing: so mix in noise", "1.1", "Why a Space Probe Destroys Its Own Photos #shorts", "XOR with noise, and XOR once more: the photo is back.",
 [pic("150", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["black = 0 0 0 0 0 0 …: no jump", "0.1", "red"], ["photo XOR noise", "1.1", "dec"], ["now it jumps all the time", "1.2", "bin"], ["the same noise once more", "2.1", "oct"], ["the photo is back!", "2.2", "bin"], ["0000 ⊕ 1011 = 1011", "3.1", "dec"], ["1011 ⊕ 1011 = 0000", "3.2", "bin"]])],
 "A space probe takes a photo of the night side of a planet. Nearly everything is black. |And thousands of zeros mean: no jump at all. The antenna on the earth would lose the beat, and the whole photo.",
 "So the probe does something crazy. |It mixes the photo with a pattern of noise, on purpose! |Now it jumps all the time.",
 "|And on the earth, the same pattern is mixed in once more. |The photo is back, as if nothing had happened!",
 "Why does that work? |Zero, zero, zero, zero, XOR the noise: you get the noise. |XOR the same noise again, and you get the zeros. It's called scrambling, and your internet cable does it, too.", tags=("space", "nasa", "communication", *T), acc="oct")
S.save()
