"""the finished voice: words that come after a pause begin where the sound begins; breath in the closing. Once after tts_whole.py (raw/ keeps the pieces as they were cut)"""
import json, os, shutil, subprocess, sys, numpy as np
sys.path.insert(0, "../tools"); import burst
SR = 24000; os.makedirs("raw", exist_ok=True); os.path.exists("raw/align0.json") or shutil.copy("align.json", "raw/align0.json"); A = json.load(open("raw/align0.json"))
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
wr = lambda f, x: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
bare = lambda w: "".join(c for c in w if "\u0621" <= c <= "\u064a").replace("أ", "ا")
def pauses(x, th=-42.):
    v = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")[::240]) + 1e-9) < th; r, a = [], None
    for n, q in enumerate(list(v) + [False]):
        if q and a is None: a = n
        elif not q and a is not None: r += [(a / 100, n / 100)] * (n - a >= 18); a = None
    return r
for k in A:
    os.path.exists(f"raw/{k}.wav") or shutil.copy(f"audio/{k}.wav", f"raw/{k}.wav"); x = rd(f"raw/{k}.wav"); W = A[k]["words"]; PS = pauses(x)
    for a, b in PS:
        for i, w in enumerate(W):
            if w[1] < b - .04 and w[2] > b + .05 and i: print(k, w[0], w[1], "->", b); w[1] = b; W[i - 1][2] = min(W[i - 1][2], a); break
    if "summary" not in k: shutil.copy(f"raw/{k}.wav", f"audio/{k}.wav"); continue
    cuts = []
    for w, d in (("اولا", .5), ("ثانيا", .9), ("ثالثا", .9), ("رابعا", .9), ("بارك", 3.)):   # in the MIDDLE of a real silence
        i = [j for j, q in enumerate(W) if bare(q[0]) == w][0]; a, b = max((p for p in PS if abs((p[0] + p[1]) / 2 - W[i][1]) < .9), key=lambda p: p[1] - p[0]); assert b - a >= .25, (w, a, b); c = int((a + b) / 2 * SR); W[i][1] = b; cuts.append((c, d, i)); print(w, "silence", a, b)
    e = np.sqrt(np.convolve(x ** 2, np.ones(1200) / 1200, "same")); q = min(((e[i:i + 4800].max(), i) for i in range(0, len(x) - 4800, 480)))[1]; room = x[q:q + 4800]; room = np.concatenate([room, room[::-1]]); out, p = [], 0
    for c, d, i in cuts:
        out += [x[p:c], np.resize(room, int(d * SR))]; p = c
        for w in W[i:]: w[1] = round(w[1] + d, 2); w[2] = round(w[2] + d, 2)
    x = np.concatenate(out + [x[p:]]); y, b = burst.clean(x, SR); b and print(k, "burst taken out", b); x = np.concatenate([y, np.zeros(len(x) - len(y), np.float32)]);   # the same length: the pictures stay as they are
    wr(f"audio/{k}.wav", x); A[k]["dur"] = round(len(x) / SR, 3); print(k, A[k]["dur"])
json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0)
