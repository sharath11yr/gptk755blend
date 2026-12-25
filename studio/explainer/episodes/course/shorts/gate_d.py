"""Shorts of gq041 to gq056"""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from gatekit import *
sys.path.insert(0, str(H.parent)); import gqlib
def x_(e, y, at, h=0.8, x=0, off=None): return brd([dict(k="expr", e=e, x=0, y=0, at="0", h=h)], y, 1, x, at, off)
def tb(V, cols, y=3.0, x=0, at="0", s=1.0, rows=None, off=None, **k): return brd([gqlib.tt(V, cols, 0, 0, rows=rows, **k)], y, s, x, at, off)
def wv(name, ch, y, at, end=6, u=0.95, c="#62e6b1"): return brd(gqlib.wav(name, ch, 0, "0", end, x=-2.4, u=u, h=0.75, c=c), y, 1, 0, at)
B = ("boolean algebra",)
G(41, "pairs", "How many self-dual functions of 3 letters?", "16 functions", "3.1", "Only Half of the Rows Are Free", "Opposite rows, opposite results.",
 [t("0 0 1  →  1", 3.0, "0", "white", 0.95), t("1 1 0  →  0", 1.9, "1.1", "red", 0.95), t("turn all inputs: the result turns", 0.7, "1.2", "dec", 0.6), t("8 rows  =  4 pairs", -0.6, "2.1", "white", 0.85), t("2 choices for each pair", -1.6, "2.2", "oct", 0.7), t("2·2·2·2 = 16", -2.9, "3.1", "bin", 1.0)],
 "A self dual function has a strange rule. If you choose this row, you've also chosen another one!", "|The row with all bits turned must give the opposite result. |So the rows live in pairs.",
 "|Eight rows are four pairs. |In every pair, you choose one result, and the partner is fixed.", "|Four times two choices: sixteen functions. With n letters, it's two to the power of the number of pairs. Don't count the rows, count the pairs!", tags=("self dual function",), acc="bin")
G(42, "swallow", "x̅ + ȳ + x·ȳ = ?", "= NAND", "3.1", "One Part Is Completely Useless", "A lonely letter swallows.",
 [x_("~x + ~y + x·~y", 3.0, "0", 1.0), t("x·ȳ  needs  ȳ = 1", 1.6, "1.1", "white", 0.75), t("but then ȳ alone is already 1", 0.6, "1.2", "dec", 0.68), x_("~x + ~y", -0.7, "2.1", 1.05), x_("= ~[x·y]", -2.0, "3.1", 1.05), t("one NAND gate", -3.1, "3.1", "bin", 0.72)],
 "Three parts, joined with OR. One of them does nothing. Can you see it?", "|The last part can only be one, if y bar is one. |But y bar also stands alone. It has already made the result one!",
 "|So the last part goes away. A lonely letter swallows every part in which it stands.", "|What's left is x bar or y bar. And that's a NAND gate. In the GATE question, five gates were drawn, and one was enough.", tags=B, acc="dec")
G(43, "orelse", "P + P̅·R + P̅·R̅·S = ?", "P + R + S", "3.1", "Read It Like a Sentence", "This, or else that.",
 [x_("P + ~P·R + ~P·~R·S", 3.0, "0", 0.78), t("P ?   fine.", 1.6, "1.1", "bin", 0.85), t("or else R ?   fine.", 0.5, "2.1", "oct", 0.85), t("or else S ?   fine.", -0.6, "2.2", "dec", 0.85), x_("= P + R + S", -2.2, "3.1", 1.05)],
 "This looks terrible. But read it like a sentence, and it's shorter at once.", "|P is there? Fine, we're finished.",
 "|No P? Then let's see, if R is there. |No R, either? Then let's see, if S is there.", "|So one of the three is enough: P or R or S! The bars only tell you in which order you ask. The order doesn't matter, so the bars can go.", tags=B, acc="oct")
