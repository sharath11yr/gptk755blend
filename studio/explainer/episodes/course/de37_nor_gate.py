from lesson import Lesson
L = Lesson(__file__, "de37", "NOR Gate", {})
L.ep["letterA"] = "gate"
L.scene("hook", "", dict(type="moonnor", acc="dec", steps=["0.1"]),
  "In nineteen sixty nine, people landed on the Moon, and a small computer helped them to get there. Its logic was built from thousands of gates. And now the surprise. |They were all of the same kind! Not seven different gates, only one. That gate is our topic today.")
L.scene("title", "", dict(type="title", n=37, text="NOR Gate", size=1.25),
  "Welcome back to Get Your Roots. This is lesson thirty seven. |The NOR gate. The name is short for, NOT OR. And its word is, none.")
L.scene("make", "OR, and then the opposite", dict(type="netlab", acc="oct", ins=[dict(n="A", x=-6.6, y=2.7), dict(n="B", x=-6.6, y=1.3)],
    gs=[dict(n="g1", k="or", x=-3.2, y=2.0, s=1.0, **{"in": ["A", "B"]}), dict(n="g2", k="not", x=0.4, y=2.0, s=0.9, **{"in": ["g1"]})], outs=[dict(of="g2", n="Y", x=3.4, y=2.0)],
    st=[dict(at="0.1", v="10"), dict(at="0.2", v="00")], tab=dict(x=6.0, y=3.0, heads=["A", "B", "Y"], w=0.7, dy=0.95)),
  ("Take an OR gate, and put a NOT gate behind it. |A is one, B is zero. The OR says one, and the NOT makes a zero out of it. |Now both are zero. The OR says zero, and the NOT makes a one. That is a NOR.", "NOR = OR, then NOT"))
L.scene("one", "One gate, four lines", dict(type="gatelab", acc="oct", kind="nor", word="none", st=[dict(at="0.1", v="00"), dict(at="0.2", v="01"), dict(at="0.3", v="10"), dict(at="0.4", v="11")], expr="Y = (A + B)′", ex="1.1"),
  ("Ask only one question. Is none of them one? |Zero, zero. Yes, none! So one. |Zero, one. No, there is a one. So zero. |One, zero. Zero again. |One, one. Zero of course.", "Only all zeros give a 1"),
  ("So this time, only the first line has a one. All other lines have a zero. |The equation is A plus B, and again a long bar over both.", "Y = (A + B)′"))
L.scene("switch", "Two ways around the lamp", dict(type="swlab", acc="dec", mode="nor", nm=["A", "B"], st=[dict(at="0.1", v="00"), dict(at="0.2", v="10")]),
  "With switches, A and B are side by side, and both are next to the lamp. |Both are open. The current has to go through the lamp. It is on. |Now close only one of them. That is already enough! The current takes the easy way, and the lamp is off.")
L.scene("trans", "The transistors", dict(type="trlab", acc="dec", mode="nor", nm=["A", "B"], st=[dict(at="0.1", v="00"), dict(at="0.2", v="01")]),
  ("With transistors, it is the same picture. The resistor at the top, and two transistors side by side at the bottom. |Both are open, so the resistor pulls Y up. One. |One of them closes, and Y goes down to ground. Zero. One transistor alone can pull the output down.", "Side by side: one is enough for a 0"))
L.scene("three", "Three inputs, like in the Moon computer", dict(type="gatelab", acc="oct", kind="nor", word="none", tab=None, st=[dict(at="0.1", v="000"), dict(at="0.2", v="010"), dict(at="0.3", v="000")]),
  "The gates in the Moon computer had three inputs. The question is the same. |Zero, zero, zero. None, so one. |Zero, one, zero. There is a one, so zero. And if you need only two inputs? |Then connect the third one to ground. A zero does not disturb a NOR.")
L.scene("wave", "Three waves", dict(type="wavelab", acc="oct", kind="nor", ins=["00111100001110000100", "01100000101100001100"], go="0.1", d=220),
  ("With waves, look only for the places, where both are down. We go from the left to the right. |There, the output goes up. Everywhere else, it stays down.", "Up only where both are down"))
L.scene("chip", "The chip from the shop: 7402. Be careful!", dict(type="chip14", acc="dec", kind="nor", code="7402", steps=["0.1", "0.2", "0.3"]),
  "The number in the shop is seventy four, zero two. And here is a trap! |You start at the notch, as always. But now look, leg one is not an input. |Leg one is the output! And legs two and three are the inputs. All four gates are turned around, compared to the other chips. Many students lose an hour in the lab, because of this. |The power is the same, five volts at fourteen, and ground at seven.")
L.scene("room", "Real example 1: a room that knows it is empty", dict(type="emptyroom", acc="dec", st=[dict(at="0.1", v="101"), dict(at="0.2", v="100"), dict(at="0.3", v="000")]),
  ("An office has three desks, and each desk has a small sensor. Somebody is there, one. Nobody, zero. |The first person goes home. The light stays on. |The second one goes home. The light still stays on, because one person is working. |And now the last one leaves. None! The NOR gives a one, and the room switches everything off by itself.", "None is here: lights off"))
