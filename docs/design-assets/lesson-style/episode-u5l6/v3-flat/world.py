"""Flat world: solid silhouettes on layers that slide at different speeds under one camera (owner's parallax reference)."""
import cv2, math, os, numpy as np
F = np.float32; W, H = 1920, 1080
hx = lambda s: F([int(s[i:i + 2], 16) / 255 for i in (5, 3, 1)])
SKY, FAR, MID, NEAR, GROUND, FRONT = map(hx, ("#1D6B54", "#185C48", "#134D3C", "#0D3E30", "#093226", "#06271E")); HALO = [hx("#22755C"), hx("#288066"), hx("#318C70")]
SEA = [hx("#14706A"), hx("#0F625E"), hx("#0B5450")]; SEAF, SEAM, SEAN, SAND = map(hx, ("#0B4F4B", "#08433F", "#063733", "#042B28")); FOAM = hx("#7CC4AE")
GOLD, CREAM = hx("#FFD77A"), hx("#F6EBCB"); WALL, OPEN, ARCH, COL, FLOOR = map(hx, ("#1D6B54", "#0F4637", "#145341", "#0D3E30", "#0A3529"))
clamp = lambda x: max(0., min(1., x))
def ez(x): x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10)
X = np.arange(W, dtype=F); Y = np.arange(H, dtype=F)[:, None]
_s = {}
def flatten(a, k):
    """keep only a few solid tones"""
    m = a[..., 3] > .5; px = (a[..., :3] / np.maximum(a[..., 3:], 1e-3))[m]; cv2.setRNGSeed(2); q = px[np.random.default_rng(1).choice(len(px), min(len(px), 30000), False)]; pal = cv2.kmeans(F(q), k, None, (3, 30, .001), 3, cv2.KMEANS_PP_CENTERS)[2]
    c = cv2.bilateralFilter(F(a[..., :3] / np.maximum(a[..., 3:], 1e-3)), 7, .15, 5); d = np.stack([((c - p) ** 2).sum(2) for p in pal], 2); b = np.exp(-d * 900) + 1e-9; c = (b @ pal) / b.sum(2, keepdims=True); return np.dstack([c * a[..., 3:], a[..., 3:]])
def sheet(E, name):
    """cut a ChatGPT sheet into its separate elements, reading order"""
    if name not in _s:
        a = E.key(f"img/{name}.png"); m = (a[..., 3] > .4).astype(np.uint8); g = cv2.dilate(m, np.ones((25, 25), np.uint8)); n, l, st, ce = cv2.connectedComponentsWithStats(g); L = [(ce[i], st[i]) for i in range(1, n) if (m[l == i].sum() > 2500)]; L.sort(key=lambda q: (int(q[0][1] / (a.shape[0] / 2 + 1)), q[0][0])); _s[name] = []
        for c, (x, y, w, h, _) in L: s = a[y:y + h, x:x + w].copy(); ys, xs = np.where(s[..., 3] > .4); _s[name].append(s[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3])
    return _s[name]
def cel(a):
    """anime light: a hard-edged shadow on the side away from the moon, a lighter tone and a thin rim on the lit side"""
    h, w = a.shape[:2]; k = max(3, int(min(h, w) * .07)); al = np.pad(a[..., 3], k); b = cv2.GaussianBlur(al, (0, 0), k * .55); sh = lambda dx, dy: cv2.warpAffine(b, F([[1, 0, dx], [0, 1, dy]]), (al.shape[1], al.shape[0]))
    st = lambda v, w_: np.clip(v / w_ + .5, 0, 1); dark = st(.62 - sh(-k * .9, -k * .7), .05); lit = st(.62 - sh(k * .9, k * .7), .05) * (1 - dark); rim = st(.60 - cv2.warpAffine(al, F([[1, 0, max(2, k * .22)], [0, 1, max(2, k * .22)]]), (al.shape[1], al.shape[0])), .2); q = slice(k, -k)
    m = lambda v: v[q, q][..., None]; c = a[..., :3]; e = a[..., 3:]; c = c * (1 - .30 * m(dark)) + (e * F((.10, .17, .13))) * m(lit) * .55 + (e * F((.42, .72, .72)) - c) * m(rim) * .42; return np.dstack([np.clip(c, 0, 1), a[..., 3]]).astype(F)
