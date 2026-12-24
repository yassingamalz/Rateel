"""The closing of a lesson (owner, 2026-12-24): after «أَحْسَنْتَ» every thing learned comes to the middle as its painted object, moves while the voice tells it, then flows into its sentence.
closing(L, "s15", lines=[(text, second)], shows=[f(out, t, k, u)], moon_at=, praise=): shows[i] draws the object about CX, CY; t = the film, k = how much it is there, u = seconds since it came."""
import cv2, hashlib, math, os, numpy as np, world as WD
from kit import ez, cl, bare
F = np.float32; W, H = WD.W, WD.H; CX, CY = 960, 655; X0, X1, Y0, Y1 = 0, W, 0, H; N = 3400; FLY = 1.7   # the part of the picture where it happens; how many drops; how long the flight is
def points(m, n):
    from scipy.spatial import cKDTree
    ys, xs = np.nonzero(m > .5); P = np.stack([xs, ys], 1).astype(F); r = np.random.default_rng(3); c = P[r.choice(len(P), n, replace=len(P) < n)] + r.random((n, 2)) * .5
    for _ in range(9): i = cKDTree(c).query(P)[1]; k = np.bincount(i, minlength=n); s = np.stack([np.bincount(i, P[:, j], n) for j in (0, 1)], 1); c = np.where(k[:, None] > 0, s / np.maximum(k, 1)[:, None], c)
    return c.astype(F)
class Flow:
    """a painted thing becomes a line of writing: drops with the colours of the picture go to the ink; the right end of the line, where one begins to read, is filled first"""
    def __init__(s, A, rgb, B, col, soft, pre):
        """A = the thing without its light, 0 or 1; soft, pre = the same place with the light round it, as it was drawn when it leaves"""
        s.B, s.col, s.soft, s.pre = B, F(col), soft, pre; f = f"txt/flow-{hashlib.md5(np.uint8(A * 9).tobytes() + np.uint8(B * 9).tobytes() + np.uint8(rgb * 40).tobytes() + str(N).encode()).hexdigest()[:12]}.npz"
        if os.path.exists(f): z = np.load(f); s.a, s.b, s.c = z["a"], z["b"], z["c"]
        else:
            from scipy.optimize import linear_sum_assignment as lsa
            a, b = points(A, N), points(B, N); na, nb = ((q - q.mean(0)) / q.std(0) * F((1., .5)) for q in (a, b)); i, j = lsa(((na[:, None] - nb[None]) ** 2).sum(-1)); s.a, s.b = a[i], b[j]; w = cv2.GaussianBlur(A, (0, 0), 2.)[..., None] + 1e-3
            q = cv2.GaussianBlur(rgb * A[..., None], (0, 0), 2.) / w; p = np.clip(s.a.astype(int), 0, (A.shape[1] - 1, A.shape[0] - 1)); s.c = q[p[:, 1], p[:, 0]]; g = f"{f[:-4]}.{os.getpid()}.npz"; np.savez(g, a=s.a, b=s.b, c=s.c); os.replace(g, f)
        s.w = ((A > .5).sum() / N, (B > .5).sum() / N); x = s.b[:, 0]; s.q = (x.max() - x) / np.ptp(x)
        h, w_ = B.shape; gy, gx = (q.astype(F).ravel()[:, None] for q in np.mgrid[0:h:20, 0:w_:20]); p, q = s.a[::4], s.q[::4]; k = 1 / ((gx - p[:, 0]) ** 2 + (gy - p[:, 1]) ** 2 + 300) ** 1.5
        s.when = cv2.resize((.34 * (k @ q) / k.sum(1)).reshape(len(range(0, h, 20)), -1).astype(F), (w_, h), interpolation=cv2.INTER_CUBIC); s.ink = .34 * (x.max() - np.arange(w_, dtype=F)[None]) / np.ptp(x)   # when every part of the picture leaves; when every part of the line is written
    def draw(s, out, u):
        if u <= 0 or u >= 1: return
        v = np.clip((u - .34 * s.q) / .66, 0, 1); e = v * v * v * (v * (6 * v - 15) + 10); P = s.a + (s.b - s.a) * e[:, None]; P[:, 0] += 46 * np.sin(np.pi * e) * np.sin(s.q * 5 + 1.); c = s.c + (s.col - s.c) * (e * e)[:, None]
        z = np.clip((u - s.when - .01) / .16, 0, 1); z = z * z * (3 - 2 * z); k = (1 - z)[..., None]; o = out[Y0:Y1, X0:X1]; o[..., :3] = o[..., :3] * (1 - s.soft[..., None] * k) + s.pre * k   # the picture stays whole where its drops have not left yet
        h, w_ = s.B.shape; m = s.w[0] * (1 - e) + s.w[1] * e; g_ = np.sin(np.pi * np.clip(e, 0, 1)); R = np.sqrt(m / np.pi) * (1 + .75 * g_); D = np.zeros((h, w_), F); C = np.zeros((h, w_, 3), F)
        lo, hi = R.min(), R.max() + 1e-3; bins = np.minimum(((R - lo) / (hi - lo) * 5).astype(int), 4)   # big drops far from the line, small ones in it: five sizes
        for b in range(5):
            i = bins == b
            if not i.any(): continue
            d = np.zeros((h, w_, 4), F); x, y = P[i, 0], P[i, 1]; x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int); v4 = np.concatenate([c[i], np.ones((i.sum(), 1), F)], 1) * (m[i] * np.clip(v[i] / .16, 0, 1))[:, None]
            for dx in (0, 1):
                for dy in (0, 1): np.add.at(d, (np.clip(y0 + dy, 0, h - 1), np.clip(x0 + dx, 0, w_ - 1)), v4 * (np.abs(1 - dx - (x - x0)) * np.abs(1 - dy - (y - y0)))[:, None])
            d = cv2.GaussianBlur(d, (0, 0), float(R[i].mean()) * .95 + .55); D += d[..., 3]; C += d[..., :3]
        a = np.clip((D - .24) * 2.8, 0, 1); g = np.clip((u - np.clip(s.ink, 0, .34) - .60) / .06, 0, 1); g = g * g * (3 - 2 * g); a = (a * (1 - g) + s.B * g)[..., None]; C = C / np.maximum(D, 1e-3)[..., None]; C = C * (1 - g[..., None]) + s.col * g[..., None]; o[..., :3] = o[..., :3] * (1 - a) + C * a
