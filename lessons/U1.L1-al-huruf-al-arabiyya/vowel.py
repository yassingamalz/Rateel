"""is the first letter of سعفص a sin or a sad? words found by whisper, then the second formant of the vowel after it (sad pulls it down) and the middle of its hiss"""
import subprocess, sys, numpy as np
from faster_whisper import WhisperModel
from scipy.signal import lfilter
m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=4); SR = 16000
def lpc(x, p=18):
    x = lfilter([1, -.97], 1, x) * np.hamming(len(x)); r = np.correlate(x, x, "full")[len(x) - 1:][:p + 1]; from scipy.linalg import solve_toeplitz; a = np.r_[1, -solve_toeplitz(r[:p] + np.r_[r[0] * 1e-6, np.zeros(p - 1)], r[1:])]
    z = [q for q in np.roots(a) if q.imag > 0]; return sorted((round(np.angle(q) * SR / 2 / np.pi), round(-np.log(abs(q)) * SR / np.pi)) for q in z)
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); W = [w for s in m.transcribe(x, language="ar", word_timestamps=True)[0] for w in s.words]; print(f, " ".join(w.word.strip() for w in W[6:]))
    for w in W:
        q = w.word.strip(" ،.")
        if q[0] in "سص" or q[-3:] in ("فضـ",):
            a = int(max(0, w.start - .3) * SR); R = []
            for i in range(a, a + int(2.2 * SR), 320):
                y = x[i:i + 480]
                if len(y) < 480: break
                S = np.abs(np.fft.rfft(y * np.hanning(480))) ** 2; fr = np.fft.rfftfreq(480, 1 / SR); hi = S[fr > 3500].sum() / S.sum(); db = 10 * np.log10(np.mean(y ** 2) + 1e-9); f = [g[0] for g in lpc(y) if 250 < g[0] < 2800 and g[1] < 400]
                R.append("S" if hi > .45 and db > -45 else "." if db < -42 else "/".join(map(str, f[:3])))
            print("  ", q, round(w.start, 2), " ".join(R[next((i for i, v in enumerate(R) if v == "S" and "." in R[max(0, i - 3):i]), 0):][:22]))
