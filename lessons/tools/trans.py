"""trans.py <start> <length>: change between consecutive frames at the start and the end of a camera move (a lone high value = a flash or a jump).
Run it from the folder of the video."""
import sys, os, importlib, numpy as np, cv2
T, d = float(sys.argv[1]), float(sys.argv[2]); sys.argv = ['x']; sys.path.insert(0, os.getcwd())
E = importlib.import_module('mF' if os.path.exists('mF.py') else 'mA'); p = None; o = []
for f in range(round((T - .12) * 25), round((T + d + .2) * 25) + 1):
    if T + .3 < f / 25 < T + d - .2: p = None; continue
    x = cv2.resize(E.frame(f / 25), (480, 270)).astype(float)
    if p is not None: o.append((round(f / 25, 2), round(float(np.abs(x - p).mean()), 2)))
    p = x
print(T, o)
