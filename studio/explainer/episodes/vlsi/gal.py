from lesson import *
L = Lesson(__file__, "gal", "models", {})
T = dict(rx=0.3, ry=-0.35)
G = [F("proc", n=0, **T), F("proc", n=2, ion="oct", **T), F("proc", n=6, **T), F("proc", n=11, **T), F("layer", u=3, **T), F("layer", u=4.5, **T), F("layer", u=6, **T), F("round", u=0.5), F("round", test=1, bad=0.12, rx=-0.5), F("round", cut=1, hi=1, rx=-0.5),
 F("ingot", u=0.8, rx=0.2), F("ingot", saw=0.5), F("litho", u=0.4, rx=0.2), F("litho", euv=1, u=0.4, rx=0.2), F("trio", kd="flat", **T), F("trio", kd="fin", cut=1, **T), F("trio", kd="gaa", cut=1, **T), F("floor", u=1), F("floor", u=2.3), F("floor", u=4),
 F("pack", u=2, rx=0.7, ry=0.4), F("pack", u=4, t="MY CHIP", rx=0.7, ry=0.4), F("pack", kd="flip", u=2, rx=0.4, ry=0.3), F("pack", kd="flip", u=3, open=1, rx=0.4, ry=0.3), F("cstack", n=8, sig=1, **T), F("mach", kd="implant", rx=0.35), F("mach", kd="depo", rx=0.35), F("mach", kd="cmp", rx=0.35), F("mach", kd="etch", rx=0.35), F("rocket", fire=1)]
for i, g in enumerate(G): L.scene(f"g{i}", "", S(g), "Look at this model now, and look at it for a little while longer.")
L.save()
