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
def lay(o, n, z=1., px=960, py=540, dx=0., dy=0., tone=1.):
    """a painted layer, enlarged z times round the point px, py of the screen, then moved"""
    a = img(n); m = F([[z, 0, px * (1 - z) + dx], [0, z, py * (1 - z) + dy]])
    if a.shape[2] == 3: o[:] = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * tone
    else: b = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR); o *= 1 - b[..., 3:]; o += b[..., :3] * tone
def at(z, px, py, dx=0., dy=0.): return lambda x, y: (px * (1 - z) + dx + z * x, py * (1 - z) + dy + z * y)
def stamp(o, a, x, y, k=1.):
    """premultiplied picture, centre at x, y (fractions of a pixel)"""
    WO.put(o, a if k >= 1 else (a * k).astype(F), x - a.shape[1] / 2, y - a.shape[0] / 2)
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
def room(o, t, z=1., px=960, py=540, dx=0., dy=0., moon=True):
    lay(o, "l2b_sky"); stars(o, t); moon and crescent(o, 420 + dx * .1, 360 + dy * .1, 50 * (1 + (z - 1) * .3)); lay(o, "l2b_city", .8 * (1 + (z - 1) * .5), 0, 760, dx * .5 - 60, dy * .5 + 20); lay(o, "l2b_room", z, px, py, dx, dy)
def street(o, t, u, shop=None):
    """the way in: u 0 = the whole street, 1 = inside the shop. shop(out) paints the things of the shop at scale 1"""
    z = math.exp(math.log(5.) * u); q = math.exp(math.log(.44) * (1 - u) ** 1.0) if u < 1 else 1.
    lay(o, "l2b_sky"); stars(o, t); crescent(o, 1500 + 500 * u, 190 - 160 * u, 62); lay(o, "l2b_city", 1 + .5 * u, 960, 760, 0, -190 - 120 * u)
    r = np.zeros((H, W, 3), F); room(r, t); shop and shop(r)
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
