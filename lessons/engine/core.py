#!/usr/bin/env python3
"""Shared engine of the Rateel lessons in look B: letters that become other letters, texts, render.
Every foreground shape (Arabic text, illustration, moon) is sampled into N drops; the drops travel to the next shape as a liquid.
Do not run this file: use `python ../engine/run.py <command>` from the folder of the lesson (see README.md here)."""
import json, os, sys, subprocess, math, re, hashlib
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
def path(p):
    """a file of the lesson if it is there, otherwise the one of the engine (img/..., audio/...)"""
    return p if os.path.exists(p) else os.path.join(HERE, p)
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
        s = key(path(f"img/{name}.png"))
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
def droplet(cx, cy, R):
    """a drop of ink (sign of unit 1): R = radius of its round part; a gleam is cut out at the left"""
    k = 3; n = int(R * 4); c = n / 2; u = np.linspace(0, 2 * math.pi, 400); f = lambda P: [np.round(P * k * 16).astype(np.int32)]
    P = np.stack([c + R * 1.30 * np.sin(u) * np.abs(np.sin(u / 2)) ** 1.6, c - R * 1.38 * np.cos(u)], 1); m = np.zeros((n * k, n * k), np.uint8); cv2.fillPoly(m, f(P), 255, cv2.LINE_AA, 4)
    a = np.radians(np.linspace(105, 185, 60)); r = R * .66; w = R * .075 * np.sin(np.linspace(.12, math.pi - .12, 60)) ** .7; ln = lambda q: np.stack([c + q * np.cos(a), c + R * .48 + q * np.sin(a)], 1); g = np.zeros_like(m); cv2.fillPoly(g, f(np.concatenate([ln(r + w), ln(r - w)[::-1]])), 255, cv2.LINE_AA, 4)
    m = cv2.resize(np.minimum(m, 255 - g), (n, n), interpolation=cv2.INTER_AREA).astype(F) / 255; return lambda t: (m, (cx - c, cy - c))
def constellation(P, ways, t0, step=.09):
    """small stars joined by thin lines: P = [(x, y, r)] on the screen, ways = [[0, 1, 2], ...]; they light up one after the other from t0"""
    def f(t):
        m = np.zeros((H, W), F); on = lambda i: ez((t - t0 - step * i) / .5)
        for w in ways:
            for a, b in zip(w, w[1:]):
                k = on(max(a, b)); p, q = F(P[a][:2]), F(P[b][:2])
                if k > .02: q = p + (q - p) * k; l = np.zeros((H, W), np.uint8); cv2.line(l, tuple(int(v * 16) for v in p), tuple(int(v * 16) for v in q), 255, 6, cv2.LINE_AA, 4); m = np.maximum(m, l.astype(F) / 255 * .62)
        for i, (x, y, r) in enumerate(P):
            k = on(i) * (1 + .10 * math.sin(t * 3 + i * 1.7))
            if k < .05: continue
            n = int(r * 1.6) + 3; x0, y0 = int(x), int(y); yy, xx = np.mgrid[-n:n + 1, -n:n + 1].astype(F); th = np.arctan2(yy, xx); d = np.hypot(xx, yy); a = np.clip(r * k * (.74 + .26 * np.cos(8 * th)) - d + .5, 0, 1)   # eight points, as the stars of the review; never four: they look like crosses
            m[y0 - n:y0 + n + 1, x0 - n:x0 + n + 1] = np.maximum(m[y0 - n:y0 + n + 1, x0 - n:x0 + n + 1], a)
        return m, (0, 0)
    return f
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

# ---------------------------------------------------------------- the frame
def background(t): return BGF(t)
def curtain(out, t):
    """leaves near the lens slide past at the sides while the camera moves; a rush of bubbles through the water"""
    FRONTF(out, t)
def bginit():
    y, x = np.mgrid[-1:1:192j, -1:1:192j].astype(F); rr = np.hypot(x, y); e = np.clip((1 - rr) * 40, 0, 1); hi = np.exp(-(((x + .42) * .7 + (y + .42) * .7) / .10) ** 2 - (((x + .42) * -.7 + (y + .42) * .7) / .24) ** 2); _bgc["glass"] = ((e * np.clip(rr, 0, 1) ** 6 * (.7 + .3 * np.sin(x * 3 + y * 4)) + .04 * e)[..., None] * F((.5, .66, .46)) + (hi * e)[..., None] * .7).astype(F)
    r = np.random.default_rng(5); g = r.normal(0, 1, (H, W)).astype(F); _bgc["grain"] = [np.roll(g, (i * 97, i * 53), (0, 1))[..., None] * .008 for i in range(6)]
def put_(cv, spr, x, y):
    x, y = int(x), int(y); h, w = spr.shape[:2]; hh, ww = cv.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(ww, x + w), min(hh, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]; d = cv[y0:y1, x0:x1]; d *= 1 - s[..., 3:]; d += s
_bgc = {}

