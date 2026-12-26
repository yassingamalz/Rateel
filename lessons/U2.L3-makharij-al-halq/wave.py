"""where every sound of a take begins and ends: wave.py <file> -> runs of sound; level over 550 Hz every 20 ms"""
import subprocess, sys, numpy as np
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
n = len(x) // 320; w = np.hanning(640); q = np.fft.rfftfreq(640, 1 / 16000); X = np.array([np.abs(np.fft.rfft(np.pad(x, 320)[i * 320:i * 320 + 640] * w)) ** 2 for i in range(n)])
hi = 10 * np.log10(X[:, (q > 550) & (q < 3500)].sum(1) + 1e-9); lo = 10 * np.log10(X[:, (q > 80) & (q < 400)].sum(1) + 1e-9); on = np.maximum(hi, lo) > max(hi.max(), lo.max()) - 38; i = 0
while i < n:
    if on[i]:
        j = i
        while j < n and (on[j] or on[j:j + 8].any()): j += 1
        print("%.2f - %.2f" % (i * .02, j * .02)); [print("  %.2f" % (k * .02), "lo", *("%3.0f" % v for v in lo[k:min(k + 10, j)]), " hi", *("%3.0f" % v for v in hi[k:min(k + 10, j)])) for k in range(i, j, 10)]; i = j
    i += 1
