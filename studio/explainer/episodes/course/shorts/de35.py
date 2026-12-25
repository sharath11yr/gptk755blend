from tallkit import *
S = Shorts(__file__, "de35_not_gate"); T = ("not gate", "inverter", "logic gates")
S.add("brake", "A train breaks into two parts", "No driver. Who stops it?", "no air = the brake is on", "1.2", "Why a Broken Train Stops by Itself #shorts", "The brakes work the opposite way: a NOT gate made of air.",
 [pic("35", "hook", {"0.1": "0.1", "1.1": "1.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["it breaks into two parts!", "0.1", "red"], ["air doesn't close the brake", "1.1", "soft"], ["no air: the brake is on", "1.2", "bin"], ["1 → 0,  0 → 1", "2.1", "dec"], ["if anything breaks, it's safe", "3.1", "bin"]])],
 "A long train drives through the night, and suddenly |it breaks into two parts. The last coaches have no driver. Who stops them?",
 "They stop by themselves! |The air doesn't press the brake on. It holds the brake open. |When the pipe breaks, the air is gone, and the brake closes.",
 "|Air is there: the brake is off. No air: the brake is on. The output is always the opposite. That's a NOT gate.",
 "Engineers think like that: |if anything breaks, the machine must go to the safe side. Look for it in lifts and in big machines.", tags=("train", "fail safe", *T), acc="red")
S.add("lamp", "Nobody presses a switch", "Light = 0. The lamp = ?", "1: it goes on", "1.2", "Who Switches On the Street Lamps? #shorts", "A sensor, and one NOT gate.",
 [pic("35", "lamp", {}, steps=["1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["a small sensor on the top", "0.1", "soft"], ["evening: light = 0", "1.1", "dec"], ["NOT 0 = 1: lamp on", "1.2", "bin"], ["morning: light = 1", "2.1", "dec"], ["NOT 1 = 0: lamp off", "2.2", "soft"], ["build it: LDR + one transistor", "3.1", "oct"]])],
 "Who switches on all the lamps in your street? Nobody. On top of many lamps is |a small sensor. It asks: is there light?",
 "|In the evening, the answer is zero. |And a NOT gate makes a one out of it: the lamp goes on.",
 "|In the morning, the light is back. |One becomes zero, and the lamp goes off.",
 "You can build it this evening. |A light sensor, a resistor, one transistor and an L E D. The transistor turns the answer around.", tags=("street light", "ldr", "project", *T), acc="dec")
S.add("ring", "Three gates that never rest", "NOT → NOT → NOT → back = ?", "it never stops", "1.3", "Three NOT Gates in a Ring Never Stop #shorts", "A ring oscillator: a thermometer hidden in a chip.",
 [pic("35", "ring", {"0.1": "1.1", "0.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["the last one feeds the first", "0.1", "soft"], ["1 → 0 → 1 → 0", "1.1", "dec"], ["back at the start: the opposite!", "1.2", "red"], ["round and round, forever", "1.3", "bin"], ["warm chip: a little slower", "2.1", "red"], ["count the rounds: °C", "2.2", "bin"], ["two gates? it rests", "3.1", "oct"]])],
 "Put three NOT gates in a ring, so |the last one feeds the first one. What happens?",
 "|The first gate turns the bit around, then the second, then the third. |And back at the start, it's the opposite of before! |So it can never rest.",
 "It runs as fast as the gates can. |When the chip gets warm, the gates usually become a little slower. |So the chip counts the rounds, and it knows its own temperature.",
 "And with two gates? |Then it's the same bit again, and the ring stays quiet. It needs an odd number: three, five or seven.", tags=("ring oscillator", "chip design", *T), acc="bin")
S.add("twin", "The secret of your USB cable", "Why two wires for one bit?", "the noise disappears", "2.2", "Why Your USB Cable Sends Every Bit Twice #shorts", "The second wire carries the opposite.",
 [pic("35", "twin", {}, steps=["0.1", "1.1", "2.1", "2.2"]), dict(k="txt", y=-1.6, h=0.7, v=[["one wire for the bit", "0.1", "soft"], ["one for the opposite", "1.1", "dec"], ["noise hits both wires", "2.1", "red"], ["take the difference: clean!", "2.2", "bin"], ["(3 + 1) − (0 + 1) = 3", "3.1", "oct"], ["the same on both: gone", "3.2", "bin"]])],
 "In your USB cable, there's |a wire for the bit. That's clear. But next to it is a second one. What for?",
 "|It carries the opposite of the bit. When the first wire goes up, the second one goes down. A NOT gate makes it.",
 "Now a motor disturbs the cable. |The noise hits both wires in the same way. |But the receiver only looks at the difference between the two, and the noise is gone!",
 "Try it with numbers. |Three volts and zero volts, and the noise adds one to both. Four minus one is still three. |What's the same on both wires disappears.", tags=("usb", "differential signal", "ethernet", *T), acc="dec")
S.save()
