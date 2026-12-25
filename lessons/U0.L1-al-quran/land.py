"""The real map of the lands of the first Mushafs, flat: coast from Natural Earth (coast.json), rivers and towns by hand from their coordinates.
Land().draw(out, (lon, lat, pixels per degree), t); p(lon, lat) = where a place is on the screen. No borders are drawn: only the names of the lands."""
import cv2, json, math, os, numpy as np, world as WD
from things import *
KY = 1.16; J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "coast.json")))
SEA, SEA2, LAND, LANDH, FOAM, RIV = map(hx, ("#0B3A40", "#0E474C", "#175741", "#226B4E", "#5FA398", "#3E9C95"))
CITY = dict(makka=(39.83, 21.42), madina=(39.61, 24.47), sham=(36.29, 33.51), kufa=(44.40, 32.03), basra=(47.80, 30.50), yaman=(44.2, 15.35), bahrayn=(49.6, 26.0), armin=(43.6, 40.0), adhar=(47.6, 37.9))
RIVER = [[(39, 39), (38.4, 38), (38, 36.9), (38.3, 36), (39, 35.8), (40.2, 35.3), (41, 34.4), (42.4, 34.1), (43, 33.6), (43.9, 33), (44.3, 32.4), (44.6, 31.9), (45.3, 31.3), (46.3, 31), (47.4, 31), (48.1, 30.4), (48.6, 29.95)], [(39.6, 38.4), (40.2, 37.9), (41.5, 37.6), (42.4, 37.1), (43.1, 36.4), (43.4, 35.5), (43.8, 34.6), (44.4, 33.5), (45, 32.8), (45.9, 32.5), (46.5, 31.9), (47.3, 31.1), (47.4, 31)], [(33, 17.5), (32, 19), (31, 21), (32.9, 24.1), (32.7, 25.6), (32.4, 26.1), (31.7, 26.6), (31, 27.5), (30.8, 28.5), (31.2, 29.5), (31.2, 30.1), (30.6, 30.8), (30.4, 31.45)], [(31.2, 30.1), (31.4, 30.8), (31.8, 31.5)]]
HILLS = [(41.6, 38.7), (44.6, 38.5), (36.5, 38.2), (39.2, 40.4), (47.4, 35), (49.3, 33), (51, 31.4), (52.7, 29.6), (33, 37.2), (43.7, 16.8), (42.3, 18.7), (41, 20), (37.6, 27.4), (45.4, 41), (50, 36.5)]
PALMS = [(41, 25.2), (38.7, 23.4), (45.9, 32.4), (47, 29.6), (31.9, 28.4), (48.6, 25.2), (45.4, 14.6), (42.8, 30.6), (30.2, 26.4), (54.5, 24.3)]
def smooth(p, n=3):
    p = np.asarray(p, float)
    for _ in range(n): p = np.vstack([p[:1], np.stack([p[:-1] * .75 + p[1:] * .25, p[:-1] * .25 + p[1:] * .75], 1).reshape(-1, 2), p[-1:]])
    return p
