"""The entrance of a unit (owner, 2026-12-24): the big island of the unit and around it one small island for each lesson, with the object of the lesson; stones join them, the light goes from one to the next.
U = Unit(M, T, 0, OBJECTS); U.draw(out, (x, y, zoom), t, p)   p = -1 nothing yet, 0 = the first lesson is lit, 1 = the second...  M = islands.Map; objects = names of the functions below."""
import cv2, math, numpy as np
import world as WO, islands as I
from islands import F, W, H, ez, hx, C, S, GY, RX, RY, DEEP, Q, poly, line, ell, soft, over, ring, line_, put_e, glow, GOLD, CREAM, FOAM, STONE, DARK, TOP, TOPL, EDGE, CLIFF, CLIFD, PATH, CLOUD
N = 640; CX, CY = 320, 440; rx, ry, dp = 236, 128, 46; WOOD, WOODL, WOODD = hx("#8A5A2F"), hx("#B9822F"), hx("#5A361C")
P = lambda *p: [(CX + x, CY + y) for x, y in p]
def lum(im, x, y, r, a): d = np.clip(1 - np.hypot(np.arange(N, dtype=F)[None] - CX - x, np.arange(N, dtype=F)[:, None] - CY - y) / r, 0, 1); I.lay(im, (d * d * a)[..., None], GOLD)
# ---- the objects: f(U, im, t, u): u = seconds since the light arrived (big = always)
def mushaf(U, im, t, u):
    b = 1 + .25 * math.exp(-u) if u > 0 else 1; lum(im, 0, -130, 210, .5 * min(1, max(0, u)) * b)
    for q in (-1, 1): line(im, P((-92 * q, 34), (74 * q, -66)), WOODD, 26); line(im, P((-92 * q, 30), (74 * q, -70)), WOOD, 17)   # the stand, two crossed boards
    e = ez(u / 1.2) if u < 50 else 1
    for q in (-1, 1):
        x = np.linspace(0, 1, 30); sw = .35 + .65 * e; up = np.stack([CX + q * 168 * x * sw, CY - 196 - 26 * np.sin(np.pi * np.minimum(1, x * 1.15)) - 34 * x], 1); lo = up + F([[0, 122]]) * 1.; lo[:, 1] += 6 * x
        poly(im, np.vstack([up + (q * 9, 9), (lo + (q * 9, 13))[::-1]]), hx("#0E5A3E")); poly(im, np.vstack([up, lo[::-1]]), CREAM if q < 0 else hx("#E9DDB8"))
        for k in range(1, 6): m = up * (1 - k / 6.6) + lo * (k / 6.6); n = int(24 * min(1., max(0., (u - .8 - .12 * k) / .5))) if u < 50 else 24; n > 2 and line(im, (m[4:4 + n] if q < 0 else m[4:27][::-1][:n]), hx("#9C8A5C"), 5, .8)
def polished(U, im, t, u):   # tajwid = to make beautiful: a rough letter is wiped and shines
    poly(im, P((-96, 34), (96, 34), (72, -12), (-72, -12)), hx("#9A8A60")); poly(im, P((-72, -12), (72, -12), (58, -34), (-58, -34)), hx("#EADFB8")); a = U.T("ob", 190); h, w = a.shape[:2]; k = 1. if u > 50 else ez((u - .3) / 1.6); xx = np.arange(w, dtype=F); m = np.clip((xx - w * (1 - k) * 1.05) / 16 + (k > .999), 0, 1)[None, :, None]
    r = np.random.default_rng(1); g = cv2.GaussianBlur(F(r.normal(0, 1, (h, w))), (0, 0), 5); g = np.clip(.62 + g / g.std() * .13, .3, .9)[..., None]; al = a[..., 3:]; rough = np.dstack([hx("#8C8468") * g * al, al]); fine = np.dstack([GOLD * al, al]); over(im, rough * (1 - m) + fine * m, CX, CY - 22); lum(im, 0, -120, 200, .42 * k)
    if 0 < k < 1: x = -w / 2 + w * (1 - k); y = -120 + 34 * math.sin(u * 13); poly(im, ell(CX + x, CY + y, 38, 27, wob=.12, seed=2), CREAM); line(im, ell(CX + x, CY + y, 28, 17)[:40], hx("#CDBE93"), 4)
    for q, (x, y) in enumerate(((78, -208), (-90, -176), (96, -96))):
        s = max(0., math.sin(t * 1.7 + q * 2.1)) * k * 17; s > 2 and [line(im, P((x - s * c, y - s * d), (x + s * c, y + s * d)), CREAM, 4) for c, d in ((1, 0), (0, 1))]
