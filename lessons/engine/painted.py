"""The map of islands with the objects painted (Codex, 2026-12-24) in place of those drawn by code: M = Painted(E, T), used exactly like islands.Map. Pictures engine/img/p_*.png (tools/intro.list, tools/key.py); every movement is still made here."""
import cv2, math, numpy as np
import islands as I, world as WO
from islands import *
_p = {}
def pic(E, name, box, w, h=None, tone=.93):
    """a painted object: box = (x, y, w, h) in the picture, made w wide (and h high)"""
    k = (name, box, w, h, tone)
    if k not in _p: x, y, bw, bh = box; a = cv2.imread(E.path(f"img/{name}.png"), -1).astype(F)[y:y + bh, x:x + bw] / 255; a[..., :3] *= a[..., 3:] * F((tone, tone, tone * .97)); h = h or bh * w / bw; _p[k] = np.clip(cv2.resize(a, (int(round(w)), int(round(h))), interpolation=cv2.INTER_AREA if w <= bw else cv2.INTER_CUBIC), 0, 1).astype(F)
    return _p[k]
def spin(im, a, piv, x, y, th, k=1.):
    """a turned by th round its point piv, which goes to x, y"""
    c, s = math.cos(th) * k, math.sin(th) * k; r = int(1.5 * k * max(a.shape[:2])) + 2; x0, y0 = int(x) - r, int(y) - r; m = cv2.warpAffine(a, F([[c, -s, x - x0 - c * piv[0] + s * piv[1]], [s, c, y - y0 - s * piv[0] - c * piv[1]]]), (2 * r, 2 * r), flags=cv2.INTER_LINEAR); over(im, m, x0 + r, y0 + 2 * r)
