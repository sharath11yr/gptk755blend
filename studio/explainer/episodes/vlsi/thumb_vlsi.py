# not a part of the film: only the picture for the thumbnail
from lesson import *
L = Lesson(__file__, "xt", "Thumbnail", {})
L.scene("thumb", "", S(F("round", x=-4.2, y=1.6, s=0.95, u=1, n=11, rx=-0.2, ry=0.45, hi=1), F("cstack", "+0.0", x=1.2, y=1.5, s=0.62, n=8, rx=0.3, ry=-0.4), F("mcu", "+0.0", x=5.3, y=1.5, s=0.62, rx=-0.1, ry=-0.45)), "This is only a picture for the thumbnail, and nothing more.", key="Sand  ·  RTL  ·  Layout  ·  Fab  ·  Chip  ·  Jobs")
L.save()
