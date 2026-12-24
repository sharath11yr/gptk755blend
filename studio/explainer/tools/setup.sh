# setup.sh: everything a fresh machine needs for the check pictures and the voice check (run once, about 3 minutes, in the background)
S=${WORK:-/tmp/getyr}; mkdir -p $S/est $S/pub; cd $(dirname $0)/.. && (npm ci || npm install) > $S/npm.log 2>&1
python3.12 -m venv $S/g2p && $S/g2p/bin/pip install -q "misaki[en]" pillow > $S/pip.log 2>&1 && $S/g2p/bin/python -m spacy download en_core_web_sm >> $S/pip.log 2>&1; python3 -c "import PIL" 2>/dev/null || pip install -q pillow --break-system-packages
$S/g2p/bin/pip uninstall -q -y spacy-curated-transformers curated-transformers  # not needed, and it breaks with the newest torch
echo "ready"
