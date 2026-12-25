from tallkit import *
S = Shorts(__file__, "de48_boolean_algebra"); T = ("boolean algebra", "logic gates",)
S.add("google", "The day Google was broken", "Why did the letters go on and off?", "a rule for every letter", "2.1", "Why Google's Letters Went Crazy One Day #shorts", "It was a birthday card for George Boole.",
 [pic("48", "hook", {}, runs="0.1", st=[{"at": "+0.0", "v": "11"}]), dict(k="txt", y=-1.6, h=0.7, v=[["2 November 2015", "0.1", "soft"], ["it's not broken!", "1.1", "bin"], ["x and y are 0 or 1", "1.2", "dec"], ["one letter: x AND y", "2.1", "bin"], ["another one: x OR y", "2.2", "oct"], ["NOT, XOR …", "2.3", "hex"], ["George Boole, born 1815", "3.1", "dec"], ["algebra with only 0 and 1", "3.2", "bin"]])],
 "One day in twenty fifteen, many people thought that Google was broken. |The letters on the page went on and off, like crazy. We've built the same with our name.",
 "|But it wasn't broken. |Behind the picture, there are two values, x and y. Each of them is zero or one, and they change all the time.",
 "Every letter follows its own rule. |One is on, if x and y are on. |One is on, if at least one of them is on. |And the others have their own rules, too.",
 "It was a birthday card for George Boole, |born two hundred years before. |He invented the algebra with only zero and one. And every computer in the world calculates with it.", tags=("george boole", "google doodle", *T), acc="dec")
S.save()
