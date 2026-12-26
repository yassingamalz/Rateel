"""Once, after tts_whole.py and before hear.py: the letters of the movement test the owner approved (moto.py: C, takes 2 and 4) take the place of the short ones; time to look, to travel, to try.
The pieces as they came stay in whole/pieces/. voce.json: map = [[from, to, new from]] (lesson.py speaks in the seconds of the piece as it came) and letters = {letter: [sound, end of the vowel, opening or null, end]} in new seconds."""
import json, os, shutil, subprocess, sys, numpy as np; sys.path[:0] = ["../tools", "../engine", "."]; import burst; from moto import C
SR = 24000; rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
wr = lambda f, x: subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
rms = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean())
def quiet(x, t):
    v = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")) < 10 ** (-40 / 20); ok = np.convolve(v, np.ones(2400), "same") > 2390; i = np.arange(len(x))[ok]; i = int(i[np.abs(i - t * SR).argmin()]); assert abs(i / SR - t) < .35, (t, i / SR); return i
def room(x, i, n): e = x[max(0, i - 900):i + 900]; return np.resize(np.r_[e, e[::-1]], max(0, int(n)))
# (second, seconds of silence more) | (from, to, letter, silence before it) | (from, to, (piece, from, to)): a part said better in another piece | (from, to) with "": taken away
OPS = {"s01-intro": [(10.1, .5), (14.3, .3)], "s02-sakhra": [(2.45, 1.4), (5.45, 1.6), (12.05, .3), (28.4, .5)], "s03-qaf": [(6.3, .2), (14.1, .8), (18.2, .2), (99, 99, "qaf", .5)],
 "s04-kaf": [(0., 1.30, ""), (3.43, .8), (11.90, 12.33, "kaf", 0.)], "s05-wasat": [(6.15, 1.2), (16.65, .4), (20., .7), (23.16, 23.58, "jim", 0.), (23.9, 1.2), (30.73, 31.22, "shin", 0.), (31.45, 1.2), (36.0, 99, "yal", 0.)],
 "s08-dad": [(2.6, .3), (6.1, 1.4), (12.5, .4), (20.4, 1.2), (22.50, 99, "dad", 0.)], "s09-lam": [(2.55, .3), (5.2, .3), (13.8, .4), (16.0, 16.60, "lami", 0.), (17.0, .6)],
 "s11-anta": [(4.7, .8), (8.85, 3.4), (10.29, 10.96, "qaf", 0.), (11.25, 1.2), (14.82, 3.4), (16.16, 16.95, "shin", 0.), (17.35, 1.2), (21.5, 3.4), (22.95, 99, "dad", 0.)], "s14-summary": [(2.80, 6.27, ("s02-sakhra", 30.62, 33.62))]}
if __name__ == "__main__":
    OUT = {}; T = {n: rd(f"whole/prova-{n}.clean.wav") for n in (2, 4)}
    def raw(k): f = f"audio/orus-{k}-n.wav"; g = f"whole/pieces/{os.path.basename(f)}"; os.path.exists(g) or shutil.copy(f, g); return burst.clean(rd(g), SR)[0]
    for k, ops in OPS.items():
        x = raw(k); lv = rms(x); n = len(x) / SR; R0 = quiet(x, {"s14-summary": 6.5, "s04-kaf": 3.43}.get(k) or [q[0] for q in ops if len(q) == 2][0]); out, seg, ls, p, m = [], [], {}, 0, 0
        for q in ops:
            if len(q) == 2: a = b = quiet(x, q[0]); y = room(x, a, q[1] * SR); w = y[:0]
            else:
                a, b = int(min(q[0], n) * SR), int(min(q[1], n) * SR); w = y = np.zeros(0, np.float32)
                if isinstance(q[2], tuple): z = raw(q[2][0]); y = z[int(q[2][1] * SR):int(q[2][2] * SR)]
                elif q[2]: g, c, v1, rel, e = C[q[2]]; i = int(c * SR); s = np.pad(T[g], (2400, 0))[i + 2400:i + 2400 + int((e + .03) * SR)].copy(); s *= min(1.35, max(.7, lv / rms(s))); s[:200] *= np.linspace(0, 1, 200); s[-900:] *= np.linspace(1, 0, 900); w = room(x, R0, q[3] * SR); y = np.r_[w, s, room(x, R0, (.1 if b < len(x) else .5) * SR)]
            assert a >= p, (k, q); seg.append((p / SR, a / SR, m / SR)); m += a - p
            if len(q) > 3: z = (m + len(w)) / SR; ls[q[2]] = [round(z, 3), round(z + v1, 3), rel and round(z + rel, 3), round(z + e, 3)]
            out += [x[p:a], y]; m += len(y); p = b
        seg.append((p / SR, len(x) / SR, m / SR)); y = np.r_[tuple(out + [x[p:]])].copy(); y[-240:] *= np.linspace(1, 0, 240); wr(f"audio/orus-{k}-n.wav", y); OUT[k] = dict(map=[[round(v, 3) for v in s] for s in seg], letters=ls); print(k, round(len(y) / SR, 2), ls)
    json.dump(OUT, open("voce.json", "w"), indent=1)
