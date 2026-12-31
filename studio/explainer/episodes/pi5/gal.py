from lesson import *
L = Lesson(__file__, "gal", "boards", {})
G = [R(rx=0, s=1.0, act=1, rmem=1), R(act=1, lk=1), R(ry=3.14159, rx=0, sd=0.3), R(**near(33, 32, 2.0), up=0.6, hp="soc"), R(**near(16, 44, 2.2), hp="pmic,usbc,btn"), R(cool=0.3, fan=1, ry=0.3), R(**near(33, 4, 1.5), hd="5v,gnd,3v", tr=1), R(ry=-0.6, rx=-0.7, hp="usb3,eth", lk=1), R4(rx=0, s=1.0), R4(ry=0.3, hp="jack,vl805"), R(s=0.8, rx=-0.3, rt=[[[[33, 32], [46, 32], [58, 20], [76, 27]], "dec"]]), F("hdr40", y=1.4, s=1.6, rx=-0.6, tr=1)]
for i, g in enumerate(G): L.scene(f"g{i}", "", S(g), "Look at this model now, and look at it for a little while longer.")
L.save()
