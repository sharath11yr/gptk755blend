"""The picture for the thumbnail (not part of the course): close view of the four big parts on a green board."""
from pw import *
L = Part(__file__, 1, "Thumbnail")
L.go("a", "", [dict(m="block", size=[22, .4, 9], c="#14603c", p=[0, -2.3, 0]), m("trafo", -5.2, .25, s=.95, a=12, b=4, r=[0, .25, 0]), *[m("diode", -1.0, -1.5, .9 * i - .3, s=.72) for i in range(3)], m("cap", 1.9, .3, s=1.15), m("reg", 5.5, .55, s=1.05, sink=1, hot=0), dict(m="wires", w=[[-11, -2.0, 2.6], [11, -2.0, 2.6]], c="red", ac="dc", p=[0, 0, 0], th=.1)],
  "One two three.", cam=[["0", -1.2, 3.6, 13.4, .1, -.1, 0]])
L.save()
