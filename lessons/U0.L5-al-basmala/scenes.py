"""The painted places of U0.L5 (ChatGPT: tools/u0l5bg.list, u0l5.list), the boat and its planks. The helpers come from U0.L3."""
import cv2, json, math, numpy as np, core as E, world as WO, islands as I
from painted import pic
F = np.float32; W, H = 1920, 1080; GOLD, CREAM = I.GOLD, I.CREAM; ez = WO.ez; cl = WO.clamp
_c = {}
def img(n):
    if n not in _c:
        try: a = cv2.imread(E.path(f"img/{n}.png"), -1).astype(F) / 255; a[..., :3] *= a[..., 3:]
        except AttributeError: a = cv2.imread(E.path(f"img/{n}.jpg")).astype(F) / 255
        _c[n] = a
    return _c[n]
def lay(o, n, z=1., px=960, py=540, dx=0., dy=0., tone=1.):
    """a painted layer, enlarged z times round the point px, py of the screen, then moved"""
    a = img(n)
    m = F([[z, 0, px * (1 - z) + dx], [0, z, py * (1 - z) + dy]])
    if a.shape[2] == 3: o[:] = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * F(tone)
    else: b = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR); o *= 1 - b[..., 3:]; o += b[..., :3] * tone
def at(z, px, py, dx=0., dy=0.): return lambda x, y: (px * (1 - z) + dx + z * x, py * (1 - z) + dy + z * y)
def stamp(o, a, x, y, k=1.):
    """premultiplied picture, centre at x, y (fractions of a pixel)"""
    WO.put(o, a if k >= 1 else (a * k).astype(F), x - a.shape[1] / 2, y - a.shape[0] / 2)
def fade(o, k, fn, dy=0.):
    """fn(out, dy) painted k strong (0..1), coming up from dy pixels lower"""
    if k >= .998: return fn(o, 0.)
    if k <= .004: return
    c = o.copy(); fn(c, dy * (1 - k)); o += (c - o) * k
