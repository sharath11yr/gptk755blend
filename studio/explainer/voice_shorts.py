"""Voice all Shorts of a lesson: python voice_shorts.py <shorts.json> <public_dir> <props_out.json> [--estimate]"""
import json, subprocess, sys, tempfile, pathlib
src, pub, out, *est = sys.argv[1:]; D = json.load(open(src)); t = pathlib.Path(tempfile.mkdtemp())
for s in D["shorts"]:
    (t / "a.json").write_text(json.dumps(s["ep"], ensure_ascii=False)); subprocess.run([sys.executable, "voice_course.py", str(t / "a.json"), pub, str(t / "b.json"), *est], check=True, stdout=subprocess.DEVNULL)
    s["ep"] = json.load(open(t / "b.json"))["ep"]; sec = sum(b["frames"] for b in s["ep"]["beats"]) / 30; print(s["id"], round(sec, 1), "s", "" if sec <= 59 else "TOO LONG", flush=True); s["seconds"] = round(sec, 1)
json.dump(D, open(out, "w"), ensure_ascii=False); sys.exit(any(s["seconds"] > 59.5 for s in D["shorts"]))
