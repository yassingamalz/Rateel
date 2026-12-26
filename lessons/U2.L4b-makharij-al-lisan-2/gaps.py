"""nothing touches the text: gaps.py [step]. The distance between the ink of every two words that are on the screen together, and the edge of the screen (half size, 4 at a time)"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]
import cv2, numpy as np, core as E; from multiprocessing import get_context
_L = []
def one(t):
    if not _L: cv2.setNumThreads(1); _L.append(E.load())
    L = _L[0]; L.PROBE = []; E.frame(t); pr, L.PROBE = L.PROBE, None; T = {}; out = []
    for kind, key, v in pr:
        if kind != "text": continue
        al, x, y = v; m = np.zeros((E.H, E.W), np.uint8); a = (np.asarray(al) > .3).astype(np.uint8); x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(E.W, x + a.shape[1]), min(E.H, y + a.shape[0])
        if x1 > x0 and y1 > y0: m[y0:y1, x0:x1] = a[y0 - y:y1 - y, x0 - x:x1 - x]
        m = m[::2, ::2]
        if m.any(): T[key] = m
    K = list(T)
    for i, a in enumerate(K):
        ys, xs = np.where(T[a]); e = min(ys.min(), xs.min(), E.H // 2 - 1 - ys.max(), E.W // 2 - 1 - xs.max()) * 2
        if e < 30: out.append((t, a, "screen edge", e))
        if ys.min() * 2 < 130 and xs.min() * 2 < 140: out.append((t, a, "emblem corner", 0))
        d = cv2.distanceTransform(1 - T[a], cv2.DIST_L2, 5) * 2
        for b in K[i + 1:]:
            v = d[T[b] > 0].min()
            if v < 14: out.append((t, a, b, v))
    return len(K), out
if __name__ == "__main__":
    st = float(sys.argv[1]) if len(sys.argv) > 1 else 1.; E.load(); ts = list(np.arange(.5, E.TOTAL - .5, st)); r = {}
    with get_context("spawn").Pool(4) as p: R = p.map(one, ts, 8)
    for n, o in R:
        for t, a, b, v in o: q = r.setdefault((a, b), [t, t, v]); q[1] = t; q[2] = min(q[2], v)
    print(len(ts), "moments,", sum(n for n, _ in R), "words measured"); [print("%.1f-%.1f  %s | %s  %.0f px" % (*q[:2], a, b, q[2])) for (a, b), q in r.items()]