class Land:
    area = ((22, 70), (11, 47), 420)   # where dunes and tufts are drawn, how many
    def __init__(s, E): s.E = E; s.L = [np.array(q) for q in J["land"]]; s.H = [np.array(q) for q in J["water"]]; s.R = [smooth(q) for q in RIVER]; s.cam = (42, 28, 50); s.gl = np.random.default_rng(5).random((260, 3)); s.c = {}
    def p(s, lon, lat): x, y, z = s.cam; return W / 2 + (lon - x) * z, H / 2 - (lat - y) * z * KY
    def at(s, k): return s.p(*CITY[k])
    def P(s, q): x, y, z = s.cam; return np.stack([W / 2 + (q[:, 0] - x) * z, H / 2 - (q[:, 1] - y) * z * KY], 1)
    def pic(s, n, i, h):
        if (n, i, h) not in s.c: s.c[n, i, h] = WD.tint(s.E, n, i, h, WD.NEAR, .0)
        return s.c[n, i, h]
    def base(s):
        z = s.cam[2]; v = np.linspace(0, 1, H)[:, None, None]; out = (SEA2 * (1 - v) + SEA * v) * np.ones((H, W, 1), F); m = np.zeros((H, W), np.uint8); fx = lambda q: [np.int32(np.clip(s.P(q), -3e4, 3e4) * 16)]; a = [fx(q)[0] for q in s.L]; h = [fx(q)[0] for q in s.H]
        for q in a: cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4)
        for q in h: cv2.fillPoly(m, [q], 0, cv2.LINE_AA, 4)
        far = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=9), (0, 0), 7).astype(F)[..., None] / 255; out = out * (1 - far * .30) + FOAM * .55 * far * .30; g = m.astype(F)[..., None] / 255
        sh = np.roll(m, (9, 0), (0, 1)).astype(F)[..., None] / 255; out = out * (1 - sh) + hx("#072A26") * sh; inn = cv2.GaussianBlur(m, (0, 0), 26).astype(F)[..., None] / 255; col = LANDH * (1 - np.clip(inn * 1.5 - .75, 0, 1)) + LAND * np.clip(inn * 1.5 - .75, 0, 1); out = out * (1 - g) + col * g
        ln = np.zeros((H, W), np.uint8); [cv2.polylines(ln, [q], True, 255, 2, cv2.LINE_AA, 4) for q in a + h]; ln = ln.astype(F)[..., None] / 255 * .8; out = out * (1 - ln) + hx("#C9A555") * ln
        for q in s.R: path(out, s.P(q), RIV, max(3, z * .10), 1.)
        rg = np.random.default_rng(12); k = m.astype(F)[..., None] / 255
        def inland(x, y): X, Y = s.p(x, y); return 0 <= X < W and 0 <= Y < H and inn[int(Y), int(X), 0] > .93
        for _ in range(s.area[2]):   # dunes of the desert, tufts where it is green
            x, y = rg.uniform(*s.area[0]), rg.uniform(*s.area[1]); X, Y = s.p(x, y); dry = y < 31.5; w = z * rg.uniform(.22, .5); u = np.linspace(-1, 1, 15)
            if not inland(x, y): continue
            if dry: path(out, np.stack([X + w * u, Y - w * .34 * np.cos(u * 1.57) * (1 - .3 * u)], 1), hx("#2F8159"), max(2, z * .035), .55)
            else: [path(out, [[X + q * z * .10, Y], [X + q * z * .16, Y - z * .16]], hx("#2F8A5C"), max(2, z * .03), .7) for q in (-1, 0, 1)]
        for x, y in HILLS:
            X, Y = s.p(x, y); r = z * .62
            for dx, k in ((-.75, .62), (.8, .55), (0, 1)): poly(out, [[X + dx * r - r * k, Y], [X + dx * r, Y - r * 1.15 * k], [X + dx * r + r * k, Y]], hx("#3E7A5E")); poly(out, [[X + dx * r, Y - r * 1.15 * k], [X + dx * r + r * k, Y], [X + dx * r + r * .15 * k, Y]], hx("#1C5240"))
        for i, (x, y) in enumerate(PALMS): X, Y = s.p(x, y); a_ = s.pic("trees", 2, 200); stamp(out, "palmtree", a_, X, Y, z * 1.35 / 200, piv=(.5, 1.))
        return out.astype(F)
    def draw(s, out, cam, t, near=1.):
        """cam = where the camera is; near = a very slow coming nearer (1 .. 1.03): the picture of the map is kept and only enlarged"""
        if cam != getattr(s, "bc", None): s.cam = cam; s.bc = cam; s.b = s.base()
        s.cam = (cam[0], cam[1], cam[2] * near); out[..., :3] = s.b if near == 1. else cv2.warpAffine(s.b, F([[near, 0, W / 2 * (1 - near)], [0, near, H / 2 * (1 - near)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        for a, b, c in s.gl:
            X, Y = s.p(15 + a * 60, 5 + b * 46)
            if 40 < X < W - 40 and 0 < Y < H - 4 and np.abs(s.b[int(H / 2 + (Y - H / 2) / near), int(W / 2 + (X - W / 2) / near)] - (SEA2 * (1 - Y / H) + SEA * Y / H)).sum() < .03: u = np.linspace(-1, 1, 9); path(out, np.stack([X + 5 * math.sin(t * .6 + c * 9) + 20 * u, Y + 4 * np.cos(u * 3.14)], 1), FOAM, 2, .25 + .2 * math.sin(t + c * 20))
    def town(s, out, k, el, size, a=1., lit=1., t=0.):
        """a town: a small building on its painted round of ground (paved for Madina, sand for the others), with a light that breathes. It comes with its light, without growing"""
        if a < .01: return
        X, Y = s.at(k); Y += 12 * (1 - a) ** 2; b = lit * (1 + .10 * math.sin(t * 1.5 + X * .01))
        if k == "makka": return s.kaaba(out, X, Y, size, a, b)
        pv = k == "madina"; g = raw("l1_town", (40, 225, 614, 369) if pv else (742, 247, 615, 347)); shadow(out, X, Y + size * .10, size * .72, size * .26, .45 * a); stamp(out, "gr" + str(pv), g, X, Y, 1.24 * size / g.shape[1], piv=(.5, .71 if pv else .65), k=a, col=.86)
        glow(out, X, Y - size * .25, size * .8, .50 * b * a); q = s.pic("city", el, 260); f = min(size / 260, size * 1.0 / q.shape[1]); shadow(out, X, Y + size * .08, q.shape[1] * f * .5, size * .07, .45 * a); stamp(out, "city%d" % el, q, X, Y + size * .10, f, piv=(.5, 1.), k=a)
    def kaaba(s, out, X, Y, size, a=1., b=1.):
        """Makka: the painted Ka'ba on its round of ground"""
        g = raw("l1_kaaba", (186, 66, 1015, 686)); shadow(out, X, Y + size * .10, size * .72, size * .26, .45 * a); glow(out, X, Y - size * .3, size * .8, .45 * a * b); stamp(out, "kaaba", g, X, Y, 1.24 * size / g.shape[1], piv=(.496, .82), k=a)
    def road(s, a, b, up, n=140): return curve(s.p(*a), s.p(*b), up, n)
def dots(out, p, u, t, k=1., col=None):
    """a caravan road: dots of light, up to u 0..1"""
    p = np.asarray(p); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; c = GOLD if col is None else col
    path(out, p[:max(2, int(len(p) * u))], c, 14, .13 * k)
    for q in np.arange(10, d[-1] * u, 22): poly(out, circ(np.interp(q, d, p[:, 0]), np.interp(q, d, p[:, 1]), 4.6), c, k)
