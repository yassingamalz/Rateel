"""The four sounds of the workshop, made here (no recording): engine/audio/sfx/copper, tear, cord, rasp. Loudest tenth of a second at -20 dB, like the others (tools/sfx.py)"""
import wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; OUT = "../engine/audio/sfx/"; r = np.random.default_rng(8)
def band(a, lo, hi): return sosfilt(butter(2, (lo, hi), "bandpass", fs=SR, output="sos"), a)
def out(n, a, i=.002, o=.12):
    m, k = int(i * SR), int(o * SR); a = a.copy(); a[:m] *= np.linspace(0, 1, m); a[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2; k = SR // 10; e = max(np.sqrt((a[j:j + k] ** 2).mean()) for j in range(0, len(a) - k, k // 4)); a *= .1 / e; p = abs(a).max(); a = a if p < .7 else np.tanh(a / .7) * .7
    w = wave.open(OUT + n + ".wav", "w"); w.setparams((1, 2, SR, 0, "NONE", "")); w.writeframes(np.int16(np.clip(a, -1, 1) * 32767).tobytes()); print(n, round(len(a) / SR, 2))
t = np.arange(int(2.6 * SR)) / SR
# a thick hammered bowl on wood: a few partials that are not in a scale, the high ones die first, each split in two near ones (slow beat); a dull knock at the start
out("copper", sum(a * np.exp(-t / d) * (np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * f * 1.0035 * t + 1.)) for f, a, d in ((412, 1., .75), (1058, .55, .42), (1894, .28, .24), (2890, .14, .13), (4030, .07, .07))) + .9 * band(r.normal(0, 1, len(t)), 200, 1400) * np.exp(-t / .012), o=.5)
t = np.arange(int(.62 * SR)) / SR; g = np.zeros(len(t)); x = np.sort(r.uniform(.01, .55, 210))   # fibres that break one after the other
for q in x: i = int(q * SR); n = min(len(g) - i, 700); g[i:i + n] += r.uniform(.3, 1) * np.exp(-np.arange(n) / r.uniform(40, 160)) * r.normal(0, 1, n)
out("tear", band(g + .16 * r.normal(0, 1, len(t)) * np.sin(np.pi * np.clip(t / .6, 0, 1)), 900, 7500), .01, .1)
t = np.arange(int(1.9 * SR)) / SR; N = int(SR / 147.); b = band(r.normal(0, 1, N * 4), 100, 2500)[-N:]; y = np.zeros(len(t))   # a plucked cord (Karplus and Strong)
for i in range(len(t)): y[i] = b[i % N]; b[i % N] = .996 * .5 * (b[i % N] + b[(i + 1) % N])
out("cord", y, .003, .4)
t = np.arange(int(1.1 * SR)) / SR; out("rasp", band(r.normal(0, 1, len(t)), 1400, 6500) * (np.sin(np.pi * np.clip((t % .55) / .46, 0, 1)) ** .7) * (.72 + .28 * np.sign(np.sin(2 * np.pi * 95 * t))), .02, .1)
