from tallkit import *
S = Shorts(__file__, "de110_registers"); T = ("register", "flip flop",)
S.add("photo", "The photo that a processor takes", "Four jumping children: up or down?", "click: 1 0 1 1", "1.1", "Your Phone Takes a Billion Photos of Its Bits #shorts", "A register is a camera for bits.",
 [pic("110", "hook", {}, clicks=["1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["nobody stands still", "0.1", "red"], ["click! 1 0 1 1", "1.1", "bin"], ["they jump, the photo stays", "1.2", "dec"], ["click: the next photo", "2.1", "bin"], ["4 bits = 4 D flip-flops", "3.1", "oct"], ["one clock for all of them", "3.2", "bin"], ["your phone: 64 in a row", "3.3", "dec"]])],
 "Four children jump and jump, |and nobody can say who is up, and who is down.",
 "|Click! In the photo, everybody stands still. Up, down, up, up. |They go on jumping, but the photo doesn't change.",
 "|Click, the next photo. Your phone takes such a photo of its bits, more than a billion times in every second.",
 "And the camera is called a register. |It has one D flip-flop for every bit, |and one clock for all of them, so they all look at the same moment. |In your phone, a register has sixty four of them.", tags=("cpu", "processor", *T), acc="dec")
S.save()
