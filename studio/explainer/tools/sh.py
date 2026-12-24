# sh.py dir out cols [filter]  contact sheet with names
import sys,glob,os
from PIL import Image, ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); q=sys.argv[4:] 
F=[f for f in sorted(glob.glob(d+"/*.jpg")+glob.glob(d+"/*.png")) if not q or any(x in os.path.basename(f) for x in q)]
w,h=600,338; im=Image.new("RGB",(c*w,((len(F)+c-1)//c)*h)); D=ImageDraw.Draw(im)
for i,f in enumerate(F): im.paste(Image.open(f).convert("RGB").resize((w,h)),(i%c*w,i//c*h)); D.text((i%c*w+4,i//c*h+h-14),os.path.basename(f)[:-4],fill="yellow")
im.save(o,quality=85); print(im.size,len(F))
