#!/usr/bin/env python3
"""Rateel "all morph" lesson engine: one uninterrupted take, nothing is cut, faded or replaced.
Every foreground shape (Arabic text, illustration, moon) is sampled into N drops; optimal transport moves the drops
to the next shape, rendered as a liquid. The landscape is a set of height curves that bend into the next landscape.
python m7.py text | plan (transport cache) | still t.. | render k n | assemble"""
import json, os, sys, subprocess, math, re, hashlib
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, N = 1920, 1080, 25, 4500
F = np.float32
GOLD, CREAM, DIMC, RED = F((.36, .78, 1.)), F((.80, .93, .98)), F((.55, .66, .62)), F((.25, .45, .95))
cl = lambda x, a=0., b=1.: max(a, min(b, x))
def ez(x): x = cl(x); return x * x * x * (x * (6 * x - 15) + 10)
def nez(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)

# ---------------------------------------------------------------- text
META = {}; _tp = {}
def tp(id):
    if not META: META.update(json.load(open("txt/meta.json")))
    if id not in _tp: _tp[id] = cv2.imread(f"txt/{id}.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(F) / 255
    return _tp[id], META[id]
def key(path):
    im = cv2.imread(path).astype(F) / 255; m = np.minimum(im[..., 0], im[..., 2]) - im[..., 1]
    a = 1 - np.clip((m - .10) / .40, 0, 1); ex = np.maximum(0, m); im[..., 0] -= ex * .95; im[..., 2] -= ex * .95
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), .7); return np.dstack([np.clip(im, 0, 1) * a[..., None], a])
_im = {}
def img(name):
    if name not in _im:
        s = key(f"img/{name}.png")
        if name.startswith("lips"):   # gold icon instead of flesh tones
            l = s[..., :3].sum(2) / np.maximum(s[..., 3], 1e-3) / 3; l = np.clip((l - .12) / .5, 0, 1)[..., None]
            c = F((.05, .16, .12)) * (1 - l) + F((.36, .74, .98)) * l; dark = (l < .10); c = np.where(dark, F((.05, .13, .07)), c); s[..., :3] = c * s[..., 3:]
        ys, xs = np.where(s[..., 3] > .5); p = 4; s = s[max(0, ys.min() - p):ys.max() + p, max(0, xs.min() - p):xs.max() + p]; _im[name] = s
    return _im[name]

class Tx:
    """text item centred on x,y. words=[(t0,t1)] gold wave right to left; lit=t whole text turns gold; dim=t it goes quiet"""
    def __init__(s, id, x, y, col=CREAM, sc=1., words=None, lit=None, dim=None, lift=None): s.id, s.x, s.y, s.col, s.sc, s.words, s.lit, s.dim, s.lift = id, x, y, col, sc, words, lit, dim, lift; s.c = {}
    def draw(s, cv, t):
        sc = s.sc * (1 + (.12 * ez((t - s.lift) / .6) if s.lift else 0)); k = round(sc, 4); A, m = tp(s.id)
        if k not in s.c:
            q = k / 2; h, w = A.shape; M = F([[q, 0, 0], [0, q, 0]]); a = cv2.GaussianBlur(A, (0, 0), max(.01, .42 / q - .3)) if q < .8 else A
            s.c = {k: cv2.warpAffine(a, M, (int(w * q) + 2, int(h * q) + 2), flags=cv2.INTER_LINEAR)}
        a = s.c[k]; h, w = a.shape; L = np.zeros((h, w), F); q = k
        if s.lit is not None: L[:] = ez((t - s.lit) / .5)
        for (t0, t1), (bx, by, bw, bh) in zip(s.words or [], m["words"]):
            if t > t0:
                x0, x1 = int(max(0, bx * q - 4)), int(min(w, (bx + bw) * q + 4)); y0, y1 = int(max(0, by * q - 8)), int(min(h, (by + bh) * q + 8)); e = x1 - cl((t - t0) / max(.05, (t1 - t0) * .94)) * (x1 - x0 + 34)
                L[y0:y1, x0:x1] = np.maximum(L[y0:y1, x0:x1], np.clip((np.arange(x0, x1, dtype=F) - e) / 30, 0, 1)[None])
        c = s.col * (1 - L[..., None]) + GOLD * L[..., None]; al = a
        if s.dim is not None: al = a * (1 - .7 * ez((t - s.dim) / .5))
        put(cv, np.dstack([c * al[..., None], al]), s.x - w / 2, s.y - h / 2)
