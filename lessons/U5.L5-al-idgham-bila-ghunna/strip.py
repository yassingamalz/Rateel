"""strip.py <name> <from> <to> [per second = 8] ... : strips of frames, to look at the movement (stills/strip-<name>.jpg). Runs on 4 cores."""
import sys, os
sys.path[:0] = [os.getcwd(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../engine")]
import cv2, numpy as np
from multiprocessing import Pool
def one(t):
    global E
    if "E" not in globals(): import core as E; E.load(); cv2.setNumThreads(1)
    f = cv2.resize(E.frame(t), (384, 216), interpolation=cv2.INTER_AREA); cv2.putText(f, f"{t:.2f}", (6, 210), 0, .45, (255, 255, 255), 1, cv2.LINE_AA); return f
if __name__ == "__main__":
    a = sys.argv[1:]; J = [(a[i], np.arange(float(a[i + 1]), float(a[i + 2]), 1 / float(a[i + 3]))) for i in range(0, len(a), 4)]; os.makedirs("stills", exist_ok=True)
    with Pool(4) as p: F = p.map(one, [float(t) for _, T in J for t in T], chunksize=4)
    k = 0
    for n, T in J:
        im = F[k:k + len(T)]; k += len(T)
        while len(im) % 5: im.append(im[0] * 0)
        cv2.imwrite(f"stills/strip-{n}.jpg", np.vstack([np.hstack(im[j:j + 5]) for j in range(0, len(im), 5)]), [1, 85]); print(n, len(T), flush=True)
