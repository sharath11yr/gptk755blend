from tallkit import *
S = Shorts(__file__, "de38_xor_gate"); T = ("xor gate", "logic gates")
S.add("cat", "Only noise? Look again", "Noise XOR noise = ?", "a cat!", "1.1", "Two Pictures of Noise Hide a Cat #shorts", "One gate compares them, pixel by pixel.",
 [pic("38", "hook", {}, steps=["1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["two pictures of noise", "0.1", "soft"], ["the same → black", "1.1", "soft"], ["different → white", "1.2", "bin"], ["cat XOR key = noise", "2.1", "red"], ["noise XOR key = cat", "2.2", "bin"], ["without the key: nothing", "3.1", "red"]])],
 "Here are |two pictures. Look as long as you want: you'll find only noise in both of them.",
 "Now one gate compares them, pixel by pixel. |The same becomes black. |Different becomes white. There was a cat inside!",
 "How was it hidden? One picture is a random key. |The cat was mixed with the key by XOR, and it looks like noise. |Mix it with the same key again, and the cat is back.",
 "|Without the key, nobody can see it. Banks, chats and Wi-Fi need exactly this gate, when they lock and unlock your messages.", tags=("encryption", "secret", "cryptography", *T), acc="hex")
S.add("stairs", "The light on the stairs", "2 switches, 1 lamp. How?", "different = on", "1.2", "Two Switches, One Lamp: The Gate in Your House #shorts", "Your stairs use an XOR gate made of copper wires.",
 [pic("38", "stairs", {}, st=[{"at": "0.2", "v": "10", "man": 1}, {"at": "0.3", "v": "11", "man": 1}], off="1.1"), pic("38", "twoway", {}, at="1.1", st=[{"at": "1.2", "v": "10"}, {"at": "2.1", "v": "11"}, {"at": "2.2", "v": "01"}]), dict(k="txt", y=-1.6, h=0.7, v=[["it's dark", "0.1", "soft"], ["press A: light on", "0.2", "dec"], ["upstairs, press B: off", "0.3", "soft"], ["inside the wall: two wires", "1.1", "dec"], ["both on one wire: on", "1.2", "bin"], ["B changes: off", "2.1", "red"], ["A changes, too: on", "2.2", "bin"], ["every press changes it: XOR", "3.1", "dec"]])],
 "|You're downstairs, and it's dark. |You press A, the light goes on, and you walk up. |There, you press B, and it goes off. How can two switches do that?",
 "|In the wall, there are two wires, and each switch chooses one of them. |Now both have chosen the same wire. The way is closed, and the lamp is on.",
 "|B changes to the other wire. The way is broken. |A changes, too, and they meet again. The lamp is on.",
 "|Every single press changes the light, wherever you are. That's an XOR gate, and it's in your house, made only of copper.", tags=("two way switch", "staircase wiring", "house wiring", *T), acc="dec", letterA="gate")
S.add("flip", "A NOT gate with a button", "A XOR 1 = ?", "the opposite of A", "2.2", "The XOR Trick Engineers Love #shorts", "XOR with zero: nothing changes. XOR with one: it turns around.",
 [pic("38", "flip", {}, st=[{"at": "1.1", "v": "00"}, {"at": "1.2", "v": "10"}, {"at": "2.1", "v": "01"}, {"at": "2.2", "v": "11"}], labs=[]), dict(k="txt", y=-1.6, h=0.7, v=[["K is a button", "0.1", "soft"], ["K = 0:  0 → 0", "1.1", "bin"], ["K = 0:  1 → 1", "1.2", "bin"], ["K = 1:  0 → 1", "2.1", "red"], ["K = 1:  1 → 0", "2.2", "red"], ["LED on/off:  x = x ^ 1", "3.1", "oct"], ["one circuit adds and subtracts", "3.2", "dec"]])],
 "Can you switch a NOT gate on and off? Yes! Take an XOR, and |use the second input as a button, K.",
 "K is zero. |Zero goes in, zero comes out. |One goes in, one comes out. The bit simply goes through.",
 "Now press the button, K is one. |Zero goes in, one comes out. |And one goes in, zero comes out. The bit is turned around!",
 "You need this all the time. |A blinking L E D: XOR with one, again and again. |And in a processor, this trick turns an adder into a subtractor.", tags=("toggle", "programming", *T), acc="hex")
S.add("board", "Find the mistake in one second", "Good board XOR new board = ?", "only the mistakes", "1.2", "How a Factory Finds a Mistake in One Second #shorts", "Everything that's the same disappears.",
 [pic("38", "board", {}, steps=["0.1", "1.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["perfect, and new", "0.1", "soft"], ["the same = 0 = black", "1.1", "soft"], ["only the difference stays", "1.2", "red"], ["one part is missing", "2.1", "red"], ["one part isn't straight", "2.2", "red"], ["it never gets tired", "3.1", "bin"]])],
 "Here's a perfect board, |and a new one from the machine. Two mistakes are in it. Can you find them?",
 "It's hard for your eyes, but easy for an XOR. It compares pixel by pixel. |Everything that's the same becomes black. |And only the difference stays!",
 "|One part is missing. |And another one isn't straight.",
 "A camera in the factory takes the picture, and the comparison needs less than a second. |It looks at thousands of boards a day, and it never gets tired.", tags=("quality control", "pcb", "factory", *T), acc="red")
S.add("pointer", "The arrow you always see", "Black on black = invisible?", "XOR turns every pixel", "1.2", "Why You Never Lost the Mouse Pointer #shorts", "And the second XOR brings the old picture back.",
 [pic("38", "pointer", {}, steps=["1.2", "1.3"]), dict(k="txt", y=-1.6, h=0.7, v=[["black on black?", "0.1", "red"], ["pixel XOR 1 = the opposite", "1.1", "dec"], ["on black: white", "1.2", "bin"], ["on letters: you see it, too", "1.3", "bin"], ["XOR once more …", "2.1", "dec"], ["… the old picture is back", "2.2", "bin"], ["no copy, no extra memory", "3.1", "oct"]])],
 "On old computers, there was a problem. A white arrow is invisible on white, and |a black one is invisible on black. What would you do?",
 "|Take an XOR! The pointer sends a one, and turns every pixel around. |On black, it becomes white. |And even on top of letters, you can see it.",
 "And now the best part. When the pointer moves away, |the XOR comes a second time. |Twice turned around is the old picture again!",
 "|So the computer didn't have to save the picture under the arrow. In a time when memory was very expensive, that was brilliant.", tags=("mouse pointer", "computer history", "graphics", *T), acc="hex")
S.save()
