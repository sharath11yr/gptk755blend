from tallkit import *
S = Shorts(__file__, "de89_comparator"); T = ("comparator", "digital electronics",)
S.add("price", "The trick with ₹999", "999 or 1,000: what sees your eye?", "only the first digit", "1.1", "Why Shops Write 999 and Not 1000 #shorts", "Your brain compares like a chip: from the left.",
 [pic("89", "hook", {}, steps=["1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["which one feels cheaper?", "0.1", "soft"], ["left: 0 against 1", "1.1", "dec"], ["your brain has decided", "1.2", "red"], ["but it's only 1 rupee!", "2.1", "red"], ["a chip starts on the left, too", "3.1", "oct"], ["1010 and 1001", "3.2", "dec"], ["the third bit decides: bigger", "3.3", "bin"]])],
 "Nine hundred ninety nine, and one thousand. |Which one feels much cheaper?",
 "Your eyes start on the left. |And there's a zero against a one! |So your brain decides at once, and doesn't look at the rest.",
 "|But the difference is only one single rupee. Shops all over the world use this trick.",
 "And here's the surprise: |a chip compares two numbers in exactly the same way. |One zero one zero, and one zero zero one. The first two bits are the same. |The third one is different, and it decides. The rest doesn't matter any more!", tags=("shopping", "psychology", "price", *T), acc="dec")
S.save()
