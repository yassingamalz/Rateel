"""Still sheet of the eighteen letters of the tongue beside the book (ORGANS.md, check 1).   tavola.py [folder with the pages of the book as p-09.png .. p-26.png]  -> out/tavola.jpg, and the measures on the painting"""
import sys; sys.path[:0] = ["../engine"]
import cv2, numpy as np, organs as O, headpaint as P; from scipy.spatial import cKDTree as K; from multiprocessing import get_context
F = np.float32; S = 5.5
# pose, letter for the file, page of the PDF and where its drawing stands on it (60 dpi: x0, y0, x1, y1)
B = (72, 122, 390, 462); LL = [("qaf", 9), ("kaf", 10), ("jim", 11), ("shin", 12), ("yal", 13), ("dad", 15), ("lami", 17), ("noon", 20), ("ra", 21), ("tah", 24), ("daal", 24), ("taa", 24), ("sad", 25), ("seen", 25), ("zay", 25), ("zah", 26), ("thal", 26), ("tha", 26)]
G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20)
def one(a):
    cv2.setNumThreads(1); n, pg = a; p = O.pose(n); o = np.full((1080, 1920, 3), (.27, .27, .05), F); P.head(o, 803, 441, S, p, 0.); q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8)
    d, i = K(G).query(T); j = d.argmin(); dv, _ = K(v[v[:, 1] > 335]).query(T); e = np.array(P.TOOTH); f = np.hypot(*(T - e).T); w = P.spin(np.array([(823, 541)]), q["jaw"])[0]; lo = np.hypot(*(T - w).T)
    ins = max((np.interp(x, G[:, 0], G[:, 1]) - y) / 5.5 for x, y in T if 836 < x < 1098)
    return n, "%-5s hard palate %.1f mm at x %4d | soft palate %.1f at x %4d | upper tooth edge %.1f | lower tooth edge %.1f | inside palate %.1f" % (n, d[j] / 5.5, T[j][0], dv.min() / 5.5, T[dv.argmin()][0], f.min() / 5.5, lo.min() / 5.5, ins), np.uint8(o[60:1060, 640:1420].clip(0, 1) * 255)
if __name__ == "__main__":
    with get_context("spawn").Pool(4) as p: R = p.map(one, LL, 1)
    [print(r[1]) for r in R]; c = [cv2.resize(r[2], None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA) for r in R]
    [cv2.putText(i, r[0], (8, 24), 0, .8, (255, 255, 255), 2) for i, r in zip(c, R)]; cv2.imwrite("out/tavola.jpg", np.vstack([np.hstack(c[k:k + 6]) for k in (0, 6, 12)]), [1, 90])
