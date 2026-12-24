"""A flat shape flows into another one: both are filled with the same number of points, every point goes to the one that is nearest for all together (optimal transport), the ink is the smooth sum of the points."""
import numpy as np, cv2, hashlib, os
F = np.float32
def points(m, n):
    ys, xs = np.nonzero(m > .5); P = np.stack([xs, ys], 1).astype(F); r = np.random.default_rng(3)
    c = P[r.choice(len(P), n, replace=len(P) < n)] + r.random((n, 2)) * .5
    from scipy.spatial import cKDTree
    for _ in range(9):   # spread them evenly in the ink
        i = cKDTree(c).query(P)[1]; k = np.bincount(i, minlength=n); s = np.stack([np.bincount(i, P[:, j], n) for j in (0, 1)], 1); c = np.where(k[:, None] > 0, s / np.maximum(k, 1)[:, None], c)
    return c.astype(F)
class Morph:
    def __init__(s, A, B, n, name):
        s.A, s.B = A, B; key = hashlib.md5(np.uint8(A * 9).tobytes() + np.uint8(B * 9).tobytes() + str(n).encode()).hexdigest()[:10]; f = f"txt/morph-{name}-{key}.npz"
        if os.path.exists(f): z = np.load(f); s.a, s.b = z["a"], z["b"]
        else:
            from scipy.optimize import linear_sum_assignment as lsa
            a, b = points(A, n), points(B, n); na = (a - a.mean(0)) * (b.std(0) / a.std(0)) * F([.6, .6]) + a.mean(0) * .4 + b.mean(0) * .6; i, j = lsa(((na[:, None] - b[None]) ** 2).sum(-1)); s.a, s.b = a[i], b[j]; np.savez(f"{f[:-4]}.{os.getpid()}.npz", a=s.a, b=s.b); os.replace(f"{f[:-4]}.{os.getpid()}.npz", f)
        s.w = ((A > .5).sum() / n, (B > .5).sum() / n); d = s.b[:, 1]; s.q = (d.max() - d) / np.ptp(d); s.q = s.q * s.q * (3 - 2 * s.q)   # the bottom arrives first, the tip last
    def __call__(s, u, liquid=1.):
        """liquid = how thick and soft the ink is on the way; 0 = it only moves (a word that must stay readable)"""
        v = np.clip((u - .14 * s.q * liquid) / (1 - .14 * liquid), 0, 1); e = v * v * v * (v * (6 * v - 15) + 10); P = s.a + (s.b - s.a) * e[:, None]; g = float(np.sin(np.pi * np.clip(u, 0, 1)) ** 1.3) * liquid
        w = (s.w[0] * (1 - e) + s.w[1] * e) * (1 + 1.25 * g + .25 * (1 - liquid)); H, W = s.A.shape; D = np.zeros((H, W), F); x, y = P[:, 0], P[:, 1]; x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
        for dx in (0, 1):
            for dy in (0, 1): np.add.at(D, (np.clip(y0 + dy, 0, H - 1), np.clip(x0 + dx, 0, W - 1)), w * np.abs(1 - dx - (x - x0)) * np.abs(1 - dy - (y - y0)))
        sg = ((.65 if liquid else 1.0) * float(np.sqrt(max(s.w))) + .8) * (1 + 2.1 * g); m = np.clip((cv2.GaussianBlur(D, (0, 0), sg) - .42) * (3.2 + 2 * g) + .5, 0, 1)
        k0, k1 = np.clip(1 - u / .10, 0, 1), np.clip((u - .93) / .07, 0, 1); m = m * (1 - k0) + s.A * k0 if k0 > 0 else m; return m * (1 - k1) + s.B * k1 if k1 > 0 else m