G(44, "ticket", "(P + Q)·(P + R) = ?", "P + Q·R", "3.1", "The Ticket for Every Gate", "The common letter walks out.",
 [x_("(P + Q)·(P + R)", 3.0, "0", 1.05), t("P = 1 :  both gates open", 1.5, "1.1", "bin", 0.72), t("P = 0 :  you need Q and R", 0.5, "2.1", "red", 0.72), x_("= P + Q·R", -1.2, "3.1", 1.1), t("which letter is in every bracket?", -2.7, "3.2", "dec", 0.6)],
 "Two gates, and you must pass both. Which letter opens them all?", "|P stands in both brackets. If P is one, both of the gates are open.",
 "|And without P? Then you need Q for the first one, and R for the second one.", "|So it's P, or Q and R. Don't multiply everything out! |First search for the letter that stands in every bracket. It's your ticket.", tags=B, acc="bin")
G(45, "opposite", "Opposite of: key AND card ?", "no key OR no card", "3.1", "What Is the Opposite?", "Turn the letters AND the sign.",
 [t("open:   key AND card", 3.0, "0", "white", 0.85), t("no key AND no card ?", 1.7, "1.1", "red", 0.8), t("key, but no card:  also closed!", 0.4, "2.1", "dec", 0.66), t("no key OR no card", -0.9, "3.1", "bin", 0.9), x_("~[A·B] = ~A + ~B", -2.6, "3.2", 0.9)],
 "The door opens with a key and a card. When does it stay closed?", "|Many people say: with no key, and no card. That's wrong!",
 "|If you've got the key, but the card is missing, the door also stays closed.", "|So one missing thing is enough: no key, or no card. |That's De Morgan. For the opposite, turn all the letters, and turn the sign as well.", tags=("de morgan",), acc="red")
G(46, "vote", "X = vote of 3.  X(a, c, c) = ?", "= c", "1.2", "Two Votes for One Person", "If two agree, it's decided.",
 [t("X(a, c, c)", 3.0, "0", "white", 1.1), t("c has two votes:  = c", 1.7, "1.1", "oct", 0.8), t("X(0, 1, c)", 0.2, "2.1", "white", 1.1), t("a tie:  c decides,  = c", -1.1, "2.2", "dec", 0.78), t("same: decided.  different: ask c", -2.7, "3.1", "bin", 0.6)],
 "Three votes, and two of three win. But here, c votes two times!", "|So c always wins. It doesn't matter what a says. |The whole vote is just c.",
 "|And now? One says no, and one says yes. |It's a tie, so the third one decides alone. Again, it's c.", "|You only need these two sentences. If two are the same, it's decided. If they're different, the third one decides. With them, a question from the GATE twenty twenty five is solved without any table.", tags=("majority function",), acc="oct")
G(47, "nornor", "NOR behind NOR = ?", "OR, then AND", "3.1", "Two Nos Make a Yes", "The circles in the middle cancel.",
 [x_("~[~[A + B] + ~[C + D]]", 3.0, "0", 0.85), t("guard:  nobody is here!", 1.5, "1.1", "red", 0.75), t("boss:  no call? then it's fine", 0.5, "2.1", "dec", 0.68), t("so both rooms have somebody", -0.6, "2.2", "white", 0.68), x_("= (A + B)·(C + D)", -2.2, "3.1", 0.9)],
 "Bars over bars. But there's a little story in it, and then they're gone.", "Two rooms, and two guards. |A guard only calls, if nobody is there. That's a NOR.",
 "|The boss is happy, if no guard calls. That's a NOR, too. |No call, that means there's somebody in both of the rooms.", "|A or B, and, C or D. All the bars are gone! So always take two levels of NOR together: OR, then AND.", tags=("nor gate",), acc="dec")
G(48, "circles", "3 circles around an XOR: which gate?", "odd: XNOR", "2.2", "Count the Little Circles", "Odd: turned. Even: nothing.",
 [brd([gqlib.net([("A", -4.6, 0.9), ("B", -4.6, -0.9)], [("p", "not", -2.4, 0.9, ["A"]), ("q", "not", -2.4, -0.9, ["B"]), ("g", "xor", 0.6, 0, ["p", "q"]), ("n", "not", 3.1, 0, ["g"])], [("n", "Y", 5.3, 0)], st=[("0", "11"), ("1.1", "01"), ("2.1", "11")])], 2.2, 0.62), t("every circle turns the result", 0.2, "1.1", "dec", 0.68), t("1, 2, 3 :  odd", -1.0, "2.1", "white", 0.85), t("so it's an XNOR", -2.0, "2.2", "bin", 0.85), t("only with XOR!  Not with AND, OR", -3.2, "3.1", "red", 0.6)],
 "Three NOT gates around an exclusive or. Which gate is this? Just count!", "|If you turn one input of an exclusive or, the result turns, too. Every circle turns it once.",
 "|One, two, three. That's odd. |So the result is turned: it's an exclusive NOR.", "|But be careful: this only works with an exclusive or. With AND and OR gates, the place of the circle is important. There you have to test the rows.", tags=("xnor gate", "xor"), acc="bin")
