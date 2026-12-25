from tallkit import *
S = Shorts(__file__, "de92_binary_gray_converter"); T = ("gray code", "code converter",)
S.add("photos", "16 photos, one rule", "From photo to photo: only 1 moves", "Gray code can do it", "2.1", "Every Group Photo, and Only One Person Moves #shorts", "Binary fails between 7 and 8. Gray code never does.",
 [pic("92", "hook", {}, st=[{"at": "1.1", "a": 7, "b": 8, "d": 45, "g": 0}, {"at": "2.1", "a": 0, "b": 15, "d": 15, "g": 1}]), dict(k="txt", y=-1.6, h=0.7, v=[["4 friends = 16 groups", "0.1", "soft"], ["0111 → 1000: all 4 move!", "1.1", "red"], ["Gray code: only 1 moves", "2.1", "bin"], ["copy the first bit", "3.1", "dec"], ["then XOR with the left one", "3.2", "oct"], ["0111 → 0100", "3.3", "bin"], ["1000 → 1100: one bit!", "3.4", "bin"]])],
 "Four friends want |a photo of every possible group: sixteen photos. But from one photo to the next, only one person may come or go.",
 "If you simply count in binary, it goes wrong. |After photo seven comes photo eight, and all four have to move!",
 "But there's a plan, where only one person moves, every single time. |It's called Gray code.",
 "And it's easy to make. |Copy the first bit. |Then every other bit is an XOR with the bit on its left side. |So seven becomes zero one zero zero, |and eight becomes one one zero zero. Only one bit is different!", tags=("friends", "puzzle", "exam", *T), acc="dec")
S.save()
