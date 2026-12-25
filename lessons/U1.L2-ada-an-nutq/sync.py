"""the finished file: does the mouth open when the voice begins? sync.py. Takes out/full.mp4: loudness of every frame, and how much the picture of the head changes"""
import subprocess, numpy as np
F = "out/full.mp4"
for name, a, b in (("aa", 92.6, 95.2), ("am", 99.8, 101.8), ("ii", 141.4, 143.6), ("uu", 144.8, 146.8), ("am again", 187.0, 189.0), ("ath", 216.6, 219.4), ("uu again", 233.2, 235.0)):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", F, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", F, "-an", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 270, 480).astype(float)
    n = min(len(v), len(x) // 640); l = 20 * np.log10(np.sqrt((x[:n * 640].reshape(n, 640) ** 2).mean(1)) + 1e-6); d = np.r_[0, np.abs(np.diff(v[:n], axis=0)).mean((1, 2))]
    print(name); print("  t    ", *("%6.2f" % (a + i / 25) for i in range(0, n, 3))); print("  voice", *("%6.0f" % l[i:i + 3].max() for i in range(0, n, 3))); print("  moves", *("%6.2f" % d[i:i + 3].max() for i in range(0, n, 3)))
