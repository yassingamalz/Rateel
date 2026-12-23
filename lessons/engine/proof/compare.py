"""compare.py <folder with the stills of B-flat> : mean difference (0-255) and share of pixels that differ by more than 24, frame by frame"""
import cv2, glob, os, sys, numpy as np
for f in sorted(glob.glob("stills/*.jpg")):
    a, b = cv2.imread(f), cv2.imread(os.path.join(sys.argv[1], os.path.basename(f)))
    if b is not None: d = np.abs(a.astype(float) - b).max(2); print(os.path.basename(f)[:-4], round(float(d.mean()), 2), f"{(d > 24).mean() * 100:.2f}%")
