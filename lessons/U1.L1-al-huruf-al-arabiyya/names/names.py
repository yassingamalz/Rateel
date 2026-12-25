"""second round of the voice (2026-12-25): the sentences on the names. Two takes of seven pieces made with tts_whole.py (folders a/ and b/ given); s05 from b, the others from a.
The abjad words stay the take already chosen by ear (s12-abjad), cut in two around the map. names.py <folder a> <folder b>; once, after voice.py and put.py"""
import json, shutil, subprocess, sys, numpy as np
sys.path.insert(0, "../tools"); import burst
SR = 24000; A = json.load(open("align.json")); a, b = sys.argv[1:3]
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def wr(f, x):
    n = int(.012 * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
def pauses(x, th=-42., m=18):
    v = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")[::240]) + 1e-9) < th; r, s = [], None
    for n, q in enumerate(list(v) + [False]):
        if q and s is None: s = n
        elif not q and s is not None: r += [(s / 100, n / 100)] * (n - s >= m); s = None
    return r
def put(k, x, W):
    x, z = burst.clean(x, SR); z and print(k, "burst out", z); W = [[w, round(p, 2), round(min(q, len(x) / SR), 2)] for w, p, q in W]
    for p, q in pauses(x):
        for i, w in enumerate(W):
            if w[1] < q - .04 and w[2] > q + .05 and i: print(k, w[0], w[1], "->", q); w[1] = q; W[i - 1][2] = min(W[i - 1][2], p); break
    wr(f"audio/orus-{k}-n.wav", x); A[f"orus-{k}-n"] = dict(dur=round(len(x) / SR, 3), words=W); print(k, round(len(x) / SR, 2))
Ta, Tb = json.load(open(a + "/align.json")), json.load(open(b + "/align.json"))
for k in ("s03-order", "s11-abjad", "s12m-peoples", "s13-shatibi", "s13j-jazari", "s13h-hafs"):
    W = Ta[f"orus-{k}-n"]["words"]; k == "s11-abjad" and W.insert(0, ["وأما", 0., W[0][1]]); put(k, rd(f"{a}/audio/orus-{k}-n.wav"), W)
y = rd(b + "/whole/gemini-3.8-flash-tts-0.clean.wav"); t0 = 15.53; x = y[int(t0 * SR):int(30.12 * SR)]; W = Tb["orus-s05-hamza-alif-n"]["words"]; d = 16.95 - t0; first = W[0][1]
put("s05-hamza-alif", x, [["تنبيه", 0., .52]] + [[w, p + d - first, q + d - first] for w, p, q in W])
if "orus-s12-abjad-n" in A:
    x, W = rd("audio/orus-s12-abjad-n.wav"), A.pop("orus-s12-abjad-n")["words"]; i, j = [[n for n, w in enumerate(W) if w[0] == q][0] for q in ("فتبدأ", "فعند")]
    c0, c1 = 2.62, 13.95; put("s12-words", x[int(c0 * SR):int(c1 * SR)], [[w, max(0., p - c0), q - c0] for w, p, q in W[i:j]]); c1 = 14.22; put("s12f-orders", x[int(c1 * SR):], [[w, max(0., p - c1), q - c1] for w, p, q in W[j:]])
json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0)
