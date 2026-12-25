"""Shorts of gq057 to gq065"""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from gate_d import *
def sp(name, on, y, at, c="bin", n=8, off=None): return brd(gqlib.strip(name, on, 0, "0", c, n=n, x=-2.15, w=0.78, h=0.66), y, 0.92, 0.35, at, off)
G(57, "zeros", "Product of sums: ring what?", "the zeros", "1.2", "Ring the Squares Nobody Loves", "Product of sums: ring the zeros.",
 [mp("WXYZ", sg(4, (0, 1, 2, 3, 7, 8, 10), (5, 6, 11, 15)), [("2.1", "1--1", "red")]), t("W = 1, Z = 1   →   (W̅ + Z̅)", -2.1, "2.2", "dec", 0.66), t("test:  0 + 0 = 0", -3.1, "3.1", "bin", 0.78)],
 "The answers are brackets, multiplied with each other. What do you have to ring now?", "|A product is zero, if one bracket is zero. |So every bracket makes zeros: ring the zeros!",
 "|This ring of zeros has two jokers in it. W is one, and Z is one. |Now turn the letters: not W or not Z.", "|Always test it. In this ring, the bracket must give zero. Zero or zero: correct! If you forget to turn the letters, you get a one, and the mark is gone.", tags=("product of sums", *K), acc="red")
G(58, "stop", "One more ring of four?", "no: no new 1 in it", "2.2", "Stop! Too Many Rings", "All ones covered? Then stop.",
 [mp("ABCD", sg(4, (0, 2, 8, 9), (1, 4, 10, 12)), [("0", "-0-0", "oct"), ("0", "-00-", "bin"), ("1.1", "--00", "red", "3.1")], rowv="CD", colv="AB"), t("0, 8: done     4, 12: jokers", -2.1, "2.1", "white", 0.66), t("no new 1,  no ring", -3.1, "3.1", "dec", 0.8)],
 "Two rings already cover all the ones. But there's another beautiful ring of four. Take it?", "|This one, the whole upper row. Many students draw it, because it's so big.",
 "|What's inside? Two ones that already have a ring, and two jokers. |There's nothing new in it!", "|So it costs a gate, and brings nothing. A ring is only useful if it catches a new one. When all the ones are covered, put down your pen.", tags=K, acc="oct")
G(59, "bridge", "4 lonely 1s: 16 letters?", "only 4 letters", "2.2", "Jokers Build Bridges", "X can connect lonely ones.",
 [mp("PQRS", sg(4, (0, 5, 10, 15), (2, 7, 8, 13)), [("1.1", "-0-0", "oct"), ("2.1", "-1-1", "bin")]), x_("~Q·~S + Q·S", -2.2, "2.2", 0.8), t("X  =  a bridge", -3.2, "3.1", "hex", 0.75)],
 "Four ones on a diagonal. No one has a neighbor. That would be sixteen letters!", "|But there are jokers. With two of them, zero and ten become the four corners.",
 "|And with the other two, five and fifteen become a square in the middle. |Two rings, and only four letters.", "|An X can be a one or a zero, whatever helps you. So use it as a bridge between lonely ones. But never draw a ring only for the jokers.", tags=("don't care", *K), acc="hex")
G(60, "nofour", "Σ(0,1,2,3,8,9,10,11) = ?", "B̅", "3.1", "No Map Needed", "Which value is never there?",
 [t("8   4   2   1", 3.0, "0", "dec", 0.95), t("A   B   C   D", 2.1, "0", "white", 0.95), t("0,  1,  2,  2+1", 0.8, "1.1", "white", 0.8), t("8,  8+1,  8+2,  8+2+1", -0.2, "1.2", "white", 0.8), t("where is the 4 ?", -1.5, "2.1", "red", 0.85), x_("F = ~B", -2.8, "3.1", 1.05)],
 "Eight numbers, and two marks in the newest GATE. You can solve it without a map!", "Build the numbers from eight, four, two and one. |Zero, one, two, two plus one. |Eight, eight plus one, eight plus two, eight plus two plus one.",
 "|Where's the four? It's never there!", "|The letter B is worth four. So B is always zero, and the answer is B bar. What's always there, or never there, is your formula.", tags=K, acc="dec")
