"""Draws one part of a video fast: python3 course_render.py <bundle> <composition> <props.json> <first-last> <out.mp4> <browser>
One browser uses only one processor core, so four browsers draw four slices side by side; the slices are joined at the end.
Mesa (--gl=angle-egl) draws the 3D many times faster on these machines than the browser's own library."""
import os, pathlib, subprocess, sys, time
bundle, comp, props, fr, out, browser = sys.argv[1:]; a, b = map(int, fr.split("-")); n = b - a + 1; K = min(4, n)
env = {**os.environ, "LIBGL_ALWAYS_SOFTWARE": "1", "LP_NUM_THREADS": "1"}; stem = out.removesuffix(".mp4")
FF = "node_modules/@remotion/compositor-linux-x64-gnu"; FE = {**os.environ, "LD_LIBRARY_PATH": FF}   # the ffmpeg that comes with Remotion, nothing to install
for x in ("ffmpeg", "ffprobe"): os.chmod(f"{FF}/{x}", 0o755)


def start(j):
    f = f"{stem}.s{j}.mp4"; log = open(f"{stem}.s{j}.log", "w")
    return subprocess.Popen(["npx", "remotion", "render", bundle, comp, f, f"--props={props}", f"--frames={a + n * j // K}-{a + n * (j + 1) // K - 1}", "--muted", "--concurrency=1", "--crf=17",
                             "--gl=angle-egl", "--timeout=180000", "--log=error", f"--browser-executable={browser}"], env=env, stdout=log, stderr=subprocess.STDOUT)


P = {j: (start(j), 1) for j in range(K)}
while P:
    time.sleep(1)
    for j, (p, t) in list(P.items()):
        if p.poll() is None: continue
        if p.returncode == 0: del P[j]; continue
        print(f"slice {j}, try {t} failed:", pathlib.Path(f"{stem}.s{j}.log").read_text()[-1500:], flush=True)
        if t == 3: [q.kill() for q, _ in P.values()]; sys.exit(1)
        P[j] = (start(j), t + 1)   # only the broken slice is drawn again
pathlib.Path(f"{stem}.txt").write_text("".join(f"file '{pathlib.Path(f'{stem}.s{j}.mp4').resolve()}'\n" for j in range(K)))
subprocess.run([FF + "/ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{stem}.txt", "-c", "copy", out], check=True, env=FE)
got = int(subprocess.run([FF + "/ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True, env=FE).stdout.strip().strip(","))
assert got == n, f"{got} frames, {n} wanted"; print("drawn", n, "frames")
