"""thumb_make.py picture.jpg out.jpg : thumbnail in the same look as the other full courses"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F = lambda n, s: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{n}.otf", s); BG, O = (11, 15, 22), (255, 181, 71)
im = Image.new("RGB", (1280, 720), BG); p = Image.open(sys.argv[1]).convert("RGB").crop((40, 130, 1840, 980)).resize((1156, 546)); p = ImageEnhance.Brightness(p).enhance(1.55)
fade = Image.new("L", p.size, 255); d = ImageDraw.Draw(fade); [d.line([(0, y), (1156, y)], fill=int(255 * y / 40)) for y in range(40)]; im.paste(p, (62, 174), fade)
d = ImageDraw.Draw(im); a, b, f = "POWER SUPPLY ", "FULL COURSE", F("ExtraBold" if False else "Bold", 88); w = d.textlength(a + b, f)
if w > 1210: f = F("Bold", int(88 * 1210 / w)); w = d.textlength(a + b, f)
x = (1280 - w) / 2; d.text((x, 92), a, "white", f, anchor="lm"); d.text((x + d.textlength(a, f), 92), b, O, f, anchor="lm")
d.rounded_rectangle((40, 584, 1240, 692), 14, O); d.text((640, 638), "Transformer  ·  Diodes  ·  Filter  ·  Regulator", (17, 20, 26), F("Bold", 48), anchor="mm"); im.save(sys.argv[2], quality=93)
