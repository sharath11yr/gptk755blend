#!/bin/bash
# bash .github/apt.sh <package>...   installs packages on a GitHub machine without ever hanging.
# The slow part is the index of the manual pages (man-db), so it is switched off. A try that takes too long is stopped, repaired and started again.
export DEBIAN_FRONTEND=noninteractive NEEDRESTART_SUSPEND=1
sudo rm -f /var/lib/man-db/auto-update
for t in 1 2 3 4; do
  s=$(date +%s); sudo timeout -k 5 60 dpkg --configure -a --force-confdef || true
  sudo -E timeout -k 5 90 apt-get update -qq -o Acquire::Retries=3 && sudo -E timeout -k 10 200 apt-get install -y -qq --no-install-recommends "$@" > /tmp/apt.log 2>&1 && { echo "installed $* in $(($(date +%s)-s)) s"; exit 0; }
  echo "try $t failed after $(($(date +%s)-s)) s"; tail -4 /tmp/apt.log 2>/dev/null; sudo pkill -9 dpkg apt-get 2>/dev/null; sleep 4
done
exit 1
