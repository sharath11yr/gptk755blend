from lesson import *
L = Lesson(__file__, "gal2", "board", {})
W = "Look at this model now."
G = [F("arty", y=1.2, s=0.98, led="1010", rgb=["r", "g", "b", "y"], btn=1, swi="0100", done=1), F("arty", y=1.4, s=1.0, rx=-0.75, ry=0.0, hp="chip,osc"), F("arty", y=1.2, s=0.98, ry=3.14159), F("arty", y=1.2, s=2.2, x=-2.5, rx=-0.5, chipup=0.5), F("arty", y=1.6, s=0.74, hp="led,usb", led="1000", x=-2.6)]
for i, g in enumerate(G): L.scene(f"g{i}", "", S(g), W)
L.save()