class Im:
    def __init__(s, name, x, y, w, flap=0, al=1., breathe=0, mix=None): s.n, s.x, s.y, s.w, s.flap, s.al, s.br, s.mix = name, x, y, w, flap, al, breathe, mix; s.c = {}
    def draw(s, cv, t):
        a = img(s.n); k = s.w / a.shape[1]; fx = 1.
        if s.flap: fx = 1 - .34 * (.5 - .5 * math.cos((t - s.flap) * 6.2)) * ez((t - s.flap) / .4)
        ky = k * (1 + s.br * math.sin(t * 1.6)); w, h = int(a.shape[1] * k * fx) + 2, int(a.shape[0] * ky) + 2
        r = cv2.warpAffine(a, F([[k * fx, 0, 0], [0, ky, 0]]), (w, h), flags=cv2.INTER_AREA) if (w, h) != s.c.get("k") else s.c["v"]; s.c = {"k": (w, h), "v": r}
        put(cv, r * s.al, s.x - w / 2, s.y - (h / 2 if not s.br else h - a.shape[0] * k / 2))
class Sh:
    """vector shape: fn(t) -> float mask(1080p, premult colour given)"""
    def __init__(s, fn, col): s.fn, s.col = fn, col
    def draw(s, cv, t): m, (x, y) = s.fn(t); put(cv, np.dstack([m[..., None] * s.col, m]), x, y)
def put(cv, spr, x, y):
    x, y = int(round(x)), int(round(y)); h, w = spr.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]; d = cv[y0:y1, x0:x1]; d *= 1 - s[..., 3:]; d += s
def moon(cx, cy, R):
    n = int(R * 3); yy, xx = np.mgrid[0:n, 0:n].astype(F); c = n / 2; e = lambda d: np.clip(d + .5, 0, 1)
    m = e(R - np.hypot(xx - c, yy - c)) * (1 - e(R * .86 - np.hypot(xx - c - R * .30, yy - c + R * .34)))
    st = np.zeros((n, n), F); th = np.arctan2(yy - c + R * .30, xx - c - R * .34); r = np.hypot(yy - c + R * .30, xx - c - R * .34); st = e(R * .15 * (1 + .45 * np.cos(5 * (th + math.pi / 2))) / 1.2 - r)
    m = np.maximum(m, st); return lambda t: (m, (cx - c, cy - c))
def bars(x1, y, ws, gap, h, t0s, lit=None, tl=0):
    def f(t):
        m = np.zeros((int(gap * len(ws)), int(max(ws)) + 8), F)
        for i, w in enumerate(ws):
            g = w * ez((t - t0s[i]) / .7) if t0s else w; v = 1. if lit is None else (.42 + .58 * ez((t - tl) / .5) if i == lit else .42)
            if g > h: xa, xb, yc = m.shape[1] - 4 - g + h / 2, m.shape[1] - 4 - h / 2, int(gap * i + gap / 2); cv2.line(m, (int(xa), yc), (int(xb), yc), v, h, cv2.LINE_AA)
        return m, (x1 - m.shape[1], y)
    return f
class Plate:
    def __init__(s, *items): s.it = items
    def draw(s, t):
        cv = np.zeros((H, W, 4), F)
        for i in s.it: i.draw(cv, t)
        return cv

