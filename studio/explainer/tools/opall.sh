# opall.sh out ep...   one fresh browser per lesson, two at a time; finished stills are kept
export LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=1 GL=angle-egl; S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); mkdir -p $S/est; out=$1; shift; cd $B/..
export SERVE=$(bash $B/bun.sh)
printf '%s\n' "$@" | xargs -P 2 -I{} sh -c "f=$S/v/{}/now.json; [ -f \$f ] || f=$S/est/{}.json; timeout -k 5 420 node course_openings.mjs $out \$f > $out/{}.log 2>&1; echo {} \$(tail -1 $out/{}.log | cut -c1-100) >> $out/done.txt"
