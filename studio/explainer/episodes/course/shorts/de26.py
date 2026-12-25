from tallkit import *
S = Shorts(__file__, "de26_ascii_code"); T = ("ascii", "ascii code")
S.add("shift", "What does Shift really do?", "a → A. How many bits change?", "only one bit!", "1.2", "The Shift Key Changes Only One Bit #shorts", "Small and big letters are 32 apart, for every letter.",
 [pic("26", "hook", {"0.1": "0"}, states=[{"at": "0", "k": "A"}, {"at": "0.2", "k": "A", "up": 1}, {"at": "2.1", "k": "Z"}, {"at": "2.2", "k": "Z", "up": 1}], mark="1.2"), dict(k="txt", y=-1.6, h=0.7, v=[["a small a", "0.1", "soft"], ["with Shift: a big A", "0.2", "dec"], ["a = 1100001", "1.1", "soft"], ["A = 1000001", "1.2", "bin"], ["97 − 65 = 32", "1.3", "dec"], ["z = 1111010", "2.1", "soft"], ["Z = 1011010", "2.2", "bin"], ["in C:  x ^ 32", "3.1", "oct"]])],
 "You press one key, |and seven bits go to the computer: a small A. |Now with Shift: a big A. What has changed?",
 "|Here are the seven bits. |Look closely: only one single bit is different. |It's worth thirty two.",
 "Is this only luck? |A small Z. |A big Z. The same bit again! It works with every letter.",
 "People planned it around sixty years ago. So a program changes big and small letters |by flipping one bit. Exclusive or, with thirty two.", tags=("shift key", "keyboard", *T), acc="dec")
S.add("table", "Never learn the table", "H in ASCII = ?", "1001000 = 72", "2.1", "ASCII Without Any Table #shorts", "Count the letter, write five bits, and put 10 in front.",
 [pic("26", "m1", {"0.1": "0", "0.2": "1.1", "0.3": "1.2", "0.4": "1.3", "0.5": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["no table!", "0.1", "red"], ["H is letter number 8", "1.1", "soft"], ["8 = 01000", "1.2", "dec"], ["big letter: 10 in front", "1.3", "oct"], ["64 + 8 = 72", "2.1", "bin"], ["small letter: 11 in front", "3.1", "oct"], ["h = 1101000 = 104", "3.2", "bin"]])],
 "Your exam wants the ASCII code of a big H, |but you didn't learn the table. No problem!",
 "|Count from the first letter to H. It's number eight. |Write eight with five bits. |And because it's a big letter, put one zero in front.",
 "|One zero, zero one zero zero zero. Sixty four plus eight is seventy two. Finished!",
 "And a small H? |Then you put one one in front. |Ninety six plus eight is one hundred four. Now try the first letter of your own name.", tags=("ascii table", *T), acc="oct")
