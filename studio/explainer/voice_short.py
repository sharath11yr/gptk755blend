"""Voice an ECE Short (Kokoro, free, runs locally) and time every beat to its narration.
  python voice_short.py <short.json> <public_dir> <props_out.json>
Each beat's `say` becomes public/audio/<id>_b<i>.mp3; frames = speech + a short pause.
A beat with "think": true gets a silent 3-2-1 countdown after its speech (puzzles)."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

FPS = 30
src, pub, props = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
ep = json.load(open(src)); (pub / "audio").mkdir(parents=True, exist_ok=True)
from kokoro import KPipeline
voice = ep.get("kokoro_voice", "af_heart"); speed = float(ep.get("speed", 1.0))  # same voice as the long courses
kp = KPipeline(lang_code=voice[0])
sid = "".join(c if c.isalnum() else "_" for c in ep.get("id", "short"))
total = 0.0
for i, b in enumerate(ep["beats"]):
    text = b.get("say", "").strip()
    if not text:
        b["frames"] = b.get("frames", 45); continue
    audio = np.concatenate([a for _, _, a in kp(text, voice=voice, speed=speed)])
    wav = pub / "audio" / f"{sid}_b{i}.wav"; mp3 = wav.with_suffix(".mp3")
    sf.write(str(wav), audio, 24000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "160k", str(mp3)], check=True); wav.unlink()
    d = len(audio) / 24000
    pad = 3.2 if b.get("think") else (0.6 if b.get("role") in ("hook", "answer", "cta") else 0.3)
    b["frames"] = int((d + pad) * FPS); b["audio"] = mp3.name; total += d + pad
    print(f"beat {i} {b.get('role','explain'):8s} {d:5.1f}s")
print(f"total {total:.1f}s")
json.dump({"ep": ep}, open(props, "w"))