G(49, "peak", "X AND X̅ : always 0?", "not for a tiny moment", "2.2", "The Zero That Isn't Always Zero", "The NOT is a little late.",
 [wv("X", [(0, 0), (2, 1)], 2.5, "0"), wv("X̅", [(0, 1), (3, 0)], 1.1, "1.1", c="#ff7a7a"), wv("Y", [(0, 0), (2, 1), (3, 0)], -0.3, "2.1", c="#ffc76b"), t("both are 1 !", -1.3, "2.2", "dec", 0.8), t("X falls:  both 0, no peak", -2.6, "3.1", "white", 0.7)],
 "X and not X is always zero. Really? Watch in slow motion, how X jumps to one.", "|This is not X. The gate needs a little time, so it reacts too late.",
 "|Look at the AND gate. |For a tiny moment, both lines are one. So the output is one!", "|If X falls, both lines are zero for a moment, and nothing happens. In the GATE twenty twenty four, exactly this was the question. The algebra only tells you the calm state.", tags=("hazard", "propagation delay"), acc="dec")
save()
def mp(V, ys, grs=(), y=0.9, at="0", s=0.92, off=None, **k): return brd([gqlib.km(V, ys, grs, X=0.35, Y=0, **k)], y, s, 0, at, off)
K = ("k-map", "karnaugh map"); sg = gqlib.sig
G(50, "pi", "F = Σ(3, 5, 6, 7) = Π( ? )", "Π(0, 1, 2, 4)", "2.2", "The Missing Numbers", "Sigma lists the ones, Pi lists the zeros.",
 [t("Σ :  the ones", 3.0, "1.1", "bin", 0.85), t("3   5   6   7", 1.9, "0", "bin", 1.1), t("Π :  the zeros", 0.3, "1.2", "red", 0.85), t("0   1   2   4", -0.8, "2.2", "red", 1.1), t("together:  0 to 7", -2.4, "3.1", "dec", 0.8)],
 "Three, five, six, seven. And what stands behind the Pi?", "|Sigma is the list of the ones. |And Pi is the list of the zeros.",
 "|With three letters, there are eight rows, from zero to seven. |So just write what's missing: zero, one, two, four.", "|Sigma and Pi always share all of the numbers. Never write the same number in both of the lists, and you've got this mark for sure.", tags=("minterms and maxterms",), acc="bin")
G(51, "grow", "How many PRIME implicants?", "3", "3.1", "Can This Ring Still Grow?", "Prime means: as big as it can be.",
 [mp("WXYZ", sg(4, (0, 2, 4, 5, 6, 10)), [("1.1", [0, 4], "red", "1.2"), ("1.2", "0--0", "bin"), ("2.1", "010-", "dec"), ("2.2", "-010", "oct")]), t("a ring that can't grow:  PRIME", -2.1, "1.2", "dec", 0.62), t("3 prime implicants", -3.1, "3.1", "bin", 0.8)],
 "Prime implicant. A terrible word, for something simple: a ring that can't grow any more.", "|This ring isn't prime. It can still grow! |Now it's stuck: a ring of four around the edge.",
 "|Five only has the four. |And ten only has the two, around the other edge.", "|Three rings are stuck, so there are three prime implicants. Small rings inside of a big one don't count. Always ask: can it still grow?", tags=K, acc="bin")
G(52, "only", "How many rings are ESSENTIAL?", "3", "3.1", "Who Can't Be Replaced?", "Only one ring reaches this 1.",
 [mp("PQRS", sg(4, (0, 2, 5, 7, 9, 11), (3, 8, 10, 12, 14)), [("1.1", "01-1", "dec"), ("2.1", "10--", "bin"), ("2.2", "-0-0", "oct")]), t("only ONE ring reaches it", -2.1, "1.1", "dec", 0.68), t("never ask an X", -3.1, "3.1", "hex", 0.75)],
 "Which rings can't be replaced? Ask the ones, and never the X.", "|Five has only one partner: the seven. Nobody else can cover it. So this ring is essential.",
 "|Nine has only this row, with the help of two jokers. |And zero has only the four corners.", "|Three essential rings. The other X squares may stay alone, because a joker never needs a ring. Ask every one: who else could cover you? If it's nobody, the ring is essential.", tags=("prime implicant", *K), acc="dec")
