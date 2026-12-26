"""the mouth of the lesson in numbers, frame by frame on the painted head: check.py. Jumps, parts through each other, distances at the second of every letter, voice in the nose"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]
import cv2, numpy as np, organs as O, headpaint as P, moto as M, core as E; from multiprocessing import Pool
def row(f, t):
    p = f(t); q = P.place(p); T = O.curve(q["T"], True, 8); a = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; m = len(P.VTOP); v = np.vstack([q["v1"][:m], q["v1"][m:][::-1]]).astype(np.float32); ins = max(cv2.pointPolygonTest(v, (float(x), float(y)), True) for x, y in T[::4])
    return (t, (np.interp(a[:, 0], M.G[:, 0], M.G[:, 1]) - a[:, 1]).max() / 5.5, (T[:, 0] - M.wall(T[:, 1])).max() / 5.5, ins / 5.5, (q["e1"][:, 0] - M.wall(q["e1"][:, 1])).max() / 5.5, O.way(p)[0][1] * p["voice"], p["folds"], *np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]).ravel())
def run(a): f = E.load().pose_; return np.array([row(f, i / 25) for i in a])
if __name__ == "__main__":
    L = E.load(); I = [i for a, b in L.HEAD_ for i in range(int(a * 25), int(b * 25) + 1)]
    with Pool(4) as p: R = np.vstack(p.map(run, np.array_split(I, 16), 1))
    t = R[:, 0]; print("frames", len(R), "| deepest through (mm, >0): palate %.1f, back wall %.1f, soft palate %.1f, epiglottis in wall %.1f | voice in the nose at most %.3f" % tuple(R[:, k].max() for k in range(1, 6)))
    Q = R[:, 7:].reshape(len(R), -1, 2); v = np.hypot(*np.moveaxis(np.diff(Q, axis=0), 2, 0)).max(1) / 5.5; v[np.diff(t) > .05] = 0; print("fastest mm a frame:", [(round(float(t[j]), 2), round(float(v[j]), 1)) for j in np.argsort(-v)[:24:3]])
    for n, (a, b, c) in sorted(L.Z_.items(), key=lambda q: q[1]):
        z = (b + c) / 2 + .05; p = L.pose_(z); print("%-6s %.2f  tongue-soft palate %.1f  epiglottis-wall %.1f  tongue-wall %.1f mm | folds %.2f voice %.2f" % (n, z, *M.dist(p), p["folds"], p["voice"]))
