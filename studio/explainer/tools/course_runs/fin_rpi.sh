R=repos/sharath11yr/gptk753c/actions/workflows/rpi.yml
gh api -X POST $R/dispatches -f ref=main -f 'inputs[stage]=final' -f "inputs[ep]=r0_from_zero r0b_first_day r1_what_is_pi r2_architecture r3_memory r4_boot r5_linux r6_pins r7_together r8_camera_net_ai r9_projects r9b_inside r10_connected" || exit 1
sleep 20
for i in $(seq 60); do s=$(gh api "$R/runs?per_page=1" --jq '.workflow_runs[0]|"\(.display_title)|\(.status)|\(.conclusion)|\(.id)"'); case "$s" in *final*"|completed|"*) echo "$s"; break;; esac; sleep 20; done
echo "$s" | grep -q "completed|success" || { echo "NOT OK $s"; exit 1; }
mkdir -p /tmp/full_rpi; cd /tmp/full_rpi; python3 - <<'P'
import json,subprocess
r=json.loads(subprocess.check_output(["gh","api","repos/sharath11yr/gptk753c/releases/tags/rpi-course"]))
a=[x for n in range(1,5) for x in json.loads(subprocess.check_output(["gh","api",f"repos/sharath11yr/gptk753c/releases/{r['id']}/assets?per_page=100&page={n}"]))]
for x in a:
    if x["name"] in("rpi_full.mp4","chapters.txt"):
        print(x["name"],x["size"]); subprocess.check_call(["gh","api",f"repos/sharath11yr/gptk753c/releases/assets/{x['id']}","-H","Accept: application/octet-stream"],stdout=open(x["name"],"wb"))
P
cat chapters.txt; ffprobe -v error -show_entries stream=codec_type,width,height,duration:format=duration,size -of csv=p=0 rpi_full.mp4