G(53, "holes", "f(W,0,0,Z) = 1 : which squares?", "0, 1, 8, 9", "2.1", "A Bracket Full of Clues", "Numbers choose, letters are free.",
 [t("f(W, 0, 0, Z) = 1", 3.0, "0", "dec", 1.0), t("X = 0   Y = 0", 1.8, "1.1", "white", 0.85), t("W, Z :  0 or 1", 0.8, "1.2", "white", 0.75), tl("0000", -0.4, "2.1", "bin", 0.62, -1.9), tl("0001", -0.4, "2.1", "bin", 0.62, 1.9), tl("1000", -1.3, "2.1", "bin", 0.62, -1.9), tl("1001", -1.3, "2.1", "bin", 0.62, 1.9), t("not said?   don't care", -2.9, "3.1", "hex", 0.8)],
 "There are two zeros in this bracket, and they tell you where the ones are.", "|A number in the bracket is fixed: X is zero, and Y is zero. |A letter is free: W and Z can be both.",
 "|So this one line gives you four squares: zero, one, eight and nine.", "|And squares that no line speaks about? They aren't zero. Nobody said anything, so they're don't cares. In a GATE question, this was the trick.", tags=K, acc="bin")
G(54, "domino", "One long bar: how many 1s?", "only one", "3.1", "Letters Fall Like Dominoes", "Every part must be zero.",
 [x_("~[~D + ~C·D + ~A·C + A·~B]", 3.0, "0", 0.68), t("every part must be 0", 1.8, "1.1", "dec", 0.75), t("D = 1", 0.6, "2.1", "bin", 0.85, -1.9), t("C = 1", 0.6, "2.2", "bin", 0.85, 1.9), t("A = 1", -0.5, "2.3", "bin", 0.85, -1.9), t("B = 1", -0.5, "2.4", "bin", 0.85, 1.9), t("only  1 1 1 1", -2.1, "3.1", "dec", 1.0)],
 "A long bar over four parts. Don't cut it! Use dominoes.", "|The result is one, only if every single part is zero.",
 "Not D is zero, |so D is one. Not C and D is zero, |so C is one. |Then A must be one. |And then B, too.", "|Only a single row is left: one, one, one, one. So there's exactly one minterm. Start with the shortest part, and the others fall by themselves.", tags=B, acc="dec")
G(55, "eleven", "Test one number: which one?", "the lonely 11", "2.1", "One Number Kills Three Answers", "Test the loneliest 1.",
 [mp("ABCD", sg(4, (0, 2, 4, 8, 10, 11, 12)), [("2.1", "101-", "red")]), t("corners, column ... and 11 ?", -2.1, "1.1", "white", 0.65), t("11 needs  A·B̅·C", -3.1, "3.1", "dec", 0.85)],
 "Seven ones. Which one do you check first in the exam?", "|Everybody sees the corners and the column. They're big and beautiful. But one square is left behind.",
 "|It's the eleven. It only has one partner, the ten. So this ring must be in every correct answer.", "|A and not B and C. In the GATE twenty twenty five, only one of the four options had this part! Look for the loneliest one first, and the question is over.", tags=K, acc="red")
G(56, "long", "Two formulas: both correct?", "yes: same map", "2.2", "Long Isn't Wrong", "4 letters = 1 square.",
 [mp("WXYZ", "1010010110100101", [("2.1", "-0-0", "oct")]), t("W̅·X̅·Y̅·Z̅  =  square 0", -2.1, "1.1", "dec", 0.68), t("4 single squares  =  the corners", -3.1, "2.2", "bin", 0.6)],
 "One option is very long, another one is very short. Can both of them be correct?", "|A part with all four letters is just a single square. Four bars: that's square zero.",
 "|The long formula names the four corners, one after the other. |The short one takes them all in one ring. It's the same map!", "If the question says, which ones represent the function, both are correct. Only if it says minimal, take the short one. One word decides about two marks.", tags=K, acc="oct")
save()
