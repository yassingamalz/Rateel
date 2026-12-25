"""the finished voice: light cleaning (the same for all), breath in the closing (recap.py). Once, from whole takes: voice.py (raw/ keeps the takes as they were cut, align0.json their words)"""
import json, os, shutil, subprocess, numpy as np
SR = 24000;
os.path.exists("raw/align0.json") or shutil.copy("align.json", "raw/align0.json"); A = json.load(open("raw/align0.json")); os.makedirs("raw", exist_ok=True)
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
wr = lambda f, x: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
A["orus-s10-tazyini-n"]["words"] = [w for w in A["orus-s10-tazyini-n"]["words"] if w[0].strip("،.") not in ("اشتركوا", "القناة")]; W = A["orus-s10-tazyini-n"]["words"]; W[-1][0] == "في" and W.pop()   # whisper adds «subscribe to the channel» on a silence
RT = {"orus-s04-khafi-n": ("rt", "orus-r1-n"), "orus-s14-mawazin-n": ("rt2", "orus-q1-n"), "orus-s16-summary-n": ("rt", "orus-r5-n")}   # said again (stop on «المدّ», «الغنّات», «المخارج»)
for k, (d, q) in RT.items(): A[k] = json.load(open(f"{d}/align.json"))[q]; shutil.copy(f"{d}/audio/{q}.wav", f"raw/{k}.wav")
for k in A:
    if not os.path.exists(f"raw/{k}.wav"): shutil.copy(f"audio/{k}.wav", f"raw/{k}.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"raw/{k}.wav", "-af", "afftdn=nr=8:nf=-45", f"audio/{k}.wav"], check=True)
k = "orus-s16-summary-n"; x = rd(f"audio/{k}.wav"); W = A[k]["words"]; e = np.sqrt(np.convolve(x ** 2, np.ones(1200) / 1200, "same"))
bare = lambda w: "".join(c for c in w if "\u0621" <= c <= "\u064a").replace("أ", "ا")
def pauses(x, th=-42.):
    """the real silences of the voice, seconds"""
    v = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")[::240]) + 1e-9) < th; r, a = [], None
    for n, q in enumerate(list(v) + [False]):
        if q and a is None: a = n
        elif not q and a is not None: r += [(a / 100, n / 100)] * (n - a >= 18); a = None
    return r
cuts, PS = [], pauses(x)
for w, d in (("اولا", .5), ("ثانيا", .9), ("ثالثا", .9), ("رابعا", .9), ("بارك", 3.)):   # breath goes in the MIDDLE of a real silence, never at a time taken from align.json alone (it opened a hole inside «التحسين», owner 2026-12-24)
    i = [j for j, q in enumerate(W) if bare(q[0]) == w][0]; a, b = max((p for p in PS if abs((p[0] + p[1]) / 2 - W[i][1]) < .75), key=lambda p: p[1] - p[0]); assert b - a >= .28, (w, a, b); c = int((a + b) / 2 * SR); W[i][1] = b; W[i - 1][2] = min(W[i - 1][2], a); cuts.append((c, d, i)); print(w, "silence", a, b)
q = min(((e[i:i + 4800].max(), i) for i in range(0, len(x) - 4800, 480)))[1]; room = x[q:q + 4800]; room = np.concatenate([room, room[::-1]]); out, p = [], 0
for c, d, i in cuts:
    out += [x[p:c], np.resize(room, int(d * SR))]; p = c
    for w in W[i:]: w[1] = round(w[1] + d, 2); w[2] = round(w[2] + d, 2)
x = np.concatenate(out + [x[p:]]); wr(f"audio/{k}.wav", x); A[k]["dur"] = round(len(x) / SR, 3); json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0); print(A[k]["dur"])
