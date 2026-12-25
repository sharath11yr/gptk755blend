from tallkit import *
S = Shorts(__file__, "de82_demultiplexer"); T = ("demultiplexer", "demux",)
S.add("bags", "How your suitcase finds the plane", "1 belt, thousands of bags. How?", "a number opens one door", "1.1", "How Your Suitcase Finds the Right Plane #shorts", "One belt in, many ways out: a demultiplexer.",
 [pic("82", "hook", {}, st=[], auto="0.1", s=0.45, x=-0.1), dict(k="txt", y=-1.6, h=0.7, v=[["all bags on one belt", "0.1", "soft"], ["the number opens one door", "1.1", "bin"], ["1 way in, many ways out", "2.1", "dec"], ["a multiplexer, backwards", "2.2", "oct"], ["MUX at the start", "3.1", "dec"], ["DEMUX at the end", "3.2", "bin"], ["one wire for many", "3.3", "bin"]])],
 "At the airport, you give away your suitcase. Behind the wall, |it lands on one belt, together with thousands of others. How does it find your plane?",
 "It carries a number. A reader reads it, |and only the right door opens.",
 "|One belt in, many ways out, and a number that decides. |It's a multiplexer, but backwards. So it's called a demultiplexer.",
 "And they love to work together. |A multiplexer at the start puts many signals on one wire. |A demultiplexer at the end brings each one to the right place. |So one wire is enough for many.", tags=("airport", "luggage", *T), acc="dec")
S.save()
