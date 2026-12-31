from lesson import *
L = Lesson(__file__, "gal3", "parts", {})
W = "Look at this model now, and look at it for a little while longer."
k = dict(y=1.2, rx=0.35, ry=-0.4)
G = [F("res", **k, s=1.3, t="330"), F("cap", **k, s=1.7, v=0.8), F("coil", **k, s=1.5), F("ledx", y=1.0, rx=-0.7, s=1.8, on=1, c="bin"), F("ledx", y=1.0, rx=-0.7, s=1.8, on3=[1, 0, 1]),
 F("xtal", y=0.8, rx=0.45, ry=-0.5, s=1.4), F("pcb", y=1.2, rx=0.35, ry=-0.45, s=1.0, sig=1), F("buck", y=0.8, s=0.95), F("press", y=1.4, rx=0.35, ry=-0.4, s=1.5, on=1), F("slide", y=1.8, rx=0.25, ry=-0.3, s=1.4, v=1),
 F("dram", y=0.8, s=1.1, ref=1), F("flc", y=1.0, rx=0.3, ry=-0.4, s=1.4, n=0.8, w=1), F("pmd", y=1.4, s=1.2, rx=-0.2, ry=0.3, hi="gnd"), F("trafo", y=1.3, s=1.2), F("lev", y=-0.8, rows=[["core", 0.95, "bin"], ["pins", 3.3, "dec"], ["USB", 5, "red"]]),
 F("arty", y=1.6, s=0.95, rt=[[[[245, 325], [340, 330], [480, 622], [718, 492]], "dec"]], hp="ckrst,vsel,jtag,spi,rgbr,lres")]
for i, g in enumerate(G): L.scene(f"g{i}", "", S(g), W)
L.save()
