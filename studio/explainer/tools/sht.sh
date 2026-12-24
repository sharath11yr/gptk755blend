# sht.sh out dir... : one sheet from several still folders
S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); mkdir -p $S/est; o=$1; shift; rm -rf $S/tmpsh; mkdir -p $S/tmpsh; for d in "$@"; do for f in $S/$d/*.jpg; do cp $f $S/tmpsh/${d}_$(basename $f); done; done; python3 -I $B/sh.py $S/tmpsh $S/$o.jpg 3 | tail -1; for d in "$@"; do grep -h FAIL $S/$d.*.log; done
