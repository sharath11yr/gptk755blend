# checks every newly finished part (/tmp/fin); ends when a course is complete, after 3 parts, or when the line fails
R=sharath11yr/gptk753c; END=$((SECONDS+6900)); c=0; touch /tmp/lseen
for l in "rpi render r5_linux" ; do grep -qxF "$l" /tmp/lseen || echo "$l" >> /tmp/lseen; done
while [ $SECONDS -lt $END ]; do
 for w in rpi esp32 kicad; do
  while IFS='|' read t id at; do grep -qxF "$t" /tmp/lseen && continue; echo "$t" >> /tmp/lseen; e=${t##* }; echo "DONE $w $e"; sed "s/rpi-course/$w-course/" /tmp/chk4.sh > /tmp/chk_l.sh; bash /tmp/chk_l.sh $e 2>&1 </dev/null | grep -v '^$'; c=$((c+1))
   case $e in r10_connected|e9b_inside|k10_own_parts) echo "COURSE $w COMPLETE"; exit 0;; esac
  done < <(gh api "repos/$R/actions/workflows/$w.yml/runs?per_page=30&created=>2026-12-25T23:40:00Z" --jq '.workflow_runs|reverse|.[]|select((.display_title|contains(" render ")) and .conclusion=="success")|"\(.display_title)|\(.id)|\(.updated_at)"' 2>/dev/null)
 done
 b=$(gh api "repos/$R/actions/workflows/course_line.yml/runs?per_page=1" --jq '.workflow_runs[0]|"\(.status)|\(.conclusion)"' 2>/dev/null); case "$b" in "completed|success"|""|queued*|in_progress*|pending*|waiting*) ;; *) echo "LINE BAD $b"; exit 0;; esac
 [ $c -ge 3 ] && exit 0; sleep 90
done; echo timeout
