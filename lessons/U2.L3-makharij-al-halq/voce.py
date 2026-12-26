"""Once, after tts_whole.py and before hear.py: the letters of the movement test the owner approved (whole/prova-3, 4) take the place of the short ones; time to look, to travel, to try.
The pieces as they came stay in whole/pieces/. voce.json: for every piece map = [[from, to, new from]] (lesson.py speaks in the seconds of the piece as it came) and letters = [[name, sound, end of the vowel, end]] in new seconds."""
import json, os, shutil, subprocess, sys, numpy as np; sys.path[:0] = ["../tools", "../engine"]; import burst
SR = 24000; rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
wr = lambda f, x: subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
C = dict(bas=(4, .02, .46, .42, .42), ham=(4, 2.28, 2.44, .12, .12), ha=(4, 4.10, 4.56, .26, .44), ayn=(3, 6.18, 6.70, .20, .48), hha=(4, 7.88, 8.48, .16, .56), ghayn=(4, 9.76, 10.30, .16, .48), khaa=(4, 11.62, 12.08, .14, .42))   # as in moto.py: take, from, to; end of the vowel, end
os.makedirs("whole/pieces", exist_ok=True); T = {n: rd(f"whole/prova-{n}.clean.wav") for n in (3, 4)}; rms = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean())
def quiet(x, t):
    v = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")) < 10 ** (-40 / 20); ok = np.convolve(v, np.ones(2400), "same") > 2390; i = np.arange(len(x))[ok]; i = int(i[np.abs(i - t * SR).argmin()]); assert abs(i / SR - t) < .6, (t, i / SR); return i
def room(x, i, n): e = x[max(0, i - 900):i + 900]; return np.resize(np.r_[e, e[::-1]], max(0, int(n)))
TRAVEL = 5.0   # from one floor to the next with the bucket, and a look
# (second, seconds of silence) | (from, to, letter, silence before it)
OPS = {"s01-intro": [(8.5, .5), (14.3, .3)], "s02-bir": [(1.15, 2.6), (5.9, 2.2), (10.65, 2.6), (12.8, 2.6), (16.5, 2.8)],
 "s03-hamza": [(5.35, 3.2), (12.4, .2), (12.72, 13.06, "bas", 0.), (18.2, .3), (20.33, 20.67, "ham", .2)], "s04-ha": [(7.47, 8.24, "ha", .1)],
 "s05-wasat": [(2.2, 2.2), (4.0, 3.0), (9.6, .5), (12.95, .5), (18.53, 19.38, "ayn", .1), (25.42, 26.60, "hha", .1)],
 "s06-adna": [(2.25, 5.4), (6.45, .3), (17.63, 18.41, "ghayn", .1), (21.92, 22.89, "khaa", .1)], "s07-ikhtibar": [(3.35, 2.8), (6.8, .3), (11.1, .5)], "s08-ala": [(7.3, .3)],
 "s11-anta": [(4.8, .3), (9.83, 10.48, "ha", 3.2), (11.30, 12.15, "hha", TRAVEL + 3.0), (12.66, 13.42, "khaa", TRAVEL + 3.0)]}
if __name__ == "__main__":
    OUT = {}
    for k, ops in OPS.items():
        f = f"audio/orus-{k}-n.wav"; g = f"whole/pieces/{os.path.basename(f)}"; os.path.exists(g) or shutil.copy(f, g); x = rd(g); x, b = burst.clean(x, SR); lv = rms(x); R0 = quiet(x, ops[0][0] if len(ops[0]) == 2 else ops[0][0] - .2); out, seg, ls, p, m = [], [], [], 0, 0
        for q in ops:
            if len(q) == 2: a = b = quiet(x, q[0]); y = room(x, a, q[1] * SR)
            else:
                a, b = int(q[0] * SR), min(len(x), int(q[1] * SR)); n, c, d, v1, e = C[q[2]]; s = T[n][int((c - .01) * SR):int(d * SR)].copy(); s *= min(1.35, max(.7, lv / rms(s))); s[:200] *= np.linspace(0, 1, 200); s[-700:] *= np.linspace(1, 0, 700); w = room(x, R0, q[3] * SR); y = np.r_[w, s, room(x, R0, (.25 if b < len(x) else .5) * SR)]
            assert a >= p, (k, q); seg.append((p / SR, a / SR, m / SR)); m += a - p
            if len(q) > 2: z = (m + len(w)) / SR + .01; ls.append((q[2], z, z + v1, z + e))
            out += [x[p:a], y]; m += len(y); p = b
        seg.append((p / SR, len(x) / SR, m / SR)); y = np.r_[tuple(out + [x[p:]])]; y = y.copy(); y[-240:] *= np.linspace(1, 0, 240); wr(f, y); OUT[k] = dict(map=[[round(v, 3) for v in s] for s in seg], letters=[[l[0]] + [round(v, 3) for v in l[1:]] for l in ls]); print(k, round(len(y) / SR, 2), OUT[k]["letters"])
    json.dump(OUT, open("voce.json", "w"), indent=1)
