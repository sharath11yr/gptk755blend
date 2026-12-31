"""The production line of the 3D course.
next                      start what is missing: voices (up to 4 at once) and one render at a time
voicekey/videokey EP      fingerprint of the script / of the script and the pictures
cues LESSON PROPS         every cue of the script must have its time in the voice
check VIDEO PROPS         length, size, frames, loudness, black or silent stretches; stops the release if something is wrong
newshorts / shortjobs / shortpart / joinshorts    the steps of course_shorts.yml
info EP PROPS             what the uploader needs: title, description with chapter times, tags"""
import datetime as dt, hashlib, json, os, pathlib, re, subprocess, sys
C = pathlib.Path(__file__).parent / "episodes/course"; WF = "course3d.yml"
J = lambda p: json.loads(pathlib.Path(p).read_text())
H = lambda o: hashlib.sha1(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
run = lambda *a: subprocess.run(a, capture_output=True, text=True)


def voicekey(ep): d = J(C / f"{ep}.json"); return H([d["kokoro_voice"], d["speed"], [b["say"] for b in d["beats"]]])
def videokey(ep): d = J(C / f"{ep}.json"); return H([d["kokoro_voice"], d["speed"], d["beats"], d["sets"], d["chapters"], d.get("early")])


def stock():
    """all releases with the sha256 of their files, in two or three requests (one question per lesson used up GitHub's 1000 requests an hour)"""
    r = run("gh", "api", "--paginate", f"repos/{os.getenv('GITHUB_REPOSITORY', 'sharath11yr/gptk755blend')}/releases?per_page=100", "-q", ".[]|[.tag_name,(.assets|map({(.name):(.digest//\"?\")})|add//{})]|tojson")
    assert r.returncode == 0 and r.stdout.strip(), f"cannot read the releases, so nothing is started: {r.stderr[:300]}"
    return dict(json.loads(x) for x in r.stdout.splitlines() if x.strip())


def released(ep, have):
    """keys stored with the finished voice and video"""
    f = have.get(f"course-{ep}", {}); out = {}; want = {"voice": voicekey(ep), "video": videokey(ep)}
    for k, w in want.items():
        g = f.get(f"{k}.key", "")
        if g == "?": r = run("gh", "release", "download", f"course-{ep}", "-p", f"{k}.key", "-O", "-"); assert r.returncode == 0, r.stderr; out[k] = r.stdout.strip()
        else: out[k] = w if g == "sha256:" + hashlib.sha256((w + "\n").encode()).hexdigest() else ("old" if g else "")
    if out["video"] == want["video"]: out["voice"] = want["voice"]  # the finished video already contains this voice
    if not out["voice"] and "voice.tgz" in f:  # a voice from before the keys: compare the script itself
        d = J(C / f"{ep}.json"); r = subprocess.run(f"gh release download course-{ep} -p voice.tgz -O - | tar xzO props.json", shell=True, capture_output=True, text=True); assert r.returncode == 0 and r.stdout, r.stderr
        if [b["say"] for b in json.loads(r.stdout)["ep"]["beats"]] == [b["say"] for b in d["beats"]]: out["voice"] = want["voice"]
    return out


SH = lambda ep: C / "shorts" / f"{ep.split('_')[0]}.json"
def shortkeys(ep): return {s["id"]: H(s["ep"]) for s in J(SH(ep))["shorts"]} if SH(ep).exists() else {}
def shortsdone(ep):
    r = run("gh", "release", "download", f"shorts-{ep}", "-p", "shorts.json", "-O", "-"); return json.loads(r.stdout) if r.returncode == 0 and r.stdout else []


def next_():
    R = []
    for wf in (WF, "course_shorts.yml"):
        r = run("gh", "run", "list", "-w", wf, "-L", "60", "--json", "databaseId,displayTitle,status,conclusion,createdAt"); assert r.returncode == 0, r.stderr; R += json.loads(r.stdout)
    R = [x for x in R if str(x["databaseId"]) != os.getenv("GITHUB_RUN_ID")]
    busy = {x["displayTitle"] for x in R if x["status"] != "completed"}; voices = sum(t.startswith("voice") for t in busy); render = any(t.startswith(("render", "shorts")) for t in busy)
    for st in ("in_progress", "queued"):  # the STM32 course goes first (owner, 24 December 2026): both repositories share the same 20 machines
        r = run("gh", "api", f"repos/sharath11yr/gptk753c/actions/workflows/stm32.yml/runs?status={st}&per_page=20", "-q", '[.workflow_runs[]|select(.display_title|startswith("stm32 render"))]|length')
        if r.returncode == 0 and r.stdout.strip().isdigit() and int(r.stdout): render = True; print("an STM32 render is running, the lessons wait")
    lim = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=18)).strftime("%Y-%m-%dT%H:%M:%SZ"); fails = lambda t: sum(x["displayTitle"] == t and x["conclusion"] == "failure" and x["createdAt"] > lim for x in R)
    todo, have = [], stock()
    def want(stage, ep):
        t = f"{stage} {ep}"
        if fails(t) >= 2: print(f"::error::{t} failed twice, somebody has to look at it"); return False
        if t not in busy: todo.append((stage, ep))
        return True
    drawn = sorted((x for x in R if x["displayTitle"].startswith(("render", "shorts"))), key=lambda x: x["createdAt"]); G, D, N = J(C / "publish_gate.json"), J(C / "publish.json"), J(C / "publish_analog.json")  # Analog goes first (owner, 31 December 2026: Digital waits until all of Analog is out)
    for L in N + (D + G if drawn and " gq" in drawn[-1]["displayTitle"] else G + D):  # lessons and GATE questions take turns
        ep = L["ep"]
        if not L.get("ready"): continue
        if voices >= 4 and render: break
        k = released(ep, have)
        if k["voice"] != voicekey(ep):
            if voices < 4 and want("voice", ep): voices += 1
        elif k["video"] != videokey(ep) and not render: render = want("render", ep)
        if not render and shortkeys(ep) and k["video"] == videokey(ep):  # the Shorts of a lesson follow its video
            done = {s["id"]: s["key"] for s in (shortsdone(ep) if "shorts.json" in have.get(f"shorts-{ep}", {}) else [])}
            if any(done.get(i) != q for i, q in shortkeys(ep).items()): render = want("shorts", ep)
    for stage, ep in todo:
        r = run("gh", "workflow", "run", *(("course_shorts.yml", "-f", f"ep={ep}") if stage == "shorts" else (WF, "-f", f"ep={ep}", "-f", f"stage={stage}"))); print(f"started {stage} {ep}" if r.returncode == 0 else f"could not start {stage} {ep}: {r.stderr}")
    print("busy:", sorted(busy) or "nothing")


