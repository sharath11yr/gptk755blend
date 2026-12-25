export DISPLAY=:77 LIBGL_ALWAYS_SOFTWARE=1; S=/tmp/claude-0/s/895968274179/scratchpad/kc
snap(){ ffmpeg -v error -y -f x11grab -draw_mouse ${M:-1} -video_size 1920x1080 -i :77 -frames:v 1 $S/g/$1.png; }
click(){ xdotool mousemove $1 $2; sleep .25; xdotool click ${3:-1}; sleep ${4:-.6}; }
key(){ xdotool key --clearmodifiers "$@"; sleep .6; }
typ(){ xdotool type --delay 40 "$1"; sleep .8; }
wins(){ xdotool search --onlyvisible --name "." 2>/dev/null | while read w; do echo "$w $(xdotool getwindowname $w)"; done; }
full(){ w=$(xdotool search --onlyvisible --name "$1" | tail -1); xdotool windowactivate --sync $w windowmove $w 0 0 windowsize $w 1920 1080; sleep 1; echo $w; }
sheet(){ python3 - "$@" <<'P'
import sys; from PIL import Image
a=[Image.open(f"/tmp/claude-0/s/895968274179/scratchpad/kc/g/{x}.png").convert("RGB").resize((1000,562)) for x in sys.argv[1:]]; n=2; m=Image.new("RGB",(2000,562*((len(a)+1)//2)))
for i,q in enumerate(a): m.paste(q,((i%2)*1000,(i//2)*562))
m.save("/tmp/claude-0/s/895968274179/scratchpad/kc/g/_.png")
P
}
c(){ click $(python3 -c "print(int($1*1.92),int($2*1.92))") ${3:-1} ${4:-.6}; }
shot(){ ( cd $S/$(dirname $1); $3 $(basename $1) >/dev/null 2>&1 & echo $! > $S/e.pid ); for i in $(seq 25); do sleep .7; w=$(xdotool search --onlyvisible --name "$4" | tail -1); [ -n "$w" ] && break; done; sleep ${5:-2}; xdotool windowactivate --sync $w windowmove $w 0 0 windowsize $w 1920 1080; sleep .8; xdotool mousemove 1100 900; key ctrl+Home; sleep .5; snap $2; }
endit(){ kill $(cat $S/e.pid) 2>/dev/null; sleep .4; }
