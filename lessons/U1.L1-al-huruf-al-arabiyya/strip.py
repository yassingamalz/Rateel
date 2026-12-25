"""strip.py <out.jpg> <columns> <seconds...>: frames side by side, drawn by 4 processes"""
import subprocess, sys, cv2, numpy as np
o, n, T = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3:]]
ps = [subprocess.Popen([sys.executable, "../engine/run.py", "still", *map(str, T[i::4])], stderr=subprocess.PIPE, text=True) for i in range(4) if T[i::4]]
for p in ps:
    e = p.communicate()[1]
    if p.returncode: print(e[-1500:])
im = []
for t in T:
    a = cv2.imread(f"stills/{t:06.2f}.jpg"); a = np.zeros((540, 960, 3), np.uint8) if a is None else a; cv2.putText(a, f"{t:.1f}", (870, 530), 0, .7, (255, 255, 255), 2); im.append(cv2.resize(a, (1920 // n, 1080 // n), interpolation=cv2.INTER_AREA))
while len(im) % n: im.append(im[0] * 0)
cv2.imwrite(o, np.vstack([np.hstack(im[j:j + n]) for j in range(0, len(im), n)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
