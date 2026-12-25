"""Once, after tts_whole.py and before hear.py: the five letters of the movement test the owner approved (whole/nun-3.clean.wav) take the place of the short ones; time to look and to point. The pieces as they came stay in whole/pieces/"""
import json, os, shutil, subprocess, numpy as np
SR = 24000; rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
os.makedirs("whole/pieces", exist_ok=True); T = rd("whole/nun-3.clean.wav"); A = json.load(open("align.json")); rms = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean())
def level(x): return np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same"))
def quiet(x, t):
    """middle of the silence nearest to t"""
    v = level(x) < 10 ** (-40 / 20); c = np.arange(len(x)); ok = np.convolve(v, np.ones(2400), "same") > 2390; i = c[ok]; i = int(i[np.abs(i - t * SR).argmin()]); assert abs(i / SR - t) < .5, (t, i / SR); return i
def room(x, i, n): e = x[max(0, i - 900):i + 900]; return np.resize(np.r_[e, e[::-1]], n)
# piece: [(from, to, letter from, letter to)] a letter in place of another; [(second, seconds)] silence put in
SWAP = {"s03-jawf": (10.62, 11.32, .02, .92), "s04-halq": (13.50, 13.96, 2.04, 2.90), "s05-lisan": (13.74, 14.16, 4.18, 4.94), "s06-shafatan": (15.18, 15.64, 6.04, 6.86), "s08-khayshum": (11.24, 11.66, 8.20, 9.10)}
PAUSE = {"s01-intro": [(4.10, .5), (7.90, .5)], "s02-five": [(7.62, .3)], "s03-jawf": [(11.32, 1.6)], "s07-waw": [(12.80, .5), (18.95, .9)], "s08-khayshum": [(11.80, 1.5), (25.6, .5)], "s10-anta": [(5.2, .5), (6.95, 3.0), (8.95, 3.0), (10.9, 3.0), (12.75, 3.0)]}
for k in sorted(set(SWAP) | set(PAUSE)):
    f = f"audio/orus-{k}-n.wav"; g = f"whole/pieces/{os.path.basename(f)}"; os.path.exists(g) or shutil.copy(f, g); x = rd(g); cuts = []
    for t, d in PAUSE.get(k, []): i = quiet(x, t); cuts.append((i, i, room(x, i, int(d * SR))))
    if k in SWAP:
        a, b, c, d = SWAP[k]; y = T[int(c * SR):int(d * SR)].copy(); y *= min(1.35, max(.75, rms(x) / rms(y))); n = 360; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); cuts.append((int(a * SR), min(len(x), int(b * SR)), np.r_[y, room(x, quiet(x, a), 2400)]))
    o, p = [], 0
    for a, b, y in sorted(cuts, key=lambda q: q[0]): assert a >= p; o += [x[p:a], y]; p = b
    x = np.r_[tuple(o + [x[p:]])]; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True); print(k, round(len(x) / SR, 2), "silences at", [round(q[0] / SR, 2) for q in cuts])
