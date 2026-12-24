"""snd.py: the whole sound track without the pictures (out/a.wav); a voice file that is not there yet is left silent. Prints the list, the loudest point and the seconds that are too quiet."""
import os, sys, subprocess, numpy as np
sys.path[:0] = [os.getcwd(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../engine")]
import core as E
E.load(); os.makedirs("out", exist_ok=True); os.makedirs("clips", exist_ok=True); E.AU.sort(key=lambda a: a[0]); miss = [a for a in E.AU if not os.path.exists(E.path(a[1]))]; E.AU[:] = [a for a in E.AU if a not in miss]
print("not there yet:", [a[1] for a in miss]); print(" ".join(f"{t:.1f}:{os.path.basename(a)[:-4]}({g})" for t, a, g, _ in E.AU if "voice" != g))
run = subprocess.run; subprocess.run = lambda c, **k: run(c, **k) if c[-1] == "out/a.wav" else None; E.assemble(0); subprocess.run = run
x = np.frombuffer(run(["ffmpeg", "-loglevel", "error", "-i", "out/a.wav", "-af", "pan=mono|c0=c0", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
db = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9); r = np.array([db(x[i:i + 16000]) for i in range(0, len(x) - 16000, 16000)])
print("seconds", len(x) / 16000, "peak dB", round(20 * np.log10(np.abs(x).max()), 2), "| quiet seconds (< -55 dB):", [i for i, v in enumerate(r) if v < -55], "| bed", round(float(np.percentile(r, 5)), 1), "speech", round(float(np.percentile(r, 80)), 1))
