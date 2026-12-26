"""Do the eighteen sounds of the test really say their letter? ascolta.py <take>   -> spectrogram of every piece (out/spettro-<n>.png) and what Gemini hears, every piece alone, without knowing the answer"""
import base64, json, os, subprocess, sys, urllib.request, numpy as np, cv2; from concurrent.futures import ThreadPoolExecutor as T
L = "قكجشيضلنرطدتصسزظذث"
TXT = {4: "ضضضظظذثضظض", 5: "ضضضظظذثضظض"}
CUT = {4: [(.02, .72), (1.78, 2.64), (3.88, 4.64), (5.92, 6.5), (7.76, 8.58), (9.78, 10.36), (11.5, 11.74), (13.16, 13.78), (14.9, 15.56), (16.58, 17.2)],
       5: [(.02, .44), (1.68, 2.34), (3.66, 4.32), (5.5, 5.96), (7.08, 7.78), (8.94, 9.48), (10.4, 10.64), (11.9, 12.28), (13.26, 13.78), (14.7, 15.12)],
       1: [(.02, .40), (1.36, 1.78), (2.58, 3.0), (3.8, 4.22), (5.02, 5.3), (6.1, 6.46), (7.26, 7.62), (8.36, 8.8), (9.5, 9.88), (10.64, 10.96), (11.76, 12.1), (12.9, 13.32), (14.06, 14.46), (15.26, 15.52), (16.34, 16.74), (17.44, 18.06), (18.58, 19.0), (19.66, 19.82)],
       2: [(.04, .46), (1.64, 2.16), (3.46, 3.96), (5.18, 5.72), (6.62, 7.26), (8.24, 8.76), (9.74, 10.32), (11.26, 11.82), (12.7, 13.18), (14.04, 14.38), (15.36, 15.84), (16.74, 17.16), (18.08, 18.44), (19.4, 19.6), (20.74, 21.18), (22.0, 22.46), (23.4, 23.84), (24.7, 25.02)]}
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def hear(a):
    i, w = a; q = f"One Arabic syllable: a hamza with fatha followed by ONE consonant with sukun, said by a Quran teacher. Which consonant is it? Choose among: {' '.join(sorted(L))}. Answer with the letter only, then a second choice."
    b = dict(contents=[dict(parts=[dict(inlineData=dict(mimeType="audio/wav", data=base64.b64encode(w).decode())), dict(text=q)])]); r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try: return "".join(p.get("text", "") for p in json.load(urllib.request.urlopen(r, timeout=120))["candidates"][0]["content"]["parts"]).replace("\n", " ")
    except Exception as e: return repr(e)[:60]
if __name__ == "__main__":
    n = int(sys.argv[1]); x = rd(f"whole/prova-{n}.clean.wav"); R, J = [], []
    for i, (a, b) in enumerate(CUT[n]):
        y = x[max(0, int((a - .06) * 24000)):int((b + .30) * 24000)]; w = subprocess.run("ffmpeg -nostdin -loglevel error -f f32le -ar 24000 -i - -af adelay=300,apad=pad_dur=0.3 -f wav -".split(), input=y.tobytes(), capture_output=True); w = w.stdout or sys.exit(w.stderr.decode()); J.append((i, w))
        z = np.pad(y, (0, max(0, 24000 - len(y))))[:24000]; h = np.hanning(480); s = np.array([20 * np.log10(np.abs(np.fft.rfft(z[k:k + 480] * h)) + 1e-5) for k in range(0, 24000 - 480, 60)]).T[::-1]; m = np.uint8(np.clip((s + 45) / 70, 0, 1) * 255); m = cv2.resize(m, (300, 240)); cv2.putText(m, f"{i + 1}", (250, 24), 0, .8, 255, 2); [cv2.line(m, (int(.1 * k * 300), 232), (int(.1 * k * 300), 239), 255, 1) for k in range(10)]; R.append(m)
    R += [R[0] * 0] * (-len(R) % 6); cv2.imwrite(f"out/spettro-{n}.png", np.vstack([np.hstack(R[k:k + 6]) for k in range(0, len(R), 6)]))
    with T(6) as p: [print(n, TXT.get(n, L)[i], "->", r) for (i, _), r in zip(J, p.map(hear, J))]
