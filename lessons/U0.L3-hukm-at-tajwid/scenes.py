"""The painted places of U0.L3 (ChatGPT: tools/u0l3bg.list, u0l3.list) and the balance. The helpers come from U0.L2."""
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
    if a.shape[2] == 3: o[:] = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * tone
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
# ---- places
def sky(o, t, mx, my, R=50, day=0.):
    lay(o, "l2b_sky")
    if day > .01: d = np.empty_like(o); lay(d, "l2b_dawn", dy=-300); o += (d - o) * day
    stars(o, t, 1 - day); day < .99 and crescent(o, mx, my, R, 1 - day)
def quay(o, t=0., z=1.):
    """the harbour; through the door one sees the house of weights with its balance"""
    sky(o, t, 1560, 190, 58); r = np.zeros((H, W, 3), F); house(r, t); balance(r, 1000, 1010, 1.15); q = .32; s = warp(r, q, 1000, 1010, 960, 742); m = np.zeros((H, W, 1), F); m[360:750, 820:1090] = 1; o[:] = o * (1 - m) + s * m; lay(o, "l3b_quay", z, 960, 700)
def house(o, t=0., z=1.): sky(o, t, 1690, 330, 44); lay(o, "l3b_sea", .7, 1700, 1080, 0, -270); lay(o, "l3b_house", z)
def doors(o, t=0.): sky(o, t, -300, 0); lay(o, "l3b_sea", 1., dy=60); lay(o, "l3b_doors")
def stairs(o, t=0.): sky(o, t, 1640, 200, 58); lay(o, "l3b_sea", 1., dy=40); lay(o, "l3b_stairs")
def seawall(o, t=0.): sky(o, t, 0, 0, day=1.); lay(o, "l3b_sea", 1., dy=60, tone=1.08); lay(o, "l3b_wall")
# ---- the balance
STAND, BEAM, PAN = (77, 25, 192, 569), (330, 25, 719, 133), (521, 188, 329, 398); DIAL, NEEDLE = (56, 130, 943, 508), (1181, 44, 45, 387)
TILE = dict(cream=(32, 210, 286, 367), green=(382, 210, 286, 367), coral=(732, 210, 286, 367), amber=(1082, 210, 286, 367)); INK = F((.16, .24, .06))
def turned(o, a, px, py, x, y, th):
    """picture a turned by th (radians, + = clockwise) round its point px, py, which goes to x, y"""
    c, s = math.cos(th), math.sin(th); m = F([[c, -s, x - c * px + s * py], [s, c, y - s * px - c * py]]); b = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR); o *= 1 - b[..., 3:]; o += b[..., :3]
def letter(o, job, x, y, w, h, col, k=1.):
    """a letter that stays inside w x h"""
    a = E.tp(job)[0]; ys, xs = np.where(a > .2); text(o, job, x, y, None, col, k, min(w / (np.ptp(xs) + 1), h / (np.ptp(ys) + 1)))
def tile(o, x, yb, w, kind, job, k=1.):
    """a letter on its tablet, standing on yb"""
    a = ob("l3tile", TILE[kind], w, .85, .92); stamp(o, a, x, yb - a.shape[0] / 2, k); job and letter(o, job, x, yb - a.shape[0] * .48, w * .74, a.shape[0] * .62, CREAM if kind == "green" else INK, k)
def dial(o, x, y, w, th, col=GOLD):
    """dial with its pivot at x, y; the needle out of its mark by th; the gap is filled with colour"""
    a = ob("l3dial", DIAL, w, .85, .85); q = w / 943; stamp(o, a, x, y - a.shape[0] / 2 + 20 * q); r = 400 * q
    if abs(th) > .01: u = np.linspace(0, th, 30); p = np.concatenate([np.stack([x + r * .97 * np.sin(u), y - r * .97 * np.cos(u)], 1), [[x, y]]]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(p * 16)], 255, cv2.LINE_AA, 4); m = m[..., None] / F(255) * .55; o *= 1 - m; o += m * col
    n = ob("l3dial", NEEDLE, 45 * q * 1.05, .95, 1.); turned(o, n, n.shape[1] / 2, n.shape[0] * .95, x, y, th)
def balance(o, x, yb, q=1.2, th=0., left=None, right=None, needle=None, col=GOLD):
    """yb = its foot; th = lean of the beam (+ = the right pan goes down); left, right = functions(out, x, y, q) that stand something on the pan at x, y"""
    shadow(o, x, yb - 6, 170 * q, 26 * q, .5); s = ob("u0scale", STAND, 192 * q); y0 = yb - 569 * q; stamp(o, s, x, y0 + s.shape[0] / 2); py = y0 + 62 * q
    needle is not None and dial(o, x, py - 26 * q, 250 * q, needle, col); b = ob("u0scale", BEAM, 719 * q); turned(o, b, 357 * q, 78 * q, x, py, th)
    p = ob("u0scale", PAN, 329 * q); h, w = p.shape[:2]; X = (np.arange(w) - w / 2) / (161 * q); lip = 281 * q + 26 * q * np.sqrt(np.clip(1 - X * X, 0, 1)); fm = np.clip(np.arange(h)[:, None] - lip[None] + .5, 0, 1)[..., None].astype(F)
    for sd, fn in ((-1, left), (1, right)):
        dx, dy = sd * 344 * q, 44 * q; hx = x + dx * math.cos(th) - dy * math.sin(th); hy = py + dx * math.sin(th) + dy * math.cos(th); cy = hy + h / 2 - 2 * q; stamp(o, p, hx, cy)
        if fn: shadow(o, hx, cy - h / 2 + 288 * q, 62 * q, 12 * q, .4); fn(o, hx, cy - h / 2 + 292 * q, q); stamp(o, (p * fm).astype(F), hx, cy)
