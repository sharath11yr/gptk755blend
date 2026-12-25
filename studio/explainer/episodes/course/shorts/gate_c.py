"""Shorts of gq030 to gq040"""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from gatekit import *
def x_(e, y, at, h=0.8, x=0, off=None): return brd([dict(k="expr", e=e, x=0, y=0, at="0", h=h)], y, 1, x, at, off)
def tb(V, cols, y=3.0, x=0, at="0", s=1.0, rows=None, off=None, **k):
    sys.path.insert(0, str(H.parent)); import gqlib; return brd([gqlib.tt(V, cols, 0, 0, rows=rows, **k)], y, s, x, at, off)
B = ("boolean algebra",)
G(30, "plus1", "x + 1 = x : true?", "false: x + 1 = 1", "2.1", "1 + 1 = 1 ?!", "In Boolean algebra, + means OR.",
 [x_("x + 1 = x ?", 3.0, "0", 1.1), tb("x", [("x+1", "1.1", "dec")], 1.7, w=1.0, hh=0.75), t("x = 0  gives 1", -2.0, "2.1", "red", 0.8), t("a 1 wins every OR", -3.0, "3.1", "bin", 0.72)],
 "x plus one is x. In school, that's nonsense. In Boolean algebra too, but for another reason!", "The plus means OR: is there a one? |Zero or one is one. One or one is one, too.",
 "|Look at the first row: x is zero, but the result is one. So the line is false.", "|If one side is already one, x has nothing to say. In the exam, just put in a zero, and then a one. One wrong row, and the statement is false.", tags=B, acc="dec")
G(31, "opposite", "a · a̅ = 1 : true?", "false: it's always 0", "2.2", "Which One Is Not a Rule?", "A letter AND its opposite is never 1.",
 [x_("a · ~a = 1 ?", 3.0, "0", 1.1), t("a = 0 :   0 · 1 = 0", 1.4, "1.1", "white", 0.82), t("a = 1 :   1 · 0 = 0", 0.4, "1.2", "white", 0.82), seq(-1.1, 0.8, ["open AND closed: never", "2.1", "red"]), t("open OR closed: always", -2.1, "3.1", "bin", 0.76), x_("a + ~a = 1", -3.0, "3.1", 0.8)],
 "One of the rules in this question is a lie. Is it this one?", "|If a is zero, the bar makes a one, and zero and one is zero. |If a is one, one and zero is zero, again.",
 "Think of a door. |It's open and closed at the same time? Never! |So the result is always zero, and this rule is the lie.", "|With OR, it's the other way round: the door is open, or it's closed. That's always true. Remember the door, and you'll never mix them up.", tags=B, acc="red")
G(32, "ignore", "F = 0 0 1 1 : which function?", "F = X", "3.1", "Which Letter Does Nothing?", "Move one letter and look at F.",
 [tb("XY", [("F", "0", "dec", "0011")], 3.2, w=0.85, hh=0.66, hl=[[0, "1.1", "2.1"], [1, "1.1", "2.1"], [2, "2.1", "3.1"], [3, "2.1", "3.1"]]), seq(-2.75, 0.72, ["only Y moves:  F stays 0", "1.1", "white"], ["only Y moves:  F stays 1", "2.1", "white"], ["Y does nothing.  F = X", "3.1", "bin"])],
 "Which function belongs to this table? You can see it in three seconds.", "|Look at the first two rows. X stays, and only Y moves. And F? It stays zero.",
 "|The last two rows: again, only Y moves. And F stays one.", "|So Y does nothing at all! Only X decides, and F is simply X. In the exam, always search for the letter that does nothing.", tags=("truth table",), acc="bin")
G(33, "mixed", "(x + y) ⊕ z = x ⊕ (y + z) ?", "not valid", "2.2", "One Row Kills This Equation", "Mixed signs: never move the brackets.",
 [x_("(x + y) ⊕ z", 3.0, "0", 0.95), x_("= x ⊕ (y + z) ?", 1.9, "0", 0.95), t("x = 0    y = 1    z = 1", 0.8, "1.1", "dec", 0.78), t("1 ⊕ 1 = 0", -0.3, "2.1", "white", 0.78, -2.0), t("0 ⊕ 1 = 1", -0.3, "2.2", "white", 0.78, 2.0), t("0 is not 1", -1.35, "2.2", "red", 0.9), t("+ and ⊕ are mixed:", -2.4, "3.1", "white", 0.62), t("don't move the brackets", -3.2, "3.1", "dec", 0.62)],
 "Only the brackets have moved. So both sides are equal, right?", "Let's test it. |x is zero, y and z are one.",
 "|Left: zero or one is one. One, exclusive or one, is zero. |Right: one or one is one. Zero, exclusive or one, is one. They're different!",
 "|You may move brackets only if all signs are the same. And don't test with zeros only: then it looks fine. Take mixed values!", tags=("xor",), acc="red")
