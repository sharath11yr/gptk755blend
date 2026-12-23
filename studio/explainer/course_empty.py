"""course_empty.py VIDEO: stretches of a finished lesson where the stage (without heading and caption) shows nothing for a second or more."""
import subprocess, sys
import numpy as np
W, H, R = 160, 90, 4


def empty(video):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-vf", f"fps={R},scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); out, start, i = [], None, 0
    while len(d := p.stdout.read(W * H * 3)) == W * H * 3:
        f = np.frombuffer(d, np.uint8).reshape(H, W, 3).astype(int)[int(H * .1):int(H * .84)]; m = f.max(2); nothing = ((m > 105) | ((m - f.min(2) > 45) & (m > 60))).sum() < 12
        if nothing and start is None: start = i
        if not nothing and start is not None: out.append((start / R, i / R)); start = None
        i += 1
    if start is not None: out.append((start / R, i / R))
    return [(a, b) for a, b in out if b - a >= 1]


if __name__ == "__main__":
    E = empty(sys.argv[1]); t = lambda x: f"{int(x) // 60}:{x % 60:05.2f}"
    for a, b in E: print(f"::warning::empty stage {t(a)} - {t(b)}")
    print(len(E), "empty stretches,", round(sum(b - a for a, b in E), 1), "s")
