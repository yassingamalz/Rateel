"""The map of the course: 13 islands in the night sea, one for each unit, seen from above (owner, 2026-12-24), joined by stones that a thread of light turns on.
M = Map(E, T); M.draw(out, (x, y, zoom), t, p): camera on the point x,y of the map; p = how far the light has come (0 = first island, 12 = last).
Everything lives: trees, water, lamps, foam, boat, birds, fireflies; clouds lie on the islands still to come and open when the light arrives. M.name(...) = flat letters standing on the water, with their reflection."""
import cv2, math, numpy as np
import world as WO
F = np.float32; W, H = 1920, 1080; hx = WO.hx; ez = WO.ez
SEA0, SEA1 = hx("#0F4F45"), hx("#07302B"); TOP, TOPL, EDGE, CLIFF, CLIFD = map(hx, ("#1F7150", "#2B8A61", "#D9B565", "#7A5533", "#472F1D")); SANDC, SANDL = hx("#C99A52"), hx("#E0B870"); PATH = hx("#CDB57C"); FOAM = hx("#8FD9C0"); GOLD, CREAM = WO.GOLD, WO.CREAM; STONE = hx("#5E7A68"); DARK = hx("#062019"); CLOUD = hx("#2F6F62")
POS = [(4330, 2420, 1.12), (3170, 2480, 1.0), (2010, 2420, 1.0), (850, 2480, 1.0), (470, 1470, .86), (1530, 1430, 1.0), (2590, 1490, .88), (3620, 1420, .88), (4620, 1470, .86), (4330, 540, .86), (3190, 490, .86), (2060, 540, .86), (900, 480, .98)]
NAMES = ["الْمُقَدِّمَاتُ", "الْحُرُوفُ وَجِهَازُ النُّطْقِ", "مَخَارِجُ الْحُرُوفِ", "صِفَاتُ الْحُرُوفِ", "الأَخْطَاءُ فِي النُّطْقِ", "أَحْكَامُ النُّونِ وَالْمِيمِ", "الْمُدُودُ", "الْحَرَكَاتُ وَالسَّاكِنَانِ", "أَبْحَاثٌ مُتَفَرِّقَةٌ", "الْوَقْفُ وَالِابْتِدَاءُ", "الْهَمَزَاتُ وَالأَلِفَاتُ", "رَسْمُ الْمُصْحَفِ", "حِفْظُ الْقُرْآنِ الْكَرِيمِ"]
S = 1040; C = S / 2; GY = 620; RX, RY = 420, 236; DEEP = 62; Q = RY / RX   # canvas of an island, its centre, half axes of the top (the height of the camera), thickness
def mask(shape, p, a=1.):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.asarray(p) * 16))], 255, cv2.LINE_AA, 4); return F(m)[..., None] / 255 * a
def lay(im, m, c): im[..., :3] = im[..., :3] * (1 - m) + np.asarray(c, F) * m; im[..., 3:] = im[..., 3:] * (1 - m) + m
def poly(im, p, c, a=1.): lay(im, mask(im.shape, p, a), c)
def line(im, p, c, w, a=1.):
    m = np.zeros(im.shape[:2], np.uint8); cv2.polylines(m, [np.int32(np.round(np.asarray(p) * 16))], False, 255, max(1, int(w)), cv2.LINE_AA, 4); lay(im, F(m)[..., None] / 255 * a, c)
def soft(p, n=2):
    p = np.asarray(p, float)
    for _ in range(n): q = np.roll(p, -1, 0); p = np.stack([p * .82 + q * .18, p * .18 + q * .82], 1).reshape(-1, 2)
    return p
def ell(cx, cy, rx, ry, a0=0, a1=360, n=90, wob=0., seed=0):
    th = np.radians(np.linspace(a0, a1, n)); k = 1 + wob * (np.sin(3 * th + seed) * .6 + np.sin(5 * th + seed * 2.1) * .4); return np.stack([cx + rx * k * np.cos(th), cy + ry * k * np.sin(th)], 1)
