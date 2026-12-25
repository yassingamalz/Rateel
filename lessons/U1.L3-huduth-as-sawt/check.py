"""the mouth of the lesson in numbers, frame by frame on the painted head: check.py. Jumps of any part, tongue inside palate, tooth or wall, what the poses touch, voice and mouth together"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]
import json, numpy as np, organs as O, headpaint as P; from scipy.spatial import cKDTree as K; from multiprocessing import Pool
import core as E
def run(a):
    k, n = a; L = E.load(); f = L.pose_; R = []
    G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
    for i in range(int(90 * 25) + k * (int(302 * 25) - 2250) // n, 2250 + (k + 1) * (int(302 * 25) - 2250) // n + 1):
        t = i / 25; p = f(t); q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 6); X = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; ins = (np.interp(X[:, 0], G[:, 0], G[:, 1]) - X[:, 1]).max() if len(X) else -99
        R.append((t, ins / 5.5, (T[:, 0] - wall(T[:, 1])).max() / 5.5, K(T).query(v)[0].min() / 5.5, *np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]).ravel()))
    return np.array(R)
if __name__ == "__main__":
    with Pool(4) as p: B = p.map(run, [(k, 4) for k in range(4)])
    R = np.vstack([b if i == 0 else b[1:] for i, b in enumerate(B)]); t = R[:, 0]; M = R[:, 4:].reshape(len(R), -1, 2); v = np.hypot(*np.moveaxis(np.diff(M, axis=0), 2, 0)).max(1) / 5.5; a = np.abs(np.diff(v))
    print("tongue inside the palate: %.1f mm at %.2f | inside the back wall: %.1f mm at %.2f" % (R[:, 1].max(), t[R[:, 1].argmax()], R[:, 2].max(), t[R[:, 2].argmax()]))
    for j in np.argsort(-v)[:200:25]: print("fast: %.2f s %.1f mm a frame" % (t[j], v[j]))
    print("sudden change of speed:", [(round(float(t[j]), 2), round(float(a[j]), 1)) for j in np.argsort(-a)[:8]])
