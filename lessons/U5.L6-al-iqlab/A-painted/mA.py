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
    """painted object; x, y may be functions of t; flap=t0: wings beat in perspective; pulse: breathing light"""
    def __init__(s, name, x, y, w, flap=None, breathe=0, sway=0): s.n, s.x, s.y, s.w, s.flap, s.br, s.sway = name, x, y, w, flap, breathe, sway; s.c = {}; s.rel = 0
    def draw(s, cv, t):
        a = img(s.n); k = s.w / a.shape[1]; x, y = [v(t) if callable(v) else v for v in (s.x, s.y)]
        if "v" not in s.c: s.c["v"] = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        r = s.c["v"]; h, w = r.shape[:2]
        if s.flap is not None:
            g = ez((t - s.flap) / .4); an = g * (.62 - .62 * math.cos((t - s.flap) * 7.5)) ; ca, sa = math.cos(an), math.sin(an); o = np.zeros((int(h * 1.5), w, 4), F); hh = o.shape[0]; m = w // 2
            for sg in (0, 1):
                src = F([[0, 0], [m, 0], [m, h], [0, h]]) + F([[m * sg, 0]]); e = m * ca; z = 1 + .30 * sa; c = hh / 2
                L = [[m - e, c - h / 2 * z], [m, c - h / 2], [m, c + h / 2], [m - e, c + h / 2 * z]] if not sg else [[m, c - h / 2], [m + e, c - h / 2 * z], [m + e, c + h / 2 * z], [m, c + h / 2]]
                q = r.copy(); q[:, m:] = 0 if not sg else q[:, m:]; q[:, :m] = q[:, :m] if not sg else 0; q[..., :3] *= 1 - .28 * sa * (1 if sg else .5); o += cv2.warpPerspective(q, cv2.getPerspectiveTransform(src, F(L)), (w, hh), flags=cv2.INTER_LINEAR)
            r = o; h = hh; y += 16 * math.sin((t - s.flap) * 7.5) * g
        if s.br: r = cv2.warpAffine(r, F([[1, 0, 0], [0, 1 + s.br * math.sin(t * 1.6), -h * s.br * math.sin(t * 1.6)]]), (w, h))
        if s.sway: an = s.sway * math.sin(t * 1.5); r = cv2.warpAffine(r, cv2.getRotationMatrix2D((w / 2, 0), an, 1), (w, h))
        put(cv, r, x - w / 2, y - h / 2)
class Sh:
    """vector shape: fn(t) -> float mask(1080p, premult colour given)"""
    def __init__(s, fn, col): s.fn, s.col = fn, col
    def draw(s, cv, t): m, (x, y) = s.fn(t); put(cv, np.dstack([m[..., None] * s.col, m]), x, y)
