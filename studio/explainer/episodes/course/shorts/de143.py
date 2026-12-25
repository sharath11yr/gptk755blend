from tallkit import *
S = Shorts(__file__, "de143_logic_families"); T = ("logic families", "ttl", "cmos", "level shifter",)
S.add("strip", "The light strip goes crazy", "The program is right. What's wrong?", "3.3 V isn't a 1 for it", "1.2", "Why Your LED Strip Flickers With a 3.3 V Board #shorts", "The board says one, but the strip doesn't hear it.",
 [pic("143", "hook", {}, steps=["0.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["it flickers, wrong colors!", "0.1", "red"], ["your board: 1 = 3.3 V", "1.1", "dec"], ["the strip: from 3.5 V", "1.2", "red"], ["one cheap chip in between", "2.1", "bin"], ["TTL input: 1 from 2 V", "2.2", "bin"], ["output: a real 5 V", "2.3", "dec"], ["always read V IH and V OH", "3.1", "oct"]])],
 "You connect a strip of lights to your small board. The program is right, the wires are right. |But the strip goes crazy!",
 "Here's the reason. |Your board says one with three point three volts. |But the strip works with five volts, and for it, a one starts at three and a half! So sometimes it hears a one, and sometimes it doesn't.",
 "|Put a chip for a few cents in between. |Its input takes everything above two volts as a one. |And its output is a real five volts. A perfect rainbow!",
 "|So look into the data sheet: which voltage is a one for the output, and which one for the input? That's the secret of the logic families.", tags=("ws2812", "neopixel", "esp32", "arduino", *T), acc="red")
S.save()
