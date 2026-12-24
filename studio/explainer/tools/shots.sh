# shots.sh <lesson> <fractions> [scenes]   check pictures of one part with 3 browsers, waits, sheets in $WORK/<id>_N.jpg (12 pictures each)
export LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=1 GL=angle-egl; S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); cd $B/..; l=$1; id=${l%%_*}; o=$S/sh_$id; rm -rf $o $S/${id}_*.jpg; mkdir -p $o; export SERVE=$(bash $B/bun.sh); [ -z "$SERVE" ] && { tail -5 $S/bun.log; exit 1; }
python3 - $S/est/$l.json "${3:-all}" > $o/g <<'P'
import json,sys
e=json.load(open(sys.argv[1]))["ep"]["beats"]; q=sys.argv[2]; n=[str(i) for i,b in enumerate(e) if q=="all" or b["scene"] in q.split(",") or str(i) in q.split(",")]
for k in range(3):
    if n[k::3]: print(",".join(n[k::3]))
P
i=0; while read g; do i=$((i+1)); timeout -k 5 500 node course_stills.mjs $S/est/$l.json $o $g ${2:-0.93} > $o/$i.log 2>&1 & done < $o/g; wait; grep -h FAIL $o/*.log
python3 - $o $S/$id <<'P'
import sys,glob,os
from PIL import Image, ImageDraw
F=sorted(glob.glob(sys.argv[1]+"/*.jpg"))
for k in range(0,len(F),12):
    G=F[k:k+12]; w,h=660,371; im=Image.new("RGB",(3*w,(len(G)+2)//3*h)); D=ImageDraw.Draw(im)
    for i,f in enumerate(G): im.paste(Image.open(f).convert("RGB").resize((w,h)),(i%3*w,i//3*h)); D.text((i%3*w+4,i//3*h+h-14),os.path.basename(f)[:-4],fill="yellow")
    im.save(f"{sys.argv[2]}_{k//12+1}.jpg",quality=85); print(f"{sys.argv[2]}_{k//12+1}.jpg",len(G))
P
