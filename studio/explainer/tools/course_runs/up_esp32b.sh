W=repos/sharath-IXVII/aptk752zx/actions/workflows/esp32_upload.yml
gh api repos/sharath-IXVII/aptk752zx/contents/state/esp32_course_v2.json >/dev/null 2>&1 && { echo "already uploaded"; exit 1; }
gh api -X POST $W/dispatches -f ref=main || exit 1
sleep 20
for i in $(seq 160); do s=$(gh api "$W/runs?per_page=1" --jq '.workflow_runs[0]|"\(.status)|\(.conclusion)|\(.id)"'); case "$s" in completed*) break;; esac; sleep 30; done
echo "$s"; gh api repos/sharath-IXVII/aptk752zx/contents/state/esp32_course_v2.json -H "Accept: application/vnd.github.raw"
