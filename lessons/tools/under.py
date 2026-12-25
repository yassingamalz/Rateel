"""The narrator is never lost under the background (rule of the owner, 2026-12-25). From the folder of a lesson: under.py [least dB, 20]
Mixes apart the voice (narrator and reciter) and everything else, with the same volumes as the video, and measures, wherever somebody speaks, how far below the voice the rest is.
Says the middle and the worst second of every place (L.PLACES = [(name, from second)], if the lesson gives them) and which beds play there: neighbouring places must not have the same ones."""
import os, subprocess, sys, numpy as np
sys.path[:0] = [os.getcwd(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../engine")]; import core as E
MIN = float(sys.argv[1]) if len(sys.argv) > 1 else 20.; L = E.load(); SR = 16000; N = int(E.TOTAL * SR); mix = [np.zeros(N), np.zeros(N)]; C = {}
for t, f, g, tr in E.AU:
    k = (f, tr, g == "voice")
    if k not in C: C[k] = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", E.path(f), "-af", (f"atrim={tr[0]:.3f}:{tr[1]:.3f},asetpts=PTS-STARTPTS," if tr else "") + ("loudnorm=I=-17:TP=-2:LRA=9," if g == "voice" else "") + "aresample=16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
    x = C[k] * (1. if g == "voice" else float(g)); i = int(t * SR); x = x[:max(0, N - i)]; mix[g != "voice"][i:i + len(x)] += x
mix[1] *= E.under_voice(N, SR)   # as in the video
n = SR // 2; M = N // n; db = lambda x: 10 * np.log10((x[:M * n].reshape(M, n) ** 2).mean(1) + 1e-12); v, b = db(mix[0]), db(mix[1]); on = v > -32; w3 = 10 ** (v / 10) * on; v = np.where(on, 10 * np.log10(np.convolve(w3, [1, 1, 1], 'same') / np.maximum(np.convolve(on, [1., 1, 1], 'same'), 1) + 1e-12), v)   # the voice as one hears it, over a second and a half
d = v - b; T = np.arange(M) / 2; bad = 0
def near(q): z = [(os.path.basename(f)[:-4], t) for t, f, g, tr in E.AU if g != 'voice' and not tr and q - 1.5 < t < q + .5]; return '+'.join(a for a, _ in z) or 'bed'
PL = getattr(L, "PLACES", [("whole lesson", 0.)]); prev = None
for (name, a), z in zip(PL, [p[1] for p in PL[1:]] + [E.TOTAL]):
    m = on & (T >= a) & (T < z); beds = sorted({os.path.basename(f)[:-4] for t, f, g, tr in E.AU if g != "voice" and tr and a - .5 <= t < z - 1}); w = T[m][d[m] < MIN]; bad += len(w)
    if m.any(): print(f"{name:12s} {a:6.1f}-{z:6.1f}  under the voice: middle {np.median(d[m]):4.1f} dB, worst {d[m].min():4.1f} dB at {T[m][d[m].argmin()]:.1f}  beds {beds}{'  SAME AS BEFORE' if beds and beds == prev else ''}")
    len(w) and print("   nearer than", MIN, "dB at", " ".join(f"{q:.1f}({d[int(q * 2)]:.0f} {near(q)})" for q in w)); prev = beds
print("ok" if not bad else f"{bad} half seconds to look at")
