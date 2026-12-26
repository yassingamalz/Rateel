"""Once, after tts_whole.py and before hear.py: the letters of the movement test the owner approved (whole/prova-1.clean.wav) take the place of the short ones; time to look, to travel, to try.
The pieces as they came stay in whole/pieces/. voce.json: for every piece [[from, to, new from]] in seconds, so that lesson.py speaks in the seconds of the piece as it came, and the letters [[name, from, to]] (new seconds)."""
import json, os, shutil, subprocess, sys, numpy as np; sys.path.insert(0, "../tools"); import burst
SR = 24000; rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
wr = lambda f, x: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
os.makedirs("whole/pieces", exist_ok=True); T = rd("whole/prova-1.clean.wav"); rms = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean())
LET = dict(A=(.02, .92), I=(2.08, 3.18), U=(4.36, 5.52), W=(6.50, 7.04), Y=(8.24, 8.70)); ON = dict(A=(.04, .88), I=(2.10, 3.14), U=(4.38, 5.48), W=(6.54, 7.00), Y=(8.28, 8.68))   # cut; where it is heard
def quiet(x, t):
    v = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")) < 10 ** (-40 / 20); ok = np.convolve(v, np.ones(2400), "same") > 2390; i = np.arange(len(x))[ok]; i = int(i[np.abs(i - t * SR).argmin()]); assert abs(i / SR - t) < .5, (t, i / SR); return i
def room(x, i, n): e = x[max(0, i - 900):i + 900]; return np.resize(np.r_[e, e[::-1]], n)
# piece: [(from, to, letter)] in place of the short one; [(second, seconds)] silence put in; TRY = (second, letter): a question, time to answer, the letter
SWAP = {"s03-alif": [(6.50, 7.14, "A")], "s04-ya": [(7.56, 8.24, "I")], "s05-waw": [(9.00, 9.58, "U")], "s08-dayyiq": [(11.60, 12.20, "I"), (14.80, 15.08, "Y"), (15.82, 16.42, "U"), (18.54, 18.80, "W")]}
PAUSE = {"s01-intro": [(4.40, .5), (14.2, .3)], "s02-qanat": [(1.85, .8), (8.6, .3)], "s03-alif": [(6.2, .4)], "s04-ya": [(7.3, .4)], "s05-waw": [(8.7, .4)], "s06-nuhiha": [(4.5, .8), (11.9, .3)], "s07-muqaddar": [(2.9, .6), (11.5, 1.0), (12.8, .6), (22.0, .8)], "s08-dayyiq": [(10.3, 3.2), (11.3, .9), (14.6, .4), (15.45, 1.1), (18.4, .5)], "s11-anta": [(8.2, 1.2)]}
TRY = {"s11-anta": [(9.86, "U"), (11.6, "A"), (13.2, "I")]}; WAIT, REST = 3.0, 1.5
g = "whole/pieces/orus-s11-anta-n.wav"; os.path.exists(g) or wr(g, rd("whole/s11.wav")[int(8.46 * SR):])   # said again (the first take: «فَمًا» was not clear)
OUT = {}; SWAPQ = {"s11-anta": 8.}
for k in sorted(set(SWAP) | set(PAUSE) | set(TRY)):
    f = f"audio/orus-{k}-n.wav"; g = f"whole/pieces/{os.path.basename(f)}"; os.path.exists(g) or shutil.copy(f, g); x = rd(g); x, b = burst.clean(x, SR); b and print("burst taken out", k, b); x = np.r_[x[:-1200], x[-1200:] * np.linspace(1, 0, 1200), room(x, quiet(x, SWAPQ.get(k, 2.)), SR // 2)]; lv = rms(x); cuts = []
    def letter(n): c, d = LET[n]; y = T[int(c * SR):int(d * SR)].copy(); y *= min(1.35, max(.75, lv / rms(y))); y[:360] *= np.linspace(0, 1, 360); y[-360:] *= np.linspace(1, 0, 360); return y
    for t, d in PAUSE.get(k, []): i = quiet(x, t); cuts.append((i, i, room(x, i, int(d * SR)), None, 0))
    for a, b, n in SWAP.get(k, []): cuts.append((int(a * SR), int(b * SR), np.r_[letter(n), room(x, quiet(x, a), 2400)], n, 0))
    for t, n in TRY.get(k, []): i = quiet(x, t); cuts.append((i, i, np.r_[room(x, i, int(WAIT * SR)), letter(n), room(x, i, int(REST * SR))], n, WAIT))
    o, p, seg, ls, m = [], 0, [], [], 0
    for a, b, y, n, w in sorted(cuts, key=lambda q: q[0]):
        assert a >= p, (k, a / SR); seg.append((p / SR, a / SR, m / SR)); m += a - p; o += [x[p:a], y]
        if n: z = m / SR + w - LET[n][0]; ls.append((n, round(z + ON[n][0], 3), round(z + ON[n][1], 3)))
        m += len(y); p = b
    seg.append((p / SR, len(x) / SR, m / SR)); x = np.r_[tuple(o + [x[p:]])]; wr(f, x); OUT[k] = dict(map=[[round(v, 3) for v in s] for s in seg], letters=ls); print(k, round(len(x) / SR, 2), ls)
json.dump(OUT, open("voce.json", "w"), indent=1)
