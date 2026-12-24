# frames.sh <video> <out.jpg> <count> <columns>
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); T=$(mktemp -d); python3 -c "
for i in range($3): print(round($D*(i+0.6)/$3,2), '%03d'%i)" | xargs -P 4 -L 1 sh -c 'ffmpeg -v error -ss $1 -i "$0" -frames:v 1 -vf scale=640:-2 -y '$T'/f_$2.jpg' "$1"
ffmpeg -v error -framerate 1 -i $T/f_%03d.jpg -vf "tile=$4x$(( ($3+$4-1)/$4 )):padding=4" -frames:v 1 -q:v 3 -y "$2"; rm -r $T
