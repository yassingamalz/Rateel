"""noise that is not voice: the model (gemini-3.8-flash-tts) can end a recording with a short burst, like a television switched off (owner, U0.L4, 2026-12-25).
    python ../tools/burst.py [files]      from the folder of the lesson; without files = every audio/orus-*.wav and out/full.mp4. It says where a burst is; `clean(x, sr)` takes away one at the end (used by tts_whole.py)
    python ../tools/burst.py fix f.wav    silence in place of a burst after the last word, same length: align.json and the pictures stay right; then only `run.py assemble` and mark.sh, no new render
RULE (owner, 2026-12-25, it came twice): on every voice piece and on the END OF EVERY FINISHED VIDEO. Exit 1 if one is found; mark.sh runs it and then makes no final file.
A burst = loud, and flat like a hiss from 200 Hz up to the top: also «س» and «ش» are a hiss, but with nothing low under it."""
import glob, os, subprocess, sys, numpy as np
def rows(x, sr, h=.01, n=.03):
    """for every 10 ms: level dB, flatness 200-9000 Hz, low part (200-1500) against high part (4000-9000) in dB"""
    w = int(n * sr); s = int(h * sr); x = np.pad(np.asarray(x, np.float64), (w // 2, w)); W = np.hanning(w); f = np.fft.rfftfreq(w, 1 / sr); a = (f > 200) & (f < 9000); lo = (f > 200) & (f < 1500); hi = (f > 4000) & (f < 9000); R = []
    for i in range(0, len(x) - w, s): p = np.abs(np.fft.rfft(x[i:i + w] * W)) ** 2 + 1e-12; R.append((10 * np.log10(np.mean(x[i:i + w] ** 2) + 1e-12), np.exp(np.log(p[a]).mean()) / p[a].mean(), 10 * np.log10(p[lo].mean() / p[hi].mean())))
    return np.array(R)
def find(x, sr, least=.04):
    """[(from s, to s, dB)]"""
    r = rows(x, sr); on = (r[:, 0] > -24) & (r[:, 1] > .4) & (np.abs(r[:, 2]) < 9); out = []; a = None
    for i, q in enumerate(list(on) + [False]):
        if q and a is None: a = i
        elif not q and a is not None: (i - a) * .01 >= least and out.append((round(a * .01, 2), round(i * .01, 2), round(float(r[a:i, 0].max()), 1))); a = None
    return out
def clean(x, sr, tail=.45):
    """takes a burst out of the last `tail` seconds: the sound ends before it, softly"""
    b = [q for q in find(x, sr) if q[0] > len(x) / sr - tail]
    if not b: return x, None
    c = max(1, int((b[0][0] - .02) * sr)); x = np.array(x[:c], np.float32); k = min(len(x), int(.03 * sr)); x[-k:] *= np.linspace(1, 0, k); return x, b[0]
if __name__ == "__main__":
    n = 0; read = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-vn", "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    if sys.argv[1:2] == ["fix"]:
        f = sys.argv.pop(2) if len(sys.argv) > 2 else sys.exit("fix which file?"); sys.argv[1] = f; x = read(f); y, b = clean(x, 24000); b or sys.exit("no burst at the end of " + f)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", "24000", "-ac", "1", "-i", "-", f], input=np.pad(y, (0, len(x) - len(y))).astype(np.float32).tobytes(), check=True); print("taken out", b)
    for f in sys.argv[1:] or sorted(glob.glob("audio/orus-*.wav")) + [f for f in ["out/full.mp4"] if os.path.exists(f)]:
        x = read(f); b = find(x, 24000); n += len(b); b and print("LOOK", os.path.basename(f), f"({len(x) / 24000:.2f} s)", b)
    print(n, "bursts"); sys.exit(1 if n else 0)
