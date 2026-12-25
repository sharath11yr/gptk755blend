# chk.sh ep  : download the finished part, check length, black/silence, contact sheet
cd /tmp/fin; id=$(gh api repos/sharath11yr/gptk753c/releases/tags/kicad-course --jq ".assets[]|select(.name==\"$1.mp4\")|.id"); gh api -H "Accept: application/octet-stream" repos/sharath11yr/gptk753c/releases/assets/$id > $1.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 $1.mp4
ffmpeg -hide_banner -i $1.mp4 -vn -af silencedetect=n=-45dB:d=2.5,volumedetect -f null - 2>&1 | grep -E "silence_dur|mean_vol|max_vol"
bash /home/user/gptk755blend/studio/explainer/tools/frames.sh $1.mp4 $1.jpg 36 6