# ---------------------------------------------------------------- liquid transport
def sample(cv, n=N):
    a = cv[..., 3]; ys, xs = np.where(a > .35)
    if len(ys) < 50: raise SystemExit("empty plate")
    # low discrepancy pick: shuffled order inside a hilbert-like block sort
    b = 4; k = ((ys // b).astype(np.int64) * 4096 + np.where((ys // b) % 2, 4095 - xs // b, xs // b)); o = np.lexsort((ys * 7919 % 13, k)); q = o[(np.arange(n) * len(o) / n).astype(int)]
    P = np.stack([xs[q], ys[q]], 1).astype(F); rng = np.random.default_rng(1); sp = math.sqrt(len(ys) / n); P += (rng.random((n, 2)) - .5) * min(sp, 6)
    C = cv[ys[q], xs[q]]; return P, (C[:, :3] / np.maximum(C[:, 3:], 1e-3)).astype(F), C[:, 3].astype(F), sp
def assign(P, Q):
    """near-optimal transport: both clouds are halved again and again along the same axis (keeps neighbours together),
    then pairs are swapped while that shortens the way"""
    n = len(P); r = np.zeros(n, int); st = [(np.arange(n), np.arange(n))]
    while st:
        i, j = st.pop()
        if len(i) == 1: r[i[0]] = j[0]; continue
        ax = int(np.argmax(np.ptp(P[i], 0) + np.ptp(Q[j], 0))); h = len(i) // 2; i = i[np.argsort(P[i, ax], kind="stable")]; j = j[np.argsort(Q[j, ax], kind="stable")]; st += [(i[:h], j[:h]), (i[h:], j[h:])]
    rng = np.random.default_rng(4); c = lambda a, b: ((P[a] - Q[b]) ** 2).sum(1)
    order = np.argsort(P[:, 0] // 40 * 4000 + P[:, 1])
    for k in range(1500):
        if k % 3: p = rng.permutation(n)
        else: p = np.roll(order, rng.integers(n))
        a, b = p[:n // 2], p[n // 2:n // 2 * 2]
        if k % 3 == 0: d = int(rng.integers(1, 60)); a = order[:n - d][np.arange(n - d) // d % 2 == 0]; b = order[d:][np.arange(n - d) // d % 2 == 0]
        ok = c(a, r[b]) + c(b, r[a]) < c(a, r[a]) + c(b, r[b]); x, y = a[ok], b[ok]; r[x], r[y] = r[y].copy(), r[x].copy()
    assert len(np.unique(r)) == n; return r
class Morph:
    def __init__(s, A, B, seed):
        s.A, s.B = A, B; c = np.minimum(A[..., 3], B[..., 3]); ov = c.sum() / max(A[..., 3].sum(), B[..., 3].sum()); s.common = None; same = 0
        if ov > .55:   # same letter, only a mark changes: the body does not move
            m = c.copy(); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); s.cm = m[..., None]; rA = A * (1 - s.cm); rB = B * (1 - s.cm)
            rA[..., 3][cv2.morphologyEx(rA[..., 3], cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)) < .3] = 0; rB[..., 3][cv2.morphologyEx(rB[..., 3], cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)) < .3] = 0
            if (rA[..., 3] > .5).sum() > 60 and (rB[..., 3] > .5).sum() > 60: s.common = 1; pA, pB = rA, rB
        if not s.common: pA, pB = A, B
        s.P, s.cA, s.aA, s.sA = sample(pA); Q, cB, aB, s.sB = sample(pB); r = assign(s.P, Q); s.Q, s.cB, s.aB = Q[r], cB[r], aB[r]
        rng = np.random.default_rng(seed); D = s.Q - s.P; s.dist = np.hypot(*D.T) + 1e-3; x = s.P[:, 0]; y = s.P[:, 1]; s.delay = np.clip((x.max() - x) / max(80, np.ptp(x)), 0, 1) * .82 + .18 * (.5 + .5 * np.sin(x / 150 + y / 110 + seed))
        s.perp = np.stack([-D[:, 1], D[:, 0]], 1) * (.16 * np.sin(x / 160 + y / 110 + seed * 1.7))[:, None]; 
        from scipy.spatial import cKDTree
        k = 90; nA = cKDTree(s.P).query(s.P, k)[1]; nB = cKDTree(s.Q).query(s.Q, k)[1]; s.soft = (.5 * D[nA].mean(1) + .5 * D[nB].mean(1) - D).astype(F)   # neighbours travel together
        s.wob = np.stack([np.sin(y / 60 + seed), np.cos(x / 60 + seed)], 1).astype(F)
    def draw(s, u):
        st = .42; v = nez(u * (1 + st) - st * s.delay)[:, None]; b = np.clip(np.sin(math.pi * v), 0, 1); X = s.P + (s.Q - s.P) * v + s.perp * b + s.soft * (.55 * b ** 1.5) + s.wob * b * np.minimum(16, s.dist * .12)[:, None]
        col = s.cA + (s.cB - s.cA) * v; al = (s.aA[:, None] + (s.aB - s.aA)[:, None] * v); m = float(v.mean()); sp = s.sA + (s.sB - s.sA) * m
        q = .5; x0, y0 = np.floor(X.min(0) - 60).astype(int); x1, y1 = np.ceil(X.max(0) + 60).astype(int); x0, y0 = max(0, x0 // 2 * 2), max(0, y0 // 2 * 2); x1, y1 = min(W, x1 // 2 * 2 + 2), min(H, y1 // 2 * 2 + 2)
        w, h = int((x1 - x0) * q), int((y1 - y0) * q); gx, gy = (X[:, 0] - x0) * q, (X[:, 1] - y0) * q; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); fx, fy = gx - ix, gy - iy; mass = (sp * q) ** 2; G = np.zeros((h * w, 5), F); V = np.hstack([col * al, al, np.ones_like(al)]) * mass
        for dx, dy, we in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            a, b_ = ix + dx, iy + dy; ok = (a >= 0) & (a < w) & (b_ >= 0) & (b_ < h); k = b_[ok] * w + a[ok]
            for j in range(5): G[:, j] += np.bincount(k, weights=(V[ok, j] * we[ok]), minlength=h * w).astype(F)
        mid = math.sin(math.pi * cl(u)); sg = max(.75, sp * q * (.62 + .75 * mid) + 2.0 * mid); G = cv2.GaussianBlur(G.reshape(h, w, 5), (0, 0), sg); G = cv2.resize(G, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
        d = G[..., 4]; th = .46 - .20 * mid; gs = max(1e-3, .5 / max(1., sg * 2.2)); e = np.clip((d - th) / (gs * 1.5) + .5, 0, 1); c = G[..., :3] / np.maximum(G[..., 3:4], 1e-4); aa = np.clip(G[..., 3] / np.maximum(d, 1e-4), 0, 1)
        if mid > .05:   # liquid sheen
            hf = 5.5 * cv2.GaussianBlur(e * (.6 + .4 * np.minimum(d, 1.4)), (0, 0), 7.5); gy_, gx_ = cv2.Sobel(hf, cv2.CV_32F, 0, 1, ksize=3), cv2.Sobel(hf, cv2.CV_32F, 1, 0, ksize=3); l = np.clip((gx_ * .5 + gy_ * .9) * .55, -.4, .8) * mid; c = np.clip(c * (1 + .55 * l[..., None]) + np.maximum(l, 0)[..., None] * .28, 0, 1.15)
        out = np.zeros((H, W, 4), F); al_ = e * aa; out[y0:y1, x0:x1] = np.dstack([c * al_[..., None], al_])
        kA, kB = 1 - ez(u / .14), ez((u - .84) / .16)
        if s.common:
            base = (s.A * (1 - m) + s.B * m) * s.cm; out = out * (1 - s.cm) + base
        if kA > 0: out = out * (1 - kA) + s.A * kA
        if kB > 0: out = out * (1 - kB) + s.B * kB
        return out

class Track:
    """keys: (t0, d, Plate, src Track|None) or (t0, d, None, into Track). First key may have src None: it is simply there."""
    def __init__(s, name, *keys):
        s.name, s.k, s.m = name, sorted(keys, key=lambda k: k[0]), {}
        for i, (a, b) in enumerate(zip(s.k, s.k[1:])):
            if b[0] < a[0] + a[1]:   # a short pause: the first change is a little quicker
                nd = b[0] - a[0]; assert nd > .7, (name, "overlap", a[0], a[1], b[0]); s.k[i] = (a[0], nd) + tuple(a[2:])
    def plate(s, t):
        p = None
        for k in s.k:
            if t >= k[0] + k[1] - 1e-6: p = k[2]
        return p
    def snap(s, t): p = s.plate(t); assert p, (s.name, t, "nothing to take"); return p.draw(t)
    def morph(s, i):
        if i not in s.m:
            t0, d, pl, o = (s.k[i] + (None,))[:4]; A = o.snap(t0) if (o and pl) else s.k[i - 1][2].draw(t0); B = pl.draw(t0 + d) if pl else o.snap(t0 + d); s.m = {i: Morph(A, B, i + len(s.name))}
        return s.m[i]
    def draw(s, t):
        for i, k in enumerate(s.k):
            if k[1] > 0 and k[0] <= t < k[0] + k[1]: return s.morph(i).draw((t - k[0]) / k[1])
        p = s.plate(t); return p.draw(t) if p else None

# ---------------------------------------------------------------- landscape
X_ = np.arange(W, dtype=F); Yg = np.arange(H, dtype=F)[:, None]
def hill(b, a, s): return lambda t: b + a * (.6 * np.sin(X_ / 310 + s) + .3 * np.sin(X_ / 140 + s * 2.3) + .1 * np.sin(X_ / 60 + s * 4))
def wave(b, a, s, v): return lambda t: b + a * (np.sin(X_ / 170 + s + t * v) + .45 * np.sin(X_ / 83 + s * 3 - t * v * 1.4))
def sky(b, sc, cx):
    y = np.full(W, float(b), F)
    def dome(x, r, base):
        d = (X_ - x) / r; on = np.abs(d) < 1; h = np.sqrt(np.clip(1 - d * d, 0, 1)) * r * 1.02 + np.clip(1 - np.abs(d) * 4.5, 0, 1) ** 1.6 * r * .55; y[on] = np.minimum(y[on], (b - base - h)[on]); dr = np.abs(d) < 1.08; y[dr] = np.minimum(y[dr], b - base)
    def tower(x, w, h):
        for ww, hh in ((w, h), (w * 1.5, h * .74), (w * .62, h * 1.12)): on = np.abs(X_ - x) < ww / 2; y[on] = np.minimum(y[on], b - hh) if ww != w * 1.5 else np.minimum(y[on], b - hh)
        on = np.abs(X_ - x) < w * .31; y[on] = np.minimum(y[on], (b - h * 1.12 - (w * .31 - np.abs(X_ - x)) * 3.2)[on])
    for x, r, ba in ((0, 150, 120), (-265, 78, 74), (265, 78, 74), (-430, 52, 48), (430, 52, 48)): dome(cx + x * sc, r * sc, ba * sc)
    on = np.abs(X_ - cx) < 520 * sc; y[on] = np.minimum(y[on], b - 44 * sc)
    for x, h in ((-560, 430), (560, 430), (-790, 300), (790, 300)): tower(cx + x * sc, 30 * sc, h * sc)
    y = np.minimum(y, b + 16 * np.sin(X_ / 210)); return lambda t: y
def book(b, a, s): return lambda t: b - a * np.abs(np.sin(np.clip((X_ - 960) / 960, -1, 1) * math.pi * .93)) ** .7 + 60 * np.abs(X_ - 960) / 960 * s
NOARCH = lambda t: np.full(W, -80., F)
def arch(crown, w, cx=960, n=1):
    y = np.full(W, 1400., F)
    for i in range(-3, 4):
        d = np.abs(X_ - cx - i * w * 2.3) / w; on = d < 1; y[on] = (crown + 250 * d ** 2.3 + 120 * d + 700 * np.clip(d - .93, 0, 1) ** .5)[on]
    return lambda t: y
SC = {  # four ground layers far to near, two curtains (far, near), star amount, halo x,y
 "mosque": ([hill(800, 40, 1), sky(930, .84, 960), hill(965, 20, 4), hill(1020, 22, 6)], [NOARCH, NOARCH], 1., (960, 640)),
 "garden": ([hill(700, 90, 2.2), hill(800, 60, 5), hill(890, 46, .7), hill(985, 40, 3)], [NOARCH, NOARCH], .6, (960, 520)),
 "arches": ([hill(850, 14, 1), hill(900, 8, 2), hill(960, 6, 4), hill(1030, 5, 6)], [arch(60, 610), arch(-190, 900)], .35, (960, 500)),
 "waves": ([wave(770, 34, 0, .8), wave(850, 30, 2, -1.), wave(925, 26, 4, 1.2), wave(1005, 22, 1, -1.4)], [NOARCH, NOARCH], .7, (960, 480)),
 "hall": ([sky(900, .55, 560), hill(935, 8, 2), hill(985, 6, 4), hill(1040, 5, 6)], [arch(40, 560, 560), arch(-230, 830, 700)], .8, (640, 480)),
 "page": ([book(900, 150, 1), book(935, 130, 1), book(975, 110, 1), book(1030, 80, 1)], [NOARCH, arch(-260, 1000)], .4, (960, 470)),
 "levels": ([lambda t: 700 + 70 * np.floor(X_ / 480) + 0 * X_, lambda t: 800 + 45 * np.floor(X_ / 480), hill(985, 6, 1), hill(1040, 5, 2)], [NOARCH, NOARCH], .6, (900, 470)),
}
LC = [F((.20, .285, .075)), F((.135, .19, .04)), F((.085, .125, .024)), F((.045, .068, .013))]; CC = [F((.13, .185, .036)), F((.06, .09, .016))]
_bgc = {}
def bginit():
    p = cv2.resize(cv2.imread("img/paint.png"), (W + 200, H + 200)).astype(F); g = p.mean(2); g = g / cv2.GaussianBlur(g, (0, 0), 60); _bgc["tex"] = [np.roll(np.clip(1 + (g - 1) * .95, .7, 1.35), (i * 311, i * 577), (1, 0))[:H, :W, None] for i in range(7)]
    r = np.random.default_rng(5); _bgc["st"] = [(r.integers(0, W), r.integers(0, 640), r.random() * 6.28, r.random()) for _ in range(120)]; yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(F) * 4; _bgc["xy"] = (yy, xx)
    s = key("img/plants.png"); hw = s.shape[1] // 2; L = []
    for part in (s[:, :hw], s[:, hw:]):
        ys, xs = np.where(part[..., 3] > .4); part = part[ys.min():ys.max(), xs.min():xs.max()]; part = cv2.resize(part, None, fx=.95, fy=.95, interpolation=cv2.INTER_AREA); part[..., :3] *= .55; pad = 60; part = cv2.copyMakeBorder(part, pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=0); L.append(cv2.GaussianBlur(part, (0, 0), 2.6))
    _bgc["pl"] = L; g = r.normal(0, 1, (H, W)).astype(F); _bgc["grain"] = [np.roll(g, (i * 97, i * 53), (0, 1))[..., None] * .011 for i in range(6)]
def scene(t):
    i = max(j for j, x in enumerate(BG) if x[0] <= t); a = SC[BG[i][1]]
    if i == 0 or t > BG[i][0] + 2.4: return a, a, 1.
    return SC[BG[i - 1][1]], a, (t - BG[i][0]) / 2.4
def background(t):
    A, B, u = scene(t); lerp = lambda f, g, o: (lambda v: f(t) * (1 - v) + g(t) * v)(nez((u * 1.5 - .5 * (.5 + .5 * np.sin(X_ / 260 + o)))) if u < 1 else F(1.)) if u < 1 else g(t)
    e = ez(u); hx, hy = [p + (q - p) * e for p, q in zip(A[3], B[3])]; stars = A[2] + (B[2] - A[2]) * e; tx = _bgc["tex"]
    yy, xx = _bgc["xy"]; g = np.exp(-(((xx - hx) / 760) ** 2 + ((yy - hy) / 430) ** 2)) * (1 + .04 * math.sin(t * .9)); s = (F((.066, .096, .014)) * (1 - yy[..., None] / H * .2) + g[..., None] * F((.20, .29, .075)) + np.exp(-(((xx - hx) / 900) ** 2 + ((yy - 800) / 170) ** 2))[..., None] * F((.02, .12, .15)))
    out = cv2.resize(s, (W, H), interpolation=cv2.INTER_LINEAR) * tx[0]
    for x, y, ph, z in _bgc["st"]:
        b = stars * (.35 + .65 * (.5 + .5 * math.sin(t * (1 + z) + ph))) * (.35 + .65 * z)
        if b > .05: cv2.circle(out, ((x + int(t * 1.5)) % W, y), 1 + int(z > .8), (float(.75 * b), float(.9 * b), float(1. * b)), -1, cv2.LINE_AA)
    def layer(out, y, col, tex, sign, rim):
        y = y.astype(F); sl = np.abs(np.gradient(y)); n = np.sqrt(1 + np.minimum(sl, 40) ** 2); d = (Yg - y[None]) * sign / n[None]; ya, yb = (max(0, int(y.min()) - 4), H) if sign > 0 else (0, min(H, int(y.max()) + 4)); 
        if yb <= ya: return out
        d = d[ya:yb]; m = np.clip(d + .5, 0, 1)[..., None]; dv = np.maximum(0, (Yg[ya:yb] - y[None]) * sign); c = col * (1 + .75 * np.exp(-dv / 85))[..., None] * tex[ya:yb]; o = out[ya:yb]; o *= 1 - m; o += c * m; o += np.exp(-np.abs(d) / 1.3)[..., None] * F((.22, .52, .70)) * rim; return out
    dx = 14 * math.sin(t * .13)
    for i in range(2): out = layer(out, lerp(A[1][i], B[1][i], i + 9), CC[i], tx[5 + i], -1, .55 + .2 * i)
    for i in range(4):
        y = lerp(A[0][i], B[0][i], i); y = np.interp(X_ + dx * (i + 1) * .5, X_, y).astype(F); out = layer(out, y, LC[i], tx[i + 1], 1, (.5, .62, .4, .3)[i])
    for k, p in enumerate(_bgc["pl"]):
        h, w = p.shape[:2]; sh = .035 * math.sin(t * .9 + k * 2); M = F([[1, -sh, sh * h + (-70 if k == 0 else W - w + 70) + dx * (1 if k == 0 else 1)], [0, 1, H - h + 150]]); q = cv2.warpAffine(p, M, (W, H)); y0 = H - h + 100; out[y0:] = out[y0:] * (1 - q[y0:, :, 3:]) + q[y0:, :, :3]
    return out

def frame(t):
    if not _bgc: bginit()
    out = background(t); fg = np.zeros((H, W, 4), F)
    for tr in TR:
        c = tr.draw(t)
        if c is not None: fg = fg * (1 - c[..., 3:]) + c
    for f in FXS: f(fg, t)
    z = 1.012 + .012 * math.sin(t * .11); M = F([[z, 0, (1 - z) * W / 2 + 5 * math.sin(t * .31)], [0, z, (1 - z) * H / 2 + 5 * math.sin(t * .43 + 1)]]); fg = cv2.warpAffine(fg, M, (W, H), flags=cv2.INTER_LINEAR)
    sm = cv2.resize(fg, (W // 4, H // 4), interpolation=cv2.INTER_AREA); sh = cv2.resize(cv2.GaussianBlur(sm[..., 3], (0, 0), 5), (W, H)); out *= 1 - np.clip(sh * .75, 0, .62)[..., None]
    gold = np.clip((sm[..., 2] - sm[..., 0] * 1.25) * 1.5, 0, 1); gl = cv2.resize(cv2.GaussianBlur(gold, (0, 0), 7), (W, H))[..., None]
    out = out * (1 - fg[..., 3:]) + fg[..., :3] + gl * F((.05, .20, .34)) * (.9 + .1 * math.sin(t * 2.6)) * (1 - .6 * fg[..., 3:])
    out += _bgc["grain"][int(t * 12) % 6]
    k = min(1, t / .8) * (1 - ez((t - TOTAL + 1.3) / 1.2)); return (np.clip(out * k, 0, 1) * 255).astype(np.uint8)

# ---------------------------------------------------------------- lesson hook
from lesson import setup
TR, FXS, BG, TOTAL, AU, JOBS = setup(sys.modules[__name__])
def cuts(n): return [round(TOTAL * FPS * i / n) for i in range(n + 1)]
def assemble(n):
    open("clips/l.txt", "w").write("".join(f"file 'c{i}.mp4'\n" for i in range(n))); ins, fl = [], []
    for i, (t, a, g, tr) in enumerate(AU):
        ins += ["-i", a]; v = "loudnorm=I=-17:TP=-2:LRA=9,aresample=48000," if g == "voice" else f"volume={g},"; at_ = f"atrim={tr[0]:.3f}:{tr[1]:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={tr[1]-tr[0]-.12:.3f}:d=0.12," if tr else ""
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{at_}{v}adelay={int(t*1000)}:all=1[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(AU))) + f"amix=inputs={len(AU)}:normalize=0:duration=longest,alimiter=limit=0.8:level=false[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl), "-map", "[o]", "-t", f"{TOTAL:.3f}", "out/a.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "clips/l.txt", "-i", "out/a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "out/full.mp4"], check=True); print("total", TOTAL)
if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]; cv2.setNumThreads(1)
    if c == "text": json.dump(JOBS, open("txt/jobs.json", "w"), ensure_ascii=False); subprocess.run(["node", "text6.js", "txt/jobs.json", "txt"], check=True); print(TOTAL)
    elif c == "plan":
        L = [(tr, i) for tr in TR for i, k in enumerate(tr.k) if k[1] > 0]
        for tr, i in L[int(a[0])::int(a[1])]: tr.morph(i)
        print("ok", len(L))
    elif c == "still":
        for t in a: cv2.imwrite(f"stills/{float(t):06.2f}.jpg", cv2.resize(frame(float(t)), (960, 540), interpolation=cv2.INTER_AREA))
    elif c == "render":
        i, n = int(a[0]), int(a[1]); f0, f1 = cuts(n)[i], cuts(n)[i + 1]; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/c{i}.mp4"], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(frame(f / FPS).tobytes())
            if f % 100 == 0: print(f - f0, "/", f1 - f0, flush=True)
        p.stdin.close(); p.wait(); print("done", i)
    elif c == "assemble": assemble(int(a[0]))
