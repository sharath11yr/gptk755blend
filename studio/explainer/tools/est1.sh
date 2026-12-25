# est1.sh <lesson>: write, voice check, estimate (no types)
S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); mkdir -p $S/est; cd $B/..; python3 episodes/${COURSE:-stm32}/$1.py 2>&1 | grep Error && exit 1
$S/g2p/bin/python episodes/${COURSE:-stm32}/check_voice.py $1 2>&1 | grep -v " ok \| A ɐ | "; echo "$1 $(python3 voice_course.py episodes/${COURSE:-stm32}/$1.json $S/pub $S/est/$1.json --estimate | tail -1)"
