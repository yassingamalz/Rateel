"""the mouth of the lesson in numbers, frame by frame on the painted head: check.py. Jumps, tongue inside palate or wall, contacts at the second of the letters, nose shut in every vowel and madd"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]
import numpy as np, organs as O, headpaint as P; from scipy.spatial import cKDTree as K; from multiprocessing import Pool
import core as E, moto as M
A0, A1 = 41, 297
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
    f = E.load().pose_; r = G["REC"]
    for n, z, k in (("ayn", G["AYN"], 2), ("qaf", G["QAF"], 0), ("ba", G["BA"], 9), ("waw", G["WA"], 9), ("nun", G["NUN"], 1), ("nun held", G["NU2"], 1), ("rec qaf", r + .43, 0), ("rec ba", r + 2.546, 9), ("rec bb", r + 3.21, 9), ("rec bb opens", r + 3.72, 9), ("rec nn", r + 4.0, 1), ("rec aa", r + 4.94, 1)):
        i0 = round(z * 25); print("%-13s %.2f |" % (n, z), *("%s%.2f:%.1f" % ("*" if i == i0 else "", i / 25, M.lips(f(i / 25)) if k == 9 else M.dist(f(i / 25))[k]) for i in range(i0 - 5, i0 + 6)))
    nose = R[:, 3] > .05; seg = [list(t[nose])[0]] if nose.any() else []; ts = t[nose]; print("voice in the nose:", [(round(float(x[0]), 2), round(float(x[-1]), 2)) for x in np.split(ts, np.where(np.diff(ts) > .06)[0] + 1)] if len(ts) else None, "| noon at", round(G["NUN"], 2), round(G["NU2"], 2), "rec", round(r + 4.0, 2), "-", round(r + 4.94, 2))
