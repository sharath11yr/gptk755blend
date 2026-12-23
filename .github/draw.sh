#!/bin/bash
# bash ../../.github/draw.sh <composition> <first-last> <out.mp4>   (in studio/explainer, props.json ready)
# Draws frames with Mesa (EGL), four browsers side by side: about 4.7 times faster than SwiftShader, same pictures (bench of 23 December 2026).
set -e
bash ../../.github/apt.sh libegl1 libgl1-mesa-dri libgles2
curl -fsSL --retry 5 --retry-all-errors -o /tmp/c.zip https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip
unzip -qo /tmp/c.zip -d /tmp/chrome
npx remotion bundle src/index.ts --out-dir=build --log=error
python3 course_render.py build "$1" props.json "$2" "$3" /tmp/chrome/chrome-headless-shell-linux64/chrome-headless-shell