def warp(src, z, ax, ay, bx, by):
    """the picture z times larger, its point ax, ay at bx, by of the screen"""
    return cv2.warpAffine(src, F([[z, 0, bx - z * ax], [0, z, by - z * ay]]), (W, H), flags=cv2.INTER_LINEAR if z >= 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
def ring(o, x, y, r, a, w=4, c=GOLD, a0=0., a1=2 * math.pi, wob=0., t=0.):
    """a circle of light or a piece of it; wob = it is not steady"""
    if a < .01 or r < 2: return
    u = np.linspace(a0, a1, 90); q = r + wob * np.sin(u * 9 + t * 11) + wob * .6 * np.sin(u * 17 - t * 17); I.line_(o, F(np.stack([x + q * np.cos(u), y + q * np.sin(u)], 1)), c, w, a)
def shadow(o, x, y, rx, ry, k=.4): o *= 1 - (np.exp(-(((WO.X[None] - x) / rx) ** 2 + ((WO.Y - y) / ry) ** 2) * 1.6) * k)[..., None]
def dark(o, x, y, rx, ry, k): o *= 1 - k * np.exp(-(((WO.X[None] - x) / rx) ** 4 + ((WO.Y - y) / ry) ** 4))[..., None]
def crescent(o, x, y, R, k=1.):
    I.glow(o, x, y, R * 3.4, GOLD, .22 * k); m, (a, b) = E.moon(x, y, R)(0); WO.put(o, (np.dstack([m[..., None] * CREAM, m]) * k).astype(F), a, b)
def stars(o, t, k=1., dx=0.):
    r = np.random.default_rng(5).random((46, 4))
    for x, y, s, p in r: WO.disc(o, x * W + dx, y * 520, .9 + 1.3 * s * s, CREAM, k * (.25 + .5 * (.5 + .5 * math.sin(t * (.8 + p) + p * 40))))
def matte(a, s=.80, v=.90):
    """the first painted objects are brighter than the places: less colour, a little darker, towards the teal of the course"""
    al = np.maximum(a[..., 3:], 1e-3); c = a[..., :3] / al; g = c.mean(2, keepdims=True); c = (g + (c - g) * s) * v; return np.dstack([np.clip(c * F((.96, 1., 1.02)), 0, 1) * a[..., 3:], a[..., 3]]).astype(F)
def ob(n, box, w, s=.80, v=.90):
    k = (n, box, round(w, 1), s, v)
    if k not in _c: _c[k] = matte(pic(E, n, box, w, None, 1.), s, v)
    return _c[k]
def text(o, i, x, y, h=None, col=CREAM, k=1., q=.5):
    a = E.tp(i)[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f = h / a.shape[0] if h else q; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)[..., None] * k; stamp(o, np.dstack([a * col, a]).astype(F), x, y)
CORAL, AMBER = F((.36, .42, .92)), F((.30, .66, .96))
_m = {}
def mip(n, box, s, v, cut=None):
    """the painted part (premultiplied) and its halves, for clean small sizes"""
    k = (n, box, s, v, cut)
    if k not in _m:
        a = matte(pic(E, n, box, box[2], None, 1.), s, v); a = cv2.copyMakeBorder(a, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)
        if cut == "front": h, w = a.shape[:2]; X = (np.arange(w) - w / 2) / 161; lip = 283 + 26 * np.sqrt(np.clip(1 - X * X, 0, 1)); a = (a * np.clip(np.arange(h)[:, None] - lip[None] + .5, 0, 1)[..., None]).astype(F)
        L = [a]
        while min(L[-1].shape[:2]) > 24 and len(L) < 5: L.append(cv2.resize(L[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
        _m[k] = L
    return _m[k]
def spr(o, L, px, py, x, y, s, th=0., k=1.):
    """part L, s times its painted size, turned by th round its point px, py, which goes to x, y"""
    if k <= .004 or s <= .01: return
    j = 0
    while j + 1 < len(L) and s * 2 ** (j + 1) <= 1.02: j += 1
    a = L[j]; h, w = a.shape[:2]; fx, fy = w / L[0].shape[1], h / L[0].shape[0]; c, n = math.cos(th) * s, math.sin(th) * s; px, py = px + 2, py + 2
    m = np.array([[c / fx, -n / fy, x - c * px + n * py], [n / fx, c / fy, y - n * px - c * py]]); q = m @ np.array([[0, w, 0, w], [0, 0, h, h], [1, 1, 1, 1.]]); x0, y0 = np.maximum(np.floor(q.min(1)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(q.max(1)).astype(int) + 2, (W, H))
    if x1 <= x0 or y1 <= y0: return
    m[:, 2] -= (x0, y0); b = cv2.warpAffine(a, F(m), (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR) * F(k); d = o[y0:y1, x0:x1]; d *= 1 - b[..., 3:]; d += b[..., :3]
# ---- the painted things: boxes in their pictures
HULL, SAIL = (49, 134, 955, 577), (1046, 356, 606, 308); PLANK, BRIDGE = (598, 186, 485, 81), (474, 517, 725, 303); QL, QR = (0, 67, 662, 762), (1019, 68, 661, 761); ISLE = ((45, 270, 475, 423), (575, 265, 504, 428), (1124, 262, 521, 431)); ANS = ((345, 64, 989, 221), (345, 359, 989, 222), (345, 656, 989, 221)); INK = F((.16, .24, .06))
def sea(o, t=0., day=0., moon=None, dx=0., z=1.):
    """the lagoon; day 0..1 = from night to first light"""
    if day < 1: lay(o, "l5b_sea", z, 960, 594, dx)
    if day > 0: d = np.empty_like(o); lay(d, "l5b_dawn", z, 960, 594, dx); o += (d - o) * day
    stars(o, t, 1 - day); moon and day < 1 and crescent(o, *moon, 1 - day)
def ripples(o, x, y, w, t=0., k=.5):
    for j in range(3): r = w * (.52 + .10 * j) + 8 * math.sin(t * 1.1 + j); u = np.linspace(-r, r, 60); I.line_(o, F(np.stack([x + u, y + 5 + 11 * j + 2.2 * np.sin(u / 47 + t * 1.3 + j)], 1)), F((.62, .74, .60)), 3, k * (.6 - .16 * j))
def boat(o, x, yw, w, t=0., text_=None, k=1., glow=1., tint=None, still=False):
    """the boat floats with its waterline at x (middle of the hull), yw; w = width of its picture; text_ = what is written on the sail"""
    if k <= .004: return x, yw
    s = w / 955; bob = 0 if still else 3 * math.sin(t * 1.2); th = 0 if still else .006 * math.sin(t * .9); y = yw + bob; H_, S_ = mip("l5boat", HULL, .85, .95), mip("l5boat", SAIL, .85, .90); mx, base = 505, 570
    r = np.zeros((H, W, 4), F); q = int(min(H, yw + 4)); shadow(o, x, yw + 12, w * .42, 22 * s + 8, .5 * k)
    c = np.zeros((H, W, 3), F); a = np.ones((H, W, 3), F)
    for v in (c, a): spr(v, H_, 512, base, x, y, s, th); spr(v, S_, 303, 8, x + (mx - 512) * s + (base - 90) * s * math.sin(th), y - (base - 88) * s, s, th * 1.6)
    al = np.clip(1 - (a - c).mean(2, keepdims=True), 0, 1); c[q:] = 0; al[q:] = 0
    n = min(q, H - q); m = np.arange(n)[:, None, None]; f = np.clip(1 - m / (190 * s + 60), 0, 1) * .26 * k; o[q:q + n] = o[q:q + n] * (1 - al[q - n:q][::-1] * f) + c[q - n:q][::-1] * f   # what the water gives back
    o *= 1 - al * k; o += c * k; ripples(o, x, yw + 4, w * .8, t, .5 * k); lx, ly = x + (28 - 512) * s, y - (base - 350) * s; I.glow(o, lx, ly, 190 * s + 30, GOLD if tint is None else tint, .75 * k * glow)
    if text_: sx, sy = x + (mx - 512) * s, y - (base - 88 - 165) * s; text(o, text_, sx, sy, 150 * s, INK, k)
    return x, y
def ends(x, yw, w): """the two ends of the boat where a plank rests: left, right"""; s = w / 955; return (x + (75 - 512) * s, yw - 152 * s), (x + (948 - 512) * s, yw - 152 * s)
def plank(o, hx, hy, x1, up=0., side=1, k=1.):
    """hinge on the quay at hx, hy; when it lies it reaches x1; up 0..1 = raised. side 1 = the hinge is at the right"""
    w = abs(hx - x1); L = mip("l5plank", PLANK, .9, .95); s = w / 455
    if side < 0: L = _m.setdefault("plankL", [a[:, ::-1].copy() for a in L])
    spr(o, L, 455 if side > 0 else 30, 40, hx, hy, s, side * 1.12 * up, k)
def quay(o, side, yw, q=.8, job=None, col=CREAM, k=1., t=0.):
    """side 1 = right; its foot goes under the water at yw. Returns the edge where the plank is fixed"""
    b = QR if side > 0 else QL; top = yw - 108; w = b[2] * q; x = W - w / 2 if side > 0 else w / 2; a = ob("l5quay", b, w, .8, .88); h = a.shape[0]; y0 = top - 529 * q; a = a[:int(round(yw - y0))].copy(); g = np.clip((np.arange(a.shape[0]) - (529 * q)) / (108.), 0, 1)[:, None, None]; a[..., :3] *= 1 - .45 * g; stamp(o, a, x, y0 + a.shape[0] / 2, k); ripples(o, x, yw, w * .9, t + side, .45 * k)
    sx = (W - (610 + 175) / 2 * q) if side > 0 else (610 + 175) / 2 * q; sy = y0 + (493 - 67) * q
    if job: text(o, job, sx, sy, 74, col, k)
    return ((W - w + 14, top + 10) if side > 0 else (w - 14, top + 10)), (sx, sy)
def isle(o, i, x, yb, w, t=0., k=1.): a = ob("l5isle", ISLE[i], w, .82, .88); shadow(o, x, yb - 14, w * .5, 26, .5 * k); stamp(o, a, x, yb - a.shape[0] / 2, k); ripples(o, x, yb - 16, w * .74, t + i, .5 * k)
def shore(o, t=0., bx=960, moon=(1560, 190, 58)): sea(o, t, moon=moon); boat(o, bx, 905, 780, t, "bas"); lay(o, "l5b_shore")
def tawba(o, t=0.): sea(o, t); lay(o, "l5b_tawba"); [I.glow(o, x, 560, 130, GOLD, .22) for x in (745, 1175)]
def pavilion(o, t=0.): lay(o, "l5b_sea", .8, 1500, 900); crescent(o, 1530, 250, 44); lay(o, "l5b_pavilion")
def longisle(o, t=0., z=1., px=960, py=700, day=0.): sea(o, t, day, z=1 + (z - 1) * .4); lay(o, "l5b_long", z, px, py); ripples(o, 960, 756 * z + py * (1 - z), 1900, t, .4)
def bridge(o, x, y, w=620, k=1., h=345):
    """it comes from under the lower edge of the screen"""
    a = cv2.resize(ob("l5plank", BRIDGE, w, .85, .85), (int(w), h), interpolation=cv2.INTER_LINEAR); stamp(o, a, x, y + a.shape[0] / 2, k)
def sail(o, x, y, w, kind=0, k=1.): a = ob("l5sail", ANS[kind], w, (.85, .7, .7)[kind], (.95, .95, .75)[kind]); stamp(o, a, x, y, k)
def beam(o, x0, x1, y, col=GOLD, k=1., r=11): I.glow(o, (x0 + x1) / 2, y, 200, col, .18 * k); I.line_(o, F(np.stack([np.linspace(x0, x1, 60), np.full(60, y)], 1)), col, r, .95 * k)
def spark(o, x, y, col=GOLD, k=1.): I.glow(o, x, y, 80, col, .8 * k); I.put_e(o, x, y, 13, 13, CREAM, k)
