from tallkit import *
S = Shorts(__file__, "de33_and_gate"); T = ("and gate", "logic gates")
S.add("plant", "A plant that can count", "1 touch, 2 touches: which one?", "touch AND touch: it closes", "2.1", "This Plant Is an AND Gate #shorts", "The Venus flytrap waits for two touches.",
 [pic("33", "hook", {"0.1": "0.2", "0.2": "1.1", "0.3": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["it eats flies", "0.1", "soft"], ["rain: one touch", "0.2", "soft"], ["nothing happens", "0.3", "red"], ["a fly: one touch", "1.1", "dec"], ["still nothing", "1.2", "red"], ["second touch, within 20 s", "2.1", "bin"], ["it closes in 0.1 seconds", "2.2", "bin"], ["all of them must be there: AND", "3.1", "bin"]])],
 "This plant |eats flies. |A drop of rain touches one of its small hairs, |and nothing happens. How does it know the difference?",
 "|Now a fly comes, and touches one hair, too. |Still nothing.",
 "|But when it touches a second hair, within about twenty seconds, |the trap closes, faster than you can blink!",
 "The plant doesn't waste its energy on a drop of rain. |First touch and second touch. That's an AND gate, and nature had it long before us.", tags=("venus flytrap", "biology", *T), acc="bin")
S.add("press", "Two buttons save your hands", "Why are the buttons so far apart?", "both hands must be outside", "1.3", "Why This Machine Needs Both of Your Hands #shorts", "An AND gate that saves fingers in every factory.",
 [pic("33", "press", {}, st=[{"at": "1.1", "v": "10"}, {"at": "1.2", "v": "00"}, {"at": "1.3", "v": "11"}]), dict(k="txt", y=-1.6, h=0.7, v=[["a force of 40 tons", "0.1", "red"], ["one hand: nothing moves", "1.1", "soft"], ["where's the other hand?", "1.2", "red"], ["both buttons: it moves", "1.3", "bin"], ["tape on one button?", "2.1", "red"], ["both within ½ second!", "2.2", "dec"], ["button A AND button B", "3.1", "bin"]])],
 "This press cuts metal with |a force of forty tons. Why does it have two buttons, so far away from each other?",
 "|With one button pressed, nothing moves. |Because your other hand could still be inside! |Only when both hands are on the buttons, it comes down.",
 "Some workers put tape on one button, to work faster. |That's dangerous! |So the machine also checks: were both pressed within half a second?",
 "|Button A, and button B. A simple AND gate, and it has saved thousands of fingers.", tags=("safety", "factory", "machine", *T), acc="red", letterA="gate")
S.add("door", "Why is it called a gate?", "A sends, B = 0. Y = ?", "the door is closed", "1.1", "Why a Logic Gate Is Called a Gate #shorts", "One input is the signal, the other one is the door.",
 [pic("33", "door", {"0.1": "0.2"}, d=420), dict(k="txt", y=-1.7, h=0.7, v=[["A: a fast signal", "0.1", "dec"], ["B: the door", "0.2", "oct"], ["B = 0: nothing comes out", "1.1", "red"], ["B = 1: it walks through", "1.2", "bin"], ["0 again: closed", "1.3", "red"], ["B open for 1 second …", "2.1", "soft"], ["… count: that's the frequency", "2.2", "dec"]])],
 "Why do we call it a gate? Send |a fast signal to A, |and use B as a door.",
 "|As long as B is zero, nothing comes out. The door is closed. |Now B is one, and the signal walks straight through. |B is zero again: closed.",
 "And here's something you can build with it. |Open the door for exactly one second, and count what comes through. |This number is the frequency of the signal!",
 "A machine that measures frequencies works exactly like that: a good clock, a counter, and one single AND gate as its door.", tags=("frequency counter", "clock gating", *T), acc="bin", letterA="gate")
S.add("mask", "Cut out a picture", "How does a game cut out a face?", "picture AND mask", "1.2", "How Games Cut Out a Picture With AND #shorts", "One means keep, zero means throw away.",
 [pic("33", "mask", {"0.1": "1.1", "0.2": "1.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["every picture is a rectangle", "0.1", "soft"], ["the mask: 1 = keep, 0 = away", "1.1", "dec"], ["pixel AND 1 = pixel", "1.2", "bin"], ["pixel AND 0 = 0", "1.3", "red"], ["1011 0110 AND 0000 1111", "2.1", "soft"], ["= 0000 0110", "2.2", "bin"], ["in C:  x & 0x0F", "2.3", "oct"]])],
 "In a game, a round face runs in front of the background. But |every picture is a rectangle! How do you cut it out?",
 "The game has a second picture: |a mask. One means keep, and zero means throw away. |Every pixel is combined with its mask by AND. Something and one stays as it is. |Something and zero becomes zero. And the face is cut out.",
 "You can do the same with a byte. |This mask keeps only the four bits on the right side. |Everything else is zero. |In C, you write one small sign. And on every chip, this is one of the fastest things you can do.", tags=("bit mask", "game development", *T), acc="dec")
S.save()
