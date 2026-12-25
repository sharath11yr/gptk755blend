from tallkit import *
S = Shorts(__file__, "de27_ebcdic_code"); T = ("ebcdic", "ibm mainframe")
S.add("strange", "A file from a bank computer", "ÈÅÓÓÖ = ?", "it says HELLO", "2.1", "This File Isn't Broken: It's EBCDIC #shorts", "The bytes are right. Your computer uses the wrong list.",
 [pic("27", "hook", {"0.1": "0", "1.1": "1.1", "1.2": "2.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["five strange signs …", "0.1", "red"], ["C8  C5  D3  D3  D6", "1.1", "dec"], ["your computer's list: nonsense", "1.2", "soft"], ["the list of the bank: HELLO", "2.1", "bin"], ["H is C8, letter number 8", "3.1", "oct"]])],
 "You open a file from a big bank, |and you see this. Is it broken? Is it a secret language?",
 "No. |Here are the bytes, and every one is correct. |But your computer looks them up in the wrong list.",
 "|Now take the list of the bank, and look. It says: hello!",
 "Your computer uses the ASCII family. Big IBM computers use E B C D I C. |There, H is C eight, because it's the eighth letter. The same bits, another list, and a completely different text.", tags=("mainframe", "encoding", *T), acc="red")
S.add("cards", "The code from a paper card", "2 holes. Which letter?", "team 1, place 3 = C", "2.1", "Read an Old Punch Card in 30 Seconds #shorts", "The upper hole is the team, the lower hole is the place.",
 [pic("27", "card", {"0.1": "0", "0.2": "0.2", "0.3": "1.1", "0.4": "1.2", "1.1": "3.1", "1.2": "3.1"}), dict(k="txt", y=-1.6, h=0.7, v=[["one column is one letter", "0.1", "soft"], ["A: top row, and row 1", "0.2", "dec"], ["B: top row, and row 2", "1.1", "dec"], ["top row, and row 3 = ?", "1.2", "soft"], ["C, of course", "2.1", "bin"], ["3 teams × 9 places = 27", "3.1", "oct"], ["enough for 26 letters", "3.2", "oct"]])],
 "Before there were screens, text was stored |on paper cards. A machine punched holes into them. |This is the letter A.",
 "|This is B. |And now you: which letter is this?",
 "|C! The upper hole is the team, and the lower hole is the place in the team.",
 "|Here's the whole alphabet. Do you see the stairs? Three teams, nine places. That makes twenty seven, |and that's enough for twenty six letters.", tags=("punch card", "history", *T), acc="dec")
S.add("loop", "Count from A to Z", "26 letters. Why 41 signs?", "there are holes in the code", "2.1", "The Alphabet With 41 Letters #shorts", "A correct program breaks on another computer.",
 [pic("27", "loop", {"0.1": "1.1"}), dict(k="txt", y=-1.6, h=0.68, v=[["start at A, + 1, stop at Z", "0.1", "soft"], ["your laptop: 26", "0.2", "bin"], ["big IBM computer: 41!", "1.1", "red"], ["I = C9,  J = D1", "1.2", "soft"], ["7 empty places in between", "2.1", "red"], ["R = D9,  S = E2: 8 more", "2.2", "red"], ["26 + 7 + 8 = 41", "2.3", "dec"], ["ask “is it a letter?”", "3.1", "bin"]])],
 "A small program: |start at A, add one, and stop at Z. On your laptop, |it prints twenty six letters.",
 "But on a big IBM computer, |it prints forty one signs, and fifteen of them are nonsense. Why? |I is C nine. But J is D one.",
 "|Between them, there are seven empty places. |Between R and S, there are eight more. |Twenty six, plus seven, plus eight: forty one.",
 "The holes come from the old paper card. So never count through the alphabet with plus one. |Always ask the language: is this a letter?", tags=("programming", "bug", *T), acc="red")
S.add("judge", "A code before a judge", "Can two dots change a bank?", "yes: the judge said so", "2.1", "Two Dots on a Letter Went to Court #shorts", "A bank had to change its old computer for one name.",
 [pic("27", "court", {"0.1": "0", "0.2": "0.2", "1.1": "2.1", "1.2": "2.2"}), dict(k="txt", y=-1.6, h=0.7, v=[["Belgium: a name with two dots", "0.1", "soft"], ["the bank writes it without", "0.2", "red"], ["“our code has no such letter”", "1.1", "red"], ["the customer goes to court", "1.2", "dec"], ["2019: the customer wins", "2.1", "bin"], ["a right to a correct name", "2.2", "bin"], ["8 bits: only 256 signs", "3.1", "oct"]])],
 "A bank customer in Belgium has a name |with two dots on one letter. |But the bank always writes it without the dots.",
 "Please correct my name, said the customer. We can't, said the bank. |Our big computer works with an old code, and our program has no such letter. |So they went to court.",
 "|And in twenty nineteen, the customer won! |Everybody has the right to a correct name.",
 "|Eight bits are only two hundred fifty six signs, and they can't hold all letters of the world. That's why we use Unicode today.", tags=("gdpr", "unicode", *T), acc="red")
S.add("eighty", "Why 80?", "Why is a code line 80 letters?", "because of a card from 1928", "2.1", "Why Programmers Stop at 80 Letters #shorts", "A piece of paper still decides how code looks.",
 [pic("27", "eighty", {"0.1": "0.1", "0.2": "1.2", "0.3": "2.1"}, at="0.1"), dict(k="txt", y=-1.6, h=0.7, v=[["max. 80 letters in a line", "0.1", "soft"], ["a paper card from 1928", "1.1", "dec"], ["80 columns = 80 letters", "1.2", "dec"], ["the first screens: 80 wide", "2.1", "bin"], ["one line = one card", "2.2", "bin"], ["today: still 80!", "3.1", "oct"]])],
 "Many programmers write |no line longer than eighty letters. Ask them why, and most of them don't know it.",
 "Here's the reason. |This is a paper card from nineteen twenty eight. |It has exactly eighty columns, so one card was eighty letters.",
 "Later came the first screens. |They were made eighty letters wide. |One line on the screen was one card.",
 "Today nobody uses these cards. |But the rule is still in many programs. So we all follow a piece of paper that's almost a hundred years old.", tags=("coding style", "history", *T), acc="dec")
S.save()
