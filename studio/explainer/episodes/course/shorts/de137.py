from tallkit import *
S = Shorts(__file__, "de137_cache_memory"); T = ("cache memory", "programming", "cpu",)
S.add("loops", "Swap two letters: 10 times slower", "Row by row, or column by column?", "0.1 s against 1.4 s", "1.2", "Two Letters Make This Program 10 Times Slower #shorts", "The same work, the same result. The cache decides.",
 [pic("137", "hook", {}, go="0.1", v0=1.5), dict(k="txt", y=-1.6, h=0.7, v=[["the same table, the same sum", "0.1", "soft"], ["row by row: 0.1 seconds", "1.1", "bin"], ["column by column: 1.4 seconds", "1.2", "red"], ["one number? 16 come along!", "2.1", "dec"], ["row: the next 15 are here", "2.2", "bin"], ["column: every time a new trip", "2.3", "red"], ["for i, for j: this order", "3.1", "oct"]])],
 "Two programs add up |the same table with one hundred million numbers. Only two letters are swapped.",
 "I've measured it on a real computer. |Row by row: about a tenth of a second. |Column by column: one point four seconds! Why?",
 "The memory never sends only one number. |It always sends sixteen, and they wait in the cache. |If you go along the row, the next fifteen are already here. |If you go down the column, you need a new trip every time.",
 "So in C, |go through the rows outside, and through the columns inside. You didn't change the work, only the way. And your program flies!", tags=("coding", "c programming", "optimization", *T), acc="dec")
S.save()