G(34, "guest", "A·B + A̅·C + B·C : what can go?", "B·C", "3.1", "This Part Is Useless", "B·C brings nothing new.",
 [x_("A·B + ~A·C + B·C", 3.0, "0", 0.9), t("B = 1   and   C = 1", 1.6, "1.1", "white", 0.78), t("A = 1 :   A·B is already 1", 0.4, "2.1", "dec", 0.66), t("A = 0 :   A̅·C is already 1", -0.5, "2.2", "oct", 0.66), x_("= A·B + ~A·C", -2.2, "3.1", 0.95)],
 "Three parts. One of them is completely useless. Which one?", "It's the last one. It's only one, |if B and C are both one.",
 "But then A is one or zero. |If A is one, the first part is already one. |If A is zero, the second part is already one.", "|So the last part never brings anything new, and you can delete it. Look for the letter with two faces, here it's A. The part with its two partners can go.", tags=("consensus theorem",), acc="bin")
G(35, "bars", "x̅ ⊕ y̅ = XOR or XNOR?", "XOR: 2 bars cancel", "2.1", "Just Count the Bars", "Odd: XNOR. Even: XOR.",
 [x_("~x ⊕ y", 3.0, "1.1", 0.95, -1.8), t("1 bar: XNOR", 3.0, "1.1", "bin", 0.62, 2.1), x_("~x ⊕ ~y", 1.5, "0", 0.95, -1.8), t("2 bars: XOR", 1.5, "2.1", "red", 0.62, 2.1), x_("~[~x ⊕ ~y]", 0.0, "3.1", 0.95, -1.8), t("3 bars: XNOR", 0.0, "3.1", "bin", 0.62, 2.1), t("odd: turned around", -1.7, "3.2", "dec", 0.72), t("even: nothing happens", -2.6, "3.2", "white", 0.72)],
 "Is this an exclusive or, or an exclusive nor? You don't need a table. Count the bars!", "Every bar turns the result around. |With one bar, exclusive or becomes exclusive nor.",
 "|With two bars, it's turned twice. So nothing happens, and it's a normal exclusive or.", "|Three bars? Turned again: exclusive nor. |Odd means turned around, even means nothing happens. It doesn't matter where the bars are.", tags=("xnor", "xor"), acc="dec")
G(36, "hash", "x # 0 = x,  x # 1 = x̅ : what is #?", "it's XOR", "3.1", "An Operator You Never Saw", "Fill the four rows, and you know it.",
 [tb("xy", [("#", "0", "white", "????")], 3.2, off="2.2", w=0.8, hh=0.62), t("y = 0 :  copy x      0 , 1", -2.2, "1.1", "dec", 0.66), t("y = 1 :  turn x      1 , 0", -3.0, "2.1", "red", 0.66), tb("xy", [("#", "2.2", "dec", "0110")], 3.2, at="2.2", w=0.8, hh=0.62)],
 "The hash operator isn't in any book. GATE invented it. And you can still find out what it is!", "|x hash zero is x. So if y is zero, just copy x: zero, and one.",
 "|x hash one is x bar. So if y is one, turn x around: one, and zero. |Now fill the table: zero, one, one, zero.", "|One, if they're different. It's our old friend, the exclusive or! Every operator is only a table with four places. Fill them, and there's nothing to guess.", tags=("xor",), acc="dec")
