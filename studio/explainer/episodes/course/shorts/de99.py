from tallkit import *
S = Shorts(__file__, "de99_clock_and_triggering"); T = ("edge triggering", "clock", "flip flop",)
S.add("bullet", "How do you take a photo of a bullet?", "The bullet is too fast. What now?", "one very short flash", "1.2", "The Photo of a Bullet, and How Memory Works #shorts", "Not a long look, but one flash: edge triggering.",
 [pic("99", "hook", {}, steps=["0.1", "1.1", "1.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["a long look: only a smear", "0.1", "red"], ["a dark room, an open camera", "1.1", "soft"], ["one flash: it stands still!", "1.2", "bin"], ["level: looks all the time", "2.1", "red"], ["edge: looks only for a moment", "2.2", "bin"], ["0 → 1: now!", "2.3", "dec"], ["billions of flashes a second", "3.1", "oct"]])],
 "A bullet flies through an apple. How do you take a photo of that? |If the camera looks all the time, the bullet is only a smear.",
 "In nineteen sixty four, Harold Edgerton did it in another way. |The room is dark, and the camera is already open. |Then one flash, shorter than a millionth of a second. The bullet stands still in the air!",
 "A memory in a computer needs exactly this. |If it looks as long as the clock is high, it catches a mess. |So it looks only at one moment: |when the clock jumps from zero to one.",
 "|That's the edge of the clock. And your phone takes such a photo of all its bits, billions of times in a second.", tags=("harold edgerton", "photography", "high speed", *T), acc="red")
S.save()
