"""The rustle that Gemini leaves in the voice («a TV that switches off», twice at the end of a lesson: owner, 2026-12-25). RULE: checked on every voice piece and on the finished video, always.
A burst = 60 ms or more of noise flat over the whole band and as loud as the voice, over -21.5 dB (a س or ش is shorter or lower). It stands after the last word of the take, so the last piece (the summary) is the first suspect.
    burst.py [files]     from the folder of the lesson; without files: every audio/orus-*.wav and out/full.mp4. Exit 1 if one is found (tools/mark.sh then makes no final file)
    burst.py fix f.wav   silence from the burst to the end of the piece, same length (so align.json and the pictures stay right); only when the burst comes after the last word"""
import glob, subprocess, sys, numpy as np
R, N = 24000, 480
def bursts(p):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    m = len(x) // N; y = x[:m * N].reshape(m, N); f = np.abs(np.fft.rfft(y * np.hanning(N), axis=1)) ** 2 + 1e-12; hz = np.fft.rfftfreq(N, 1 / R); f = f[:, (hz > 100) & (hz < 10500)]
    k = (np.exp(np.log(f).mean(1)) / f.mean(1) > .25) & (10 * np.log10((y ** 2).mean(1) + 1e-12) > -21.5); out, i = [], 0
    while i < m:
        j = i
        while j < m and (k[j] or (j + 1 < m and j > i and k[j + 1])): j += 1
        if j - i >= 3: out.append((i * N / R, j * N / R))
        i = max(j, i + 1)
    return out, len(x) / R
def main():
    a = sys.argv[1:]
    if a and a[0] == "fix":
        b, d = bursts(a[1]); assert b and d - b[-1][1] < .3, "no burst at the end of the piece"; t = b[-1][0] - .03
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", a[1], "-af", f"afade=out:st={t - .05:.3f}:d=0.05,volume=0:enable='gte(t,{t:.3f})'", "-c:a", "pcm_s16le", a[1] + ".new.wav"], check=True)
        import os; os.replace(a[1] + ".new.wav", a[1]); a = a[1:]
    bad = 0
    for p in a or sorted(glob.glob("audio/orus-*.wav")) + ["out/full.mp4"]:
        b, d = bursts(p); bad += len(b); print(p, "BURST " + ", ".join("%.2f-%.2f" % q for q in b) + " of %.2f s" % d if b else "ok")
    sys.exit(1 if bad else 0)
main()
