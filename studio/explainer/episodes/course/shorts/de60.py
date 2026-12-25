from tallkit import *
S = Shorts(__file__, "de60_k_map_idea"); T = ("karnaugh map", "k map",)
S.add("snow", "The map that saved London", "600 names. What killed them?", "the water of one pump", "2.1", "The Map That Found a Killer in London, 1854 #shorts", "A list and a map know the same. Only the map shows it.",
 [pic("60", "hook", {}, steps=["+0.0", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["London, 1854", "0.1", "soft"], ["a long list, and no reason", "0.2", "red"], ["every death = a black line", "1.1", "dec"], ["all around one water pump!", "2.1", "red"], ["they took off its handle", "2.2", "bin"], ["truth table = the list", "3.1", "soft"], ["Karnaugh map = the map", "3.2", "bin"]])],
 "|In a few weeks, more than six hundred people die in one small part of London. |There's a long list with all the names, but nobody sees the reason.",
 "Then a doctor, John Snow, doesn't write a list. |He draws every death on a map, as a small black line.",
 "And suddenly, you can see it. |The lines are all around one water pump! The water was the killer. |So they took away the handle of the pump.",
 "The list and the map know the same. But only the map shows it to your eyes. |A truth table is a list. |And a Karnaugh map is the map: the ones that belong together are neighbors.", tags=("john snow", "cholera", "history", *T), acc="red")
S.save()
