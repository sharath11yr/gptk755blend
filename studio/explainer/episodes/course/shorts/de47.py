from tallkit import *
S = Shorts(__file__, "de47_threshold_logic"); T = ("threshold logic", "logic gates")
S.add("baby", "The first exam of your life", "2 + 2 + 1 + 2 + 1 = 8. Passed?", "yes: 7 or more is normal", "2.1", "Every Baby Gets an Exam After One Minute #shorts", "Points and a limit: that can be a gate, too.",
 [pic("47", "hook", {}, steps=["1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["one minute after birth!", "0.1", "dec"], ["5 signs: 0, 1 or 2 points", "1.1", "soft"], ["2 + 2 + 1 + 2 + 1 = 8", "1.2", "dec"], ["7 or more: normal", "2.1", "bin"], ["welcome to the world!", "2.2", "bin"], ["points and a limit", "3.1", "oct"], ["= a threshold gate", "3.2", "bin"]])],
 "Did you know that you had your first exam |one minute after your birth?",
 "The doctor looks at five signs, |and gives zero, one or two points for each. The heartbeat, the breathing, the muscles, the reaction, and the colour of the skin. |This baby has eight points.",
 "|Seven or more, and everything is normal. |Welcome to the world!",
 "There's no AND here, and no OR. |Only points and a limit. |And exactly this is a threshold gate. The neural networks of today are made of the same idea.", tags=("apgar score", "baby", "medicine", *T), acc="bin")
S.add("knob", "Turn an AND into an OR", "How many new wires?", "none: only one number", "2.2", "One Number Turns an AND Into an OR #shorts", "The limit goes from two to one.",
 [pic("47", "andor", {}, ths=[{"at": "2.1", "v": 1}], st=[{"at": "1.1", "v": "10"}, {"at": "1.2", "v": "11"}, {"at": "2.2", "v": "10"}]), dict(k="txt", y=-1.6, h=0.7, v=[["both count 1, the limit is 2", "0.1", "soft"], ["1 isn't enough", "1.1", "red"], ["1 + 1 = 2: it's on", "1.2", "bin"], ["that's an AND", "1.3", "bin"], ["now turn the limit to 1", "2.1", "dec"], ["one is enough: an OR!", "2.2", "bin"], ["3 inputs, limit 2 = majority", "3.1", "oct"]])],
 "This gate counts. |Each input is worth one point, and the limit is two.",
 "|One input alone isn't enough. |Both together reach the limit, and the lamp is on. |You know this gate, it's an AND!",
 "|Now I only turn the limit down, from two to one. |Suddenly, one input is enough. The same gate is an OR! No new wire, no new switch. Only one number has changed.",
 "And with three inputs and a limit of two? |Then two of three decide. One gate, and you choose what it does by a number.", tags=("neuron", *T), acc="bin")
S.add("council", "39 points for the whole world", "14 say yes, 1 says no. Accepted?", "no: 38 points, 39 needed", "2.2", "The Security Council Is One Logic Gate #shorts", "Five members count seven, ten members count one.",
 [pic("47", "council", {}, steps=["1.1", "2.1", "3.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["15 members, 9 must say yes", "0.1", "soft"], ["the five: 7 points each", "1.1", "dec"], ["the other ten: 1 point", "1.2", "dec"], ["the limit: 39", "1.3", "oct"], ["one of the five says no", "2.1", "red"], ["4 × 7 + 10 = 38: rejected", "2.2", "red"], ["5 × 7 + 4 = 39: accepted!", "3.1", "bin"]])],
 "The Security Council of the United Nations has |fifteen members, and nine must say yes. But if one of the five permanent members says no, it's over. Complicated?",
 "You can do it with one single gate. |The five get seven points each. |The other ten get one point. |And the limit is thirty nine.",
 "Now fourteen say yes, |and one of the five says no. |Four times seven, plus ten: thirty eight. Rejected, by one single point!",
 "And if all five say yes, and only four of the others? |Thirty five plus four: thirty nine. Accepted! One rule, made only of numbers.", tags=("united nations", "voting", "veto", *T), acc="dec")
S.add("learn", "The machine that learned alone, 1958", "Nobody told it the rule. How?", "after each mistake: new weights", "1.2", "The Machine That Learned Left From Right in 1958 #shorts", "One threshold gate, and it finds its weights alone.",
 [pic("47", "learn", {}, steps=["1.1", "1.2", "3.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["mark on the left, or right?", "0.1", "soft"], ["first, it only guesses", "1.1", "red"], ["wrong? change the weights", "1.2", "dec"], ["after about 50 cards …", "2.1", "dec"], ["… it knows left from right", "2.2", "bin"], ["AI today: billions of weights", "3.1", "oct"], ["the idea is the same", "3.2", "bin"]])],
 "In nineteen fifty eight, a machine got cards with a mark on them. |Is the mark on the left, or on the right? And nobody told it the rule.",
 "|At the beginning, it only guesses. |But after every mistake, it changes its weights a little.",
 "|After about fifty cards, |it knows left from right. All by itself!",
 "It was only one gate, with weights and a limit. |The artificial intelligence of today has billions of weights. |But the idea is the same: guess, look at the mistake, and change the weights a little.", tags=("ai", "perceptron", "machine learning", *T), acc="bin")
S.save()