G(37, "killer", "( long story ) · y = x · y̅ ?", "incorrect", "2.2", "Find the Killer Letter", "One letter kills the whole side.",
 [x_("(w·~x·(y + x·~z) + ~w·~x)·y", 3.0, "0", 0.52), x_("= x·~y ?", 2.0, "0", 0.8), t("y = 0", 0.7, "1.1", "dec", 1.0), t("left:  0", -0.6, "2.1", "white", 0.8, -2.0), t("right:  x", -0.6, "2.2", "white", 0.8, 2.0), t("· letter:  try 0", -2.1, "3.1", "dec", 0.76), t("+ letter:  try 1", -3.0, "3.2", "bin", 0.76)],
 "Is this equation correct? Don't open the brackets! One letter gives it away.", "Everything on the left is multiplied by y. |So let y be zero.",
 "|Then the left side is dead. It's zero, whatever stands in the brackets. |But the right side is x, and that can be one. So the equation is incorrect!",
 "Search for the killer letter. |If it's multiplied, try zero. |If it's added, try one. Ten seconds, and not ten minutes.", tags=B, acc="red")
G(38, "four", "x1⊕x2⊕x3⊕x4 = 0 : are all four 0?", "no: the number of ones is even", "1.1", "Zero Doesn't Mean All Zeros", "The number of ones is even.",
 [tl("0000", 3.0, "0", "bin", 0.85, -1.5), t("0 ones", 3.0, "0", "white", 0.66, 2.4), tl("0101", 1.7, "1.2", "bin", 0.85, -1.5), t("2 ones", 1.7, "1.2", "white", 0.66, 2.4), tl("1111", 0.4, "1.3", "bin", 0.85, -1.5), t("4 ones", 0.4, "1.3", "white", 0.66, 2.4), t("test 1111 first:", -1.2, "2.1", "dec", 0.76), t("it breaks 3 of 4 answers", -2.1, "2.2", "red", 0.72)],
 "|Four bits, joined with exclusive or, give zero. So all of them are zero, right?", "|No! The chain only asks, if the number of ones is odd. Zero means, it's even. |So two ones are allowed. |And four ones, too.",
 "In the exam, they ask: what must always be true? |Then take the strongest case, four ones, and try to break the answers. |Here, three of the four answers break at once. And the last one must be correct.", tags=("xor",), acc="bin")
G(39, "pairs", "5 letters: which one is left?", "only P", "3.1", "Watch the Letters Disappear", "Odd stays, even goes.",
 [x_("P ⊕ Q ⊕ P ⊕ P ⊕ Q", 3.0, "0", 0.95), t("P ⊕ P = 0", 1.7, "1.1", "red", 0.85), t("P :  3 times, one is left", 0.4, "2.1", "oct", 0.7), t("Q :  2 times, gone", -0.5, "2.2", "dec", 0.7), t("= P", -1.9, "3.1", "bin", 1.2), t("only with ⊕, not with + or ·", -3.1, "3.2", "white", 0.6)],
 "A long chain of exclusive ors. You can solve it with your finger!", "The same letter twice gives zero. |So every pair disappears.",
 "Count! |P comes three times. A pair goes, and one is left. |Q comes two times. It's gone completely.", "|So the whole chain is just P. Odd stays, even goes. |But be careful: this only works with exclusive or. P or P isn't zero, it's P.", tags=("xor",), acc="dec")
G(40, "inside", "(a + b) ⊕ (a · b) = ?", "a ⊕ b", "3.1", "The Small One Is Cut Out", "OR without AND is exclusive or.",
 [dict(k="plate", x=0, y=1.6, w=5.6, h=3.4, at="0.1", c="#26405e"), t("a + b", 2.8, "0.1", "oct", 0.7), dict(k="plate", x=0, y=1.2, w=2.4, h=1.4, z=-0.1, at="1.1", off="2.1", c="#8a6a2a"), dict(k="plate", x=0, y=1.2, w=2.4, h=1.4, z=-0.1, at="2.1", c="#0b0f16"), t("a · b", 1.2, "1.1", "white", 0.62, 0, "2.1"), t("at least one", -0.8, "1.2", "oct", 0.7), seq(-1.7, 0.7, ["both", "1.2", "dec"], ["without: both", "2.1", "dec"]), t("exactly one:  a ⊕ b", -2.9, "3.1", "bin", 0.85)],
 "An OR, an AND, and an exclusive or between them. |Let's draw it. The big plate is the OR.", "|The small plate is the AND. It's always inside, |because who has both, has at least one.",
 "|The exclusive or cuts the small plate out of the big one.", "|So exactly one is left. That's a exclusive or b! With this picture, a question from the newest GATE paper takes one line.".replace("a exclusive", "ay, exclusive"), tags=("xor", *B), acc="oct")
save()
