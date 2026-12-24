"""The painted places of U0.L2 (ChatGPT: tools/u0l2bg.list) and its objects. Every function paints on out (H, W, 3) at any camera; used by story.py and lesson.py."""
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
def _hall(a):
    """the lantern of the hall hangs a little more to the right: the corner is for the small emblem"""
    b = a.copy(); b[:, :330] = a[:, 330:660][:, ::-1]; x = np.arange(330, dtype=np.float32); y = np.arange(420, dtype=np.float32); m = (np.clip((330 - x) / 120, 0, 1)[None] * np.clip(x / 40, 0, 1)[None] * np.clip((420 - y) / 120, 0, 1)[:, None])[..., None]; p = b[:420, 130:460]; b[:420, 130:460] = p + (a[:420, :330] - p) * m; return b
def lay(o, n, z=1., px=960, py=540, dx=0., dy=0., tone=1.):
    """a painted layer, enlarged z times round the point px, py of the screen, then moved"""
    a = img(n)
    if n == "l2b_hall": a = _c["hall"] = _c["hall"] if "hall" in _c else _hall(a)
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
FARS = dict(room=(.8, -60, 172, 420, 360, 50), hall=(.7, 330, 130, 1310, 318, 44))   # city: scale and place; moon: place and radius
def far(o, t, e, down=0., day=0., fly=0.):
    """what is seen out of the windows: e 0 = from the workshop, 1 = from the hall; down = the camera rises (px); day 0..1 = dawn comes"""
    c = [a + (b - a) * e for a, b in zip(FARS["room"], FARS["hall"])]; c[:3] = [a + (b - a) * fly for a, b in zip(c, (1.15, -150, -130))]; lay(o, "l2b_sky")
    if day > .01: d = np.empty_like(o); lay(d, "l2b_dawn", dy=-300); o += (d - o) * day
    stars(o, t, 1 - day); day < .99 and crescent(o, c[3], c[4] + down * .25, c[5], 1 - day); down < 900 and lay(o, "l2b_city", c[0], 0, 0, c[1], c[2] + down * .8)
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
SX = 1120   # where the stone stands in the workshop
# ---- places
def night(o, t, z=1., dx=0., dy=0., city=1.): lay(o, "l2b_sky", 1 + (z - 1) * .15, dx=dx * .1, dy=dy * .1); stars(o, t, 1., dx * .1); lay(o, "l2b_city", 1 + (z - 1) * .35, 960, 800, dx * .4, dy * .4) if city else None
def room(o, t, z=1., px=960, py=540, dx=0., dy=0., moon=1.):
    lay(o, "l2b_sky"); stars(o, t); moon > .01 and crescent(o, 420 + dx * .1, 360 + dy * .1, 50 * (1 + (z - 1) * .3), moon); lay(o, "l2b_city", .8 * (1 + (z - 1) * .5), 0, 760, dx * .5 - 60, dy * .5 + 20); lay(o, "l2b_room", z, px, py, dx, dy)