def put(cv, spr, x, y):
    x, y = int(round(x)), int(round(y)); h, w = spr.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]; d = cv[y0:y1, x0:x1]; d *= 1 - s[..., 3:]; d += s[..., :d.shape[2]]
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
    def __init__(s, *items): s.it = items; s.rel = max(getattr(i, 'rel', 1) for i in items)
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
    def __init__(s, A, B, seed, ra=1, rb=1, arc=(0, 0), spin=0):
        s.ra, s.rb, s.arc = ra, rb, F(arc)
        s.A, s.B = A, B; c = np.minimum(A[..., 3], B[..., 3]); ov = c.sum() / max(A[..., 3].sum(), B[..., 3].sum()); s.common = None; same = 0
        if ov > .55:   # same letter, only a mark changes: the body does not move
            m = c.copy(); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); s.cm = m[..., None]; rA = A * (1 - s.cm); rB = B * (1 - s.cm)
            rA[..., 3][cv2.morphologyEx(rA[..., 3], cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)) < .3] = 0; rB[..., 3][cv2.morphologyEx(rB[..., 3], cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)) < .3] = 0
            if (rA[..., 3] > .5).sum() > 60 and (rB[..., 3] > .5).sum() > 60: s.common = 1; pA, pB = rA, rB
        if not s.common: pA, pB = A, B
        s.P, s.cA, s.aA, s.sA = sample(pA); Q, cB, aB, s.sB = sample(pB); r = assign(s.P, Q); s.Q, s.cB, s.aB = Q[r], cB[r], aB[r]
        s.spin = spin
        al_c = np.vstack([s.cA, s.cB]).astype(F); far = np.ptp(al_c, 0).max()
        s.smooth = min(ra, rb) == 0   # painted objects keep soft colours, letters are one flat colour
        if s.smooth: s.pal = F([[1, 1, 1]])
        elif far < .06: s.pal = al_c.mean(0, keepdims=True)
        else:
            KN = 9; cv2.setRNGSeed(3); s.pal = cv2.kmeans(al_c, KN, None, (3, 30, .002), 3, cv2.KMEANS_PP_CENTERS)[2]
            keep = [];   # merge near twins so that letters stay one flat colour
            for p_ in s.pal:
                if all(np.abs(p_ - o).max() > .05 for o in keep): keep.append(p_)
            s.pal = F(keep)
        D = s.Q - s.P; s.dist = np.hypot(*D.T) + 1e-3; x = s.P[:, 0]; y = s.P[:, 1]; s.delay = np.clip((x.max() - x) / max(80, np.ptp(x)), 0, 1) * .82 + .18 * (.5 + .5 * np.sin(x / 150 + y / 110 + seed))
        if spin: s.delay = s.delay * .25
        s.perp = np.stack([-D[:, 1], D[:, 0]], 1) * (.16 * np.sin(x / 160 + y / 110 + seed * 1.7))[:, None]; 
        from scipy.spatial import cKDTree
        k = 90; nA = cKDTree(s.P).query(s.P, k)[1]; nB = cKDTree(s.Q).query(s.Q, k)[1]; s.soft = (.5 * D[nA].mean(1) + .5 * D[nB].mean(1) - D).astype(F)   # neighbours travel together
        s.wob = np.stack([np.sin(y / 60 + seed), np.cos(x / 60 + seed)], 1).astype(F)
    def draw(s, u):
        st = .42; v = nez(u * (1 + st) - st * s.delay)[:, None]; b = np.clip(np.sin(math.pi * v), 0, 1); X = s.P + (s.Q - s.P) * v + s.arc * b ** 1.4 + s.perp * b + s.soft * (.55 * b ** 1.5) + s.wob * b * np.minimum(16, s.dist * .12)[:, None]
        col = s.cA + (s.cB - s.cA) * v; 
        if s.spin:   # the letter turns over: this is what the word iqlab means
            ctr = s.P.mean(0) + (s.Q.mean(0) - s.P.mean(0)) * v; th = 2 * math.pi * s.spin * v[:, 0]; R = X - ctr; X = (ctr + np.stack([R[:, 0] * np.cos(th) - R[:, 1] * np.sin(th), R[:, 0] * np.sin(th) + R[:, 1] * np.cos(th)], 1) * (1 - .18 * b)).astype(F)
        al = (s.aA[:, None] + (s.aB - s.aA)[:, None] * v); m = float(v.mean()); sp = s.sA + (s.sB - s.sA) * m
        q = .5; x0, y0 = np.floor(X.min(0) - 60).astype(int); x1, y1 = np.ceil(X.max(0) + 60).astype(int); x0, y0 = max(0, x0 // 2 * 2), max(0, y0 // 2 * 2); x1, y1 = min(W, x1 // 2 * 2 + 2), min(H, y1 // 2 * 2 + 2)
        w, h = int((x1 - x0) * q), int((y1 - y0) * q); gx, gy = (X[:, 0] - x0) * q, (X[:, 1] - y0) * q; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); fx, fy = gx - ix, gy - iy; mass = (sp * q) ** 2; K = 4 if s.smooth else len(s.pal); G = np.zeros((h * w, K), F)
        cls = ((col[:, None] - s.pal[None]) ** 2).sum(2).argmin(1)
        for dx, dy, we in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            a, b_ = ix + dx, iy + dy; ok = (a >= 0) & (a < w) & (b_ >= 0) & (b_ < h); k = b_[ok] * w + a[ok]
            if s.smooth:
                for j in range(4): G[:, j] += np.bincount(k, weights=((al[:, 0] if j == 3 else col[:, j] * al[:, 0]) * we)[ok] * mass, minlength=h * w).astype(F)
                continue
            k = k * K + cls[ok]; G += np.bincount(k, weights=(we * al[:, 0])[ok] * mass, minlength=h * w * K).astype(F).reshape(-1, K)
        mid = math.sin(math.pi * cl(u)); sg = max(.75, sp * q * (.62 + .75 * mid) + 1.6 * mid); G = cv2.GaussianBlur(G.reshape(h, w, K), (0, 0), sg).reshape(h, w, K); G = np.dstack([cv2.resize(G[..., k], (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC) for k in range(K)])
        d = G[..., 3] if s.smooth else G.sum(2); th = .46 - .18 * mid; gs = .3 / max(1., sg * 2.2); e = np.clip((d - th) / gs + .5, 0, 1); aa = 1.
        if s.smooth: c = np.clip(G[..., :3] / np.maximum(d, 1e-3)[..., None], 0, 1)
        elif K > 1: R_ = np.exp(np.minimum((G / np.maximum(d, 1e-3)[..., None] - 1) * 16, 0)); c = (R_ @ s.pal) / R_.sum(2, keepdims=True)
        else: c = np.broadcast_to(s.pal[0], d.shape + (3,))
        out = np.zeros((H, W, 4), F); al_ = e * aa; out[y0:y1, x0:x1] = np.dstack([c * al_[..., None], al_])
        kA, kB = 1 - ez(u / .14), ez((u - .84) / .16)
        if s.common:
            base = (s.A * (1 - m) + s.B * m) * s.cm; out = out * (1 - s.cm) + base
        if kA > 0: out = out * (1 - kA) + s.A * kA
        if kB > 0: out = out * (1 - kB) + s.B * kB
        return solid(out, max(s.ra * (1 - m) + s.rb * m, ez(mid * 1.6) * .9))

class Track:
    """keys: (t0, d, Plate, src Track|None) or (t0, d, None, into Track). First key may have src None: it is simply there."""
    def __init__(s, name, *keys):
        s.name, s.k, s.m = name, sorted(keys, key=lambda k: k[0]), {}; s.spins = {}
        for i, (a, b) in enumerate(zip(s.k, s.k[1:])):
            if b[0] < a[0] + a[1]:   # a short pause: the first change is a little quicker
                nd = b[0] - a[0]; assert nd > .7, (name, "overlap", a[0], a[1], b[0]); s.k[i] = (a[0], nd) + tuple(a[2:])
    def plate(s, t):
        p = None
        for k in s.k:
            if t >= k[0] + k[1] - 1e-6: p = k[2]
        return p
    def snap(s, t): p = s.plate(t); assert p, (s.name, t, "nothing to take"); return p.draw(t)
    def rel(s, t): p = s.plate(t); return p.rel if p else 1
    def morph(s, i):
        if i not in s.m:
            t0, d, pl, o = (s.k[i] + (None,))[:4]; A = o.snap(t0) if (o and pl) else s.k[i - 1][2].draw(t0); B = pl.draw(t0 + d) if pl else o.snap(t0 + d); ra = o.rel(t0) if (o and pl) else s.k[i - 1][2].rel; rb = pl.rel if pl else o.rel(t0 + d); arc = (0, 0)
            for c0, cd, n, (dx, dy) in CAM:
                if cd and c0 < t0 + d / 2 < c0 + cd: arc = (-dx * 330, -dy * 230)
            s.m = {i: Morph(A, B, i + len(s.name), ra, rb, arc, s.spins.get(round(t0, 3), 0))}
        return s.m[i]
    def draw(s, t):
        for i, k in enumerate(s.k):
            if k[1] > 0 and k[0] <= t < k[0] + k[1]: return s.morph(i).draw((t - k[0]) / k[1])
        p = s.plate(t); return solid(p.draw(t), p.rel) if p else None

# ---------------------------------------------------------------- one solid material for everything (letters at rest, drops in flight)
def solid(p, k): return p   # v3: letters are flat shapes, like the drawn world

# ---------------------------------------------------------------- the world: painted screens with depth, one camera
SW, SH = 2080, 1170   # painted screen, a little larger than the frame
_w = {}
def scr(n):
    if n not in _w:
        im = cv2.resize(cv2.imread(f"img/{n}.png"), (SW, SH), interpolation=cv2.INTER_CUBIC).astype(F) / 255; d = cv2.imread(f"depth/{n}.png", cv2.IMREAD_UNCHANGED).astype(F) / 65535; d = cv2.GaussianBlur(cv2.resize(d, (SW, SH)), (0, 0), 5)
        yy, xx = np.mgrid[0:SH, 0:SW].astype(F); calm = np.exp(-(((xx - SW / 2) / 700) ** 2 + ((yy - 480) / 330) ** 2)); im *= (1 - .22 * calm)[..., None]
        lum = im.min(2) * 0 + np.clip((im[..., 2] - im[..., 0] * 1.4 - .35) / .4, 0, 1); _w[n] = (im, d, cv2.GaussianBlur(lum, (0, 0), 3))
    return _w[n]
def travel(t):
    """current screen, next screen, progress, direction (where the camera goes)"""
    cur = CAM[0][2]
    for t0, d, n, dr in CAM:
        if t >= t0 + d: cur = n
        elif t >= t0: return cur, n, ez((t - t0) / d), dr
    return cur, cur, 1., (0, 0)
OV = 300
_g = np.mgrid[0:H, 0:W].astype(F)
def view(n, ox, oy, t, pz):
    """screen n seen with offset (ox,oy): near planes travel faster (parallax pz) and sway"""
    im, d, lum = scr(n); bx, by = (SW - W) / 2, (SH - H) / 2; mx, my = _g[1] - ox + bx, _g[0] - oy + by
    dd = cv2.remap(d, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - .45; sx, sy = 17 * math.sin(t * .21), 8 * math.sin(t * .27 + 1)
    mx2, my2 = mx - dd * (sx + ox * pz) - sx * .4, my - dd * (sy + oy * pz); o = cv2.remap(im, mx2, my2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); L = cv2.remap(lum, mx2, my2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return o * (1 + L * .16 * math.sin(t * 2.1 + ox * .001) * math.sin(t * 1.3 + 2))[..., None]
def fade_(n, t):
    """the next screen comes in softly at its edge (no sudden strip on the first and last frame of a move)"""
    a, b, p, _ = travel(t); return 1. if a == b else ez((p if n == b else 1 - p) / .08)
def background(t):
    a, b, p, (dx, dy) = travel(t); Lx, Ly = SW - OV, SH - OV
    if a == b: out = view(a, 0, 0, t, 0)
    else:
        A = view(a, -dx * p * Lx, -dy * p * Ly, t, .22); B = view(b, dx * (1 - p) * Lx, dy * (1 - p) * Ly, t, .22)
        if dx: e = ((_g[1] if dx > 0 else W - _g[1]) - ((1 - p) * Lx - (SW - W) / 2)) / OV
        else: e = ((_g[0] if dy > 0 else H - _g[0]) - ((1 - p) * Ly - (SH - H) / 2)) / OV
        m = nez(np.clip(e, 0, 1))[..., None]; m = 1 - (1 - m * fade_(b, t)) * fade_(a, t); out = A * (1 - m) + B * m; v = 4 * p * (1 - p); k = int(1 + 46 * v) | 1; out = cv2.blur(out, (k, 1) if dx else (1, k))
    return out
r_ = np.random.default_rng(8); MO = r_.random((70, 6))
def camera_px(t):
    x = y = 0.
    for t0, d, n, (dx, dy) in CAM: e = ez((t - t0) / d) if d else 1.; x += dx * e * (SW - OV); y += dy * e * (SH - OV)
    return x, y
def motes(out, t):
    """fireflies above, bubbles under water: they live in the same world, at several depths"""
    cx, cy = camera_px(t); a, b, p, _ = travel(t); wet = (a == "D") * (1 - p) + (b == "D") * p if a != b else float(a == "D")
    L = np.zeros((H // 2, W // 2, 3), F)
    for x, y, z, ph, sp, s in MO:
        k = .5 + 1.3 * z * z; X = (x * W * 1.2 - cx * k + 40 * math.sin(t * (.3 + sp * .4) + ph * 6.28)) % (W * 1.2) - W * .1; Y = (y * H * 1.2 - cy * k - t * (10 + 60 * wet) * k + 26 * math.cos(t * .5 + ph * 9)) % (H * 1.2) - H * .1; g = (.35 + .65 * (.5 + .5 * math.sin(t * (1 + sp * 1.6) + ph * 20)))
        if wet > .5: r = 2 + 7 * s * k; cv2.circle(L, (int(X * 4), int(Y * 4)), int(r * 4), tuple(float(c) * .33 * wet for c in (.7, .95, .75)), 1, cv2.LINE_AA, 3)
        else: cv2.circle(L, (int(X * 4), int(Y * 4)), int((1.1 + 1.6 * z) * 8), tuple(float(c) * g * (1 - wet) for c in (.25, .7, .95)), -1, cv2.LINE_AA, 3)
    G = cv2.GaussianBlur(L, (0, 0), 7); out += cv2.resize(cv2.GaussianBlur(L, (0, 0), .8) * 1.1 + G * 1.5 * (1 - .8 * wet), (W, H), interpolation=cv2.INTER_LINEAR)
def curtain(out, t):
    """leaves near the lens slide past at the sides while the camera moves; a rush of bubbles through the water"""
    for t0, d, n, (dx, dy) in CAM:
        if not (d and t0 < t < t0 + d): continue
        p = ez((t - t0) / d); a = travel(t)[0]
        if "D" in (a, n):
            G = 4 * p * (1 - p); g_ = _bgc["glass"]
            for i, (x, y, z, ph, sp, s_) in enumerate(np.vstack([MO, MO[:, ::-1]])):
                R = 7 + 80 * s_ ** 3.5 * (1 + z); Y = (y * 1.9 + (.9 - 2.3 * p if dy > 0 else -.9 + 1.8 * (1 - p) * -1 + .9)) * H; X = x * W + 28 * math.sin(t * 6 + ph * 6)
                if not (R < X < W - R and R < Y < H - R): continue
                b = cv2.resize(g_, (int(2 * R), int(2 * R)), interpolation=cv2.INTER_AREA); X, Y = int(X - R), int(Y - R); out[Y:Y + b.shape[0], X:X + b.shape[1]] += b * G * (.5 + .5 * z)
            continue
        q = _bgc["near"]; h, w = q.shape[:2]
        if dy: y = H - p * (H + h) if dy > 0 else -h + p * (H + h); put(out, q, -w * .36, y); put(out, q[:, ::-1], W - w * .62, y + 170)
        else: x = W + 60 - p * (W + w + 700) if dx > 0 else -w - 60 + p * (W + w + 700); put(out, q, x, H - h * .62); put(out, q[:, ::-1], x + 560, H - h * .5)
def bginit():
    y, x = np.mgrid[-1:1:192j, -1:1:192j].astype(F); rr = np.hypot(x, y); e = np.clip((1 - rr) * 40, 0, 1); hi = np.exp(-(((x + .42) * .7 + (y + .42) * .7) / .10) ** 2 - (((x + .42) * -.7 + (y + .42) * .7) / .24) ** 2); _bgc["glass"] = ((e * np.clip(rr, 0, 1) ** 6 * (.7 + .3 * np.sin(x * 3 + y * 4)) + .04 * e)[..., None] * F((.5, .66, .46)) + (hi * e)[..., None] * .7).astype(F)
    r = np.random.default_rng(5); g = r.normal(0, 1, (H, W)).astype(F); _bgc["grain"] = [np.roll(g, (i * 97, i * 53), (0, 1))[..., None] * .008 for i in range(6)]
    s = key("img/plants.png"); hw = s.shape[1] // 2; s = s[:, :hw]; ys, xs = np.where(s[..., 3] > .4); s = s[ys.min():ys.max(), xs.min():xs.max()]; s = cv2.resize(s, None, fx=1.5, fy=1.5); s[..., :3] *= .30
    s = cv2.copyMakeBorder(s, 50, 50, 50, 50, cv2.BORDER_CONSTANT, value=0); _bgc["near"] = cv2.GaussianBlur(s, (0, 0), 8)
def put_(cv, spr, x, y):
    x, y = int(x), int(y); h, w = spr.shape[:2]; hh, ww = cv.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(ww, x + w), min(hh, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]; d = cv[y0:y1, x0:x1]; d *= 1 - s[..., 3:]; d += s
_bgc = {}

def frame(t, bg=True):
    if not _bgc: bginit()
    out = background(t); motes(out, t); fg = np.zeros((H, W, 4), F)
    SOFT(out, t)
    for f in FXB: f(out, fg, t)
    for tr in TR:
        c = tr.draw(t)
        if c is not None: fg = fg * (1 - c[..., 3:]) + c
    for f in FXS: f(fg, t)
    fg = cv2.warpAffine(fg, F([[1, 0, 3 * math.sin(t * .31)], [0, 1, 5 * math.sin(t * .6)]]), (W, H), flags=cv2.INTER_LINEAR)
    sm = cv2.resize(fg, (W // 4, H // 4), interpolation=cv2.INTER_AREA); sh = cv2.resize(cv2.GaussianBlur(sm[..., 3], (0, 0), 12), (W, H)); out *= 1 - np.clip(sh * .5, 0, .4)[..., None]
    gold = np.clip((sm[..., 2] - sm[..., 0] * 1.25) * 1.5, 0, 1); gl = cv2.resize(cv2.GaussianBlur(gold, (0, 0), 9), (W, H))[..., None]
    out = out * (1 - fg[..., 3:]) + fg[..., :3] + gl * F((.025, .10, .16)) * (.9 + .1 * math.sin(t * 2.6)) * (1 - .6 * fg[..., 3:]); curtain(out, t); DRIFT(out, t); out += _bgc["grain"][int(t * 12) % 6]
    k = min(1, t / .8) * (1 - ez((t - TOTAL + 1.3) / 1.2)); return (np.clip(out * k, 0, 1) * 255).astype(np.uint8)

# ---------------------------------------------------------------- lesson hook
from lessonA import setup
TR, FXB, FXS, CAM, TOTAL, AU, JOBS = setup(sys.modules[__name__])
def cuts(n): return [round(TOTAL * FPS * i / n) for i in range(n + 1)]
def assemble(n):
    open("clips/l.txt", "w").write("".join(f"file 'c{i}.mp4'\n" for i in range(n))); ins, fl = [], []
    for i, (t, a, g, tr) in enumerate(AU):
        ins += ["-i", a]; v = "loudnorm=I=-17:TP=-2:LRA=9,aresample=48000," if g == "voice" else f"volume={g},"; at_ = f"atrim={tr[0]:.3f}:{tr[1]:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={tr[1]-tr[0]-(.24 if 'husary' in a else .12):.3f}:d={.24 if 'husary' in a else .12}," if tr else ""
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{at_}{v}adelay={int(t*1000)}:all=1[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(AU))) + f"amix=inputs={len(AU)}:normalize=0:duration=longest,alimiter=limit=0.8:level=false[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl), "-map", "[o]", "-t", f"{TOTAL:.3f}", "out/a.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "clips/l.txt", "-i", "out/a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "out/full.mp4"], check=True); print("total", TOTAL)
if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]; cv2.setNumThreads(1)
    if c == "text": json.dump(JOBS, open("txt/jobs.json", "w"), ensure_ascii=False); subprocess.run(["node", "../../tools/text6.js", "txt/jobs.json", "txt"], check=True); print(TOTAL)
    elif c == "plan":
        L = [(tr, i) for tr in TR for i, k in enumerate(tr.k) if k[1] > 0]
        for tr, i in L[int(a[0])::int(a[1])]: tr.morph(i)
        print("ok", len(L))
    elif c == "still":
        for t in a: cv2.imwrite(f"stills/{float(t):06.2f}.jpg", cv2.resize(frame(float(t)), (960, 540), interpolation=cv2.INTER_AREA))
    elif c == "render":
        i, n = int(a[0]), int(a[1]); f0, f1 = cuts(n)[i], cuts(n)[i + 1]; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/c{i}.mp4"], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(frame(f / FPS).tobytes())
            if f % 100 == 0: print(f - f0, "/", f1 - f0, flush=True)
        p.stdin.close(); p.wait(); print("done", i)
    elif c == "part":   # part name t0 t1: a piece for checking the movement
        f0, f1 = round(float(a[1]) * FPS), round(float(a[2]) * FPS); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/{a[0]}.mp4"], stdin=subprocess.PIPE)
        for f in range(f0, f1): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait()
    elif c == "rest":   # rest i n f0: frames f0..end in n parts (the frames before f0 are already made)
        i, n, f0 = [int(v) for v in a]; f0 = 307; f1 = round(TOTAL * FPS); q = [f0 + round((f1 - f0) * j / n) for j in range(n + 1)]; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/c{3 + i}.mp4"], stdin=subprocess.PIPE)
        for f in range(q[i], q[i + 1]): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("done", i, flush=True)
    elif c == "assemble": assemble(35)