WALK = (389, 12, 368, 652)
def person(im, q, y, k, a, E): b = pic(E, "p_walker", WALK, 100); h = 104 * k; f = h / b.shape[0]; glow4(im, q[0] + 24 * k, y - 34 * k, 110, .6 * a); over(im, cv2.resize(b, None, fx=f, fy=f, interpolation=cv2.INTER_AREA) * a, q[0], y + 3)
FIX = {(0, "trees", 4, -270): (-262, 40), (0, "garden", 1, -120): (104, 96), (3, "garden", 0, -140): (-226, 14), (3, "garden", 1, 300): (346, -4), (3, "garden", 3, 210): (222, 62), (5, "garden", 2, 320): (352, 22), (5, "trees", 4, -340): (-336, 2), (8, "city", 3, 190): (130, -104, 180), (8, "city", 3, -60): (-76, 12, 236), (8, "garden", 0, -230): (236, 96), (8, "garden", 1, 200): (344, 44), (8, "trees", 2, 300): (346, -30, 210), (10, "garden", 1, 330): (346, 6)}   # (island, sheet, element, x) -> its new place (x, y, height), or None to leave it out: nothing on the path, nothing out of the lawn (tools/places.py)
class Painted(Map):
    def __init__(s, E, tx=None):
        I.DEEP = 88; I.person = lambda im, q, y, k, a: person(im, q, y, k, a, E); super().__init__(E, tx); s.st = [pic(E, "p_seaset", b, 64) for b in ((944, 136, 192, 102), (55, 451, 193, 103))]; s.fi = pic(E, "p_seaset", (323, 418, 248, 158), 248); s.bi = pic(E, "p_seaset", (623, 400, 250, 176), 250)
    def _way(s, i):   # nearer to the front edge than in the old map: the things have room behind it
        a = s._land(i, i - 1)[0] if i else F((0, 24)); b = s._land(i, i + 1)[0] if i < 12 else F((-214, 74)); b = F((33, 18)) if i == 8 else b; u = np.linspace(0, 1, 40)[:, None]; m = F((0, 372)) if i != 3 else F((40, 360)); return a * (1 - u) ** 2 + 2 * m * u * (1 - u) + b * u ** 2
    def road(s, i):   # the side towards us is higher now: the stones begin under it
        a, b = F(POS[i][:2]) + s._land(i, i + 1)[1] * POS[i][2], F(POS[i + 1][:2]) + s._land(i + 1, i)[1] * POS[i + 1][2]; side = abs(b[0] - a[0]) > 230
        d = b - a; L = math.hypot(d[0], d[1] * 1.4); n = max(2, int(round(L / 70)) - 1); u = (np.arange(n) + 1.) / (n + 1); return a + d * u[:, None] + F((0, 26) if side else (30, 0)) * np.sin(np.pi * u)[:, None]
    def _land(s, i, j):
        """where the path of island i meets the shore towards j: the point on the edge of the lawn, and the landing on the water under it (the first stone lies one step after it)"""
        d = F(POS[j][:2]) - F(POS[i][:2])
        if abs(d[0]) > 600: e = 1 if d[0] > 0 else -1; g = math.radians(24); r = F((e * RX * .955 * math.cos(g), RY * .955 * math.sin(g))); return r, F((e * (RX + 20), RY * math.sin(g) + 58))
        if d[1] > 0: r = s._shore(i, j, .96); return r, r + F((d[0] * .06, 118))   # towards us: down the front
        r = s._shore(i, j, .97); return r, r + F((d[0] * .04, -34))   # away from us: the back edge, no cliff is seen
    def _full(s, i):
        """the path of an island as ONE line: landing, slope, lawn, slope, landing (owner, 2026-12-24)"""
        w = s.way[i]; P = [w]
        for k, j in ((0, i - 1), (-1, i + 1)):
            if not 0 <= j <= 12 or (i == 8 and k == -1): continue
            r, q = s._land(i, j); v = w[0] - w[2] if k == 0 else w[-1] - w[-3]; v = v / (np.hypot(*v) + 1e-6) * np.hypot(*(q - r)) * .55; u = np.linspace(0, 1, 14)[1:, None]; c = r + v; l = r * (1 - u) ** 2 + 2 * c * u * (1 - u) + q * u ** 2; P = [l[::-1]] + P if k == 0 else P + [l]
        return F(np.vstack(P))
    def pave(s, w, sand=False, seed=0, d=None):   # a paved path on the ground
        im = s.now; r = np.random.default_rng(seed); d = hx("#A97B3C") if sand else hx("#14523A"); line(im, w + (0, 4), d, 42, .55); line(im, w, hx("#8E7B55") if not sand else hx("#A0713A"), 36, .9); q = np.r_[0, np.cumsum(np.hypot(*np.diff(w, axis=0).T))]; n = int(q[-1] / 21)
        for j in range(n):
            e = (j + .5) * q[-1] / n; x, y = np.interp(e, q, w[:, 0]), np.interp(e, q, w[:, 1]); v = np.array([np.interp(e + 4, q, w[:, 0]) - np.interp(e - 4, q, w[:, 0]), np.interp(e + 4, q, w[:, 1]) - np.interp(e - 4, q, w[:, 1])]); v /= np.hypot(*v) + 1e-6
            for g in ((-1, 1) if j % 2 else (0,)): c = (CREAM * .86 if not sand else SANDL * 1.05) * r.uniform(.84, 1.02); X, Y = x - v[1] * 9 * g, y + v[0] * 9 * g * .8; poly(im, soft(ell(X, Y, 9.5 if g else 13, 6.4 if g else 8.6, n=8, wob=.16, seed=r.uniform(0, 9)), 1), c)
    def cloud(s, k):
        a = pic(s.E, "p_clouds", ((621, 68, 561, 233), (23, 73, 556, 228), (307, 388, 584, 217))[k], 540, None, .86); h = a.shape[0]; return a * np.clip((h - 2 - np.arange(h, dtype=F)) / (.30 * h), 0, 1)[:, None, None] ** .8   # the bottom melts into the air
    def begin(s, i, sand=False):
        s.L, s.I = [], i; s.now = np.zeros((S, S, 4), F); a = pic(s.E, "p_isleS", (144, 24, 908, 636), 840, 576) if sand else pic(s.E, "p_isle", (190, 73, 813, 558), 840)
        if i % 2: a = a[:, ::-1]
        if not sand: g = a[..., :3]; m = np.clip((g[..., 1:2] - g[..., 2:3]) * 6, 0, 1) * .30; a = np.dstack([g * (1 - m) + TOPL * .92 * a[..., 3:] * m, a[..., 3]]).astype(F)
        else: a = np.dstack([a[..., :3] * .88, a[..., 3]]).astype(F)
        over(s.now, a, C, GY - 238 + a.shape[0])
        if i == 9: s.pave(np.linspace(s.way[9][20], (0, 4), 20) + (C, GY), seed=40)
        s.full = {**getattr(s, "full", {}), i: s._full(i)}; s.pave(s.full[i] + (C, GY), sand, i)
        s.flush(); s.L.append(("p",))
    def quill(s, im, t):
        u = s.A(1); g = ez(u / .7) * (1 - ez((u - 2.3) / .8)); v = min(1., max(0., (u - .7) / 1.5)); h, w = s.i1.shape[:2] if s.tx else (260, 260); col = min(w - 1, max(0, int(w * (1 - v)))); ys = np.where(s.i1[:, max(0, col - 8):col + 9, 3] > .4)[0] if s.tx else []; yy = float(np.median(ys)) if len(ys) else h * .55
        s.qy = yy if not hasattr(s, "qy") or v in (0., 1.) else s.qy + .3 * (yy - s.qy); a = np.array([C + 256, GY + 22.]) * (1 - g) + np.array([C - 80 - w / 2 + col, GY + 16 - h + s.qy]) * g; a[1] -= 90 * math.sin(math.pi * g) * (g < .99); p = pic(s.E, "p_desk", (1013, 26, 25, 320), 21, 270); spin(im, p, (12, 268), a[0], a[1], .30 + .16 * g)
        if g < .5: b = s.ink; over(im, b[int(b.shape[0] * .52):], C + 256, GY + 78)   # the front of the inkwell hides the nib
    def springs(s, im, t):
        for x, y0, y1, w in s.falls:
            for k in range(7): u = (t * .8 + k * .618) % 1; v = min(1, u + .16); q = ((k % 5) - 2) / 2.6 * w; line(im, [(C + x + q, GY + y0 + (y1 - y0) * z) for z in (u, v)], CREAM, 3, .6)
            for k in range(3): u = (t * .45 + k / 3) % 1; line(im, ell(C + x, GY + y1 + 8, 12 + 62 * u, 5 + 22 * u), CREAM, 3, .5 * (1 - u))
        if not s.tx: return
        for k, (n, x, y, h) in enumerate((("s1", -170, -262, 140), ("s2", 122, -356, 150))):
            u = (s.A(2) - .9 * k) / 1.9; o_ = min(1, u * 3) * (1 - ez((s.act.get(3, -9.) + 1.5) / .6))
            if u > 0 and o_ > .01: e = ez(u); y0 = s.falls[k][2]; a = flat(s.tx(n, h), GOLD); Y = GY + y0 + (y - y0) * e + 6 * math.sin(t * 1.4 + k) * e; n_ = int(max(1, min(a.shape[0], a.shape[0] - (Y - GY - y0) if e > .4 else a.shape[0] * e * 2.5))); glow4(im, C + x, Y - h / 2, 130, .5 * o_); over(im, a[:n_] * o_, C + x, Y - a.shape[0] + n_)
    def put(s, n, i, h, x, y, sway=0., flip=False, sh=True):
        k = (s.I, n, i, x) if isinstance(n, str) else None
        if k in FIX:
            if FIX[k] is None: return
            x, y, *h_ = FIX[k]; h = h_[0] if h_ else h
        a = WO.tint(s.E, n, i, h, TOP, .02, 0, flip) if isinstance(n, str) else n; s.note(f"{n}{i}", a, x, y); super().put(n, i, h, x, y, sway, flip, sh)
    def note(s, n, a, x, y):   # for the check of the places: the foot of the thing on the ground
        q = a[int(a.shape[0] * .93):, :, 3].max(0) > .4; xs = np.where(q)[0]; m = a.shape[1] / 2; s.log = getattr(s, "log", {}); s.log.setdefault(s.I, []).append((n, x + xs.min() - m, x + xs.max() - m, y, a.shape[1], a.shape[0], x))
    def obj(s, n, box, w, x, y, h=None, sh=True): a = pic(s.E, n, box, w, h); s.note(n, a, x, y); sh and s.shadow(a, x, y, .30); over(s.now, a, C + x, GY + y); return a
    def island(s, i):
        if i == 3: w = s.way[3]; k = int(np.argmin(np.abs(w[20:, 1] - 16))) + 20; FIX[3, "garden", 4, 90] = (float(w[k, 0]) + 2, 16)   # the path goes through the gate
        if i not in (1, 2, 4, 6, 7, 9, 11, 12): return super().island(i)
        s.begin(i, i == 6); e, o = s.put, s.obj
        if i == 1:
            e("trees", 1, 230, -290, -80, .01); e("trees", 5, 240, 290, -90, .01); e("trees", 0, 180, 80, -150, .012); o("p_desk", (58, 99, 807, 530), 372, -80, 92); s.ink = pic(s.E, "p_desk", (943, 378, 172, 254), 104); s.note("ink", s.ink, 256, 78); over(s.now, s.ink, C + 256, GY + 78); a = flat(s.tx("i1", 250), GOLD) if s.tx else None; s.i1 = a
            if s.tx:
                h, w = a.shape[:2]; dk = cv2.GaussianBlur(cv2.dilate(cv2.copyMakeBorder(a[..., 3], 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=0), np.ones((5, 5))), (0, 0), 1.)[..., None]; dk = np.dstack([hx("#5E3B12") * dk, dk]).astype(F)
                def f(im, t): u = min(1., max(0., (s.A(1) - .7) / 1.5)); m = lambda n, z: np.clip((np.arange(n, dtype=F) - z - w * (1 - u) * 1.05) / 14 + u, 0, 1)[None, :, None]; u > 0 and (over(im, dk * m(w + 16, 8), C - 80, GY + 24), over(im, a * m(w, 0), C - 80, GY + 16))
                s.move(f)
            s.move(s.quill); e("trees", 4, 62, -340, -4, .012); e("garden", 3, 60, 110, 132, .05)
        if i == 2: e("trees", 0, 200, -330, -80, .012); e("trees", 0, 170, 350, -50, .012); o("p_springs", (19, 205, 465, 442), 330, -170, 84); o("p_springs", (582, 32, 595, 617), 400, 116, 104); s.falls = [(-165, 84 - 314 * .835, 84 - 314 * .19, 5), (122, 104 - 415 * .84, 104 - 415 * .175, 6)]; s.move(s.springs); e("garden", 3, 60, -40, 140, .05)
        if i == 4:
            e("trees", 1, 220, -300, -90, .01); e("trees", 0, 200, 310, -90, .012)
            a = pic(s.E, "p_river", (136, 24, 899, 627), 350, 316, .90); over(s.now, a, C - 62, GY + 150)
            W_, y, X_ = 560, 70, -50; a = o("p_bridge", (51, 143, 874, 388), W_, X_, y); h = a.shape[0]; b = pic(s.E, "p_bridge", (1025, 254, 68, 163), 45); x = X_ + (.4925 - .5) * W_
            s.move(lambda im, t: over(im, b, C + x, GY + y - h + b.shape[0] + 4 - 120 + 120 * ez((s.A(4) - 1.7) / .7) + 7 * math.sin(t * 1.3) * (1 - ez((s.A(4) - 1.4) / .5)))); e("garden", 3, 66, -260, 118, .05)
        if i == 6: o("p_dunes", (32, 246, 691, 214), 640, 20, -44, None, False); e("trees", 2, 300, 300, 20, .02); e("trees", 2, 230, -330, 20, .02); s.word("i6", 230, 20, 100, .01, hx("#5A2E12")); o("p_dunes", (775, 238, 382, 211), 216, -196, 104, None, False)
        if i == 7:
            e("trees", 1, 200, -310, -90, .01); e("trees", 1, 200, 320, -90, .01)
            for k, x, w in (("i7c", -210, 176), ("i7b", 0, 206), ("i7a", 210, 176)): y = 60 if x else 20; s.flush(); a = o("p_block", (319, 22, 556, 630), w, x, y); s.word(k, .56 * w, x - .02 * w, y - a.shape[0] * .27, 0., hx("#1B5A41"), False); s.jump({-210: .75, 0: .4, 210: .05}[x])
            e("garden", 3, 70, 104, 134, .05); e("garden", 2, 66, -100, 128, .015)
        if i == 9:
            e("trees", 0, 210, -310, -60, .012); e("trees", 0, 210, 310, -60, .012); e("city", 4, 330, 0, 14); e("garden", 2, 74, -262, 56, .015); e("garden", 2, 74, 262, 56, .015)
            def walk(im, t):
                u = s.A(9); v = .62 * ez((u - .6) / 1.7) + .38 * ez((u - s.go9) / 1.4)
                if u > 60: v = .62
                w = s.way[9] + (C, GY); q = np.array([w[20][0], w[20][1]]) * (1 - v) + np.array([C, GY - 2.]) * v; k = 1.6 * (1 - .30 * v); a = 1 - ez((v - .86) / .12); y = q[1] - 6 * abs(math.sin(u * 7)) * (0 < v < .61 or .63 < v < 1)
                if a > 0: person(im, q, y, k, a, s.E)
            s.go9 = 1e3; s.move(walk)
        if i == 11:
            e("trees", 5, 270, -310, -70, .01); e("trees", 5, 250, 320, -74, .01); W_, y = 490, 112; a = o("p_bigbook", (38, 12, 1124, 652), W_, 0, y); q = W_ / 1124; Z = lambda x, y_: np.array([C - W_ / 2 + ((x - 1280) / .5333 - 38) * q, GY + y - a.shape[0] + ((y_ - 760) / .5333 - 12) * q]); P_ = {-1: [Z(*v) for v in ((1444, 806), (1566, 812), (1566, 934), (1414, 924))], 1: [Z(*v) for v in ((1634, 812), (1756, 806), (1786, 924), (1634, 934))]}
            def rows(im, t):
                for g, (tl, tr, br, bl) in P_.items():
                    for k in range(1, 7):
                        n = min(1., max(0., (s.A(11) - .3 - .2 * (k - 1) - (1.2 if g < 0 else 0)) / .26)); v = (k - .5) / 6; z = 1 - np.linspace(0, n * (1 if k < 6 else .55), 14)
                        if n > .05: l = (tl * (1 - v) + bl * v)[None] * (1 - z[:, None]) + (tr * (1 - v) + br * v)[None] * z[:, None]; l[:, 1] -= 5 * np.sin(np.pi * z); line(im, l, hx("#7A6A45"), 5, .8)
            s.move(rows); e("trees", 4, 62, -334, 2, .012); e("garden", 2, 80, 344, 34, .015)
        if i == 12:
            e("trees", 0, 180, -350, -40, .012); W_, H_, y = 640, 430, 66; o("p_mount", (1, 5, 1197, 663), W_, 0, y, H_); Z = lambda a, b: (-W_ / 2 + (a / .5333 - 1) / 1197 * W_, y - H_ + ((b - 1140) / .5333 - 5) / 663 * H_); z = [Z(*v) for v in ((110, 1484), (425, 1405), (165, 1342), (430, 1285), (228, 1223), (338, 1158))]; s.top = np.array([(C + a, GY + b) for a, b in z]); x, b = Z(338, 1160); e("city", 5, 170, x, b, 0, False, False); [o("p_seaset", (933, 436, 226, 123), w, x, y_, None, False) for x, y_, w in ((-96, 82, 74), (54, 84, 80), (238, 82, 96), (142, 90, 56))]; e("trees", 4, 48, -26, 88, .012); e("garden", 3, 56, 190, 96, .05); e("garden", 2, 66, 356, 24, .015)
        s.flush(); return s.L
    def path(s, out, j, sx, sy, z, p, t):
        g = s.stones[j]; n = len(g); k_ = np.clip((p - j - .14) / .72, 0, 1) * n; f = 66 * z / 64; st = [cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA) for a in s.st]
        for k, (x, y) in enumerate(g):
            X, Y_ = sx(x), sy(y + 3 * math.sin(t * 1.3 + k)); on = ez((k_ - k) / .5); r = 30 * z
            if not (-60 < X < W + 60 and -60 < Y_ < H + 60): continue
            u = (t * .3 + k * .37) % 1; ring(out, X, Y_ + 8 * z, r * (1.1 + .6 * u), r * (1.1 + .6 * u) * Q, FOAM, .35 * (1 - u), max(1, int(3 * z))); a = (st[0] * (1 - on) + cv2.resize(st[1], st[0].shape[1::-1]) * on).astype(F); WO.put(out, a, X - a.shape[1] / 2, Y_ - a.shape[0] * .38)
            if on > .02: glow(out, X, Y_, r * 3.2, GOLD, .34 * on)
        if k_ > .5:
            q = np.array([[sx(x), sy(y)] for x, y in g]); u = np.linspace(0, min(k_ - .5, n - 1), max(2, int(k_ * 14))); f = u % 1; a = np.minimum(u.astype(int), n - 1); b = np.minimum(a + 1, n - 1); l = q[a] * (1 - f[:, None]) + q[b] * f[:, None]; l[:, 1] -= 40 * z * np.sin(np.pi * f); line_(out, l, GOLD, max(5, int(16 * z)), .22); line_(out, l, CREAM * .5 + GOLD * .5, max(2, int(5 * z)), .95)
            if k_ < n: glow(out, *l[-1], 70 * z, CREAM, .9)
    def bird(s, im, x, y, k, t, a):   # the doves of the first island
        b = s.bi[:, ::-1] if k < 2 else s.bi; v = .80 + .28 * math.sin(t * 13 + k * 2); over(im, cv2.resize(b, (72, int(51 * v)), interpolation=cv2.INTER_AREA) * a, x, y + 25 * v)
    def birds(s, out, sx, sy, z, t):
        for g, (x0, y0) in enumerate(((1250, 2130), (3780, 2790), (2620, 850))):
            for k in range(3):
                u = t * .32 + 1.1 * k + g; x = sx(x0 + 190 * math.cos(u) + 40 * k); y = sy(y0 + 80 * math.sin(u) - 30 * (k % 2)); w = (104 - 16 * k) * z
                if not (-120 < x < W + 120 and -120 < y < H + 120): continue
                a = s.bi if math.sin(u) < 0 else s.bi[:, ::-1]; v = .86 + .22 * math.sin(t * 6 + k * 1.7 + g); f = w / a.shape[1]; a = cv2.resize(a, (max(2, int(w)), max(2, int(a.shape[0] * f * v))), interpolation=cv2.INTER_AREA); WO.put(out, a.astype(F), x - a.shape[1] / 2, y - a.shape[0])
    def fish(s, out, sx, sy, z, t):
        for t0, x0, y0, d, k in s.leaps:
            u = (t - t0) / 1.05; R = 150 * k; hi = 150 * k
            for v0, x in ((0., x0 - d * R), (1., x0 + d * R)):
                w = (u - v0) * 1.05
                if 0 < w < 1.7:
                    for j in range(3):
                        q = (w - .16 * j) / 1.3
                        if 0 < q < 1: ring(out, sx(x), sy(y0), (20 + 150 * q) * k * z, (20 + 150 * q) * k * z * Q, FOAM * .5 + CREAM * .5, .75 * (1 - q), max(1, int(7 * z)))
                    for j in range(7):
                        h = w / (.42 + .05 * (j % 3))
                        if h < 1: put_e(out, sx(x + (j - 3) * 30 * k * h), sy(y0 - 4 * (60 + 26 * ((j * 5) % 4)) * k * h * (1 - h)), max(1.2, 9 * k * z), max(1.2, 11 * k * z), CREAM, .9 * (1 - h * h))
            if not 0 < u < 1: continue
            P = lambda v: np.array([x0 - d * R * math.cos(math.pi * v), y0 - hi * math.sin(math.pi * v) ** .9 if 0 < v < 1 else y0]); c = P(u); dv = P(min(.999, u + .02)) - P(max(.001, u - .02)); a = s.fi if d > 0 else s.fi[:, ::-1]; an = math.atan2(dv[1], dv[0]) if d > 0 else math.atan2(-dv[1], -dv[0])
            f = 230 * k * z / 248; h, w = a.shape[:2]; r_ = int(.75 * w * f) + 3; an += d * .28; m = cv2.warpAffine(a, F([[f * math.cos(an), -f * math.sin(an), r_ - f * (math.cos(an) * w / 2 - math.sin(an) * h / 2)], [f * math.sin(an), f * math.cos(an), r_ - f * (math.sin(an) * w / 2 + math.cos(an) * h / 2)]]), (2 * r_, 2 * r_), flags=cv2.INTER_AREA)
            X, Y = sx(c[0]) - r_, sy(c[1]) - r_; cut = int(sy(y0) - Y)   # under the water it is not seen
            if cut > 2: WO.put(out, m[:min(cut, 2 * r_)].astype(F), X, Y)
