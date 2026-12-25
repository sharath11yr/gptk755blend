from tallkit import *
S = Shorts(__file__, "de31_block_coding"); T = ("block coding", "line code")
S.add("silence", "How many zeros were that?", "1 0 1 1 _______ 1 = ?", "13 bits? Nobody knows", "1.3", "Why a Cable Must Never Be Silent #shorts", "Every four bits get a new word that always jumps.",
 [pic("31", "hook", {"0.1": "0", "0.2": "0.1", "0.3": "0.2"}, off="2.1"), pic("31", "three", {"0.1": "2.1", "0.2": "2.2", "0.3": "2.3", "0.4": "2.4"}, at="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["1 = jump,  0 = stay", "0.1", "soft"], ["how many zeros?", "0.2", "red"], ["nothing happens on the line", "1.1", "red"], ["every clock is a little wrong", "1.2", "soft"], ["11, 12 or 13?", "1.3", "red"], ["cut it: blocks of 4", "2.1", "soft"], ["new words with 5 bits", "2.2", "dec"], ["0000 → 11110", "2.3", "dec"], ["now it never sleeps", "2.4", "bin"], ["4B/5B: in network cables", "3.1", "oct"]])],
 "On this cable, |a one means the line jumps, and a zero means it stays. |So how many zeros were that?",
 "|Nothing happens on the line, so the receiver has to count time. |But each clock is a little bit wrong. |After a long silence, it doesn't know any more.",
 "The repair is simple. |Cut the bits into blocks of four. |Each block gets a new word with five bits. |Four zeros become one one one one zero. |Look, now the line never sleeps!",
 "It's called four B, five B. |And it's in network cables with one hundred megabits a second.", tags=("4b5b", "ethernet", *T), acc="red")
S.add("alpha", "Why pilots say “Bravo”", "B, D, P, T: which one was it?", "Bravo, Delta, Papa, Tango", "1.2", "Why Pilots Say Bravo, Delta, Papa #shorts", "Longer words are farther apart. Bits can do it, too.",
 [pic("31", "pilot", {"0.1": "0.1", "0.2": "1.2"}, off="2.1"), pic("31", "dist", {"0.1": "2.2"}, at="2.1"), dict(k="txt", y=-1.7, h=0.7, v=[["on a bad radio …", "0.1", "soft"], ["they all sound the same!", "0.2", "red"], ["longer, but far apart", "1.2", "bin"], ["half a word is enough", "1.3", "dec"], ["10110 and 11100", "2.1", "soft"], ["count the places: distance 2", "2.2", "dec"], ["2 bits must flip", "2.3", "red"], ["far apart = safe", "3.1", "bin"]])],
 "Listen to a bad radio. |B. D. P. T. |Was it a B, or a D? They all sound the same.",
 "|So pilots use whole words. |Bravo. Delta. Papa. Tango. They're longer, but far apart from each other. |Even with one half of the word, you know which one it was.",
 "Bits can do the same. |Here are two words. |Count the places where they're different: two. |So two bits must flip before one becomes the other.",
 "This is the Hamming distance. |The farther apart the words are, the safer the message is. Alpha, Bravo, Charlie: a code for your ears.", tags=("nato alphabet", "aviation", "hamming distance", *T), acc="bin")
S.add("cd", "A pit isn't a one", "8 bits on a CD = ? bits", "14 bits", "2.1", "Your Music on a CD Isn't What You Think #shorts", "Every edge is a one, and edges need space.",
 [pic("31", "cd", {"0.1": "0", "0.2": "1.1", "1.1": "1.3", "1.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["tiny pits, and a laser", "0.1", "soft"], ["pit = 1?  no!", "0.2", "red"], ["every edge is a 1", "1.1", "dec"], ["between edges: zeros", "1.2", "soft"], ["too close: it sees only one", "1.3", "red"], ["8 bits → 14 bits", "2.1", "bin"], ["at least two 0 between two 1", "2.2", "dec"], ["267 words can do that", "3.1", "oct"], ["256 are needed. Close!", "3.2", "bin"]])],
 "On a C D, |a laser runs over tiny pits. Most people think: a pit is a one, and flat is a zero. |That's wrong!",
 "|Every edge is a one. |And everything between two edges is a row of zeros. |But two edges can't be too close, or the laser sees only one.",
 "So your byte never goes on the disc directly. |Eight bits become fourteen. |In these words, there are always at least two zeros between two ones.",
 "There are more than sixteen thousand words with fourteen bits. |Only two hundred sixty seven of them are good enough. |And they needed two hundred fifty six. That was close!", tags=("compact disc", "cd", "efm", *T), acc="dec")
S.add("mars", "A photo from Mars, 1971", "6 bits, and 32 are sent. Why?", "7 may break, and it's perfect", "2.1", "Why Mars Photos Were Sent With 32 Bits for 6 #shorts", "Mariner 9 used words that are 16 steps apart.",
 [pic("31", "mars", {"0.1": "0", "0.2": "0.2", "0.3": "1.1", "1.1": "2.1", "1.2": "2.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["Mariner 9 at Mars", "0.1", "soft"], ["one point: 6 bits", "0.2", "dec"], ["sent as 32 bits", "1.1", "bin"], ["64 words, all far apart", "1.2", "dec"], ["7 broken bits …", "2.1", "red"], ["… and still correct", "2.2", "bin"], ["distance 16: 7 steps are safe", "3.1", "oct"], ["8 steps: exactly the middle", "3.2", "red"]])],
 "In nineteen seventy one, |a spacecraft sent photos from Mars. |Every point of a picture had six bits.",
 "But for these six bits, |it sent thirty two! |It has only sixty four words, and they're all very far apart from each other.",
 "On the long way to the earth, |seven of the thirty two bits may break. |And the point is still perfect!",
 "Why seven? |Two words are at least sixteen steps apart. After seven steps, you're still closer to home. |After eight, you could stand exactly in the middle, and nobody knows the way.", tags=("mariner 9", "mars", "nasa", "reed muller code", *T), acc="dec")
S.save()
