"""Still sheet of the eighteen letters of the tongue beside the book (ORGANS.md, check 1).   tavola.py [folder with the pages of the book as p-09.png .. p-26.png]  -> out/tavola.jpg, and the measures on the painting"""
import sys; sys.path[:0] = ["../engine"]
import cv2, numpy as np, organs as O, headpaint as P; from scipy.spatial import cKDTree as K; from multiprocessing import get_context
F = np.float32; S = 5.5
# pose, letter for the file, page of the PDF and where its drawing stands on it (60 dpi: x0, y0, x1, y1)
B = (72, 122, 390, 462); LL = [("qaf", 9, B), ("kaf", 10, B), ("jim", 11, B), ("shin", 12, B), ("yal", 13, B), ("dad", 15, B), ("lami", 17, (349, 122, 667, 462)), ("noon", 20, B), ("ra", 21, B), ("tah", 24, (368, 122, 620, 389)), ("daal", 24, (108, 122, 360, 389)), ("taa", 24, (108, 122, 360, 389)), ("sad", 25, (369, 122, 613, 350)), ("seen", 25, (117, 122, 361, 350)), ("zay", 25, (117, 122, 361, 350)), ("zah", 26, (384, 131, 628, 382)), ("thal", 26, (105, 131, 349, 382)), ("tha", 26, (105, 131, 349, 382))]
G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20)
def one(a):
    cv2.setNumThreads(1); n, pg, bx = a; p = O.pose(n); o = np.full((1080, 1920, 3), (.27, .27, .05), F); P.head(o, 803, 441, S, p, 0.); q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8)
    d, i = K(G).query(T); j = d.argmin(); dv, _ = K(v[v[:, 1] > 335]).query(T); e = np.array(P.TOOTH); f = np.hypot(*(T - e).T); w = P.spin(np.array([(823, 541)]), q["jaw"])[0]; lo = np.hypot(*(T - w).T)
    ins = max((np.interp(x, G[:, 0], G[:, 1]) - y) / 5.5 for x, y in T if 836 < x < 1098)
    return n, "%-5s hard palate %.1f mm at x %4d | soft palate %.1f at x %4d | upper tooth edge %.1f | lower tooth edge %.1f | inside palate %.1f" % (n, d[j] / 5.5, T[j][0], dv.min() / 5.5, T[dv.argmin()][0], f.min() / 5.5, lo.min() / 5.5, ins), np.uint8(o[60:1060, 640:1420].clip(0, 1) * 255)
if __name__ == "__main__":
    with get_context("spawn").Pool(4) as p: R = p.map(one, LL, 1)
    [print(r[1]) for r in R]; HB, HO, C = 430, 430, []
    for (n, pg, b), r in zip(LL, R):
        k = cv2.imread(f"{sys.argv[1]}/q-{pg:02d}.png"); q = k.shape[1] / 702.; k = k[int(b[1] * q):int(b[3] * q), int(b[0] * q):int(b[2] * q)]; k = cv2.resize(k, (int(k.shape[1] * HB / k.shape[0]), HB), interpolation=cv2.INTER_AREA); m = cv2.resize(r[2], None, fx=HO / 1000, fy=HO / 1000, interpolation=cv2.INTER_AREA)
        c = np.full((HB + 20, 980, 3), (62, 66, 12), np.uint8); c[10:10 + HO, 150:150 + m.shape[1]] = m; x = 520 + (450 - min(450, k.shape[1])) // 2; k = k[:, :450]; c[10:10 + HB, x:x + k.shape[1]] = k
        g = cv2.imread(f"txt/l_{n}.png", -1); g = (g[..., 3] if g.shape[2] == 4 else g[..., 0]).astype(F) / 255; ys, xs = np.where(g > .2); g = cv2.resize(g[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA); h, w = g.shape; y0, x0 = 225 - h // 2, 75 - w // 2; v = c[y0:y0 + h, max(0, x0):max(0, x0) + w]; g = g[:, :v.shape[1], None]; v[:] = np.uint8(v * (1 - g) + g * (124, 215, 255)); C.append(c)
    cv2.imwrite("out/tavola-insegnante.jpg", np.vstack([np.hstack(C[k:k + 2]) for k in range(0, 18, 2)]), [1, 88])