S.add("sort", "Is the computer stupid?", "Why is photo10 before photo2?", "“1” is 49, “2” is 50", "2.2", "Why photo10 Comes Before photo2 #shorts", "It compares signs, not numbers.",
 [pic("26", "sort", {"0.1": "0", "0.2": "0.2", "1.1": "1.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["photo 2, 9 and 10", "0.1", "soft"], ["sorted by name …", "0.2", "red"], ["it sees no numbers", "1.1", "soft"], ["only signs, from the left", "1.2", "dec"], ["photo… the same", "2.1", "soft"], ["49 is smaller than 50", "2.2", "bin"], ["photo02, photo09, photo10", "3.1", "bin"]])],
 "You have |photo two, photo nine and photo ten. You sort them by name, |and the ten comes first! Why?",
 "The computer |doesn't see a number ten. |It sees signs, and it compares their codes, from the left to the right.",
 "|Photo is the same everywhere. Then comes a one, a two, and a nine. |The code of the one is forty nine, and that's the smallest. So photo ten wins.",
 "Here's a tip for your files. |Write zero two, zero nine and ten. Then the order is always right.", tags=("sorting", "files", *T), acc="oct")
S.add("smiley", "One smiley costs you 90 letters", "160 letters + 1 smiley = ?", "only 70 fit", "2.2", "One Smiley Eats Half of Your SMS #shorts", "140 bytes: 7 bits a letter, or 16 bits.",
 [pic("26", "sms", {"0.1": "0", "0.2": "1.1", "1.1": "2.1", "1.2": "2.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["one SMS: 140 bytes", "0.1", "soft"], ["7 bits for a letter", "1.1", "dec"], ["140 × 8 = 1,120 bits", "1.2"], ["1,120 ÷ 7 = 160 letters", "1.3", "bin"], ["now 16 bits for every sign", "2.1", "red"], ["1,120 ÷ 16 = 70", "2.2", "red"], ["100 letters + smiley = 2 SMS", "3.1", "oct"]])],
 "One text message has room for |one hundred forty bytes. But you can write one hundred sixty letters. How?",
 "|A letter needs only seven bits. |One hundred forty bytes are one thousand one hundred twenty bits. |Divided by seven: one hundred sixty.",
 "Now you add one smiley. It isn't in the small list, |so the phone changes to a list with sixteen bits, for every sign. |Now only seventy fit!",
 "|So one hundred letters and a smiley are suddenly two messages, and you may pay twice.", tags=("sms", "emoji", *T), acc="bin")
S.add("mars", "A secret message on Mars", "0000100 = which letter?", "4 = D, and then DARE", "2.1", "The Secret Message on the Mars Parachute #shorts", "Red is one, white is zero, and seven bits are a letter.",
 [pic("26", "mars", {"0.1": "0", "0.2": "0.2"}, off="1.1"), pic("26", "mars2", {"0.1": "1.2", "1.1": "2.2", "1.2": "2.3", "1.3": "2.4"}, at="1.1"), dict(k="txt", y=-1.6, h=0.7, v=[["February 2021", "0.1", "soft"], ["a strange pattern …", "0.2", "red"], ["red = 1,  white = 0", "1.1", "dec"], ["0000100 = 4", "1.2"], ["letter number 4: D", "2.1", "bin"], ["1 = A", "2.2", "bin"], ["18 = R", "2.3", "bin"], ["5 = E", "2.4", "bin"], ["“dare mighty things”", "3.1", "dec"]])],
 "In twenty twenty one, |a rover landed on Mars. |On its parachute was a strange pattern. Is it a message?",
 "|Red is one, and white is zero. Start at the top, and always take seven bits. |The first letter: zero zero zero zero one zero zero. That's four.",
 "|Letter number four is D. |One is A. |Eighteen is R. |Five is E. Dare!",
 "All three rings together say: |dare mighty things. People on the internet solved it in a few hours. And now you can read it, too.", tags=("mars", "perseverance", "nasa", *T), acc="red")
S.add("delete", "The strangest code of all", "Why is Delete 1111111?", "all seven holes", "2.1", "Why the Delete Code Is All Ones #shorts", "You can't take a hole back out of the paper.",
 [pic("26", "del", {"0.1": "0", "0.2": "1.1", "1.1": "2.1", "1.2": "3.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["text on paper: a hole is a 1", "0.1", "soft"], ["a wrong letter!", "1.1", "red"], ["you can't close a hole", "1.2", "red"], ["but you can make more", "2.1", "bin"], ["7 holes: nothing here", "2.2", "dec"], ["C … A T", "3.1", "bin"]])],
 "Long ago, computers stored text |on paper tape. Every one is a hole, and every zero is no hole.",
 "Now you make a mistake, |and type a wrong letter. |You can't take a hole back out of the paper! What now?",
 "|You can make more holes. So they punched all seven. |And there was a rule: seven holes mean, here's nothing, go on.",
 "|The machine reads C, nothing, A, T. Cat! The mistake is gone. And that's why, even today, Delete is one hundred twenty seven: seven ones.", tags=("delete", "history", "paper tape", *T), acc="red")
S.save()
