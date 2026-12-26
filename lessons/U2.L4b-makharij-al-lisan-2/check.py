"""the mouth of the lesson in numbers, frame by frame on the painted head (moto.py check is the test): check.py. Jumps, parts through each other, distances at every letter, voice in the nose; the large head and the three windows"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]
import cv2, numpy as np, organs as O, headpaint as P, moto as M, core as E; from multiprocessing import get_context
_L = []
def row(a):
    if not _L: cv2.setNumThreads(1); _L.append(E.load())
    w, i = a; L = _L[0]; t = i / 25; p = L.pose_(t) if w == "head" else L.posew_(w, t); q = P.place(p); T = O.curve(q["T"], True, 8); a = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; m = len(P.VTOP); v = np.vstack([q["v1"][:m], q["v1"][m:][::-1]]).astype(np.float32)
    return t, (np.interp(a[:, 0], M.G[:, 0], M.G[:, 1]) - a[:, 1]).max() / 5.5, (T[:, 0] - M.wall(T[:, 1])).max() / 5.5, max(cv2.pointPolygonTest(v, (float(x), float(y)), True) for x, y in T[::4]) / 5.5, O.way(p)[0][1] * p["voice"], np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]])
if __name__ == "__main__":
    L = E.load(); J = [("head", i) for a, b in L.HEAD_ for i in range(int(a * 25), int(b * 25) + 1)] + [(w, i) for w in ("jim", "shin", "yal") for i in range(int(L.WIN_[0] * 25), int(L.WIN_[1] * 25) + 1)]
    with get_context("spawn").Pool(4) as p: R = p.map(row, J, 60)
    for w in ("head", "jim", "shin", "yal"):
        r = [x for (k, _), x in zip(J, R) if k == w]; A = np.array([x[:5] for x in r]); st = np.array([np.hypot(*(b[5] - a[5]).T).max() / 5.5 if b[0] - a[0] < .05 else 0 for a, b in zip(r, r[1:])]); o = np.argsort(-st)[:12:3]
        print("%-5s frames %d | deepest through (mm, >0): palate %.1f, back wall %.1f, soft palate %.1f | voice in the nose at most %.3f | fastest mm a frame" % (w, len(r), *A[:, 1:].max(0)), [(round(A[j, 0], 2), round(st[j], 1)) for j in o])
    for n, (z, v1, r, e) in sorted(L.Z_.items(), key=lambda q: q[1]):
        if n[:2] == "a_": continue
        f = (lambda t: L.posew_(n, t)) if n in ("jim", "shin", "yal") else L.pose_; t = min(v1 + .06, (v1 + (r or e)) / 2 + .02); p = f(t); print("%-5s %.2f  tongue: hard palate %.1f, soft palate %.1f, upper teeth %.1f, lower teeth %.1f mm | folds %.2f voice %.2f" % (n, t, *M.dist(p), p["folds"], p["voice"]) + (" | opened %.1f mm" % min(M.dist(f(r + .08))[:2]) if r else ""))
