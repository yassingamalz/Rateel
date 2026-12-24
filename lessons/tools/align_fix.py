"""After tools/align.py: a word that comes after a pause is marked up to .6 s too early (the recogniser counts the silence as part of it).
Here a start that falls in a silence is moved to where the sound really begins. Run once, from this folder."""
import json, subprocess, numpy as np
A = json.load(open("align.json")); n = 0
for k, v in A.items():
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"audio/{k}.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    r = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, "same"))[::160]; q = r > .035 * np.percentile(r, 95)          # 10 ms steps: is there sound?
    for w in v["words"]:
        i, e = int(w[1] * 100), int(w[2] * 100); z = [j for j in range(i, i + 13) if not q[j:j + 8].any()]   # only a silence at the very beginning (the closure of a ta or a qaf inside a word is not a pause)
        if not z or w[1] == 0: continue
        s = z[0]
        while s < len(q) and not q[s]: s += 1
        if 6 <= s - i and s < e - 12: print(k[5:], w[0], w[1], "->", round(s / 100, 2)); w[1] = round(s / 100, 2); n += 1
json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0); print(n, "moved")
