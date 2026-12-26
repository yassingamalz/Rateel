"""every piece heard alone: hear.py <i> <n> -> whole/heard-<i>.json (for ../tools/voice_finish.py); hear.py join"""
import glob, json, os, subprocess, sys, numpy as np
if sys.argv[1] == "join": R = {}; [R.update(json.load(open(f))) for f in glob.glob("whole/heard-*.json")]; json.dump(R, open("whole/heard.json", "w"), ensure_ascii=False); sys.exit()
from faster_whisper import WhisperModel
i, n = map(int, sys.argv[1:3]); m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=2); R = {}; J = sorted(glob.glob("audio/orus-*.wav"), key=os.path.getsize)[i::n]
for f in J:
    g = f.replace("audio/", "raw/"); x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", g if os.path.exists(g) else f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); x = np.r_[np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)]
    W = [[w.word.strip(), max(0, w.start - .5), w.end - .5] for s in m.transcribe(x, language="ar", word_timestamps=True, beam_size=5)[0] for w in s.words]; R[f] = W; print(f[11:-4], " ".join(w[0] for w in W), flush=True)
json.dump(R, open(f"whole/heard-{i}.json", "w"), ensure_ascii=False)
