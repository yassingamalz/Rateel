"""The entrance of a unit (owner, 2026-12-24): the big island of the unit and around it one small island for each lesson, with the object of the lesson; stones join them, the light goes from one to the next.
U = Unit(M, T, 0, OBJECTS); U.draw(out, (x, y, zoom), t, p)   p = -1 nothing yet, 0 = the first lesson is lit, 1 = the second...  M = islands.Map; objects = names of the functions below."""
import cv2, math, numpy as np
import world as WO, islands as I
from islands import F, W, H, ez, hx, C, S, GY, RX, RY, DEEP, Q, poly, line, ell, soft, over, ring, line_, put_e, glow, GOLD, CREAM, FOAM, STONE, DARK, TOP, TOPL, EDGE, CLIFF, CLIFD, PATH, CLOUD
N = 640; CX, CY = 320, 440; rx, ry, dp = 236, 128, 46; WOOD, WOODL, WOODD = hx("#8A5A2F"), hx("#B9822F"), hx("#5A361C")
P = lambda *p: [(CX + x, CY + y) for x, y in p]
def lum(im, x, y, r, a): d = np.clip(1 - np.hypot(np.arange(N, dtype=F)[None] - CX - x, np.arange(N, dtype=F)[:, None] - CY - y) / r, 0, 1); I.lay(im, (d * d * a)[..., None], GOLD)
# ---- the objects: f(U, im, t, u): u = seconds since the light arrived (big = always)
_p = {}
def pic(E, name, box, w):
    """a painted object: box = (x, y, w, h) in the picture of engine/img, made w wide"""
    if (name, box, w) not in _p: x, y, bw, h = box; a = cv2.imread(E.path(f"img/{name}.png"), -1).astype(F)[y:y + h, x:x + bw] / 255; a[..., :3] *= a[..., 3:]; _p[name, box, w] = cv2.resize(a, None, fx=w / bw, fy=w / bw, interpolation=cv2.INTER_AREA).astype(F)
    return _p[name, box, w]
def at(im, a, x, y): h, w = a.shape[:2]; m = np.zeros_like(im); m2 = cv2.warpAffine(a, F([[1, 0, x], [0, 1, y]]), (N, N), flags=cv2.INTER_LINEAR); im *= 1 - m2[..., 3:]; im += m2
def spin(im, a, piv, x, y, th): c, s = math.cos(th), math.sin(th); m = cv2.warpAffine(a, F([[c, -s, x - c * piv[0] + s * piv[1]], [s, c, y - s * piv[0] - c * piv[1]]]), (N, N), flags=cv2.INTER_LINEAR); im *= 1 - m[..., 3:]; im += m
def shade(im, x, y, a, b, k=.34): d = np.clip(1.25 - np.hypot((np.arange(N, dtype=F)[None] - CX - x) / a, (np.arange(N, dtype=F)[:, None] - CY - y) / b), 0, 1) * k; im[..., :3] *= 1 - d[..., None]
def green(U, im, L):
    for sp, i, h, x, y in L: a = WO.tint(U.E, sp, i, h, TOP, .02); over(im, a, CX + x, CY + y)
def mushaf(U, im, t, u):   # the light comes: the lantern is lit, the lines appear on the pages
    green(U, im, [("trees", 0, 150, -178, 2), ("trees", 4, 62, 176, 6)]); shade(im, 0, 74, 214, 30); k = 1. if u > 50 else ez(u / 1.2); lum(im, 0, -70, 250, .42 * k); q = 392 / 883; a = pic(U.E, "u0mushaf", (101, 51, 883, 528), 392); X0, Y0 = CX - 196, CY + 88 - a.shape[0]; at(im, a, X0, Y0)
    for g in (0, 1):
        tl, tr, br, bl = [np.array(v, F) for v in (((378, 92), (524, 126), (524, 250), (356, 214)) if not g else ((577, 126), (724, 92), (746, 214), (577, 250)))]
        for j in range(6):
            v = (j + .9) / 6.6; n = 1. if u > 50 else min(1., max(0., (u - .7 - .16 * j - .1 * (1 - g)) / .5)); z = np.linspace(0, n * (1 if j < 5 else .6), 16); z = 1 - z
            if n > .05: L_ = (tl * (1 - v) + bl * v)[None] * (1 - z[:, None]) + (tr * (1 - v) + br * v)[None] * z[:, None]; L_[:, 1] -= 9 * np.sin(np.pi * z); line(im, np.stack([X0 + (L_[:, 0] - 101) * q, Y0 + (L_[:, 1] - 51) * q], 1), hx("#7A6A45"), 4, .75)
    lum(im, -139, 12, 90, .6 * k * (1 + .12 * math.sin(t * 5)))
