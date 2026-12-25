"""puts the chosen take of the abjad piece in its place (after voice.py): cut, word times, the times of the numbers that whisper writes as digits"""
import json, subprocess, sys, numpy as np
sys.path.insert(0, "../tools"); import burst; from faster_whisper import WhisperModel
rd = lambda f, r: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
x = rd("whole/abjad-3.clean.wav", 24000); e = np.sqrt(np.convolve(x ** 2, np.ones(720) / 720, "same")); on = np.where(e > .035 * np.percentile(e, 95))[0]; x = x[max(0, on[0] - 1200):on[-1] + 2880]; x, b = burst.clean(x, 24000); print("burst", b)
f = "audio/orus-s12-abjad-n.wav"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", "24000", "-ac", "1", "-i", "-", f], input=np.asarray(x, np.float32).tobytes(), check=True)
y = rd(f, 16000); r = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, "same"))[::160]; q = r > .035 * np.percentile(r, 95); S = []; a = 0; run = 0   # pieces of sound between silences of .22 s
P = []; st = None
for i, v in enumerate(list(q) + [False] * 30):
    if v: st = i if st is None else st; last = i
    elif st is not None and i - last > 22: P.append((round(st / 100, 2), round(last / 100, 2))); st = None
print(P)
m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=4); W = [(w.word.strip(), float(w.start), float(w.end)) for s in m.transcribe(y, language="ar", word_timestamps=True)[0] for w in s.words]; print([(w, round(a, 2), round(b, 2)) for w, a, b in W])
A = json.load(open("align.json")); A["orus-s12-abjad-n"] = dict(dur=round(len(x) / 24000, 3), words=[(w, round(a, 2), round(b, 2)) for w, a, b in W]); json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0)
for k in ("s02-count-n", "s15-summary-n", "s04-letters-n"):
    y = rd(f"audio/orus-{k}.wav", 16000)[:14 * 16000]; r = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, "same"))[::160]; print(k, "sound", [i / 100 for i in range(1, len(r)) if r[i] > .035 * np.percentile(r, 95) and not (r[max(0, i - 8):i] > .035 * np.percentile(r, 95)).any()])
