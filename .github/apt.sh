#!/bin/bash
# bash .github/apt.sh <package>...   installs packages on a GitHub machine without ever hanging.
# On some machines a download from the package server simply stops. So: short time limits, the next server, and a new try.
export DEBIAN_FRONTEND=noninteractive NEEDRESTART_SUSPEND=1
O="-o Acquire::http::Timeout=8 -o Acquire::https::Timeout=8 -o Acquire::Retries=4 -o DPkg::Lock::Timeout=30"
sudo rm -f /var/lib/man-db/auto-update
# second source, if the package server is too slow: ready-made ffmpeg and ffprobe from PyPI and npm (only when nothing else is asked for)
other() { [ "$*" = ffmpeg ] || return 1; d=$(mktemp -d); (cd "$d" && timeout 120 python3 -m pip download -q --no-deps imageio-ffmpeg==0.6.0 && python3 -m zipfile -e imageio_ffmpeg*.whl w && timeout 60 npm pack --silent @ffprobe-installer/linux-x64@5.2.0 && tar xzf ffprobe-installer*.tgz) || return 1
  sudo install -m 755 "$d"/w/imageio_ffmpeg/binaries/ffmpeg-linux* /usr/local/bin/ffmpeg && sudo install -m 755 "$d"/package/ffprobe /usr/local/bin/ffprobe && ffmpeg -version | head -1 && ffprobe -version | head -1; }
for t in 1 2 3 4 5 6; do
  s=$(date +%s); sudo -E timeout -k 5 45 apt-get update -qq $O || echo "try $t: list not complete"
  if sudo -E timeout -k 5 $((40 + 40*t)) apt-get install -y -qq --no-install-recommends --download-only $O "$@" > /tmp/apt.log 2>&1 && sudo -E timeout -k 10 240 apt-get install -y -qq --no-install-recommends $O "$@" >> /tmp/apt.log 2>&1; then echo "installed $* in $(($(date +%s)-s)) s (try $t)"; exit 0; fi
  echo "try $t stopped after $(($(date +%s)-s)) s"; tail -3 /tmp/apt.log; sudo -E timeout 60 dpkg --configure -a --force-confdef
  [ $t -ge 2 ] && other "$@" && { echo "second source (try $t)"; exit 0; }
done
exit 1
