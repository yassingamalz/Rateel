"""every camera move, frame by frame: change between neighbours (blurred), a jump = much more than both sides. tr.py <i> <n>"""
import sys, os; sys.path[:0] = [os.getcwd(), "../engine"]; import cv2, numpy as np, core as E; cv2.setNumThreads(1); L = E.load(); i, n = int(sys.argv[1]), int(sys.argv[2])
for t0, d, name, *_ in L.world.moves[1:][i::n]:
    p, o, S = None, [], []
    for f in range(round((t0 - .2) * 25), round((t0 + d + .3) * 25)):
        a = E.frame(f / 25); x = cv2.GaussianBlur(cv2.resize(a, (480, 270), interpolation=cv2.INTER_AREA), (0, 0), 2).astype(float); p is not None and o.append((f / 25, float(np.abs(x - p).mean()))); p = x; (f % 9 == 0) and S.append(cv2.resize(a, (480, 270), interpolation=cv2.INTER_AREA))
    v = np.array([q[1] for q in o]); j = [(round(o[k][0], 2), round(v[k], 1), round(max(v[k - 1], v[k + 1]), 1)) for k in range(1, len(v) - 1) if v[k] > 1.35 * max(v[k - 1], v[k + 1]) + .35]; print(name, "max", round(v.max(), 1), "jumps", j, flush=True)
    while len(S) % 6: S.append(S[0] * 0)
    cv2.imwrite(f"stills/tr-{name}.jpg", np.vstack([np.hstack(S[k:k + 6]) for k in range(0, len(S), 6)]))