def polished(U, im, t, u):   # tajwid = to make beautiful: on the bench of the craftsman a rough letter is polished and shines
    green(U, im, [("trees", 3, 150, -172, 4), ("garden", 2, 58, 178, 48)]); shade(im, 0, 78, 186, 28); q = 318 / 674; a = pic(U.E, "u0bench", (213, 48, 674, 517), 318); at(im, a, CX - 159, CY + 92 - a.shape[0]); y0 = CY + 92 - a.shape[0] + 178 * q; k = 1. if u > 50 else ez((u - .3) / 1.7); lum(im, 0, -210, 210, .45 * k)
    a = U.T("ob", 172); h, w = a.shape[:2]; xx = np.arange(w, dtype=F); e = w * (1 - k) * 1.1 - 10; m = np.clip((xx - e) / 14, 0, 1)[None, :, None]; r = np.random.default_rng(1); g = cv2.GaussianBlur(F(r.normal(0, 1, (h, w))), (0, 0), 4); g = np.clip(.60 + g / g.std() * .16, .28, .9)[..., None]; al = a[..., 3:]; yy = np.arange(h, dtype=F)[:, None, None] / h
    rough = np.dstack([hx("#8C8468") * g * al, al]); G = hx("#FFC94F") * (1 - yy) + hx("#D98A1C") * yy; rim = np.clip(al - np.pad(al, ((5, 0), (4, 0), (0, 0)))[:h, :w], 0, 1); fine = np.dstack([G * al * (1 - rim) + hx("#FFF0C2") * rim, al]); s_ = np.exp(-((xx - e - 6) / 9) ** 2)[None, :, None] * al * (0 < k < 1); c = rough * (1 - m) + fine * m; c[..., :3] = np.clip(c[..., :3] + s_, 0, 1) * 1.; poly(im, ell(CX + 4, y0 - 2, w * .40, 11), hx("#8E7B55"), .5); dk = cv2.dilate(cv2.copyMakeBorder(al[..., 0], 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=0), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); dk = cv2.GaussianBlur(dk, (0, 0), .8)[..., None]; over(im, np.dstack([hx("#5E3B12") * dk, dk]).astype(F), CX, y0 + 6); over(im, c.astype(F), CX, y0)
    for q_, (x, y) in enumerate(((84, -262), (-92, -236), (104, -170))):
        s = max(0., math.sin(t * 1.7 + q_ * 2.1)) * k * 17; s > 2 and [line(im, P((x - s * c, y - s * d), (x + s * c, y + s * d)), CREAM, 4) for c, d in ((1, 0), (0, 1))]
def balance(U, im, t, u):   # the manifest mistake is a heavy stone, the hidden one a pebble
    green(U, im, [("garden", 1, 74, -186, 40), ("garden", 3, 44, 118, 76)]); shade(im, 0, 72, 96, 20); th = .17 * (1. if u > 50 else ez((u - .4) / 1.4) + .12 * math.exp(-1.4 * max(0, u - 1.8)) * math.sin(6 * max(0, u - 1.8)) * (u > 1.8)) + .010 * math.sin(t * 1.3); a = pic(U.E, "u0scale", (77, 25, 192, 569), 128); lum(im, 0, -190, 210, .32 * min(1, max(0, u))); y0 = CY + 86 - a.shape[0]; at(im, a, CX - 64, y0)
    q = 372 / 719; b = pic(U.E, "u0scale", (330, 25, 719, 133), 372); py = y0 + 58; pan = pic(U.E, "u0scale", (521, 188, 329, 398), 140); g = 140 / 329
    for hk, hs in (((15, 116), 22), ((703, 116), 62)):
        dx, dy = (hk[0] - 357) * q, (hk[1] - 75) * q; x = CX + dx * math.cos(th) - dy * math.sin(th); y = py + dx * math.sin(th) + dy * math.cos(th); X0, Y0 = x - 70, y - 8; at(im, pan, X0, Y0); st = WO.tint(U.E, "lake", 6, hs, TOP, .02); over(im, st, x, Y0 + 296 * g); H_, W_ = pan.shape[:2]; xs = (np.arange(W_, dtype=F) / g - 165) / 158; f = 279 + 24 * np.sqrt(np.clip(1 - xs ** 2, 0, 1)); fr = pan * np.clip(np.arange(H_, dtype=F)[:, None] / g - f[None], 0, 1)[..., None]; at(im, fr.astype(F), X0, Y0)
    spin(im, b, (357 * q, 75 * q), CX, py, th)
