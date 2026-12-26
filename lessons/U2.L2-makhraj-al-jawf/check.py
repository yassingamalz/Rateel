"""the mouth of the lesson in numbers, frame by frame on the painted head: check.py. Jumps, tongue inside palate or wall, contacts at the second of the letters, nose shut in every vowel and madd"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]
import numpy as np, organs as O, headpaint as P; from scipy.spatial import cKDTree as K; from multiprocessing import Pool
import core as E, moto as M
A0, A1 = 57, 316
def run(a):
    k, n = a; L = E.load(); f = L.pose_; R = []
    for i in range(A0 * 25 + k * (A1 - A0) * 25 // n, A0 * 25 + (k + 1) * (A1 - A0) * 25 // n + 1):
        t = i / 25; p = f(t); q = P.place(p); T = O.curve(q["T"], True, 8); X = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; ins = (np.interp(X[:, 0], M.G[:, 0], M.G[:, 1]) - X[:, 1]).max() if len(X) else -99
        R.append((t, ins / 5.5, (T[:, 0] - M.wall(T[:, 1])).max() / 5.5, O.way(p)[0][1] * p["voice"], *np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]).ravel()))
    return np.array(R), (L.G_, L.HEARD_) if k == 0 else None
if __name__ == "__main__":
    with Pool(4) as p: B = p.map(run, [(k, 4) for k in range(4)])
    R = np.vstack([b[0] if i == 0 else b[0][1:] for i, b in enumerate(B)]); G, HE = B[0][1]; t = R[:, 0]; Q = R[:, 4:].reshape(len(R), -1, 2); v = np.hypot(*np.moveaxis(np.diff(Q, axis=0), 2, 0)).max(1) / 5.5; a = np.abs(np.diff(v))
    print("tongue inside the palate: %.1f mm at %.2f | inside the back wall: %.1f mm at %.2f" % (R[:, 1].max(), t[R[:, 1].argmax()], R[:, 2].max(), t[R[:, 2].argmax()]))
    print("fastest:", [(round(float(t[j]), 2), round(float(v[j]), 1)) for j in np.argsort(-v)[:160:12]]); print("sudden change of speed:", [(round(float(t[j]), 2), round(float(a[j]), 1)) for j in np.argsort(-a)[:8]])
    f = E.load().pose_; NA = ["bone", "tip", "mid", "back"]
    from headpaint import place
    def gap(p, x0, x1): q = place(p); T = O.curve(q["T"], True, 8); X = T[(T[:, 0] > x0) & (T[:, 0] < x1)]; return (X[:, 1] - np.interp(X[:, 0], M.G[:, 0], M.G[:, 1])).min() / 5.5
    for n, z in [(k, v) for k, v in G.items() if k not in ("RA", "RB")] + [("rec1 " + k, G["RA"] + x) for k, x in (("yy", .62), ("aa", .95), ("k", 1.18), ("n", 1.39), ("ba", 1.78), ("dal", 2.01), ("yy", 2.72), ("k", 3.31), ("n", 3.56), ("t", 3.95), ("ii", 5.0))] + [("rec2 " + k, G["RB"] + x) for k, x in (("ll", 1.), ("ii", 2.), ("w", 2.7), ("w", 3.58), ("f", 4.39), ("ii", 4.8), ("s", 5.22), ("d", 5.6), ("uu", 6.), ("nn", 7.), ("aa", 8.5))]:
        p = f(z); print("%-10s %6.2f  tongue-palate %4.1f mm  lips %5.1f  nose %.2f" % (n, z, gap(p, 836, 1098), M.lips(p), O.way(p)[0][1] * p["voice"]))
    nose = R[:, 3] > .05; ts = t[nose]; print("voice in the nose:", [(round(float(x[0] - (G["RA"] if x[0] < G["RB"] else G["RB"])), 2), round(float(x[-1] - (G["RA"] if x[0] < G["RB"] else G["RB"])), 2)) for x in np.split(ts, np.where(np.diff(ts) > .06)[0] + 1)] if len(ts) else None, "(file seconds; n 1.36-1.42, 3.56-3.60, 5.80-5.95 | nn 6.70-7.76)")
