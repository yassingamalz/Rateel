"""stills on numbered sheets of 12: guarda.py [from] [to] -> out/g0.jpg ..."""
import cv2, glob, sys, numpy as np
a, b = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0, 1e9); f = [x for x in sorted(glob.glob("stills/*.jpg")) if a <= float(x[7:-4]) <= b]
for k in range(0, len(f), 12):
    im = [cv2.resize(cv2.imread(x), (660, 371), interpolation=cv2.INTER_AREA) for x in f[k:k + 12]]; [cv2.putText(i, x[7:-4], (8, 362), 0, .6, (255, 255, 255), 2) for i, x in zip(im, f[k:])]; im += [im[0] * 0] * (-len(im) % 3); cv2.imwrite(f"out/g{k // 12}.jpg", np.vstack([np.hstack(im[j:j + 3]) for j in range(0, len(im), 3)]))
print(len(f))