def refuge(U, im, t, u):   # to take shelter: the gate of the fortress closes, light inside
    green(U, im, [("trees", 0, 170, -176, 0), ("trees", 2, 210, 176, 4)]); a = WO.tint(U.E, "city", 4, 250, TOP, .02); over(im, a, CX, CY + 34); k = 1. if u > 50 else ez((u - .4) / 1.3); lum(im, 0, -60, 170, .55 * k); h = 96.
    for q in (-1, 1):
        w = 41 * (.22 + .78 * k); x0 = 41 * q; y0 = 32; arc = [(x0 - q * w * v, y0 - h - 38 * math.sin(math.pi / 2 * v)) for v in np.linspace(0, 1, 12)]; pts = [(x0, y0)] + arc + [(x0 - q * w, y0)]; poly(im, P(*pts), hx("#7A4A22")); line(im, P(*(pts + pts[:1])), WOODD, 4)
        for z in (.35, .68): line(im, P((x0 - q * w * z, y0 - 4), (x0 - q * w * z, y0 - h - 12)), WOODD, 3, .8)
        poly(im, ell(CX + x0 - q * w * .82, CY - 30, 5, 6), GOLD)
def firstdoor(U, im, t, u):   # the basmala: the open door at the beginning of a surah
    green(U, im, [("trees", 3, 150, -160, 0), ("garden", 1, 80, 128, 44)]); k = 1. if u > 50 else ez((u - .3) / 1.4); lum(im, 0, -80, 210, .55 * k); poly(im, P((-42, 30), (42, 30), (78, 96), (-78, 96)), hx("#FFE9B0"), .45 * k); poly(im, P((-52, 30), (-52, -84), (-30, -122), (0, -140), (30, -122), (52, -84), (52, 30)), hx("#FFDF96"), .85 * k); a = WO.tint(U.E, "garden", 4, 236, TOP, .02); over(im, a, CX, CY + 34)
