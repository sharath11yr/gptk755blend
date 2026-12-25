from tallkit import *
S = Shorts(__file__, "de65_six_variable_k_map"); T = ("karnaugh map", "six variables",)
S.add("dna", "The table inside of your body", "4 letters, 3 in a word = ?", "64 words", "2.1", "Your Body Reads a Table With 64 Rooms #shorts", "4 × 4 × 4 words. Three of them say: stop!",
 [pic("65", "hook", {}, st=[{"at": "+0.0", "k": 0}, {"at": "1.1", "k": 1}, {"at": "1.2", "k": 2}, {"at": "3.1", "k": 3}], big="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["it reads three letters", "0.1", "soft"], ["one word → one block", "1.1", "dec"], ["the next word …", "1.2", "dec"], ["4 × 4 × 4 = 64", "2.1", "bin"], ["= 2⁶: a map with 6 bits", "2.2", "oct"], ["3 words mean: stop!", "3.1", "red"], ["2 bits for every letter", "3.2", "bin"]])],
 "Right now, inside of your cells, tiny machines are reading a plan. |They always read three letters.",
 "|For these three letters, the machine takes one building block. |Then the next three, and the next block. That's how your body is built.",
 "There are only four letters. |Four times four times four is sixty four possible words. |And sixty four rooms are exactly a Karnaugh map with six bits!",
 "|Three of these words mean: stop, the plan is finished. |Two bits for every letter, six bits for a word. Nature had digital code long before we did.", tags=("dna", "genetic code", "biology", *T), acc="hex")
S.save()
