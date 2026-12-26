"""does the voice stay the same from the beginning to the end? pitch, level, brightness, speed of every piece, in the order of the lesson; and each piece heard alone. voicecheck.py [hear]"""
import json, re, subprocess, sys, numpy as np
SR = 24000; D = json.load(open("script.json")); J = [(s["id"] + "-" + q, s[f]) for s in D["steps"] for q, f in (("n", "narration"), ("x", "explanation")) if s.get(f)]
rd = lambda f, r=SR: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
bare = lambda w: re.sub("[^\u0621-\u064a]", "", w)
if "hear" in sys.argv:
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=2)
    for n, t in J:
        if n[:3] in sys.argv: x = np.concatenate([np.zeros(8000, np.float32), rd(f"audio/orus-{n}.wav", 16000), np.zeros(8000, np.float32)]); print(n, " ".join(s.text for s in m.transcribe(x, language="ar", beam_size=5)[0]), flush=True)
    sys.exit()
R = []
for n, t in J:
    x = rd(f"audio/orus-{n}.wav"); N = 1200; f0 = []; lv = []; ce = []
    for i in range(0, len(x) - N, 480):
        w = x[i:i + N] * np.hanning(N); e = np.sqrt((w ** 2).mean())
        if e < .02: continue
        sp = np.abs(np.fft.rfft(w)); fr = np.fft.rfftfreq(N, 1 / SR); lv.append(e); ce.append((sp * fr).sum() / sp.sum()); a = np.fft.irfft(np.abs(np.fft.rfft(w, 2 * N)) ** 2)[:N]; l = np.arange(SR // 260, SR // 70); k = l[a[l].argmax()]
        if a[k] > .5 * a[0]: f0.append(SR / k)
    R.append((n, len(x) / SR, np.median(f0), np.percentile(f0, 90) - np.percentile(f0, 10), 20 * np.log10(np.sqrt((np.array(lv) ** 2).mean())), np.median(ce), len(bare(t)) / (len(lv) * .02))); print("%-22s %5.1f s  pitch %5.1f Hz (range %3.0f)  level %5.1f dB  brightness %5.0f Hz  %4.1f letters/s" % R[-1])
A = np.array([r[1:] for r in R]); h = len(A) // 3
for k, c in (("pitch", 1), ("level", 3), ("brightness", 4), ("letters/s", 5)): print(k, "first third %.1f  middle %.1f  last %.1f  spread %.1f" % (*(np.average(q[:, c], weights=q[:, 0]) for q in (A[:h], A[h:2 * h], A[2 * h:])), A[:, c].std()))