class Unit:
    def __init__(s, M, T, i, objects, stretch=1.):
        s.M, s.T, s.E, s.i, s.ob = M, T, M.E, i, objects; n = len(objects); s.n = n; s.k = .82 if n <= 6 else .64; A = np.radians(np.linspace(50, -230, n)) if n > 1 else [math.pi / 2]; s.pos = [(1010 * math.cos(a), 40 + 560 * math.sin(a)) for a in A]; s.base = [[s.islet(j, d) for d in (0, 1)] for j in range(n)]; s.roads = [s.road(j) for j in range(n - 1)]; s.boxes = {}
    def islet(s, j, on):
        im = np.zeros((N, N, 4), F); a, b, c, d, e = (TOP, TOPL, CLIFF, CLIFD, EDGE) if on else (hx("#2B5B4D"), hx("#346856"), hx("#2A4A3E"), hx("#203C32"), hx("#4B7F6C")); top = ell(CX, CY, rx, ry, wob=.03, seed=j + 20); low = ell(CX, CY + dp, rx * .95, ry * .96, wob=.04, seed=j + 21); hull = cv2.convexHull(F(np.vstack([top, low])))[:, 0]; poly(im, hull, d); g = np.zeros_like(im); r = np.random.default_rng(j); m = I.mask(im.shape, hull)
        for k in range(8): z = math.radians(166 - 21 * k); x, y = CX + rx * math.cos(z), CY + ry * math.sin(z); poly(g, [(x - 24, y - 10), (x + 20, y - 10), (x + 12, y + 26 + 14 * r.random()), (x - 13, y + 24 + 10 * r.random())], c)
        g *= m; im *= 1 - g[..., 3:]; im += g; poly(im, top, a); poly(im, ell(CX - 14, CY - 12, rx * .85, ry * .8, wob=.05, seed=j + 22), b, .8); line(im, np.vstack([top, top[:1]]), e, 5, .75)
        for _ in range(9): z, q = r.uniform(0, 2 * np.pi), .55 + .3 * r.random(); x, y = CX + rx * q * math.cos(z), CY + ry * q * math.sin(z); line(im, [(x - 8, y - 6), (x, y), (x + 7, y - 7)], a * .72, 3, .7)
        return im
    def road(s, j):
        a, b = np.array(s.pos[j]), np.array(s.pos[j + 1]); d = b - a; L = math.hypot(*d); v = d / L; e = lambda w: 1 / math.hypot(w[0] / (rx * s.k), w[1] / (ry * s.k)); p, q = a + v * (e(v) + 34) + (0, 14), b - v * (e(v) + 34) + (0, 14); l = math.hypot(*(q - p)); n = max(2, int(l / 74)); o = np.array([v[1], -v[0]]) * (1 if v[1] * 0 + v[0] < .2 else -1) * min(60, l * .12); return np.array([p + (q - p) * u + o * math.sin(math.pi * u) for u in (np.arange(n) + .5) / n])
    def draw(s, out, cam, t, p, life=1., mist=None):
        """mist[j] = seconds since the clouds of the small island j began to go (None: they go with the light)"""
        cx, cy, z = cam; X = lambda x: (x - cx) * z + W / 2; Y = lambda y: (y - cy) * z + H / 2; v = np.linspace(0, 1, H)[:, None, None]; out[:] = I.SEA0 * (1 - v) + I.SEA1 * v
        for a, b, c, d in s.M.gl[:260]:
            x, y = X(a * 4200 - 2100 + 26 * math.sin(t * .4 + d * 6)), Y(b * 2700 - 1350); w = (22 + 46 * c) * z ** .7; k = max(0., .13 + .13 * math.sin(t * .9 + d * 20)); xx = np.linspace(-w, w, 9); -90 < x < W + 90 and 0 < y < H and line_(out, np.stack([x + xx, y + 5 * z * np.cos(xx / w * np.pi)], 1), FOAM, max(1, int(3 * z)), k)
        for j, r in enumerate(s.roads):
            k_ = np.clip((p - j - .1) / .7, 0, 1) * len(r)
            for k, (x, y) in enumerate(r): on = ez((k_ - k) / .5); x_, y_ = X(x), Y(y + 3 * math.sin(t * 1.3 + k)); u = (t * .3 + k * .37) % 1; ring(out, x_, y_ + 8 * z, 27 * z * (1.1 + .6 * u), 27 * z * (1.1 + .6 * u) * Q, FOAM, .3 * (1 - u), max(1, int(3 * z))); put_e(out, x_, y_ + 9 * z, 27 * z, 16 * z, hx("#2C4438")); put_e(out, x_, y_, 27 * z, 15.5 * z, STONE * (1 - on) + GOLD * on); on > .02 and glow(out, x_, y_, 84 * z, GOLD, .34 * on)
        L = [(0., -1)] + [(s.pos[j][1], j) for j in range(s.n)]
        for y0, j in sorted(L):
            if j < 0:
                for r_ in range(3): u = (t * .16 + r_ / 3) % 1; ring(out, X(0), Y(0) + DEEP * z, (RX + 10 + 60 * u) * z, (RY + 8 + 44 * u) * z, FOAM, .3 * (1 - u), max(1, int(4 * z)))
                put_e(out, X(0), Y(0) + DEEP * z, (RX + 16) * z, (RY + 12) * z, FOAM, .3); glow(out, X(0), Y(-40), 620 * z, GOLD, .22); im = s.M.render(s.i, t, 1., s.i); WO.put(out, cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC).astype(F), X(0) - C * z, Y(0) - GY * z); continue
            x, y = s.pos[j]; y += 4 * math.sin(t * .8 + j); q = s.k * z; on = ez((p - j + .10) / .14); u = s.when[j](t) if hasattr(s, "when") else (99. if on > .5 else -1.); X_, Y_ = X(x), Y(y)
            if X_ + N * q < 0 or X_ - N * q > W or Y_ + N * q < 0 or Y_ - N * q > H: continue
            for r_ in range(2): v_ = (t * .18 + r_ / 2 + j * .2) % 1; ring(out, X_, Y_ + dp * q, (rx + 8 + 46 * v_) * q, (ry + 6 + 30 * v_) * q, FOAM, .3 * (1 - v_), max(1, int(3 * z)))
            put_e(out, X_, Y_ + dp * q, (rx + 13) * q, (ry + 9) * q, FOAM, .3); on > .01 and glow(out, X_, Y_ - 70 * q, 430 * q, GOLD, .34 * on); im = s.base[j][0] * (1 - on) + s.base[j][1] * on; o_ = np.zeros((N, N, 4), F); s.ob[j](s, o_, t, u)
            if on < .99: g = o_[..., :3] @ F((.2, .6, .2)); f = np.stack([g * .50, g * .60, g * .42], 2) + F((.13, .16, .05)) * o_[..., 3:]; o_ = np.dstack([o_[..., :3] * on + f * (1 - on), o_[..., 3]])
            im = im * (1 - o_[..., 3:]) + o_; WO.put(out, cv2.resize(im, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC).astype(F), X_ - CX * q, Y_ - CY * q); m = mist[j] if mist else (99. if on > .5 else -1.)
            for c, dx, dy, sc in ((0, -110, 26, .72), (1, 120, -50, .66)):
                w = min(1., max(0., (m - .2 * c) / 1.7)); e = w * w * (3 - 2 * w); a = .84 * (1 - ez((w - .3) / .7))
                if a > .01: g = s.M.cl[(c + j) % 3]; h = sc * q * (1 + .2 * e); g = cv2.resize(g, None, fx=h, fy=h, interpolation=cv2.INTER_AREA) * a; WO.put(out, g.astype(F), X_ + (dx + (-300, 310)[c] * e + 18 * math.sin(t * .3 + c * 2 + j)) * q - g.shape[1] / 2, Y_ + (dy + (20, -70)[c] * e) * q - g.shape[0] / 2)
