from tallkit import *
S = Shorts(__file__, "de25_gray_code"); T = ("gray code",)
S.add("arm", "A robot arm goes crazy", "7 → 8. Why does it read 15?", "4 bits change at once", "1.2", "Why This Robot Arm Reads 15 Between 7 and 8 #shorts", "No part is broken. The mistake is in the numbers.",
 [pic("25", "hook", {"0.1": "0", "0.2": "0.1", "1.1": "0.2", "1.2": "1.1"}, off="2.1"), pic("25", "hook", {"0.1": "2.1", "0.2": "2.1", "1.1": "2.2", "1.2": "3.1"}, at="2.1"), dict(k="txt", y=-1.5, h=0.7, v=[["place 5, 6, 7 …", "0.1", "soft"], ["15 ???", "0.2", "red"], ["7 = 0111,  8 = 1000", "1.1", "dec"], ["one sensor is a little faster", "1.3", "soft"], ["the first bit is early", "2.1", "soft"], ["0111 → 1111: that's 15!", "2.2", "red"], ["Gray: 0100 → 1100", "3.1", "bin"], ["only 1 bit changes", "3.2", "bin"]])],
 "Four sensors tell a computer where the robot arm is. |Five, six, seven. |And suddenly: fifteen! No part is broken. So what happened?",
 "|Seven is zero one one one, and eight is one zero zero zero. |All four bits must change at the same moment. |But one sensor is always a little faster.",
 "|When the first bit is early, the computer |reads four ones. That's fifteen!",
 "The Gray code repairs it. |From seven to eight, |only one single bit changes. So nothing can come too early or too late.", tags=("robot", "encoder", *T), acc="red")
S.add("gray", "One question is enough", "1011 in Gray = ?", "1110", "2.1", "Binary to Gray in Ten Seconds #shorts", "Are the two neighbours the same, or different?",
 [pic("25", "to1", {"0.1": "0.1", "0.2": "1.1", "1.1": "1.2", "1.2": "1.3", "1.3": "1.4"}, drop=("lines",)), dict(k="txt", y=-1.7, h=0.7, v=[["from left to right", "0.2", "dec"], ["copy the first bit", "1.1", "soft"], ["1, 0: different → 1", "1.2", "bin"], ["0, 1: different → 1", "1.3", "bin"], ["1, 1: the same → 0", "1.4", "bin"], ["1011 → 1110", "2.1", "dec"], ["1100 → 1010", "3.1", "oct"]])],
 "|One zero one one, in Gray code. You need only one question. |We go from the left side to the right side.",
 "|Copy the first bit. Now ask: are the two neighbours the same, or different? |One and zero, different: one. |Zero and one, different: one. |One and one, the same: zero.",
 "|One one one zero. Finished!",
 "Now you. |One one zero zero. Copy the one. The same: zero. Different: one. The same: zero. One zero one zero.", tags=("binary to gray", *T), acc="bin")
S.add("back", "Gray back to a number", "Gray 110010 = ?", "100011 = 35", "2.1", "Gray to Binary: Keep or Change #shorts", "Read every bit like an order.",
 [pic("25", "back", {"0.1": "0.1", "0.2": "1.1", "1.1": "1.2", "1.2": "1.3", "1.3": "1.3", "1.4": "1.4", "1.5": "1.5"}, drop=("lines",), steps=["1.1", "1.2", "1.3", "1.4", "1.5", "1.6"]), dict(k="txt", y=-1.7, h=0.7, v=[["1 = change,  0 = keep", "0.2", "dec"], ["copy the first: 1", "1.1", "soft"], ["1: change → 0", "1.2", "red"], ["0: keep → 0", "1.3", "bin"], ["0: keep → 0", "1.4", "bin"], ["1: change → 1", "1.5", "red"], ["0: keep → 1", "1.6", "bin"], ["32 + 2 + 1 = 35", "2.1", "dec"], ["look at your last answer!", "3.1", "oct"]])],
 "|One one zero, zero one zero. This is Gray code. |Read every bit like an order: one means change, and zero means keep.",
 "|Copy the first bit: one. |Change: zero. |Keep: zero. |Keep: zero. |Change: one. |Keep: one.",
 "|One zero zero zero one one. Thirty two, plus two, plus one: thirty five!",
 "Where do most students make a mistake? |They look at the bit next to it. No! Always change or keep your last answer.", tags=("gray to binary", *T), acc="oct")