_t = {}
def tint(E, sp, i, h, col, k, blur=0, flip=False):
    """element i of a sheet, height h, moved towards its layer colour by k (air)"""
    key = (sp, i, h, k, blur, flip, tuple(col))
    if key not in _t:
        a = sheet(E, sp)[i]; q = h / a.shape[0]; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC); a = np.clip(a, 0, 1)
        if flip: a = a[:, ::-1]
        if k < .9: a = cel(a)
        a = np.dstack([a[..., :3] * (1 - k) + col * a[..., 3:] * k, a[..., 3:]]).astype(F)
        if blur: a = cv2.GaussianBlur(cv2.copyMakeBorder(a, 3 * blur, 3 * blur, 3 * blur, 3 * blur, cv2.BORDER_CONSTANT, value=0), (0, 0), blur)
        _t[key] = a
    return _t[key]
def fill(out, y, col, lit=1.):
    """solid colour below the curve y (above y1)"""
    a, b = max(0, int(y.min()) - 1), H
    if a >= H: return
    d = Y[a:b] - y[None]; m = np.clip(d + .5, 0, 1)[..., None]; c = col * (1 + lit * .28 * np.exp(-np.maximum(d, 0) / 150)[..., None] + lit * .30 * np.clip(1.5 - np.abs(d - 3) / 2, 0, 1)[..., None]); out[a:b] = out[a:b] * (1 - m) + c * m   # lit crest, darker below
def put(out, s, x, y, clip=None):
    # sub-pixel, so that slow layers glide
    fx, fy = x - math.floor(x), y - math.floor(y); x, y = math.floor(x), math.floor(y); h, w = s.shape[:2]
    if x > W or x + w < 0 or y > H or y + h < 0: return
    if fx > .02 or fy > .02: s = cv2.warpAffine(s, F([[1, 0, fx], [0, 1, fy]]), (w + 1, h + 1)); h += 1; w += 1
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    q = s[y0 - y:y1 - y, x0 - x:x1 - x]; d = out[y0:y1, x0:x1]; d *= 1 - q[..., 3:]; d += q[..., :3]
def hill(u, b, a, s): return b + a * (.55 * np.sin(u / 430 + s) + .3 * np.sin(u / 190 + s * 2.3) + .15 * np.sin(u / 95 + s * 4.1))
def disc(out, x, y, r, col, al=1.):
    x0, y0, x1, y1 = [int(v) for v in (max(0, x - r - 2), max(0, y - r - 2), min(W, x + r + 2), min(H, y + r + 2))]
    if x1 <= x0 or y1 <= y0: return
    m = (np.clip(r - np.hypot(X[None, x0:x1] - x, Y[y0:y1] - y) + .5, 0, 1) * al)[..., None]; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + col * m
class World:
    """cam = list of (t0, d, dx, dy, dh): sideways, down into the water, up into the hall"""
    def __init__(s, E, cam, drift=20.): s.E, s.cam, s.v = E, cam, drift; r = np.random.default_rng(4); s.st = r.random((90, 5)); s.has = lambda n: os.path.exists(f"img/{n}.png")
    def at(s, t):
        x, y, h = s.v * t, -420 * (1 - ez(t / 3.2)), 0.
        for t0, d, dx, dy, dh in s.cam: e = ez((t - t0) / d); x += dx * e; y += dy * e; h += dh * e
        return x, y, h
    def layer(s, out, cx, cy, sp, b, a, sd, col, items, air, t, ph=0):
        u = X + cx * sp; oy = -cy * sp
        for n, i, U, h, *o in items:
            f = o and o[0] == "f"; q = tint(s.E, n, i, h, col, air, 0, bool(f)); x = U - cx * sp - q.shape[1] / 2
            if -q.shape[1] < x < W: put(out, q, x, float(hill(F([U]), b, a, sd)[0]) + oy - q.shape[0] + 8)
        fill(out, hill(u, b, a, sd) + oy, col)
    def front(s, out, cx, cy, items, t):
        for n, i, U, h, yb, *o in items:
            q = tint(s.E, n, i, h, FRONT, 1., 10, bool(o)); x = U - cx * 1.9 - q.shape[1] / 2
            if -q.shape[1] < x < W: sh = .02 * math.sin(t * 1.1 + U); w = q.shape[1]; q = cv2.warpAffine(q, F([[1, -sh, sh * q.shape[0]], [0, 1, 0]]), (w, q.shape[0])); put(out, q, x, yb - q.shape[0] - cy * 1.5)