def frame(t, bg=True):
    if not _bgc: bginit()
    out = background(t); fg = np.zeros((H, W, 4), F)
    for f in FXB: f(out, fg, t)
    for tr in TR:
        c = tr.draw(t)
        if c is not None: fg = fg * (1 - c[..., 3:]) + c
    for f in FXS: f(fg, t)
    fg = cv2.warpAffine(fg, F([[1, 0, 3 * math.sin(t * .31)], [0, 1, 5 * math.sin(t * .6)]]), (W, H), flags=cv2.INTER_LINEAR)
    
    sm = cv2.resize(fg, (W // 4, H // 4), interpolation=cv2.INTER_AREA); sh = cv2.resize(cv2.GaussianBlur(sm[..., 3], (0, 0), 12), (W, H)); out *= 1 - np.clip(sh * .5, 0, .4)[..., None]
    gold = np.clip((sm[..., 2] - sm[..., 0] * 1.25) * 1.5, 0, 1); gl = cv2.resize(cv2.GaussianBlur(gold, (0, 0), 9), (W, H))[..., None]
    out = out * (1 - fg[..., 3:]) + fg[..., :3] + gl * F((.025, .10, .16)) * (.9 + .1 * math.sin(t * 2.6)) * (1 - .6 * fg[..., 3:]); curtain(out, t); out += _bgc["grain"][int(t * 12) % 6]
    k = min(1, t / .8) * (1 - ez((t - TOTAL + 1.3) / 1.2)); return (np.clip(out * k, 0, 1) * 255).astype(np.uint8)

# ---------------------------------------------------------------- lesson hook
TR, FXB, FXS, CAM, TOTAL, AU, JOBS, BGF, FRONTF, STAGE = [], [], [], [], 0., [], [], None, None, None
def load():
    """reads lesson.py of the current folder: its setup(E) returns a kit.Stage"""
    import importlib
    g = globals(); L = importlib.import_module("lesson").setup(sys.modules[__name__]); g["STAGE"] = L
    g["TR"], g["FXB"], g["FXS"], g["CAM"], g["TOTAL"], g["AU"], g["JOBS"], g["BGF"], g["FRONTF"] = L.finish(); return L
def cuts(n): return [round(TOTAL * FPS * i / n) for i in range(n + 1)]
DUCK = 0.   # dB: how much the surroundings go down, softly, while somebody speaks or recites (rule of the owner, 2026-12-25: the narrator is never lost). A lesson sets E.DUCK; measure with tools/under.py
def under_voice(n, sr):
    """the volume of everything that is not voice, for n samples: 1 in the pauses, DUCK dB lower under the voice; down in .5 s before it, up again in .9 s; pauses under 1.8 s stay low (no pumping)"""
    if not DUCK: return np.ones(n)
    sp = []
    for t, a, g, tr in sorted(AU, key=lambda q: q[0]):
        if g != "voice": continue
        d = tr[1] - tr[0] if tr else float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path(a)], capture_output=True, text=True, check=True).stdout)
        if sp and t - sp[-1][1] < 1.8: sp[-1][1] = max(sp[-1][1], t + d)
        else: sp.append([t, t + d])
    T = np.arange(n) / sr; k = np.zeros(n)
    for a, b in sp: k = np.maximum(k, nez((T - a + .55) / .5) * (1 - nez((T - b - .05) / .9)))
    return 10 ** (-DUCK * k / 20)
def assemble(n):
    open("clips/l.txt", "w").write("".join(f"file 'c{i}.mp4'\n" for i in range(n))); ins, fl = [], []
    for i, (t, a, g, tr) in enumerate(AU):
        ins += ["-i", path(a)]; v = "loudnorm=I=-17:TP=-2:LRA=9,aresample=48000," if g == "voice" else f"volume={g},"; at_ = f"atrim={tr[0]:.3f}:{tr[1]:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={tr[1]-tr[0]-(.24 if 'husary' in a else .12):.3f}:d={.24 if 'husary' in a else .12}," if tr else ""
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{at_}{v}adelay={int(t*1000)}:all=1[a{i}]")
    bus = {q: [i for i, c in enumerate(AU) if (c[2] == "voice") == q] for q in (True, False)}; N_ = int(TOTAL * 48000); w = {}   # the voice and the rest apart, so that the rest can go down under the voice
    for q, m in bus.items(): fl.append("".join(f"[a{i}]" for i in m) + f"amix=inputs={len(m)}:normalize=0:duration=longest,apad[b{int(q)}]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl)] + [x for q in bus for x in ("-map", f"[b{int(q)}]", "-t", f"{TOTAL + 1:.3f}", "-c:a", "pcm_f32le", "-f", "f32le", f"out/b{int(q)}.f32")], check=True)
    for q in bus: w[q] = np.fromfile(f"out/b{int(q)}.f32", np.float32).reshape(-1, 2)[:N_]; os.remove(f"out/b{int(q)}.f32")
    mix = w[True] + w[False] * under_voice(len(w[False]), 48000)[:, None].astype(np.float32)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.8:level=false", "-t", f"{TOTAL:.3f}", "out/a.wav"], input=mix.tobytes(), check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "clips/l.txt", "-i", "out/a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "out/full.mp4"], check=True); print("total", TOTAL)