S.add("hanoi", "A puzzle that solves itself", "Which disc comes next?", "the bit that changes", "1.1", "Solve the Tower of Hanoi With Gray Code #shorts", "Count in Gray code. The bit that changes is your disc.",
 [pic("25", "hanoi", {"0.1": "0", "0.2": "1.1"}, speed=74), dict(k="txt", y=-1.6, h=0.7, v=[["never a big one on a small one", "0.1", "red"], ["right bit: the small disc", "1.2", "bin"], ["left bit: the big disc", "1.3", "dec"], ["7 steps: solved", "2.1", "bin"], ["4 discs: 15 steps", "3.1", "oct"], ["64 discs: 585 billion years", "3.2", "red"]])],
 "The tower of Hanoi. Move the whole tower to the other side, |and never put a big disc on a small one. Which disc is next?",
 "Count in Gray code, |and look at the one bit that changes. |The right bit is the small disc, the middle bit is the middle disc, |and the left bit is the big one.",
 "The code tells you at every step which disc you must move. |After seven steps, it's solved.",
 "|With four discs, it's fifteen steps. |And with sixty four discs, one step a second? You'd need more than five hundred billion years.", tags=("tower of hanoi", "puzzle", *T), acc="bin")
S.add("scan", "How a camera sees in 3D", "4 pictures. Which stripe?", "1, 1, 1, 0: stripe 11", "2.1", "How a Camera Measures a Tooth in 3D #shorts", "Stripes of light, and every point collects its bits.",
 [pic("25", "scan", {"0.1": "0", "0.2": "1.1", "0.3": "1.2", "0.4": "1.3", "0.5": "1.4", "1.1": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["a projector throws stripes", "0.1", "soft"], ["picture 1: light = 1", "1.1", "dec"], ["picture 2: light = 1", "1.2", "dec"], ["picture 3: light = 1", "1.3", "dec"], ["picture 4: dark = 0", "1.4", "soft"], ["Gray 1110 = stripe 11", "2.1", "bin"], ["so it knows how far away", "2.2", "oct"], ["at a border: only 1 bit unclear", "3.1", "red"]])],
 "A dentist's camera can measure your tooth in 3 D. |A projector throws stripes of light on it. Look at the red point.",
 "|The first picture: it's light. A one. |The second: a one. |The third: a one. |And in the fourth picture, it's dark. A zero.",
 "|One one one zero, in Gray code. That's stripe eleven. |So the camera knows where this light came from, and how far away the point is.",
 "Why Gray code? |At the border between two stripes, only one picture is unclear. So the mistake is never bigger than one stripe.", tags=("3d scanner", "structured light", *T), acc="dec")
S.add("wind", "Where does the wind come from?", "Gray 011000 = ? degrees", "place 16 = 90°", "2.1", "How an Airport Reads the Wind With Gray Code #shorts", "Six rings, sixty four places, and light.",
 [pic("25", "vane", {"0.1": "0", "0.2": "0.2", "1.1": "1.1", "1.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["it never stands still", "0.1", "soft"], ["6 rings, and light", "0.2", "dec"], ["011000 is Gray code", "1.1", "soft"], ["keep or change: 010000 = 16", "1.2", "bin"], ["360° ÷ 64 = 5.625°", "1.3", "soft"], ["16 × 5.625° = 90°: east", "2.1", "bin"], ["place 63 → 0: still only 1 bit", "3.1", "oct"]])],
 "At an airport, |a weather vane turns with the wind. |Inside is a small wheel with six rings, and light shines through it.",
 "|Now the rings say: zero one one, zero zero zero. |With keep and change, you get zero one zero, zero zero zero. That's place sixteen. |And one place is about five and a half degrees.",
 "|Ninety degrees. The wind comes from the east!",
 "The best part: |from the last place to the first, only one bit changes, too. So the wheel can turn round and round, without any jump.", tags=("weather vane", "airport", "encoder", *T), acc="oct")
S.save()