G(61, "three", "How many SHORTEST formulas?", "3", "3.1", "There Isn't Only One", "Several formulas can be equally short.",
 [mp("PQRS", sg(4, (1, 2, 3, 4, 5, 7, 10, 12, 13, 14)), [("0", "0--1", "bin"), ("0", "-10-", "dec"), ("2.1", "001-", "oct", "2.2"), ("2.1", "1-10", "red", "2.2"), ("2.2", "-010", "oct", "2.3"), ("2.2", "11-0", "red", "2.3"), ("2.3", "-010", "oct"), ("2.3", "1-10", "red")]), t("2, 10, 14 are left", -2.1, "1.1", "white", 0.78), t("3 ways, equally long", -3.1, "3.1", "dec", 0.76)],
 "This map has more than one shortest formula. Can you see them?", "Green and yellow must be there. |Three ones are left: two, ten and fourteen.",
 "|Way one: left and right. |Way two: up, and left. |Way three: both in the same column.", "|All three are equally long, so all of them are minimal. In the newest GATE, two of them were in the list, and you had to mark both! Don't compare the look. Test the ones.", tags=("minimal form", *K), acc="oct")
G(62, "guard", "C AND A̅ : how many NOR gates?", "only 1", "3.1", "Give a NOR the Problems", "NOR is 1 only if nothing is wrong.",
 [x_("C·~A", 3.0, "0", 1.2), t("NOR:   1 only for  0 0", 1.6, "1.1", "dec", 0.8), t("C missing?   C̅", 0.3, "2.1", "red", 0.8), t("A is there?   A", -0.6, "2.2", "red", 0.8), x_("= ~[~C + A]", -2.1, "3.1", 1.05), t("(if the bars are for free)", -3.2, "3.2", "white", 0.6)],
 "You need C, but not A. And you've only got NOR gates. How many?", "|A NOR says one, only if both inputs are zero. It's like a guard: green, only if nobody reports a problem.",
 "So what are the problems? |C is missing: that's C bar. |And A is there: that's A.", "|Give both of them to the NOR gate. Finished, one single gate! |In the GATE question, a whole map with sixteen squares became this one gate.", tags=("nor gate",), acc="dec")
G(63, "which", "Only NOR gates: ring 0s or 1s?", "the zeros", "2.1", "NOR Gates Love Zeros", "NOR: zeros. NAND: ones.",
 [t("NOR behind NOR", 3.0, "0", "white", 0.9), t("=  OR, then AND", 2.0, "1.1", "dec", 0.9), x_("(~Q + S)·(Q + ~S)", 0.7, "1.2", 0.8), t("brackets come from ZEROS", -0.6, "2.1", "red", 0.72), t("2 brackets + 1  =  3 gates", -1.9, "3.1", "bin", 0.78), t("NAND gates?   ring the ones", -3.1, "3.2", "white", 0.68)],
 "You may only use NOR gates. Which squares do you ring in the map?", "|NOR behind NOR is an OR, and then an AND. |So it makes brackets that are multiplied.",
 "|And these brackets come from the zeros. So ring the zeros, and not the ones!", "|Then one gate for each bracket, and one more at the end. |With NAND gates, it's the other way round. If you ring the ones for a NOR circuit, you need one gate too many.", tags=("nor gate", "universal gates"), acc="red")
G(64, "lists", "(f1 AND f2) XOR f3 = ?", "2, 6", "3.1", "Calculate with Lists", "AND: in both. XOR: in exactly one.",
 [sp("f1", {1, 2, 5}, 3.0, "0", "oct"), sp("f2", {2, 5, 7}, 2.1, "0", "dec"), sp("AND", {2, 5}, 0.8, "1.1", "bin"), sp("f3", {5, 6}, -0.1, "2.1", "hex"), sp("f", {2, 6}, -1.4, "3.1", "dec"), t("XOR:  in exactly one list", -2.7, "2.2", "white", 0.7)],
 "Three functions, given as lists of numbers. You don't need any map for this!", "First AND: which lamps glow in both lines? |Two and five.",
 "|Now the exclusive or with f three. |It wants the numbers that are in exactly one line. Five is in both, so it goes out.", "|Two and six are left. That's the whole method. AND keeps the common ones, OR takes everybody, and exclusive or throws the pairs away.", tags=("xor", "minterms"), acc="bin")
G(65, "exclude", "Which gate cuts out the middle?", "XOR", "3.1", "The Gate in Your Drawing Program", "Unite, intersect, exclude.",
 [sp("1", {0, 1, 2, 3, 4}, 3.0, "0", "oct"), sp("2", {3, 4, 5, 6, 7}, 2.1, "0", "dec"), sp("OR", set(range(8)), 0.7, "1.1", "bin"), sp("AND", {3, 4}, -0.4, "2.1", "hex"), sp("XOR", {0, 1, 2, 5, 6, 7}, -1.5, "3.1", "red"), t("a hole in the middle", -2.8, "3.2", "white", 0.8)],
 "Every drawing program has three buttons for two shapes that overlap. They're three gates that you know!", "|Unite takes every point that's in at least one shape. That's OR.",
 "|Intersect only takes the points that are in both. That's AND.", "|And exclude takes the points that are in exactly one. |The middle disappears: exclusive or! In a GATE question, lists of numbers went through the same three gates.", tags=("xor", "logic gates"), acc="oct")
save()