def over(im, s, x, y):   # premultiplied s, foot at x, y
    h, w = s.shape[:2]; x, y = int(round(x - w / 2)), int(round(y - h)); x0, y0, x1, y1 = max(0, x), max(0, y), min(im.shape[1], x + w), min(im.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    q = s[y0 - y:y1 - y, x0 - x:x1 - x]; d = im[y0:y1, x0:x1]; d *= 1 - q[..., 3:]; d += q
def flat(a, c):   # texts and letters are always flat, one colour, like the lessons (owner, 2026-12-24)
    return np.dstack([a[..., 3:] * c, a[..., 3:]]).astype(F)
class Map:
    def __init__(s, E, tx=None):
        s.E, s.tx, s.fx, s.act, s.open, s.leaps = E, tx, {}, {}, {}, []; s.shore = lambda i, j: s._shore(i, j); s.way = [s._way(i) for i in range(13)]; s.isl = [s.island(i) for i in range(13)]; s.stones = [s.road(i) for i in range(12)]; s.gl = np.random.default_rng(7).random((620, 4)); s.cl = [s.cloud(k) for k in range(3)]; s.ff = np.random.default_rng(3).random((13, 14, 4)); s.boat = WO.tint(E, "lake", 2, 190, TOP, .02)
    def _shore(s, i, j, k=1.):   # point of the edge of i that looks at j (canvas of the island, from its centre)
        d = F(POS[j][:2]) - F(POS[i][:2]); a = math.atan2(d[1] + (90 if abs(d[0]) > 600 else 0), d[0] * Q); return F((RX * k * math.cos(a), RY * k * math.sin(a)))
    def _way(s, i):   # the path on the ground, from where one arrives to where one leaves
        a = s._shore(i, i - 1, .93) if i else F((0, 42)); b = s._shore(i, i + 1, .93) if i < 12 else F((-150, 60)); u = np.linspace(0, 1, 40)[:, None]; m = F((0, 318)); return a * (1 - u) ** 2 + 2 * m * u * (1 - u) + b * u ** 2
    def cloud(s, k):
        r = np.random.default_rng(k + 11); im = np.zeros((230, 520, 4), F); c = [(90 + 57 * j + r.uniform(-12, 12), 128 - 34 * math.sin(math.pi * (j + .5) / 7) + r.uniform(-8, 8), 46 + 34 * math.sin(math.pi * (j + .5) / 7)) for j in range(7)]
        for dy, col in ((14, CLOUD * .72), (0, CLOUD), (-13, CLOUD * 1.22)):
            for x, y, q in c: poly(im, ell(x, y + dy, q * (1 if dy >= 0 else .8), q * .62 * (1 if dy >= 0 else .75)), col)
        return im
    # ---- an island = a list of things: still pictures and things that move
    def begin(s, i, sand=False):
        s.L, s.I = [], i; im = s.now = np.zeros((S, S, 4), F); r = np.random.default_rng(i + 3); top = ell(C, GY, RX, RY, wob=.035, seed=i); low = ell(C, GY + DEEP, RX * .95, RY * .96, wob=.045, seed=i + 1); hull = cv2.convexHull(F(np.vstack([top, low])))[:, 0]; poly(im, hull, CLIFD); m = mask(im.shape, hull)
        g = np.zeros_like(im)
        for k in range(13): a = math.radians(168 - 13 * k + r.uniform(-3, 3)); x = C + RX * math.cos(a); y = GY + RY * math.sin(a); poly(g, [(x - 30, y - 14), (x + 26, y - 14), (x + 15, y + 34 + 20 * r.random()), (x - 16, y + 30 + 12 * r.random())], CLIFF)
        g *= m; im *= 1 - g[..., 3:]; im += g; a, b = (SANDC, SANDL) if sand else (TOP, TOPL); poly(im, top, a); poly(im, ell(C - 24, GY - 22, RX * .86, RY * .82, wob=.05, seed=i + 2), b, .8); line(im, np.vstack([top, top[:1]]), EDGE, 5, .6)
        for _ in range(26):   # tufts
            q, z = r.uniform(0, 2 * np.pi), math.sqrt(r.random()) * .88; x, y = C + RX * z * math.cos(q), GY + RY * z * math.sin(q); line(im, [(x - 9, y - 7), (x, y), (x + 8, y - 8)], a * .72, 3, .7)
        w = s.way[i] + (C, GY); line(im, w + (0, 3), a * .6, 40, .5); line(im, w, PATH if not sand else hx("#A97B3C"), 30, .8); s.flush(); s.L.append(("p",))
    def flush(s):
        ys, xs = np.where(s.now[..., 3] > .002)
        if len(ys): y, x = ys.min(), xs.min(); s.L.append(("s", s.now[y:ys.max() + 1, x:xs.max() + 1].copy(), x, y))
        s.now = np.zeros((S, S, 4), F)
    def jump(s, d): s.flush(); _, a, x, y = s.L.pop(); s.L.append(("j", a, x + a.shape[1] // 2, y + a.shape[0], d))
    def shadow(s, a, x, y, k=.42):   # the moon is up on the left: the shadow lies on the ground to the right
        h, w = a.shape[:2]; fl, sh = .34, .46; m = cv2.warpAffine(a[..., 3], F([[1, -sh, C + x - w / 2 + sh * h], [0, -fl, GY + y + fl * h - 6]]), (S, S)); g = mask((S, S), ell(C, GY, RX * .985, RY * .985, wob=.035, seed=s.I))[..., 0]; s.now[..., :3] = s.now[..., :3] * (1 - (cv2.GaussianBlur(m, (0, 0), 2) * g * k)[..., None])
    def put(s, n, i, h, x, y, sway=0., flip=False, sh=True):
        a = WO.tint(s.E, n, i, h, TOP, .02, 0, flip) if isinstance(n, str) else n
        if sh: s.shadow(a, x, y)
        if sway: s.flush(); s.L.append(("a", a, C + x, GY + y, sway))
        else: over(s.now, a, C + x, GY + y)
    def move(s, f): s.flush(); s.L.append(("f", f))
    def word(s, k, h, x, y, bob=0., c=GOLD, sh=True):
        if not s.tx: return
        a = flat(s.tx(k, h), c)
        if sh: s.shadow(a, x, y, .4)
        if bob: s.flush(); s.L.append(("b", a, C + x, GY + y, bob))
        else: over(s.now, a, C + x, GY + y)
    def A(s, i): return s.act.get(i, 99.)
    def pool(s, x, y, rx, ry, rim=CREAM):
        im = s.now; poly(im, ell(C + x, GY + y, rx + 12, ry + 9), rim * .7); poly(im, ell(C + x, GY + y - 5, rx + 12, ry + 9), rim); poly(im, ell(C + x, GY + y - 1, rx, ry), hx("#0F5A58")); poly(im, ell(C + x, GY + y + 6, rx * .97, ry * .92), hx("#2C9A90"))
        def f(im, t):
            for k in range(3): u = (t * .22 + k / 3) % 1; line(im, ell(C + x, GY + y + 4, rx * .92 * u, ry * .88 * u), CREAM, 3, .45 * (1 - u))
        s.move(f)
    def write(s):
        if not s.tx: return
        a = flat(s.tx("i1", 260), GOLD); s.i1 = a; h, w = a.shape[:2]
        def f(im, t): u = min(1., max(0., (s.A(1) - .7) / 1.5)); b = a * np.clip((np.arange(w, dtype=F) - w * (1 - u) * 1.05) / 14 + u, 0, 1)[None, :, None]; u > 0 and over(im, b, C - 70, GY + 64)
        s.move(f)
    def quill(s, im, t):
        u = s.A(1); g = ez(u / .7) * (1 - ez((u - 2.3) / .8)); v = min(1., max(0., (u - .7) / 1.5)); h, w = s.i1.shape[:2] if s.tx else (260, 260); col = min(w - 1, max(0, int(w * (1 - v)))); ys = np.where(s.i1[:, max(0, col - 8):col + 9, 3] > .4)[0] if s.tx else []; yy = float(np.median(ys)) if len(ys) else h * .55
        s.qy = yy if not hasattr(s, "qy") or v in (0., 1.) else s.qy + .3 * (yy - s.qy); a = np.array([C + 230, GY + 4.]) * (1 - g) + np.array([C - 70 - w / 2 + col, GY + 64 - h + s.qy]) * g; a[1] -= 90 * math.sin(math.pi * g) * (g < .99); d = np.array([98 + 40 * g, -270.]); line(im, [a, a + d], hx("#8A5A2B"), 17); line(im, [a + (-4, -6), a + d + (-6, 2)], hx("#C98F4C"), 6); g > .5 and poly(im, ell(*a, 7, 7), hx("#2A1B0C"))
    def springs(s, im, t):
        if not s.tx: return
        for k, (n, x, y, h) in enumerate((("s1", -166, -345, 150), ("s2", 122, -425, 165))):
            u = (s.A(2) - .9 * k) / 1.9; o_ = min(1, u * 3) * (1 - ez((s.act.get(3, -9.) + 1.5) / .6))
            if u > 0 and o_ > .01: e = ez(u); y0 = 40; a = flat(s.tx(n, h), GOLD); Y = GY + y0 + (y - y0) * e + 6 * math.sin(t * 1.4 + k) * e; n_ = int(max(1, min(a.shape[0], a.shape[0] - (Y - GY - y0) if e > .4 else a.shape[0] * e * 2.5))); glow4(im, C + x, Y - h / 2, 130, .5 * o_); over(im, a[:n_] * o_, C + x, Y - a.shape[0] + n_)
    def fall(s, x, y0, y1, w0, w1):
        poly(s.now, [(C + x - w0, GY + y0), (C + x + w0, GY + y0), (C + x + w1, GY + y1), (C + x - w1, GY + y1)], hx("#5FC4B4"))
        def f(im, t):
            for k in range(9): u = (t * .8 + k * .618) % 1; v = min(1, u + .2); q = (k % 5 - 2) / 2.6; line(im, [(C + x + q * (w0 + (w1 - w0) * z), GY + y0 + (y1 - y0) * z) for z in (u, v)], CREAM, 4, .7)
            for k in range(6): a = t * 3 + k * 1.05; poly(im, ell(C + x + w1 * 1.3 * math.cos(k * 1.05), GY + y1 + 5 + 5 * math.sin(k * 1.05), 13 + 4 * math.sin(a), 8 + 3 * math.sin(a)), CREAM, .55)
        s.move(f)
    def island(s, i):
        s.begin(i, i == 6); e, g, c = s.put, GY, C
        def P(p): return [(C + x, GY + y) for x, y in p]
        im = lambda: s.now
        if i == 0: e("trees", 2, 240, -300, -70, .02); e("trees", 0, 215, 300, -84, .012); e("trees", 0, 180, 352, -10, .012); e("city", 0, 420, 0, 20); e("trees", 4, 74, -270, 96, .012); e("trees", 3, 150, -345, 46, .012); e("garden", 2, 84, 236, 104, .015); e("garden", 3, 80, 120, 196, .05); e("garden", 1, 96, -120, 200)
        if i == 0:
            def doves(im, t):
                u = s.A(0)
                for k in range(10):
                    v = (u - .25 * (k % 5) - 2.3 * (k // 5)) / 3.2; k %= 5
                    if 0 < v < 1: x, y = C + (k - 2) * 50 + (k - 1.6) * 210 * v, GY - 300 - 330 * v ** .8 + 20 * math.sin(6 * v + k); w = 26; b = math.sin(t * 13 + k * 2); a_ = min(1, 6 * v) * min(1, 4 * (1 - v)); s.bird(im, x, y, k, t, a_) if hasattr(s, "bird") else poly(im, [(x - w, y - w * .8 * b), (x, y - 5), (x + w, y - w * .8 * b), (x + 3, y + 9)], CREAM, a_)
            s.move(doves)
            def door(im, t):   # the last words: the traveller goes up the path, on «bismillah» the door opens and he goes in
                u = s.A(13)
                if not 0 < u < 60: return
                d, hw, x0, y1, ys_, y0 = ez((u - s.go13) / .9), 32.5, C, GY + 14.5, GY - 41., GY - 73.
                arch_ = lambda a, b: [(x0 + a, y1)] + [(x0 + v, y0 + (ys_ - y0) * (abs(v) / hw) ** 1.7) for v in np.linspace(a, b, 14)] + [(x0 + b, y1)]
                if d > .01:
                    poly(im, arch_(-hw, hw), hx("#C98425")); poly(im, [(x0 + v * .62, y1 + (p - y1) * .86) for v, p in [(q[0] - x0, q[1]) for q in arch_(-hw, hw)]], hx("#E9A940")); glow4(im, x0, GY - 60, 90, .55 * d); poly(im, [(x0 - hw, y1), (x0 + hw, y1), (x0 + hw + 46, y1 + 74), (x0 - hw - 46, y1 + 74)], hx("#FFE9B0"), .17 * d)
                w = s.way[0] + (C, GY); v = ez(u / 2.1); g = ez((u - s.go13 - .6) / 1.25); p = 17 * (1 - v); i_ = int(p); q = w[i_] + (w[min(i_ + 1, len(w) - 1)] - w[i_]) * (p - i_); q = np.array([q[0], q[1] - 30 * g]); k = (1.25 - .33 * v) * (1 - .16 * g); a = min(1, u * 3) * (1 - ez((g - .72) / .28))
                if a > 0: person(im, q, q[1] - 5 * abs(math.sin(u * 7)) * (0 < v < .97 or 0 < g < 1), k, a)
                if d > .01:   # the two leaves, hinged at the sides
                    c_ = 1 - .74 * d
                    for m in (-1, 1):
                        L_ = [(x0 + m * (hw - (hw - abs(x - x0)) * c_), y + (5 * d * (hw - abs(x - x0)) / hw if y == y1 else -4 * d * (hw - abs(x - x0)) / hw)) for x, y in (arch_(0, hw) if m > 0 else arch_(-hw, 0))]
                        poly(im, L_, hx("#B9822F")); line(im, L_ + L_[:1], hx("#5A361C"), 2.5); [line(im, [(x0 + m * (hw - hw * c_ * .5), y) for y in (yy, yy + 12)], hx("#FFD77A"), 4 * c_ + 1) for yy in (GY - 34, GY - 14, GY + 0)]
            s.go13 = 1e3; s.move(door)
        if i == 1:
            e("trees", 1, 230, -270, -70, .01); e("trees", 5, 240, 285, -78, .01); e("trees", 0, 180, 60, -140, .012)
            poly(im(), P([(-250, 90), (-170, -50), (100, -50), (90, 90)]), hx("#2A170C")); poly(im(), P([(-250, 80), (-170, -60), (100, -60), (90, 80)]), hx("#5A361C")); line(im(), P([(-226, 68), (-160, -48), (88, -48), (78, 68), (-226, 68)]), hx("#8A5A2F"), 4); s.write(); [poly(im(), ell(C + 226, GY + y, 62, 34), k) for y, k in ((60, hx("#0A2B22")),)]; poly(im(), P([(164, 0), (288, 0), (288, 60), (164, 60)]), hx("#12402F")); poly(im(), ell(C + 226, GY, 62, 34), GOLD); poly(im(), ell(C + 226, GY, 49, 25), hx("#081C16")); s.move(s.quill); e("trees", 4, 70, -330, 60, .012); e("garden", 3, 76, 150, 190, .05)
        if i == 2:
            e("trees", 0, 200, -300, -90, .012); e("trees", 0, 170, 330, -60, .012)
            for x, y, h, w in ((-150, -10, 300, 250), (110, 6, 400, 330)):
                poly(im(), soft(P([(x - w * .6, y + 6), (x - w * .38, y - h * .55), (x - w * .1, y - h), (x + w * .16, y - h * .95), (x + w * .42, y - h * .5), (x + w * .6, y + 10)])), hx("#47695A")); poly(im(), soft(P([(x - w * .6, y + 6), (x - w * .38, y - h * .55), (x - w * .1, y - h), (x - w * .02, y - h * .5), (x - w * .16, y + 14)])), hx("#6F8C75")); poly(im(), soft(P([(x - w * .24, y - h * .78), (x - w * .1, y - h * 1.02), (x + w * .16, y - h * .97), (x + w * .28, y - h * .74), (x + w * .1, y - h * .82), (x - w * .06, y - h * .74)])), TOPL)
                s.pool(x + 4, y + 40, w * .36, w * .17); s.fall(x + 2, y - h * .76, y + 36, w * .07, w * .12)
            s.move(s.springs); e("lake", 1, 130, -330, 70, .03); e("trees", 4, 74, 290, 90, .012); e("lake", 0, 60, 122, 66, 0, False, False); e("garden", 3, 76, -90, 196, .05)
        if i == 3: e("trees", 3, 260, -240, -76, .012); e("trees", 3, 240, 250, -84, .012); e("garden", 0, 210, -140, 30); e("garden", 4, 300, 90, 34); e("garden", 2, 110, -290, 70, .015); e("garden", 1, 110, 300, 60); e("garden", 3, 100, 210, 130, .05); e("garden", 2, 84, -60, 206, .015); e("trees", 4, 70, -190, 160, .012)
        if i == 3:
            b = WO.tint(s.E, "butterfly", 0, 120, TOP, .02) if False else cv2.resize(s.E.img("butterfly"), None, fx=.16, fy=.16, interpolation=cv2.INTER_AREA)
            def fly(im, t):
                for k, (x, y, sc) in enumerate(((-250, -150, .6), (230, -170, .5), (30, 120, .42))):
                    u = s.A(3) - .35 * k
                    if u <= 0: continue
                    e = ez(u / 1.2); w = .30 + .70 * abs(math.sin(t * 6 + k)); X = x + 60 * math.sin(t * .9 + k * 2); Y = y + 34 * math.sin(t * 1.5 + k) + 120 * (1 - e); a = cv2.resize(b, None, fx=sc * 2.1 * w, fy=sc * 2.1, interpolation=cv2.INTER_AREA); over(im, a * e, C + X, GY + Y)
            s.move(fly)
        if i == 4:
            e("trees", 1, 220, -290, -80, .01); e("trees", 0, 200, 300, -80, .012); poly(im(), soft(P([(-250, -170), (-60, -225), (60, -225), (250, -170), (130, -30), (200, 60), (120, 90), (-120, 90), (-200, 60), (-130, -30)])), hx("#0F5A58")); poly(im(), soft(P([(-236, -166), (-60, -218), (60, -218), (236, -166), (116, -30), (184, 56), (110, 82), (-110, 82), (-184, 56), (-116, -30)])), hx("#2C9A90"))
            s.move(lambda im, t: [line(im, [(C - 60 + 60 * k + 14 * math.sin(t + k), GY - 180 + ((t * 40 + 83 * k) % 240)), (C - 40 + 60 * k + 14 * math.sin(t + k), GY - 180 + ((t * 40 + 83 * k) % 240))], CREAM, 3, .4) for k in range(3)])
            th = np.linspace(np.pi, 0, 40); o_ = np.stack([C + 270 * np.cos(th), GY + 40 - 170 * np.sin(th)], 1); n_ = np.stack([C + 176 * np.cos(th), GY + 60 - 104 * np.sin(th)], 1); q = o_ + (24, -44)
            for a, b in ((0, 23), (28, 39)): poly(im(), np.vstack([q[a:b + 1], o_[a:b + 1][::-1]]), hx("#E6D8AE")); poly(im(), np.vstack([o_[a:b + 1], n_[a:b + 1][::-1]]), hx("#AD9A70")); [line(im(), [o_[k], n_[k]], hx("#7E6C49"), 4, .8) for k in range(a + 1, b, 3)]; line(im(), o_[a:b + 1], CREAM, 5)
            s.move(lambda im, t: (lambda d: (poly(im, np.vstack([q[23:29], o_[23:29][::-1]]) + (0, -120 + d), GOLD), poly(im, np.vstack([o_[23:29], n_[23:29][::-1]]) + (0, -120 + d), hx("#C99A52"))))(120 * ez((s.A(4) - 1.7) / .7) + 7 * math.sin(t * 1.3) * (1 - ez((s.A(4) - 1.4) / .5)))); e("lake", 6, 60, 300, 80); e("garden", 3, 80, -240, 150, .05)
        if i == 5: e("trees", 0, 230, -320, -80, .012); e("trees", 0, 210, 345, -60, .012); e("city", 5, 210, 210, -96); e("trees", 3, 190, -200, -130, .012); s.pool(-10, -4, 256, 104); s.word("i5", 380, -10, 30, 7.); e("lake", 0, 80, -186, 38, 0, False, False); e("lake", 0, 62, 172, 48, 0, False, False); e("garden", 2, 80, 320, 90, .015); e("trees", 4, 64, -340, 70, .012)
        if i == 6:
            for x, y, h, w in ((-150, -70, 150, 240), (190, -80, 120, 200), (10, -10, 130, 330)): xx = np.linspace(-w, w, 60); r_ = np.stack([C + x + xx, GY + y - h * np.exp(-(xx / (w * .45)) ** 2)], 1); poly(im(), np.vstack([r_, ell(C + x, GY + y, w, 26, 0, 180)]), SANDL); poly(im(), np.vstack([r_[30:], [(C + x + w * .25, GY + y + 22), (C + x - 10, GY + y - h * .4)]]), hx("#C08F48"), .8)
            e("trees", 2, 300, 290, 20, .02); e("trees", 2, 230, -310, 30, .02); s.word("i6", 215, 10, 100, .01, hx("#5A2E12")); s.pool(-200, 72, 84, 30, SANDC)
        if i == 7:
            e("trees", 1, 200, -300, -90, .01); e("trees", 1, 200, 310, -90, .01)
            for k, x, h in (("i7c", -205, 170), ("i7b", 0, 220), ("i7a", 205, 170)):
                y = 60 if x else 20; s.flush(); poly(im(), P([(x - 78, y), (x - 78, y - h), (x + 78, y - h), (x + 78, y)]), hx("#CDBE93")); poly(im(), P([(x - 78, y - h), (x - 50, y - h - 46), (x + 100, y - h - 46), (x + 78, y - h)]), hx("#EADFB8")); poly(im(), P([(x + 78, y), (x + 78, y - h), (x + 100, y - h - 46), (x + 100, y - 36)]), hx("#9A8A60")); s.word(k, 118, x, y - h / 2 + 62, 0., hx("#1B5A41"), False); s.jump({-205: .75, 0: .4, 205: .05}[x])
            e("trees", 4, 74, -330, 70, .012); e("trees", 4, 66, 330, 66, .012); e("garden", 3, 80, 150, 180, .05)
        if i == 8: e("trees", 0, 200, -330, -70, .012); e("city", 3, 250, 190, -100, 0, True); e("city", 3, 300, -60, 24); e("trees", 2, 250, 300, 16, .02); s.lamps(-330, 260, -260, 5); e("garden", 1, 100, 200, 100); e("garden", 0, 120, -230, 130)
        if i == 9: e("trees", 0, 210, -310, -60, .012); e("trees", 0, 210, 310, -60, .012); e("city", 4, 330, 0, 20); poly(im(), P([(-62, 14), (62, 14), (104, 124), (-104, 124)]), PATH); e("garden", 2, 80, -250, 96, .015); e("garden", 2, 80, 250, 96, .015)
        if i == 9:
            def walk(im, t):
                u = s.A(9); v = .62 * ez((u - .6) / 1.7) + .38 * ez((u - s.go9) / 1.4)
                if u > 60: v = .62
                w = s.way[9] + (C, GY); q = np.array([w[20][0], w[20][1]]) * (1 - v) + np.array([C, GY - 2.]) * v; k = 1.6 * (1 - .30 * v); a = 1 - ez((v - .86) / .12); y = q[1] - 6 * abs(math.sin(u * 7)) * (0 < v < .61 or .63 < v < 1)
                if a > 0: person(im, q, y, k, a)
            s.go9 = 1e3; s.move(walk)
        if i == 10: e("city", 2, 400, 230, 0); e("city", 2, 340, -240, -30); s.word("i10", 300, 0, 60, 5.); e("trees", 4, 74, -150, 90, .012); e("garden", 1, 100, 330, 60)
        if i == 11:
            e("trees", 5, 270, -290, -60, .01); e("trees", 5, 250, 300, -64, .01); poly(im(), P([(-150, 70), (150, 70), (70, -60), (-70, -60)]), hx("#7A4E27")); poly(im(), P([(-150, 70), (150, 70), (150, 92), (-150, 92)]), hx("#543418"))
            for q in (-1, 1): xx = np.linspace(0, 1, 30); u_ = np.stack([C + q * 236 * xx, GY - 270 - 40 * np.sin(np.pi * np.minimum(1, xx * 1.2)) + 26 * xx], 1); lo = np.stack([C + q * 270 * xx, GY - 40 - 34 * np.sin(np.pi * np.minimum(1, xx * 1.2)) + 26 * xx], 1); poly(im(), np.vstack([u_ + (q * 8, 10), (lo + (q * 10, 22))[::-1]]), hx("#0E5A3E")); poly(im(), np.vstack([u_, lo[::-1]]), CREAM if q < 0 else hx("#E9DDB8")); s.rows = getattr(s, "rows", []) + [(q, u_, lo)]
            def rows(im, t):
                for q, u_, lo in s.rows:
                    for k in range(1, 6):
                        v = min(1., max(0., (s.A(11) - .3 - .24 * (k - 1) - (1.2 if q < 0 else 0)) / .26)); p = u_[4:26] * (1 - k / 6) + lo[4:26] * (k / 6); p = p[::-1] if q > 0 else p; n = int(22 * v); n > 1 and line(im, p[:n], hx("#9C8A5C"), 5, .8)
            s.move(rows); e("trees", 4, 74, -320, 60, .012); e("garden", 2, 84, 300, 80, .015)
        if i == 12:
            e("trees", 0, 180, -330, -60, .012); poly(im(), P([(-320, 20), (-200, -170), (-120, -220), (-20, -390), (60, -390), (150, -220), (220, -150), (325, 20), (200, 74), (-180, 74)]), hx("#48695A")); poly(im(), P([(-320, 20), (-200, -170), (-120, -220), (-20, -390), (10, -390), (-30, -200), (-60, 80), (-180, 74)]), hx("#6B8B76")); z = P([(-150, 66), (150, -40), (-100, -140), (90, -230), (-20, -316), (20, -384)]); line(im(), z, hx("#2F4A3E"), 20, .7); line(im(), z, PATH, 13)
            s.top = np.array(z); e("city", 5, 190, 20, -372, 0, False, False); e("trees", 0, 170, 320, 30, .012); e("trees", 4, 74, -300, 90, .012); e("garden", 2, 80, 250, 110, .015)
        s.flush(); return s.L
    def lamps(s, x0, x1, y, n):
        xx = np.linspace(0, 1, 50); line(s.now, np.stack([C + x0 + (x1 - x0) * xx, GY + y + 70 * np.sin(np.pi * xx)], 1), hx("#B98A42"), 4)
        for k in range(n): v = (k + .5) / n; a = WO.tint(s.E, "hall", k % 3, 220, TOP, .02); a = a[a.shape[0] // 2:]; s.flush(); s.L.append(("l", a, C + x0 + (x1 - x0) * v, GY + y + 70 * math.sin(math.pi * v) + a.shape[0] - 8, k))
    def render(s, i, t, on, lit=-1.):
        im = np.zeros((S, S, 4), F)
        for q in s.isl[i]:
            if q[0] == "s": _, a, x, y = q; d = im[y:y + a.shape[0], x:x + a.shape[1]]; d *= 1 - a[..., 3:]; d += a
            elif q[0] == "p":
                f = np.clip((lit - i + .14) / .28, 0, 1); g_ = getattr(s, "full", {}).get(i, s.way[i]); n = int(len(g_) * f)
                if n > 1: l = g_[:n] + (C, GY); line(im, l, GOLD, 20, .45); line(im, l, CREAM * .5 + GOLD * .5, 7)
            elif q[0] == "f": q[1](im, t + i)
            elif q[0] == "j":   # a stone that jumps when its turn comes
                u = s.A(i) - q[4]; over(im, q[1], q[2], q[3] - (54 * abs(math.sin(math.pi * min(u, 1.) / .5)) * math.exp(-1.6 * u) if 0 < u < 1 else 0))
            elif q[0] == "b":   # a letter: fx[i] = (how much it is seen, how tall it is)
                k, g, dy = (*s.fx.get(i, (1., 1.)), 0.)[:3]; a = q[1] * k; over(im, a if g == 1 else cv2.resize(a, None, fx=1, fy=g, interpolation=cv2.INTER_LINEAR), q[2], q[3] - dy + q[4] * math.sin(t * 1.1 + i))
            else:
                a, x, y = q[1:4]; h, w = a.shape[:2]; m = q[4] * (.7 * math.sin(t * 1.15 + x * .013 + i) + .5 * math.sin(t * 2.3 + x * .02)) if q[0] == "a" else 0
                if q[0] == "l": m = .09 * math.sin(t * 1.4 + q[4] * .8); a = cv2.warpAffine(cv2.copyMakeBorder(a, 0, 0, 16, 16, cv2.BORDER_CONSTANT, value=0), F([[1, m, 0], [0, 1, 0]]), (w + 32, h)); glow4(im, x, y - h * .4, 115, on * min(1., max(0., (s.A(8) - .3 - .28 * (4 - q[4])) / .3)) * (.52 + .08 * math.sin(t * 5 + q[4] * 2)))
                elif q[4] > 0: e = int(h * .1) + 2; a = cv2.warpAffine(cv2.copyMakeBorder(a, 0, 0, e, e, cv2.BORDER_CONSTANT, value=0), F([[1, -m, m * h], [0, 1, 0]]), (w + 2 * e, h))
                over(im, a, x, y)
        return im
    def road(s, i):   # stones from the shore of i to the shore of i+1
        a, b = F(POS[i][:2]) + s._shore(i, i + 1) * POS[i][2], F(POS[i + 1][:2]) + s._shore(i + 1, i) * POS[i + 1][2]; side = abs(b[0] - a[0]) > 230; a, b = a + (0, 26), b + (0, 26); d = b - a; L = math.hypot(d[0], d[1] * 1.4); n = max(3, int(L / 74)); u = (np.arange(n) + .75) / (n + .5); return a + d * u[:, None] + F((0, 34) if side else (46, 0)) * np.sin(np.pi * u)[:, None]
    def draw(s, out, cam, t, p, life=1., clouds=1.):
        cx, cy, z = cam; sx = lambda x: (x - cx) * z + W / 2; sy = lambda y: (y - cy) * z + H / 2
        v = np.linspace(0, 1, H)[:, None, None]; out[:] = SEA0 * (1 - v) + SEA1 * v
        for a, b, c, d in s.gl:   # small waves
            x, y = sx(a * 6400 - 700 + 26 * math.sin(t * .4 + d * 6)), sy(b * 3900 - 600); w = (22 + 50 * c) * z ** .7; k = max(0., .12 + .13 * math.sin(t * .9 + d * 20))
            if -90 < x < W + 90 and 0 < y < H: xx = np.linspace(-w, w, 9); line_(out, np.stack([x + xx, y + 5 * z * np.cos(xx / w * np.pi)], 1), FOAM, max(1, int(3 * z)), k)
        s.sail(out, sx, sy, z, t)
        for i in sorted(range(13), key=lambda k: POS[k][1]):
            on = ez((p - i + .14) / .12); X, Y_, k = POS[i]; q = k * z; Y0 = Y_ + 4 * math.sin(t * .7 + i)
            for j in (i - 1, i):
                if 0 <= j < 12 and (POS[j][1] <= POS[j + 1][1]) == (j == i): s.path(out, j, sx, sy, z, p, t)
            x, y = sx(X) - C * q, sy(Y0) - GY * q
            if x > W or y > H or x + S * q < 0 or y + S * q < 0: continue
            for r_ in range(3): u = (t * .16 + r_ / 3) % 1; ring(out, sx(X), sy(Y0) + DEEP * q, (RX + 10 + 60 * u) * q, (RY + 8 + 44 * u) * q, FOAM, .30 * (1 - u), max(1, int(4 * q)))
            put_e(out, sx(X), sy(Y0) + DEEP * q, (RX + 16) * q, (RY + 12) * q, FOAM, .30)
            if on > .01: glow(out, sx(X), sy(Y0) - 40 * q, 640 * q, GOLD, .26 * on)
            im = s.render(i, t, on, p)
            if on < .99: g = im[..., :3] @ F((.2, .6, .2)); f = np.stack([g * .50, g * .60, g * .42], 2) + F((.13, .16, .05)) * im[..., 3:]; im = np.dstack([im[..., :3] * on + f * (1 - on), im[..., 3]])
            WO.put(out, cv2.resize(im, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC).astype(F), x, y)
            f = np.clip((p - i + .14) / .28, 0, 1)
            if f > .9 and i == 12:
                l = np.stack([x + s.top[:, 0] * q, y + s.top[:, 1] * q], 1); d = np.r_[0, np.cumsum(np.hypot(*np.diff(l, axis=0).T))]; e = d[-1] * min(1., max(0., (s.A(12) - .5) / 2.)); n = int((d < e).sum())
                if e > 1: h_ = np.array([np.interp(e, d, l[:, 0]), np.interp(e, d, l[:, 1])]); line_(out, np.vstack([l[:n], h_]), CREAM * .4 + GOLD * .6, max(2, int(7 * z)), .95); glow(out, *h_, 90 * z * (1 + .8 * ez((s.A(12) - 2.5) / .6)), CREAM, .9)
            for a, b, c, d in s.ff[i]:   # fireflies
                if on > .05: X1, Y1 = sx(X + (a - .5) * 760 * k + 26 * math.sin(t * .7 + d * 9)), sy(Y0 - 330 * k * b + 90 + 18 * math.sin(t * .9 + c * 9)); al = on * life * max(0, math.sin(t * 1.7 + d * 30)); glow(out, X1, Y1, 17 * z, GOLD, .7 * al); put_e(out, X1, Y1, 3.2 * z, 3.2 * z, CREAM, al)
            if i in s.open:   # seconds since the light came: the three clouds let go one after the other, slide away from the island and thin out (owner, 2026-12-24)
                for c, dx, dy, sc in ((0, -210, 70, 1.1), (1, 220, -40, 1.0), (2, 60, 190, .9)):
                    u = min(1., max(0., (s.open[i] - .22 * c) / 1.9)); e = u * u * (3 - 2 * u); a = clouds * .86 * (1 - ez((u - .30) / .70))
                    if a > .01: g = s.cl[(c + i) % 3]; h = sc * q * (1 + .22 * e); g = cv2.resize(g, None, fx=h, fy=h, interpolation=cv2.INTER_AREA) * a; WO.put(out, g.astype(F), sx(X + (dx + (-430, 440, 250)[c] * e + 30 * math.sin(t * .25 + c * 2 + i)) * k) - g.shape[1] / 2, sy(Y0 + (dy + (30, -110, 170)[c] * e) * k) - g.shape[0] / 2)
            elif on < .99 and clouds:
                for c, dx, dy, sc in ((0, -210, 70, 1.1), (1, 220, -40, 1.0), (2, 60, 190, .9)):
                    g = s.cl[(c + i) % 3]; h = sc * q; a = (1 - on) * clouds * .86; g = cv2.resize(g, None, fx=h, fy=h, interpolation=cv2.INTER_AREA) * a; WO.put(out, g.astype(F), sx(X + (dx * (1 + 1.6 * on) + 30 * math.sin(t * .25 + c * 2 + i)) * k) - g.shape[1] / 2, sy(Y0 + dy * k) - g.shape[0] / 2)
        s.fish(out, sx, sy, z, t); s.birds(out, sx, sy, z, t)
    def fish(s, out, sx, sy, z, t):   # leaps = [(second, x, y, side, size)]: a fish comes out of the water, turns in the air and goes in again
        for t0, x0, y0, d, k in s.leaps:
            u = (t - t0) / 1.05; R = 150 * k; hi = 215 * k
            for v0, x in ((0., x0 - d * R), (1., x0 + d * R)):   # the rings and the drops where it comes out and where it goes in
                w = (u - v0) * 1.05
                if 0 < w < 1.7:
                    for j in range(3):
                        q = (w - .16 * j) / 1.3
                        if 0 < q < 1: ring(out, sx(x), sy(y0), (20 + 150 * q) * k * z, (20 + 150 * q) * k * z * Q, FOAM * .5 + CREAM * .5, .75 * (1 - q), max(1, int(7 * z)))
                    for j in range(7):
                        h = w / (.42 + .05 * (j % 3))
                        if h < 1: put_e(out, sx(x + (j - 3) * 30 * k * h), sy(y0 - 4 * (60 + 26 * ((j * 5) % 4)) * k * h * (1 - h)), max(1.2, 9 * k * z), max(1.2, 11 * k * z), CREAM, .9 * (1 - h * h))
            if not 0 < u < 1: continue
            P = lambda v: np.array([x0 - d * R * math.cos(math.pi * v), y0 - hi * math.sin(math.pi * v) ** .9 if 0 < v < 1 else y0]); c = P(u); dv = P(min(.999, u + .02)) - P(max(.001, u - .02)); an = math.atan2(dv[1], dv[0]); L = 92 * k; bend = .28 * d * math.sin(math.pi * u) + .10 * math.sin(t * 22)
            def B(a, b): X_ = a * L; Y_ = b * L + bend * L * (a * a) * .8; return (sx(c[0] + X_ * math.cos(an) - Y_ * math.sin(an)), sy(min(y0 + 4, c[1] + X_ * math.sin(an) + Y_ * math.cos(an))))
            f = d; xx = np.linspace(-1, 1, 18); th = .30 * (1 - xx ** 2) ** .7 * (1 + .25 * xx); body = [B(a, -b * f) for a, b in zip(xx, th)] + [B(a, b * f) for a, b in zip(xx[::-1], th[::-1])]; belly = [B(a, .02 * f) for a in xx] + [B(a, b * f * .96) for a, b in zip(xx[::-1], th[::-1])]
            fpoly(out, [B(-.86, 0), B(-1.5, -.36), B(-1.30, 0), B(-1.5, .36)], hx("#E08A3C")); fpoly(out, [B(.18, -.26 * f), B(-.18, -.52 * f), B(-.36, -.20 * f)], hx("#E08A3C")); fpoly(out, body, hx("#F0A64B")); fpoly(out, belly, hx("#FBE3B4")); e_ = B(.62, -.07 * f); e_[1] < sy(y0) - 7 * k * z and put_e(out, *e_, max(1., 6 * k * z), max(1., 6 * k * z), DARK)
    def sail(s, out, sx, sy, z, t):
        for x0, y0, v, f in ((2590, 2790, -1, 0), (1010, 1800, 1, 1), (1480, 850, 1, 1), (3760, 830, -1, 0)):   # between two islands, where no name comes
            x = sx(x0 + 60 * math.sin(t * .1) * v); y = sy(y0 + 6 * math.sin(t * 1.2 + x0))
            if -200 < x < W + 200 and -100 < y < H + 200:
                b = s.boat[:, ::-1] if f else s.boat; b = cv2.resize(b, None, fx=z, fy=z, interpolation=cv2.INTER_AREA); k = 1 if v < 0 else -1; [line_(out, np.array([(x + k * 60 * z, y - 6 * z), (x + k * (150 + 60 * q) * z, y + (q - 1) * 26 * z)]), FOAM, max(1, int(4 * z)), .4) for q in (0, 1, 2)]
                put_e(out, x, y - 4 * z, 105 * z, 20 * z, SEA1, .5); glow(out, x - (1 if f else -1) * 50 * z, y - 120 * z, 120 * z, GOLD, .35); WO.put(out, b.astype(F), x - b.shape[1] / 2, y - b.shape[0])
    def birds(s, out, sx, sy, z, t):
        for g, (x0, y0) in enumerate(((1250, 2130), (3780, 2790), (2620, 850))):
            for k in range(4):
                u = t * .45 + .5 * k; x = sx(x0 + 130 * math.cos(u)); y = sy(y0 + 70 * math.sin(u)); w = 30 * z; a = .5 + .5 * math.sin(t * 7 + k + g)
                if -50 < x < W + 50 and -50 < y < H + 50: line_(out, np.array([(x - w, y - w * (.7 * a - .15)), (x - w * .45, y - w * .32 * a), (x, y), (x + w * .45, y - w * .32 * a), (x + w, y - w * (.7 * a - .15))]), CREAM, max(1, int(5 * z)), .85)
    def path(s, out, j, sx, sy, z, p, t):
        g = s.stones[j]; n = len(g); k_ = np.clip((p - j - .14) / .72, 0, 1) * n
        for k, (x, y) in enumerate(g):
            X, Y_ = sx(x), sy(y + 3 * math.sin(t * 1.3 + k)); on = ez((k_ - k) / .5); r = 30 * z
            if not (-60 < X < W + 60 and -60 < Y_ < H + 60): continue
            u = (t * .3 + k * .37) % 1; ring(out, X, Y_ + 8 * z, r * (1.1 + .6 * u), r * (1.1 + .6 * u) * Q, FOAM, .35 * (1 - u), max(1, int(3 * z))); put_e(out, X, Y_ + 11 * z, r, r * .62, hx("#2C4438")); put_e(out, X, Y_, r, r * .60, STONE * (1 - on) + GOLD * on); put_e(out, X - r * .2, Y_ - r * .12, r * .55, r * .3, CREAM, .18 + .4 * on)
            if on > .02: glow(out, X, Y_, r * 3.2, GOLD, .34 * on)
        if k_ > .5:
            q = np.array([[sx(x), sy(y)] for x, y in g]); u = np.linspace(0, min(k_ - .5, n - 1), max(2, int(k_ * 14))); f = u % 1; a = np.minimum(u.astype(int), n - 1); b = np.minimum(a + 1, n - 1); l = q[a] * (1 - f[:, None]) + q[b] * f[:, None]; l[:, 1] -= 40 * z * np.sin(np.pi * f)
            line_(out, l, GOLD, max(5, int(16 * z)), .22); line_(out, l, CREAM * .5 + GOLD * .5, max(2, int(5 * z)), .95)
            if k_ < n: glow(out, *l[-1], 70 * z, CREAM, .9)
    def name(s, out, k, x, y, t, h=130, a=1., c=CREAM):
        """a flat text that stands on the water at x, y (its foot), with its trembling reflection"""
        q = flat(s.tx(k, h), c); hh, w = q.shape[:2]; y = y + 3 * math.sin(t * 1.1); r = q[::-1].copy(); r = cv2.resize(r, (w, int(hh * .62))); n = r.shape[0]; yy = np.arange(n, dtype=F); sh = (2 + 7 * yy / n) * np.sin(yy * .28 - t * 3.2)
        r = cv2.copyMakeBorder(r, 0, 0, 12, 12, cv2.BORDER_CONSTANT, value=0); r = cv2.remap(r, (np.arange(w + 24, dtype=F)[None] + sh[:, None]).astype(F), np.repeat(yy[:, None], w + 24, 1), cv2.INTER_LINEAR); r = cv2.GaussianBlur(r, (0, 0), 1.6) * (.42 * (1 - yy / n) ** 1.2)[:, None, None]
        m = np.exp(-((WO.X[None] - x) / (w * .6)) ** 2 - ((WO.Y - y + hh * .4) / (hh * .95)) ** 2)[..., None] * .42 * a; out[:] = out * (1 - m) + DARK * m
        WO.put(out, (r * a).astype(F), x - w / 2 - 12, y + 4); [ring(out, x, y + 2, w * (.5 + .1 * u), 20 + 26 * u, FOAM, .3 * a * (1 - u), 2) for u in ((t * .3) % 1, (t * .3 + .5) % 1)]; WO.put(out, (q * a).astype(F), x - w / 2, y - hh + 6)
def ring(out, x, y, rx, ry, c, a, w): line_(out, ell(x, y, rx, ry), c, w, a)
def person(im, q, y, k, a): glow4(im, q[0] + 24 * k, y - 60 * k, 120, .7 * a); poly(im, soft([(q[0] - 20 * k, y), (q[0] - 15 * k, y - 62 * k), (q[0] + 15 * k, y - 62 * k), (q[0] + 20 * k, y)]), CREAM, a); poly(im, ell(q[0], y - 74 * k, 13 * k, 14 * k), hx("#C98F4C"), a); poly(im, ell(q[0], y - 82 * k, 14 * k, 9 * k), CREAM, a); line(im, [(q[0] + 10 * k, y - 48 * k), (q[0] + 28 * k, y - 48 * k)], CREAM, 6, a); poly(im, ell(q[0] + 28 * k, y - 36 * k, 7 * k, 11 * k), GOLD, a)
def glow4(im, x, y, r, a):
    x0, y0, x1, y1 = [int(v) for v in (max(0, x - r), max(0, y - r), min(S, x + r), min(S, y + r))]; d = np.clip(1 - np.hypot(np.arange(x0, x1, dtype=F)[None] - x, np.arange(y0, y1, dtype=F)[:, None] - y) / r, 0, 1); m = (d * d * a)[..., None]; lay(im[y0:y1, x0:x1], m, GOLD)
def line_(out, p, c, w, a):
    x0, y0 = np.floor(p.min(0)).astype(int) - w - 2; x1, y1 = np.ceil(p.max(0)).astype(int) + w + 2; ox, oy = x0, y0; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.polylines(m, [np.int32(np.round((p - (x0, y0)) * 16))], False, 255, w, cv2.LINE_AA, 4); m = F(m)[..., None] / 255 * a; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
def fpoly(out, p, c, a=1.):
    p = np.asarray(p, F); x0, y0 = np.floor(p.min(0)).astype(int) - 1; x1, y1 = np.ceil(p.max(0)).astype(int) + 2; ox, oy = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 <= ox or y1 <= oy: return
    m = np.zeros((y1 - oy, x1 - ox), np.uint8); cv2.fillPoly(m, [np.int32(np.round((p - (ox, oy)) * 16))], 255, cv2.LINE_AA, 4); m = F(m)[..., None] / 255 * a; out[oy:y1, ox:x1] = out[oy:y1, ox:x1] * (1 - m) + c * m
def put_e(out, x, y, rx, ry, c, a=1.):
    x0, y0, x1, y1 = max(0, int(x - rx - 2)), max(0, int(y - ry - 2)), min(W, int(x + rx + 3)), min(H, int(y + ry + 3))
    if x1 <= x0 or y1 <= y0: return
    r = np.hypot((WO.X[None, x0:x1] - x) / rx, (WO.Y[y0:y1] - y) / ry); m = (np.clip((1 - r) * ry + .5, 0, 1) * a)[..., None]; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
def glow(out, x, y, r, c, a):
    x0, y0, x1, y1 = max(0, int(x - r)), max(0, int(y - r)), min(W, int(x + r)), min(H, int(y + r))
    if x1 <= x0 or y1 <= y0: return
    d = np.clip(1 - np.hypot(WO.X[None, x0:x1] - x, WO.Y[y0:y1] - y) / r, 0, 1); m = (d * d * a)[..., None]; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
