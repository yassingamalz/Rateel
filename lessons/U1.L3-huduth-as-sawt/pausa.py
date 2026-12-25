"""s01: a breath in the middle of the real silence before «فَمَا»: there the mallet is heard alone. Once, after ../tools/voice_finish.py"""
import json, subprocess, numpy as np
K, D = "orus-s01-intro-n", 1.5; SR = 24000; A = json.load(open("align.json")); W = A[K]["words"]; f = f"audio/{K}.wav"
x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); assert abs(len(x) / SR - A[K]["dur"]) < .02 and A[K]["dur"] < 19.5
i = [j for j, w in enumerate(W) if w[0].startswith("فَمَا")][0]; v = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")) < 10 ** (-42 / 20); c = int(W[i][1] * SR) - 1; a = c - 2400
while not v[a]: a -= 1
b = a
while v[a]: a -= 1
while v[b]: b += 1
print("silence", a / SR, b / SR); assert b - a > .25 * SR; m = (a + b) // 2; e = x[m - 1200:m + 1200]; room = np.r_[e, e[::-1]]; x = np.r_[x[:m], np.resize(room, int(D * SR)), x[m:]]
W[i][1] = b / SR
for w in W[i:]: w[1] = round(w[1] + D, 2); w[2] = round(w[2] + D, 2)
A[K]["dur"] = round(len(x) / SR, 3); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True); json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0); print("sound from", a / SR, "to", b / SR + D, W[i - 1:i + 1])
