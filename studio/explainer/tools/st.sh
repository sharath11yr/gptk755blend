# st.sh lesson out frac scenes1 [scenes2]   stills, one browser per scene list, in the background, all from one bundle
S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); mkdir -p $S/est; n=$1; o=$2; f=$3; shift 3; cd $B/..; rm -rf $o; mkdir -p $o; i=0
export SERVE=$(bash $B/bun.sh); [ -z "$SERVE" ] && { echo "bundle failed"; tail -5 $S/bun.log; exit 1; }
for s in "$@"; do i=$((i+1)); (nohup timeout -k 5 900 node course_stills.mjs $S/est/$n.json $o $s $f > $o.$i.log 2>&1; echo end >> $o.$i.log) & done