def balance(U, im, t, u):   # the manifest mistake is heavy, the hidden one is light
    th = .20 * (1. if u > 50 else ez((u - .4) / 1.4) + .12 * math.exp(-1.4 * max(0, u - 1.8)) * math.sin(6 * max(0, u - 1.8))) + .012 * math.sin(t * 1.3); poly(im, P((-70, 34), (70, 34), (44, 10), (-44, 10)), WOODL); line(im, P((0, 16), (0, -218)), WOODL, 17); line(im, P((-4, 10), (-4, -212)), hx("#E9B75C"), 5); lum(im, 0, -140, 190, .3 * min(1, max(0, u)))
    c, s = math.cos(th), math.sin(th); a, b = (-136 * c, -206 - 136 * s), (136 * c, -206 + 136 * s); line(im, P(a, b), WOODL, 14); line(im, P((a[0], a[1] - 3), (b[0], b[1] - 3)), hx("#E9B75C"), 4); poly(im, ell(CX, CY - 206, 17, 17), GOLD)
    for (x, y), r_, col in ((b, 34, hx("#D9654F")), (a, 13, hx("#E9A58F"))):
        for q in (-54, 54): line(im, P((x, y), (x + q, y + 104)), CREAM, 3, .8)
        poly(im, ell(CX + x, CY + y + 100 - r_ * .8, r_, r_ * .92), col); poly(im, ell(CX + x - r_ * .3, CY + y + 100 - r_ * 1.1, r_ * .3, r_ * .24), CREAM, .5); poly(im, np.vstack([ell(CX + x, CY + y + 102, 64, 34, 0, 180)]), GOLD); poly(im, ell(CX + x, CY + y + 102, 64, 9), hx("#B9822F")); poly(im, ell(CX + x, CY + y + 100 - r_ * .8, r_, r_ * .92)[45:], col)
def refuge(U, im, t, u):   # to take shelter: the gate of the fortress closes, light inside
    a = WO.tint(U.E, "city", 4, 250, TOP, .02); over(im, a, CX, CY + 34); k = 1. if u > 50 else ez((u - .4) / 1.3); lum(im, 0, -60, 170, .55 * k); h = 96.
    for q in (-1, 1):
        w = 41 * (.22 + .78 * k); x0 = 41 * q; y0 = 32; arc = [(x0 - q * w * v, y0 - h - 38 * math.sin(math.pi / 2 * v)) for v in np.linspace(0, 1, 12)]; pts = [(x0, y0)] + arc + [(x0 - q * w, y0)]; poly(im, P(*pts), hx("#7A4A22")); line(im, P(*(pts + pts[:1])), WOODD, 4)
        for z in (.35, .68): line(im, P((x0 - q * w * z, y0 - 4), (x0 - q * w * z, y0 - h - 12)), WOODD, 3, .8)
        poly(im, ell(CX + x0 - q * w * .82, CY - 30, 5, 6), GOLD)
def firstdoor(U, im, t, u):   # the basmala: the open door at the beginning of a surah
    k = 1. if u > 50 else ez((u - .3) / 1.4); lum(im, 0, -80, 210, .55 * k); poly(im, P((-42, 30), (42, 30), (78, 96), (-78, 96)), hx("#FFE9B0"), .45 * k); poly(im, P((-52, 30), (-52, -84), (-30, -122), (0, -140), (30, -122), (52, -84), (52, 30)), hx("#FFDF96"), .85 * k); a = WO.tint(U.E, "garden", 4, 236, TOP, .02); over(im, a, CX, CY + 34)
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
