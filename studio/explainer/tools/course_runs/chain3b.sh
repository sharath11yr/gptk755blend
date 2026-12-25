# renders the approved parts one after another (newest voice must be a success), checks each finished one (/tmp/fin). Ends on a failure, after 3 finished parts, or when all are done.
R=sharath11yr/gptk753c; W=repos/$R/actions/workflows/esp32.yml; c=0; END=$((SECONDS+6900))
A="e0_from_zero e0b_first_program e1_what_is_esp32 e2_architecture e3_memory e4_boot_and_blink e5_helpers e6_radio e7_rtos e8_sleep_safety e9_projects e9b_inside e10_connected"
while [ $SECONDS -lt $END ]; do
 gh api "$W/runs?per_page=60" --jq '.workflow_runs[]|"\(.display_title)|\(.status)|\(.conclusion)|\(.id)"' > /tmp/eruns.new 2>/dev/null && [ -s /tmp/eruns.new ] || { sleep 60; continue; }; mv /tmp/eruns.new /tmp/eruns.txt
 while read l; do grep -qxF "$l" /tmp/eseen && continue; echo "$l" >> /tmp/eseen; echo "BAD $l"; exit 0; done < <(grep -E "\|(failure|cancelled|timed_out)\|" /tmp/eruns.txt)
 while read l; do grep -qxF "$l" /tmp/eseen && continue; echo "$l" >> /tmp/eseen; e=${l#esp32 render }; e=${e%%|*}; echo "DONE $e"; bash /tmp/chk3.sh $e 2>&1 </dev/null | grep -v "^$"; c=$((c+1)); done < <(grep "render.*|success" /tmp/eruns.txt)
 if ! grep render /tmp/eruns.txt | grep -qv "|completed|"; then n=0; for e in $A; do
   [ -f /tmp/ok/$e.started ] && continue; n=1; [ -f /tmp/ok/$e ] || continue
   grep -m1 "voice $e|" /tmp/eruns.txt | grep -q "|completed|success" && { gh api -X POST $W/dispatches -f ref=main -f 'inputs[stage]=render' -f "inputs[ep]=$e" && touch /tmp/ok/$e.started && echo "started $e"; break; }; done; [ $n = 0 ] && { echo ALL; exit 0; }; fi
 [ $c -ge 3 ] && exit 0; sleep 60
done; echo timeout
