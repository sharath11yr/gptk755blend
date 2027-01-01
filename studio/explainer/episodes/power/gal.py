import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "course"))
from lesson import Lesson
L = Lesson(__file__, "gal", "Gallery", {})
I = {"machine": [dict(m="machine", n=6, wv=5, hl=4)], "ring": [dict(m="ring")], "one": [dict(m="one")], "trafo": [dict(m="trafo", p=[-1, 1, 0]), dict(m="wave", p=[5, 1, 0], L=3)],
 "junc": [dict(m="junc", v=-.6, p=[0, 2.6, 0], s=.8), dict(m="junc", v=1, p=[0, -.9, 0], s=.8)], "tank": [dict(m="tank", p=[-4, 1, 0], v=.7, **{"in": .8}), dict(m="tank", p=[3, 1, 0], v=.75, lip=.75, spill=.6, **{"in": .8})],
 "parts": [dict(m="socket", p=[-6, 2.6, 0]), dict(m="phone", p=[-2.6, 2.2, 0], on=1, s=.8), dict(m="reg", p=[1, 2.4, 0], sink=1, hot=.6, pins=1, s=.8), dict(m="cap", p=[4, 2.2, 0], t="1000 µF", s=.8), dict(m="meter", p=[6.6, 2.2, 0], v=5.02, dg=2, s=.8), dict(m="fuse", p=[-5.4, -1.2, 0], i=.9, s=.7), dict(m="zen", p=[-1.6, -1.2, 0], t="5.1"), dict(m="lamp", p=[2, -1, 0]), dict(m="charger", p=[5.3, -1.6, 0], lid=.45, s=.8)],
 "scope": [dict(m="scope", p=[-3.6, 1, 0], tr=[["full", "dec", 1], ["fcap", "bin", 1, .3]], mid=0), dict(m="gen", p=[3.8, 1, 0], s=.8)], "guard": [dict(m="guard", p=[0, .6, 0], g=.5)], "foils": [dict(m="foils", p=[-4, 1, 0], v=.8), dict(m="cap", p=[1, 1, 0], open=1, v=.6), dict(m="chop", p=[5, 2.5, 0], s=.7), dict(m="warn", p=[5, -.4, 0], s=.8)]}
for k, v in I.items(): L.scene(k, k, dict(type="pow", items=v, ph=dict(k=[["0", 0], ["0.1", 2.2, 3]], lin=1)), "One |two three four five six seven eight nine ten eleven twelve")
L.save()
