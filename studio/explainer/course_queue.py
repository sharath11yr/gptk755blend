"""The production line of the 3D course.
next                      start what is missing: voices (up to 4 at once) and one render at a time
voicekey/videokey EP      fingerprint of the script / of the script and the pictures
cues LESSON PROPS         every cue of the script must have its time in the voice
check VIDEO PROPS         length, size, frames, loudness, black or silent stretches; stops the release if something is wrong
info EP PROPS             what the uploader needs: title, description with chapter times, tags"""
import hashlib, json, pathlib, re, subprocess, sys
C = pathlib.Path(__file__).parent / "episodes/course"; WF = "course3d.yml"
J = lambda p: json.loads(pathlib.Path(p).read_text())
H = lambda o: hashlib.sha1(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
run = lambda *a: subprocess.run(a, capture_output=True, text=True)


def voicekey(ep): d = J(C / f"{ep}.json"); return H([d["kokoro_voice"], d["speed"], [b["say"] for b in d["beats"]]])
def videokey(ep): d = J(C / f"{ep}.json"); return H([d["kokoro_voice"], d["speed"], d["beats"], d["sets"], d["chapters"], d.get("early")])


def released(ep):
    """keys stored with the finished voice and video"""
    out = {}
    for k in ("voice", "video"):
        r = run("gh", "release", "download", f"course-{ep}", "-p", f"{k}.key", "-O", "-"); out[k] = r.stdout.strip() if r.returncode == 0 else ""
    if not out["voice"]:  # a voice from before the keys: compare the script itself
        d = J(C / f"{ep}.json"); r = subprocess.run(f"gh release download course-{ep} -p voice.tgz -O - | tar xzO props.json", shell=True, capture_output=True, text=True)
        if r.returncode == 0 and r.stdout and [b["say"] for b in json.loads(r.stdout)["ep"]["beats"]] == [b["say"] for b in d["beats"]]: out["voice"] = voicekey(ep)
    return out


def next_():
    r = run("gh", "run", "list", "-w", WF, "-L", "40", "--json", "displayTitle,status"); assert r.returncode == 0, r.stderr
    busy = {x["displayTitle"] for x in json.loads(r.stdout) if x["status"] != "completed"}; voices = sum(t.startswith("voice") for t in busy); render = any(t.startswith("render") for t in busy)
    todo = []
    for L in J(C / "publish.json"):
        ep = L["ep"]
        if not L.get("ready"): continue
        if voices >= 4 and render: break
        k = released(ep)
        if k["voice"] != voicekey(ep):
            if f"voice {ep}" not in busy and voices < 4: todo.append(("voice", ep)); voices += 1
            render = render or f"render {ep}" in busy  # keep the order: a later lesson may render meanwhile
        elif k["video"] != videokey(ep) and not render: todo.append(("render", ep)); render = True
    for stage, ep in todo:
        r = run("gh", "workflow", "run", WF, "-f", f"ep={ep}", "-f", f"stage={stage}"); print(f"started {stage} {ep}" if r.returncode == 0 else f"could not start {stage} {ep}: {r.stderr}")
    print("busy:", sorted(busy) or "nothing")


def cues(lesson, props):
    a, b = J(lesson)["beats"], J(props)["ep"]["beats"]; assert len(a) == len(b)
    for i, (x, y) in enumerate(zip(a, b)):
        c = y["cues"]; assert len(c) == x["say"].count("|") and c == sorted(c) and (not c or c[-1] < y["frames"]), f"beat {i}: cues {c}"
    print("cues ok", len(b), "beats")


def check(video, props):
    want = sum(b["frames"] for b in J(props)["ep"]["beats"])
    st = json.loads(run("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration,nb_frames", "-of", "json", video).stdout)["streams"]; v = next(s for s in st if s["codec_type"] == "video"); a = next(s for s in st if s["codec_type"] == "audio")
    size = (1080, 1920) if J(props)["ep"].get("portrait") else (1920, 1080)
    assert (v["width"], v["height"]) == size, v; assert abs(int(v["nb_frames"]) - want) <= 2, (v["nb_frames"], want); assert abs(float(a["duration"]) - want / 30) < 1.0, a
    log = run("ffmpeg", "-nostdin", "-hide_banner", "-i", video, "-vf", "scale=160:-2,blackdetect=d=1.2:pix_th=0.02:pic_th=0.999", "-af", "volumedetect,silencedetect=n=-45dB:d=4", "-f", "null", "-").stderr
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", log).group(1)); bad = re.findall(r"black_start:[\d.]+ black_end:[\d.]+", log) + re.findall(r"silence_start: [\d.]+", log)
    assert -22 < mean < -10, f"loudness {mean}"; assert not bad, bad
    print(f"video ok: {want / 30:.0f} s, {size}, loudness {mean} dB, no black or silent stretch")


def info(ep, props):
    P = next(x for x in J(C / "publish.json") if x["ep"] == ep); e = J(props)["ep"]; t = 0; ch = []; last = None
    for b in e["beats"]:
        name = e["chapters"].get(b["scene"]) or ("Introduction" if not ch else "Next lesson" if b["scene"] == "end" else None)
        if b["scene"] != last and name and (not ch or (name != ch[-1][1] and t / 30 - ch[-1][0] >= 10)): ch.append((t / 30, name))
        last = b["scene"]; t += b["frames"]
    if len(ch) > 1 and t / 30 - ch[-1][0] < 10: ch.pop()
    ts = "\n".join(f"{int(s) // 60}:{int(s) % 60:02d} {n[0].upper() + n[1:]}" for s, n in ch); n = P["n"]
    desc = f"{P['desc']}\n\nIn this lesson:\n{ts}\n\nThis is lesson {n} of the complete Digital Electronics course by GetYr (Get Your Roots), for diploma and engineering students. We start from zero, one topic at a time, with 3D pictures, worked examples, real devices and the doubts that students usually have. Watch the lessons in order: every lesson builds on the last one.\n\nWrite your answers to the practice questions in the comments.\n\n#digitalelectronics #electronics #engineering"
    print(json.dumps(dict(ep=ep, n=n, title=P["title"][:100], description=desc[:4900], tags=P["tags"] + ["digital electronics", "digital electronics full course", "ece", "gate ece", "diploma electronics", "getyr"], playlist="Digital Electronics: Complete Course", seconds=round(t / 30), key=videokey(ep)), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    c, *a = sys.argv[1:]
    if c in ("voicekey", "videokey"): print(globals()[c](*a))
    else: {"next": next_, "cues": cues, "check": check, "info": info}[c](*a)
