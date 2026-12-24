# les.sh <lesson>   write, types, voice check, estimate; stops at the first error
S=${WORK:-/tmp/getyr}; B=$(cd $(dirname $0) && pwd); mkdir -p $S/est; cd $B/..
python3 episodes/stm32/$1.py 2>&1 | tail -1; [ -f episodes/stm32/$1.json ] || exit 1
for f in episodes/stm32/de*.py; do python3 $f 2>&1 | grep "Error" ; done
git status --short | grep "de[0-9]" | grep -v $1
npx tsc --noEmit -p . 2>/dev/null | grep "src/course\|Root" | head -5 | grep . && exit 1
$S/g2p/bin/python episodes/stm32/check_voice.py $1 2>&1 | grep -v " ok \| A ɐ | . A \| A ɐ | [a-z0-9 ]* [.,] A "
python3 voice_course.py episodes/stm32/$1.json $S/pub $S/est/$1.json --estimate | tail -1
