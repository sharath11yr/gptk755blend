"""Voice a 3D lesson (Kokoro) and time each "|" cue to the spoken word that follows it.
  python voice_course.py <ep.json> <public_dir> <props_out.json> [--estimate]   (--estimate: timing only, no audio)"""
import json, subprocess, sys
from pathlib import Path
from say_text import say_text
FPS = 30
src, pub, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; est = "--estimate" in sys.argv
ep = json.load(open(src)); (pub / "audio").mkdir(parents=True, exist_ok=True)
if not est:
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    kp = KPipeline(lang_code=ep["kokoro_voice"][0])
tot = 0
for i, b in enumerate(ep["beats"]):
    text, marks = "", []
    for ch in b["say"]:
        if ch == "|": marks.append(len(text))
        else: text += ch
    last = i + 1 == len(ep["beats"]) or ep["beats"][i + 1]["scene"] != b["scene"]; pad = 1.1 if last else 0.55
    if est:
        d = len(text) / 14.0; times = [m / 14.0 for m in marks]; spans = [(m, m / 14.0) for m in range(len(text)) if m == 0 or text[m - 1] == " "]
    else:
        parts, spans, t0, pos = [], [], 0.0, 0
        for r in kp(say_text(text, ep.get("letterA")), voice=ep["kokoro_voice"], speed=ep["speed"]):
            a = r.audio.numpy()
            for tk in r.tokens or []:
                w = tk.text.strip()
                if not w: continue
                j = text.find(w, pos)
                if j < 0 or j - pos > 40: continue
                pos = j + len(w)
                if tk.start_ts is not None: spans.append((j, t0 + tk.start_ts))
            parts.append(a); t0 += len(a) / 24000
        a = np.concatenate(parts); d = len(a) / 24000; times = []
        for m in marks:
            after = [t for j, t in spans if j >= m]
            if not after: print("WARN cue without a word", i, text[m:m + 30]); after = [d * m / len(text)]
            times.append(after[0])
        wav = pub / "audio" / f"{ep['id']}_{i}.wav"; sf.write(str(wav), a, 24000)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "192k", str(wav.with_suffix(".mp3"))], check=True); wav.unlink(); b["audio"] = f"{ep['id']}_{i}.mp3"
    if ep.get("small"): b["words"] = [[j, max(0, round(t * FPS) - 2)] for j, t in spans]  # Shorts show the spoken words
    b["cues"] = [max(0, round(t * FPS) - 3) for t in times]; b["frames"] = round((d + pad) * FPS); tot += b["frames"]
print(f"total {tot} frames = {tot/FPS/60:.1f} min"); json.dump({"ep": ep}, open(out, "w"), ensure_ascii=False)
