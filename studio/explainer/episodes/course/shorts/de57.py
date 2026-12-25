from tallkit import *
S = Shorts(__file__, "de57_product_of_sums"); T = ("product of sums", "boolean algebra",)
S.add("pizza", "The one million dollar pizza", "3 friends, 6 wishes. Which pizza?", "paneer and onion, no chilli", "1.3", "This Pizza Question Is Worth One Million Dollars #shorts", "Three toppings are easy. For one hundred, nobody knows a fast way.",
 [pic("57", "hook", {}, st=[{"at": "1.1", "v": "000"}, {"at": "1.2", "v": "010"}, {"at": "1.3", "v": "110"}]), dict(k="txt", y=-1.6, h=0.7, v=[["one wish per friend is enough", "0.1", "soft"], ["nothing on it: friend 2 is sad", "1.1", "red"], ["only onion: friend 1 is sad", "1.2", "red"], ["paneer + onion: all happy!", "1.3", "bin"], ["(A + B̅)(B + C)(A̅ + C̅)", "2.1", "dec"], ["one 0, and all is 0", "2.2", "red"], ["100 toppings: no fast way", "3.1", "oct"], ["the prize: $1,000,000", "3.2", "bin"]])],
 "Three friends share one pizza. Everybody has two wishes, and |is happy if one of them comes true. The first one says: with paneer, or without onion.",
 "|Nothing on it? The second friend is sad. |Only onion? The first one is sad. |Paneer and onion, but no chilli. All three are happy!",
 "|In a circuit, it's a product of sums. Every friend is one sum. |If only one friend is sad, the whole answer is zero.",
 "Three toppings are easy. |But for one hundred toppings, nobody knows a fast way that always works. |If you find one, or if you prove that there's none, you get one million dollars!", tags=("p vs np", "puzzle", "computer science", *T), acc="dec")
S.save()
