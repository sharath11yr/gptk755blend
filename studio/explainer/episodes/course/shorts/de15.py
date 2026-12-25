from tallkit import Shorts, X, D, num, small, line
S = Shorts(__file__, "de15_octal_arithmetic"); T = ("octal addition", "octal subtraction", "octal number")
S.add("add", "Add in octal", "47 + 35 = ? (octal)", "47 + 35 = 104", "2.1", "Octal Addition: Take Out the Eights #shorts", "Add as always, then ask: is there an eight inside?",
 [*num("47", 2.2, "0.1", n=3), *num("35", 0.85, "0.1", n=3), dict(k="txt", x=-2.1, y=0.85, h=0.9, t="+", at="0.1"), line(0.1, w=5.0), D("4", 0, -0.7, "1.3", "dec", 3), small("1", 1, 3.2, "1.3", n=3), D("0", 1, -0.7, "1.5", "dec", 3), D("1", 2, -0.7, "1.6", "dec", 3), dict(k="arrow", a=[2.0, -1.65], b=[-2.0, -1.65], at="1.1", c="dec"),
  dict(k="txt", y=-2.5, h=0.68, v=[["7 + 5 = 12", "1.1"], ["12 = one 8, and 4", "1.2", "dec"], ["write 4, carry 1", "1.3"], ["4 + 3 + 1 = 8", "1.4"], ["one 8, and 0", "1.5", "dec"], ["39 + 29 = 68 = 64 + 4", "3.1", "bin"]])],
 "|Forty seven plus thirty five, but in octal. The answer isn't eighty two!",
 "Start on the right side, and add as always. |Seven plus five is twelve. Now ask one question: is there an eight inside? |Yes, one eight, and four is left. |So write four, and carry one. |Four, plus three, plus one: eight. |One eight, and nothing left. Write zero, |and the last carry is one.",
 "|One zero four, in octal.",
 "The check: |thirty nine plus twenty nine is sixty eight. And one zero four is sixty four plus four. Correct!", tags=T, acc="dec")
S.add("sub", "Take away in octal", "62 − 25 = ? (octal)", "62 − 25 = 35", "2.1", "Octal Subtraction: You Borrow 8, Not 10 #shorts", "One from the left side is worth eight here.",
 [*num("62", 2.2, "0.1", n=2), *num("25", 0.85, "0.1", n=2), dict(k="txt", x=-2.1, y=0.85, h=0.9, t="−", at="0.1"), line(0.1, w=5.0), small("5", 1, 3.2, "1.2", n=2), small("8 + 2", 0, 3.2, "1.2", n=2), D("5", 0, -0.7, "1.3", "dec", 2), D("3", 1, -0.7, "1.4", "dec", 2), dict(k="txt", y=-2.0, h=0.7, v=[["2 − 5 doesn't work", "1.1", "red"], ["open one from the left: 8", "1.2", "dec"], ["10 − 5 = 5", "1.3"], ["5 − 2 = 3", "1.4"], ["50 − 21 = 29 = 3 × 8 + 5", "3.1", "bin"]])],
 "|Sixty two minus twenty five, in octal. Where do most students make a mistake?",
 "|Two minus five doesn't work. So take one from the left side. |But this one isn't worth ten here. It's worth eight! Eight plus two is ten. |Ten minus five is five. |And the six is only a five now. Five minus two: three.",
 "|Three five, in octal.",
 "Check: |fifty minus twenty one is twenty nine. And three times eight, plus five, is twenty nine. The borrow is always worth the base: eight in octal, two in binary, sixteen in hex.", tags=T, acc="dec")
S.add("knight", "How a computer plays chess", "square 36, jump + 12: allowed?", "6 + 2 = 8: off the board!", "2.2", "How a Computer Moves a Knight #shorts", "Every square is an octal number: row, column.",
 [dict(k="set", y=0.95, s=0.5, at="0.1", set=dict(type="chess", show="0.1", label="0.2", moves=[{"kind": "N", "show": "0.3", "at": "1.1", "from": 30, "d": 10, "bad": True, "text": "no column 8", "textAt": "2.2"}, {"kind": "N", "show": "3.1", "at": "3.1", "from": 30, "d": 17, "text": "allowed"}])),
  dict(k="txt", y=-1.35, h=0.66, v=[["first the row, then the column", "0.2", "soft"], ["+ 12: 1 row, 2 columns", "1.1", "dec"], ["row:  3 + 1 = 4", "1.2"], ["column:  6 + 2 = 8", "2.1", "red"], ["off the board!", "2.2", "red"], ["36 + 21 = 57", "3.1", "bin"]])],
 "For a chess program, |every square is a number with two digits. |The first is the row, the second is the column, from zero to seven. |A knight stands on three six.",
 "Now it wants to jump. |Plus one two means: one row up, and two columns to the side. |The row: three plus one is four. That's fine.",
 "The column: |six plus two is eight. |There's no column eight! The jump goes off the board.",
 "Another jump: |plus two one. Three plus two is five, six plus one is seven. Five seven, that's allowed. So the eight jumps of a knight are only eight small additions.", tags=("chess programming", *T), acc="red")
S.add("times", "Seven times seven isn't 49", "7 × 7 = ? (octal)", "7 × 7 = 61", "2.1", "7 × 7 = 61 in Octal #shorts", "Multiply as always, then take out the eights.",
 [dict(k="num", y=2.4, size=1.6, v=[["7 × 7", "0.1", "dec"], ["49", "1.1", "dec"], ["61", "2.1", "bin"]]), dict(k="balls", y=0.95, cols=8, r=0.2, v=[[48, "1.2", "bin"], [49, "1.3", "dec"]]), dict(k="txt", y=-2.75, h=0.64, v=[["49 balls, in rows of 8", "1.2", "soft"], ["6 full rows, 1 left", "1.3"], ["6 × 8 + 1 = 49", "2.1", "bin"], ["5 × 6 = 30 = 3 × 8 + 6 → 36", "3.1", "oct"]])],
 "|Seven times seven, in octal. Do you need a new table? No, the old one is enough.",
 "|Seven times seven is forty nine, as always. |Now put forty nine balls into rows of eight. |Six full rows, and one ball is left.",
 "|So the answer is six one.",
 "Another one: five times six is thirty. |Three rows of eight, and six are left. Three six. Calculate in the numbers you know, and only then take out the eights.", tags=("octal multiplication", *T), acc="bin")
S.save()