L.scene("lives", "Real example 2: game over", dict(type="livesnor", acc="red", st=[dict(at="0.1", v="10"), dict(at="0.2", v="01"), dict(at="0.3", v="00")]),
  ("In a game, you have three lives. The computer keeps this number in bits, one, one. |You lose one life, one, zero. |Another one, zero, one. |And the last one, zero, zero. Now none of the bits is one, and the NOR says, one! Game over.", "Is the number zero? Ask a NOR"),
  "This is not only a game. Every processor has something like this inside. After a calculation, it checks all the bits of the result at once, and asks, is none of them one? Then the result is zero, and it raises a small flag, the zero flag. Your computer does this millions of times in a second.")
L.scene("boot", "Real example 3: the chip that wakes up your computer", dict(type="flashstring", acc="dec", mode="nor", st=[dict(at="0.1", v="00000"), dict(at="0.2", v="00100")]),
  ("You remember the NAND flash, with its cells in a long string. There is also a NOR flash! Here, |every cell sits directly between the wire and ground. |One closed cell is enough, and it pulls the wire down to zero. That is a NOR.", "One closed cell → 0. That is a NOR!"),
  "It needs more space, so it is not made for your photos. But the processor can reach every single cell directly, without waiting for a whole block. That is why most computers keep their first program in a NOR flash. When you press the power button, this small chip is the first one that speaks.")
L.doubts(
  ("NAND and NOR, how do I never mix them up?", dict(type="netlab", acc="bin", ins=[dict(n="A", x=-6.3, y=2.9), dict(n="B", x=-6.3, y=0.7)],
      gs=[dict(n="g1", k="nand", x=-1.8, y=2.9, s=0.9, **{"in": [["A", -4.4], ["B", -3.9]]}), dict(n="g2", k="nor", x=-1.8, y=0.4, s=0.9, c="oct", **{"in": [["A", -4.4], ["B", -3.9]]})],
      outs=[dict(of="g1", n="NAND", x=1.6, y=2.9), dict(of="g2", n="NOR", x=1.6, y=0.4, c="oct")], tab=dict(x=5.3, y=3.0, heads=["A", "B", "NAND", "NOR"], oc=["dec", "oct"], w=0.66, dy=0.95), st=[dict(at="0.1", v="00"), dict(at="0.2", v="01"), dict(at="0.3", v="10"), dict(at="0.4", v="11")]),
    ("Do not learn the tables. Remember the two questions! NAND asks, not all? NOR asks, none? Now try it. |Zero, zero. Not all, yes. None, yes. Both say one. |Zero, one. Not all, yes, one. None? No, zero. |One, zero. The same again. |One, one. Not all? No. None? No. Both say zero. Different only in the middle.", "NAND: not all?   NOR: none?")),
  ("is a NOR the opposite of an AND?", dict(type="netlab", acc="red", ins=[dict(n="A", x=-6.3, y=2.9), dict(n="B", x=-6.3, y=0.7)],
      gs=[dict(n="g1", k="and", x=-1.8, y=2.9, s=0.9, **{"in": [["A", -4.4], ["B", -3.9]]}), dict(n="g2", k="nor", x=-1.8, y=0.4, s=0.9, c="oct", **{"in": [["A", -4.4], ["B", -3.9]]})],
      outs=[dict(of="g1", n="AND", x=1.6, y=2.9), dict(of="g2", n="NOR", x=1.6, y=0.4, c="oct")], tab=dict(x=5.3, y=3.0, heads=["A", "B", "AND", "NOR"], oc=["dec", "oct"], w=0.66, dy=0.95), st=[dict(at="0.1", v="00"), dict(at="0.2", v="11"), dict(at="0.3", v="01")]),
    ("It really looks like it! |Zero, zero. AND says zero, and NOR says one. |One, one. AND says one, and NOR says zero. The opposite, twice! |But now, zero, one. AND says zero, and NOR says zero too. The same! So no. The opposite of AND is NAND, and the opposite of OR is NOR. Always test every line, before you believe a rule.", "The opposite of AND is NAND")),
  ("why did they use only one kind of gate?", dict(type="moonnor", acc="dec", steps=["0.1"]),
    ("Is that not much more work? In the drawing, yes. You need more gates. But think about the factory. |You build, test and learn to trust only one kind of chip. In those days, chips were brand new, and nobody could repair anything on the way to the Moon. One simple part, tested again and again, is safer than seven different ones.", "One simple part, tested very well")))
L.scene("home", "Your turn", dict(type="quiz", acc="dec", cards=[["0 NOR 0 = ?", "bin"], ["4 inputs: how many lines say 1?", "oct"], ["Robot cleans if nobody swims: gate?", "dec"]], steps=["0.1", "0.2", "0.3"], poolq=True),
  ("Your turn. |Number one. Zero NOR zero. What comes out? |Number two. A NOR gate with four inputs has sixteen lines. How many of them say one? And |number three. A cleaning robot may go into the pool, only if nobody is in the water. There are two sensors. Which gate decides? Write your answers in the comments.", "3 questions for you"))
L.scene("end", "", dict(type="end"), ("Now you know five of the seven gates. The next one is my favorite. It finds the difference between two things, and it can even hide a secret picture. This is Get Your Roots. See you there.", "Next: the XOR Gate"))
L.opening(early=["room"])
L.save()