def newshorts(ep):
    d = J(SH(ep)); done = {s["id"]: s["key"] for s in shortsdone(ep)}; d["shorts"] = [s for s in d["shorts"] if done.get(s["id"]) != H(s["ep"])]; assert d["shorts"], "nothing new"
    for s in d["shorts"]: s["key"] = H(s["ep"])
    print(json.dumps(d, ensure_ascii=False))
PARTS = 3
def shortjobs(props): print("jobs=" + json.dumps([f"{s['id']}.{k}" for s in J(props)["shorts"] for k in range(PARTS)]))
def shortpart(props, job, out):
    i, k = job.rsplit(".", 1); s = next(s for s in J(props)["shorts"] if s["id"] == i); n = sum(b["frames"] for b in s["ep"]["beats"]); k = int(k); pathlib.Path(out).write_text(json.dumps({"ep": s["ep"]}, ensure_ascii=False)); print(f"{n * k // PARTS}-{n * (k + 1) // PARTS - 1}")
def joinshorts(ep, props):
    old = {s["id"]: s for s in shortsdone(ep)}; bad = []; order = [s["id"] for s in J(SH(ep))["shorts"]]
    for s in J(props)["shorts"]:
        i = s["id"]; f = [f"parts/part-{i}.{k}/part.mp4" for k in range(PARTS)]; out = f"{i}.mp4"
        try:
            pathlib.Path("list.txt").write_text("".join(f"file '{x}'\n" for x in f)); ins, fl = [], []
            for n, b in enumerate(s["ep"]["beats"]): ins += ["-i", "public/audio/" + b["audio"]]; fl.append(f"[{n}:a]aresample=48000,apad,atrim=0:{b['frames'] / 30}[a{n}]")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl) + ";" + "".join(f"[a{n}]" for n in range(len(fl))) + f"concat=n={len(fl)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[o]", "-map", "[o]", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "v.m4a"], check=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt", "-i", "v.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", out], check=True)
            pathlib.Path("p.json").write_text(json.dumps({"ep": s["ep"]})); check(out, "p.json"); assert s["seconds"] <= 59.6, s["seconds"]
            subprocess.run(["gh", "release", "upload", f"shorts-{ep}", out, "--clobber"], check=True); old[i] = {k: s[k] for k in ("id", "title", "desc", "tags", "seconds", "key")}; print("done", i)
        except Exception as e: bad.append(i); print(f"::error::{i}: {e}")  # noqa: BLE001 - the others still go out
    pathlib.Path("shorts.json").write_text(json.dumps([old[i] for i in order if i in old], ensure_ascii=False, indent=1)); subprocess.run(["gh", "release", "upload", f"shorts-{ep}", "shorts.json", "--clobber"], check=True); sys.exit(bool(bad))


