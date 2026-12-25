# renders the approved parts one after another (newest voice must be a success), checks each finished one (/tmp/fin). Ends on a failure, after 3 finished parts, or when all are done.
R=sharath11yr/gptk753c; W=repos/$R/actions/workflows/rpi.yml; c=0; END=$((SECONDS+6900))
A="r0_from_zero r0b_first_day r1_what_is_pi r2_architecture r3_memory r4_boot r5_linux r6_pins r7_together r8_camera_net_ai r9_projects r9b_inside r10_connected"
while [ $SECONDS -lt $END ]; do
 gh api "$W/runs?per_page=60" --jq '.workflow_runs[]|"\(.display_title)|\(.status)|\(.conclusion)|\(.id)"' > /tmp/rruns.new 2>/dev/null && [ -s /tmp/rruns.new ] || { sleep 60; continue; }; mv /tmp/rruns.new /tmp/rruns.txt
 while read l; do grep -qxF "$l" /tmp/rseen && continue; echo "$l" >> /tmp/rseen; echo "BAD $l"; exit 0; done < <(grep -E "\|(failure|cancelled|timed_out)\|" /tmp/rruns.txt)
 while read l; do grep -qxF "$l" /tmp/rseen && continue; echo "$l" >> /tmp/rseen; e=${l#rpi render }; e=${e%%|*}; echo "DONE $e"; bash /tmp/chk4.sh $e 2>&1 </dev/null | grep -v "^$"; c=$((c+1)); done < <(grep "render.*|success" /tmp/rruns.txt)
 if ! grep render /tmp/rruns.txt | grep -qv "|completed|"; then n=0; for e in $A; do
   [ -f /tmp/ok/$e.started ] && continue; n=1; [ -f /tmp/ok/$e ] || continue
   grep -m1 "voice $e|" /tmp/rruns.txt | grep -q "|completed|success" && { gh api -X POST $W/dispatches -f ref=main -f 'inputs[stage]=render' -f "inputs[ep]=$e" && touch /tmp/ok/$e.started && echo "started $e"; break; }; done; [ $n = 0 ] && { echo ALL; exit 0; }; fi
 [ $c -ge 3 ] && exit 0; sleep 60
done; echo timeout