def closing(L, st, lines, shows, moon_at, praise, YS=(96, 200, 304, 408), size=74, blessing="بَارَكَ اللَّهُ فِيكَ", right=1540):
    n = len(lines); YS = YS[:n]; t0 = lines[0][1]; L.label("bk", blessing, 150); L.M += [(praise - .3, 1.3, L.pl(L.tx("أَحْسَنْتَ", 300, 960, 380, L.GOLD))), (t0 - .75, 1.2, L.pl(L.stars([(right + 50, y, 30) for y in YS]))), (moon_at, 1.9, L.pl(L.moon()))]; L.end = moon_at
    IN = [q - .15 for _, q in lines]; GO = [q - FLY + .25 for _, q in lines[1:]] + [moon_at - 1.5 - FLY]; flows = {}   # each one leaves when its sentence has been told and is written when the next begins
    for i, (h, _) in enumerate(lines): L.label(f"p{i}", h, size); L.sound(GO[i] + .1, "swish", "0.4"); L.sound(GO[i] + FLY - .25, "chime", "0.26"); L.boxes.append(lambda i=i: (GO[i] + .4, moon_at + .8, right - L.label_size(f"p{i}")[0], YS[i] - 45, right, YS[i] + 45))
    L.boxes += [(t0 - .3, moon_at - 1.5, CX - 560, CY - 230, CX + 560, CY + 200), lambda: (moon_at + .5, 1e6, 960 - L.label_size("bk")[0] / 2, 525, 960 + L.label_size("bk")[0] / 2, 615)]
    def line(cv, i, a=1.): L.say(cv, f"p{i}", right - L.label_size(f"p{i}")[0] / 2 + size * .45, YS[i] - 2, a)
    def flow(i):
        if i not in flows:
            q = [np.full((H, W, 3), v, F) for v in (0, 1)]; [shows[i](o, GO[i], 1., GO[i] - IN[i]) for o in q]; A = np.clip(1 - (q[1] - q[0]).mean(-1), 0, 1)[Y0:Y1, X0:X1]; pre = q[0][Y0:Y1, X0:X1]; rgb = (pre / np.maximum(A, .05)[..., None]).clip(0, 1); z = np.zeros((H, W, 4), F); line(z, i); flows[i] = Flow((A > .9).astype(F), rgb, z[Y0:Y1, X0:X1, 3], L.CREAM, A, pre)
        return flows[i]
    def back(out, fg, t):
        k = ez((t - moon_at - .8) / 1.2)
        if k > 0: out *= 1 - .42 * k * np.exp(-((WD.X[None] - 960) / 420) ** 4 - ((WD.Y - 575) / 95) ** 2)[..., None]
        k = ez((t - t0 + .6) / 1.) * (1 - ez((t - moon_at) / .8))
        if k > 0: out *= 1 - .45 * k * np.exp(-(((WD.X[None] - 1000) / 760) ** 4 + ((WD.Y - 350) / 330) ** 4))[..., None]
        k = ez((t - t0 + .6) / 1.) * (1 - ez((t - GO[-1] - .8) / 1.))
        if k > 0: out *= 1 - .60 * k * np.exp(-(((WD.X[None] - CX) / 700) ** 2 + ((WD.Y - CY) / 260) ** 2))[..., None]
        for i in range(n):
            u = (t - GO[i]) / FLY
            if IN[i] < t and u < 1:
                if u > 0: flow(i).draw(out, u)
                k = ez((t - IN[i]) / .7)
                if u <= 0 and k > .01: shows[i](out, t, k, t - IN[i])
    def text(fg, t):
        o = 1 - ez((t - moon_at) / .6)
        for i in range(n):
            if t >= GO[i] + FLY and o > 0: line(fg, i, o)
        L.say(fg, "bk", 960, 570, 1., wipe=cl((t - moon_at - .5) / 1.4))
    L.behind.append(back); L.over.append(text); return IN, GO
