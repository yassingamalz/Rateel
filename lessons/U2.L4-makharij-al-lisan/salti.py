"""flashes: the finished film, every frame against the one before; a peak much above its neighbours is a thing that appears in one frame"""
import cv2, numpy as np, subprocess
v = np.frombuffer(subprocess.run("ffmpeg -nostdin -loglevel error -i out/full.mp4 -vf scale=192:108 -pix_fmt gray -f rawvideo -".split(), capture_output=True).stdout, np.uint8).reshape(-1, 108, 192).astype(np.float32)
d = np.r_[0, np.abs(np.diff(v, axis=0)).mean((1, 2))]; k = np.array([d[i] / (np.median(np.r_[d[max(0, i - 4):i], d[i + 1:i + 5]]) + .15) for i in range(len(d))])
print(len(v), "frames"); [print("%.2f s  change %.2f  times the neighbours %.1f" % (i / 25, d[i], k[i])) for i in sorted(np.argsort(-k)[:14])]
