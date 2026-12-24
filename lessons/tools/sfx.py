"""The small sounds of things (owner, 2026-12-24): cut, cleaned and brought to one level, from recordings in the public domain (CC0). sfx.py <folder of the originals> -> engine/audio/sfx/*.wav
All of them have their loudest tenth of a second at -20 dB: in a film use volume .25-.6 (always under the voice). List and sources: engine/audio/sfx/README.md"""
import sys, os, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; D = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../engine/audio/sfx")
def rd(f): w = wave.open(f"{D}/{f}.wav"); return np.frombuffer(w.readframes(10**9), np.int16).astype(float) / 32768
def flt(a, lo=0, hi=0): a = sosfilt(butter(2, lo, "highpass", fs=SR, output="sos"), a) if lo else a; return sosfilt(butter(2, hi, "lowpass", fs=SR, output="sos"), a) if hi else a
def env(a, i, o): a = a.copy(); n, m = int(i * SR), int(o * SR); a[:n] *= np.sin(np.linspace(0, np.pi / 2, n)) ** 2; a[-m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2; return a
def out(n, a, i=.01, o=.12, db=-20):
    a = env(a, i, o); k = SR // 10; e = max(np.sqrt((a[j:j + k] ** 2).mean()) for j in range(0, max(1, len(a) - k), k // 4)); a = a * 10 ** (db / 20) / e; p = np.abs(a).max(); a = a if p < .7 else np.tanh(a / .7) * .7
    w = wave.open(f"{OUT}/{n}.wav", "w"); w.setparams((1, 2, SR, 0, "NONE", "")); w.writeframes(np.int16(np.clip(a, -1, 1) * 32767).tobytes()); print(n, round(len(a) / SR, 2))
def cut(f, a, b, lo=80, hi=0): x = rd(f); return flt(x[int(a * SR):int(b * SR)], lo, hi)
out("quill", cut("quill", .45, 3.65, 350, 9000), .03, .15); out("page", cut("page", 0, 1., 150), .01, .2)
s = rd("steps2"); e = np.abs(s); on = [k for k in range(0, len(s) - SR // 2, 480) if e[k:k + 480].max() > .06 and (k == 0 or e[max(0, k - 9600):k].max() < .02)]; print("steps at", [round(k / SR, 2) for k in on])
for j, k in enumerate(on[:4]): out(f"step{j + 1}", flt(s[max(0, k - 200):k + int(.42 * SR)], 90, 5000), .003, .2)
out("fish1", cut("fish2", .75, 1.95, 250), .05, .5); out("fish2", cut("fish2", 3.3, 4.4, 250), .04, .5); out("fish3", cut("fish1", 1.3, 2.3, 250), .05, .5)
out("drop", cut("drop", 0, .8, 150), .003, .3); out("bubbles", cut("bubbles", 0.1, 1.5, 120, 4000), .05, .3)
out("wings", cut("pigeon", .5, 2.4, 200), .1, .5); out("fall", cut("fall", 8, 14.5, 150, 7000), .9, 1.4); out("leaves", cut("leaves", 2.4, 4.2, 200), .3, .5)
out("slide", cut("push", 0, .85, 60, 3500), .05, .15); out("stone", cut("stone", 0, .5, 60, 5000), .002, .15)
out("wind", cut("desert", 2, 8, 90, 3000), 1., 1.6); out("door", cut("doorbig", 3.0, 4.75, 80, 6000), .08, .35); out("latch", cut("doorOpen_1", 0, .5, 80), .003, .2)
r = np.random.default_rng(2)   # the clouds that go: soft air, rising and going away
n = int(1.9 * SR); q = r.normal(0, 1, n); u = np.linspace(0, 1, n); a = flt(q, 220, 700) * np.sin(np.pi * u ** .8) ** 2 + .6 * flt(q, 700, 1900) * np.sin(np.pi * u ** 1.4) ** 3; out("air", a, .2, .5)
n = int(.45 * SR); q = r.normal(0, 1, n); u = np.arange(n) / SR; out("flame", flt(q, 160, 1100) * np.exp(-u * 9) * np.minimum(1, u * 40), .01, .2)   # a lamp that lights up