def cues(lesson, props):
    a, b = J(lesson)["beats"], J(props)["ep"]["beats"]; assert len(a) == len(b)
    for i, (x, y) in enumerate(zip(a, b)):
        c = y["cues"]; assert len(c) == x["say"].count("|") and c == sorted(c) and (not c or c[-1] < y["frames"]), f"beat {i}: cues {c}"
    print("cues ok", len(b), "beats")


def check(video, props):
    want = sum(b["frames"] for b in J(props)["ep"]["beats"])
    st = json.loads(run("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration,nb_frames", "-of", "json", video).stdout)["streams"]; v = next(s for s in st if s["codec_type"] == "video"); a = next(s for s in st if s["codec_type"] == "audio")
    size = (1080, 1920) if J(props)["ep"].get("small") else (1920, 1080)
    assert (v["width"], v["height"]) == size, v; assert abs(int(v["nb_frames"]) - want) <= 2, (v["nb_frames"], want); assert abs(float(a["duration"]) - want / 30) < 1.0, a
    log = run("ffmpeg", "-nostdin", "-hide_banner", "-i", video, "-vf", "scale=160:-2,blackdetect=d=1.2:pix_th=0.02:pic_th=0.999", "-af", "volumedetect,silencedetect=n=-45dB:d=4", "-f", "null", "-").stderr
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", log).group(1)); bad = re.findall(r"black_start:[\d.]+ black_end:[\d.]+", log) + re.findall(r"silence_start: [\d.]+", log)
    assert -22 < mean < -10, f"loudness {mean}"; assert not bad, bad
    print(f"video ok: {want / 30:.0f} s, {size}, loudness {mean} dB, no black or silent stretch")


def info(ep, props):
    gate, ana = ep.startswith("gq"), ep.startswith("an"); P = next(x for x in J(C / ("publish_gate.json" if gate else "publish_analog.json" if ana else "publish.json")) if x["ep"] == ep); e = J(props)["ep"]; t = 0; ch = []; last = None
    for b in e["beats"]:
        name = e["chapters"].get(b["scene"]) or ("Introduction" if not ch else ("Next question" if ep.startswith("gq") else "Next lesson") if b["scene"] == "end" else None)
        if b["scene"] != last and name and (not ch or (name != ch[-1][1] and t / 30 - ch[-1][0] >= 10)): ch.append((t / 30, name))
        last = b["scene"]; t += b["frames"]
    if len(ch) > 1 and t / 30 - ch[-1][0] < 10: ch.pop()
    ts = "\n".join(f"{int(s) // 60}:{int(s) % 60:02d} {n[0].upper() + n[1:]}" for s, n in ch); n = P["n"]
    desc = f"{P['desc']}\n\nIn this lesson:\n{ts}\n\nThis is lesson {n} of the complete Digital Electronics course by GetYr (Get Your Roots), for diploma and engineering students. We start from zero, one topic at a time, with 3D pictures, worked examples, real devices and the doubts that students usually have. Watch the lessons in order: every lesson builds on the last one.\n\nWrite your answers to the practice questions in the comments.\n\n#digitalelectronics #electronics #engineering"
    if gate: desc = f"{P['desc']}\n\nIn this video:\n{ts}\n\nThis is question {n} of GATE Questions, Step by Step by GetYr (Get Your Roots), explained from zero with 3D pictures. New to the topic? Start with our complete Digital Electronics course.\n\nWrite your answers to the practice questions in the comments.\n\n#gate #digitalelectronics #engineering"
    if ana: desc = desc.replace("Digital Electronics", "Analog Electronics").replace("#digitalelectronics", "#analogelectronics")
    print(json.dumps(dict(ep=ep, n=n, title=P["title"][:100], description=desc[:4900], tags=P["tags"] + (["analog electronics", "analog electronics full course"] if ana else ["digital electronics", "digital electronics full course"]) + [ "ece", "gate ece", "diploma electronics", "getyr"], playlist="GATE Digital Electronics: Questions Solved Step by Step" if gate else "Analog Electronics: Complete Course" if ana else "Digital Electronics: Complete Course", seconds=round(t / 30), key=videokey(ep)), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    c, *a = sys.argv[1:]
    if c in ("voicekey", "videokey"): print(globals()[c](*a))
    else: {"next": next_, "cues": cues, "check": check, "info": info, "newshorts": newshorts, "shortjobs": shortjobs, "shortpart": shortpart, "joinshorts": joinshorts}[c](*a)
