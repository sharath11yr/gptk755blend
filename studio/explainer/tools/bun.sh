# prints the folder of a bundle of the current src (made once for each state of src)
S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); mkdir -p $S/est; cd $B/..
h=$(find src -type f | sort | xargs cat | md5sum | cut -c1-10); d=$S/bundles/$h
exec 9> $S/bun.lock; flock 9
if [ ! -f $d/ok ]; then rm -rf $d; mkdir -p $S/bundles; timeout 110 node $B/bun.mjs $d > $S/bun.log 2>&1 9>&- && touch $d/ok; ls -dt $S/bundles/*/ | tail -n +4 | xargs -r rm -rf; fi
for k in kicad vivado edap; do [ -f $d/ok ] && [ -d public/$k ] && { mkdir -p $d/public/$k; cp -u public/$k/*.jpg $d/public/$k/; }; done  # new pictures without a new bundle
[ -f $d/ok ] && echo $d