def street(o, t, u, shop=None, moon=1., inner=1.):
    """the way in: u 0 = the whole street, 1 = inside the shop. shop(out) paints the things of the shop at scale 1"""
    z = math.exp(math.log(5.) * u); q = math.exp(math.log(.44) * (1 - u) ** 1.0) if u < 1 else 1.
    lay(o, "l2b_sky"); stars(o, t); moon > .01 and crescent(o, 1500 + 500 * u, 190 - 160 * u, 62, moon); lay(o, "l2b_city", 1 + .5 * u, 960, 760, 0, -190 - 120 * u)
    r = np.zeros((H, W, 3), F); room(r, t, moon=inner); wide = cv2.copyMakeBorder(r, 0, 0, 0, 700, cv2.BORDER_REFLECT_101); shop and shop(r); wide[:, :W] = r; r = wide
    m = F([[q, 0, (960 - SX * q) * (1 - u) ** 1.3], [0, q, (892 - 1080 * q) * (1 - u) ** 1.3]]); s = cv2.warpAffine(r, m, (W, H), flags=cv2.INTER_AREA if q < .7 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a, b = cv2.warpAffine(np.ones((H, W), F), F([[z, 0, 960 * (1 - z)], [0, z, 720 * (1 - z)]]), (W, H)), None; h = np.zeros((H, W), F); f = at(z, 960, 720); x0, y0 = f(690, 470); x1, y1 = f(1232, 900); cv2.rectangle(h, (int(x0), int(y0)), (int(x1), int(y1)), 1., -1); o[:] = o * (1 - h[..., None]) + s * h[..., None]
    lay(o, "l2b_street", z, 960, 720)
    if u < .9: [I.glow(o, *f(x, 690), 150 * z, GOLD, .12) for x in (576, 1342)]
def inside(o, t, z=1.): lay(o, "l2b_gem", z, 960, 480, 0, 0, .95)
def hall(o, t, z=1., dx=0., dy=0.): night(o, t, 1., dx, dy, 0); crescent(o, 1310 + dx * .1, 318 + dy * .1, 44); lay(o, "l2b_city", .7, 1100, 800, dx * .4, -110 + dy * .4); lay(o, "l2b_hall", z, 960, 540, dx, dy, .92)
def terrace(o, t, z=1., dx=0., dy=0., up=0.): lay(o, "l2b_dawn", 1 + (z - 1) * .2, dx=dx * .1, dy=dy * .1 - 300); lay(o, "l2b_hills", 1 + (z - 1) * .5, 960, 800, dx * .4, dy * .4 - 40); lay(o, "l2b_terrace", z, 960, 1000, dx, dy)
# ---- objects
GEM = [(131, 169, 285, 449), (557, 169, 285, 449), (983, 169, 285, 449)]; CLOTH = (73, 137, 327, 206); FIVE = None
def matte(a, s=.80, v=.90):
    """the first painted objects are brighter than the places: less colour, a little darker, towards the teal of the course"""
    al = np.maximum(a[..., 3:], 1e-3); c = a[..., :3] / al; g = c.mean(2, keepdims=True); c = (g + (c - g) * s) * v; return np.dstack([np.clip(c * F((.96, 1., 1.02)), 0, 1) * a[..., 3:], a[..., 3]]).astype(F)
def ob(n, box, w, s=.80, v=.90):
    k = (n, box, round(w, 1), s, v)
    if k not in _c: _c[k] = matte(pic(E, n, box, w, None, 1.), s, v)
    return _c[k]
def bench(o, x=960, y=930, w=1500, k=1.): shadow(o, x, y + w * .10, w * .55, 60, .5); stamp(o, ob("l2_bench", (23, 247, 1354, 317), w, 1.05, .80), x, y)
def text(o, i, x, y, h=None, col=CREAM, k=1., q=.5):
    a = E.tp(i)[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f = h / a.shape[0] if h else q; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)[..., None] * k; stamp(o, np.dstack([a * col, a]).astype(F), x, y)
def table(w):
    """the flat dark middle of the clear stone, w px wide: 0..1, the size of its picture"""
    if ("table", w) not in _c:
        a = pic(E, "l2_gem", GEM[2], 285, None, 1.); d = (np.abs(a[..., :3].mean(2) * 255 - 36) < 9) & (a[..., 3] > .9); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.erode(d.astype(np.uint8), np.ones((5, 5), np.uint8))); m = cv2.dilate((l == l[225, 150]).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(F); h = ob("l2_gem", GEM[2], w, .72, .86).shape; _c["table", w] = cv2.resize(cv2.GaussianBlur(m, (0, 0), .7), (h[1], h[0]), interpolation=cv2.INTER_AREA)
    return _c["table", w]
def facets(o, x, y, w, k, t):
    """the faces round the letter shine: they belong to the stone, always"""
    if k < .01: return
    a = ob("l2_gem", GEM[2], w, .72, .86); h, w_ = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w_].astype(F); an = np.arctan2(yy - h / 2, xx - w_ / 2); m = a[..., 3] * (1 - table(w)) * (.45 + .35 * np.cos(an * 2 - t * 1.8)) * k; stamp(o, np.dstack([m[..., None] * (GOLD * .7 + CREAM * .3), m]).astype(F), x, y)
def plate(o, x, y, w, h, kind=0):
    """the plaque of an answer: 0 normal, 1 right, 2 wrong; the ends keep their shape, only the middle is stretched"""
    k = ("plate", w, h, kind)
    if k not in _c:
        b = ((353, 63, 694, 173), (353, 307, 694, 173), (353, 552, 694, 172))[kind]; a = matte(pic(E, "l2_plate", b, b[2], None, 1.), .85, (.9, 1.06, .72)[kind]); q = h / a.shape[0]; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); e = int(90 * q); m = cv2.resize(a[:, e:-e], (w - 2 * e, a.shape[0]), interpolation=cv2.INTER_LINEAR); _c[k] = np.hstack([a[:, :e], m, a[:, -e:]]).astype(F)
    stamp(o, _c[k], x, y)
def gem(o, x, y, w, cut=None, k=1., jim="jim", col=GOLD):
    """the stone; cut 0..1 = how far it has been polished, from the right. The letter in it never changes"""
    g = [ob("l2_gem", b, w, *q) for b, q in zip(GEM, ((.8, .82), (.8, .82), (.72, .86)))]; h, w_ = g[2].shape[:2]
    if k > 0: I.glow(o, x, y, w * 1.25, GOLD, .20 * k)
    stamp(o, g[2], x, y); jim and text(o, jim, x, y, h * .42, col)
    if cut is not None:
        X = np.arange(w_, dtype=F)
        for a, e in ((g[1], 1.12 * cut), (g[0], 1.4 * cut - .12)): stamp(o, (a * np.clip((w_ * (1 - e) - X) / 16 + .5, 0, 1)[None, :, None]).astype(F), x, y)
BEAD, LIT, STAR = (81, 306, 218, 174), (406, 303, 223, 180), (728, 264, 249, 250)
def strand(o, y, x0, x1, n, lit, s, star=()):
    """string of beads from right (first) to left; lit = {bead: 0..1}"""
    I.line_(o, np.stack([np.linspace(x0 - 24, x1 + 24, 40), np.full(40, y)], 1), GOLD * .8, 3, .9)
    for i in range(n):
        x = x1 - (x1 - x0) * i / (n - 1); k = lit.get(i, 0.) if isinstance(lit, dict) else 1. * (i in lit); k > .01 and I.glow(o, x, y, s * 1.5, GOLD, .55 * k)
        if i in star: stamp(o, ob("l2_strand", STAR, s * .98, .9, .95), x, y); continue
        stamp(o, ob("l2_strand", BEAD, s), x, y); k > .01 and stamp(o, ob("l2_strand", LIT, s, 1., 1.), x, y, k)
