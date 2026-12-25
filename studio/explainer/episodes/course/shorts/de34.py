from tallkit import *
S = Shorts(__file__, "de34_or_gate"); T = ("or gate", "logic gates")
S.add("smoke", "Fire in the cellar, at 3 am", "Who wakes you up?", "one alarm wakes all alarms", "1.2", "One Alarm Smells Smoke, and All of Them Shout #shorts", "At least one is enough: an OR gate saves your life.",
 [pic("34", "hook", {"0.1": "0.1", "1.1": "1.1", "1.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["smoke in the cellar", "0.1", "red"], ["and you sleep upstairs", "0.2", "soft"], ["all alarms on one wire", "1.1", "dec"], ["one smells it: all shout", "1.2", "red"], ["you get out in time", "2.1", "bin"], ["at least one: OR", "3.1", "bin"]])],
 "It's three o'clock at night. |In the cellar, a washing machine begins to smoke. The alarm there shouts, |but you sleep upstairs, and the doors are closed.",
 "In many modern houses, |all alarms are connected with a wire. |One of them smells the smoke, and all of them shout. Also the one above your bed!",
 "|So you wake up, and you get out in time.",
 "The rule is very short. |At least one is enough. That's an OR gate, and it saves lives every night. Do you have one at home?", tags=("smoke alarm", "safety", *T), acc="red")
S.add("train", "One chain stops the whole train", "Chain in coach 2, or 4?", "it doesn't matter: OR", "2.2", "How One Red Chain Stops a Whole Train #shorts", "One pipe with air is an OR gate for the whole train.",
 [pic("34", "train", {}, st=[{"at": "1.2", "k": 1}, {"at": "2.1", "k": 3}]), dict(k="txt", y=-1.6, h=0.7, v=[["a red chain in every coach", "0.1", "red"], ["one pipe, full of air", "1.1", "dec"], ["the air goes out", "1.2", "red"], ["all brakes close", "1.3", "bin"], ["and in coach 4?", "2.1", "soft"], ["at least one: OR", "2.2", "bin"], ["only in an emergency!", "3.1", "red"]])],
 "In every coach of an Indian train, there's |a red chain. How can one chain stop the whole long train?",
 "|One pipe with air runs from the first coach to the last one. |Somebody pulls the chain in coach two. It opens a valve, and the air goes out. |Then all the brakes grab the wheels.",
 "|And in coach four? Exactly the same. |It doesn't matter which one it was. At least one chain, and the train stops.",
 "It's an OR gate made of air. |But please, pull it only in a real emergency. Doing it for fun is a crime.", tags=("indian railways", "train", "brake", *T), acc="red")
S.add("bit", "Switch on one lamp", "Set only bit 5. How?", "x | 0010 0000", "1.3", "Set One Bit Without Touching the Others #shorts", "Something or zero stays. Something or one becomes one.",
 [pic("34", "bit", {"0.1": "1.1", "0.2": "1.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["8 lamps, 3 are on", "0.1", "soft"], ["the mask: a 1 at place 5", "1.1", "dec"], ["x OR 0 = x", "1.2", "soft"], ["x OR 1 = 1", "1.3", "bin"], ["PORTB |= (1 << 5);", "2.1", "oct"], ["off: AND with 1101 1111", "3.1", "red"], ["PORTB &= ~(1 << 5);", "3.2", "red"]])],
 "On your Arduino, |eight lamps hang on one register, and three are on. Now switch on lamp five, but don't touch the others!",
 "Take a mask |with a one at place five. Count from the right side, and start with zero. |Now OR. Something or zero stays as it is. |And something or one becomes a one. Finished!",
 "|In C, it's one short line. All programs for small chips are full of it.",
 "And how do you switch it off again? |Turn the mask around, and use AND. |Something and zero is zero, and everything else stays.", tags=("arduino", "bit manipulation", "embedded c", *T), acc="dec")
S.add("versus", "The question in every exam", "AND or OR: what's the difference?", "one 0 stops, one 1 starts", "2.1", "AND vs OR in One Sentence #shorts", "One zero stops an AND. One one starts an OR.",
 [pic("34", "vs", {}, st=[{"at": "0.1", "v": "00"}, {"at": "1.1", "v": "01"}, {"at": "1.3", "v": "10"}, {"at": "1.4", "v": "11"}]), dict(k="txt", y=-1.6, h=0.7, v=[["0, 0: both say no", "0.1", "soft"], ["0, 1: AND says no", "1.1", "red"], ["OR says yes", "1.2", "bin"], ["1, 0: the same again", "1.3", "soft"], ["1, 1: both say yes", "1.4", "bin"], ["one 0 stops an AND", "2.1", "dec"], ["one 1 starts an OR", "2.2", "oct"], ["8 inputs, one is 0: AND = 0", "3.1", "dec"]])],
 "Give AND and OR the same two inputs. |Zero and zero: both say no.",
 "|Zero and one. AND says no, |but OR says yes! |One and zero: the same again. |One and one: both say yes.",
 "So remember only one sentence. |One single zero is enough to stop an AND. |And one single one is enough to start an OR.",
 "It works with any number of inputs. |Eight inputs, and one of them is zero? AND is zero, and you don't have to look at the rest.", tags=("exam", "truth table", *T), acc="bin")
S.save()
