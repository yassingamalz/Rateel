"""The map of the course: 13 islands in the night sea, one for each unit, joined by stones that a thread of light turns on.
M = Map(E); M.draw(out, (x, y, zoom), t, p): camera on the point x,y of the map; p = how far the light has come (0 = first island, 12 = last)."""
import cv2, math, numpy as np
import world as WO
F = np.float32; W, H = 1920, 1080; hx = WO.hx; ez = WO.ez
SEA0, SEA1 = hx("#0E4A40"), hx("#062A26"); TOP, TOPL, EDGE, CLIFF, CLIFD = map(hx, ("#1F7150", "#2B8A61", "#D9B565", "#6B4A2C", "#472F1D")); SANDC, SANDL = hx("#C99A52"), hx("#E0B870"); FOAM = hx("#8FD9C0"); GOLD, CREAM = WO.GOLD, WO.CREAM; STONE = hx("#5E7A68")
# x, y of the ground on the map, size; the road starts at the right, as the reading does
POS = [(4330, 2230, 1.12), (3170, 2310, .98), (2010, 2230, 1.0), (850, 2310, .98), (470, 1420, .84), (1530, 1370, 1.0), (2590, 1450, .86), (3620, 1370, .86), (4620, 1430, .84), (4330, 600, .84), (3190, 540, .84), (2060, 600, .84), (900, 520, .98)]
NAMES = ["الْمُقَدِّمَاتُ", "الْحُرُوفُ وَجِهَازُ النُّطْقِ", "مَخَارِجُ الْحُرُوفِ", "صِفَاتُ الْحُرُوفِ", "الأَخْطَاءُ فِي النُّطْقِ", "أَحْكَامُ النُّونِ وَالْمِيمِ", "الْمُدُودُ", "الْحَرَكَاتُ وَالسَّاكِنَانِ", "أَبْحَاثٌ مُتَفَرِّقَةٌ", "الْوَقْفُ وَالِابْتِدَاءُ", "الْهَمَزَاتُ وَالأَلِفَاتُ", "رَسْمُ الْمُصْحَفِ", "حِفْظُ الْقُرْآنِ الْكَرِيمِ"]
LETTERS = {1: "ض", 5: "نّ", 6: "ـٓ", 7: "ـَـ ـِـ ـُـ", 10: "أ"}   # texts that stand on an island (drawn by run.py text)
S = 1000; GY = 660; RX, RY = 400, 96   # the sprite of an island: side, ground, half width and height of the top
def poly(im, p, c, a=1.):
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.asarray(p) * 16))], 255, cv2.LINE_AA, 4); m = F(m)[..., None] / 255 * a
    im[..., :3] = im[..., :3] * (1 - m) + np.asarray(c, F) * m; im[..., 3:] = im[..., 3:] * (1 - m) + m
def line(im, p, c, w, a=1.):
    m = np.zeros(im.shape[:2], np.uint8); cv2.polylines(m, [np.int32(np.round(np.asarray(p) * 16))], False, 255, w, cv2.LINE_AA, 4); m = F(m)[..., None] / 255 * a
    im[..., :3] = im[..., :3] * (1 - m) + np.asarray(c, F) * m; im[..., 3:] = im[..., 3:] * (1 - m) + m
def soft(p, n=2):
    p = np.asarray(p, float)
    for _ in range(n): q = np.roll(p, -1, 0); p = np.stack([p * .82 + q * .18, p * .18 + q * .82], 1).reshape(-1, 2)
    return p
def ell(cx, cy, rx, ry, a0=0, a1=360, n=90, wob=0., seed=0):
    th = np.radians(np.linspace(a0, a1, n)); k = 1 + wob * (np.sin(3 * th + seed) * .6 + np.sin(5 * th + seed * 2.1) * .4); return np.stack([cx + rx * k * np.cos(th), cy + ry * k * np.sin(th)], 1)
def over(im, s, x, y):   # premultiplied s, foot at x, y
    h, w = s.shape[:2]; x, y = int(x - w / 2), int(y - h); x0, y0, x1, y1 = max(0, x), max(0, y), min(im.shape[1], x + w), min(im.shape[0], y + h); q = s[y0 - y:y1 - y, x0 - x:x1 - x]; d = im[y0:y1, x0:x1]; d *= 1 - q[..., 3:]; d += q
class Map:
    def __init__(s, E, tx=None):
        s.E, s.tx = E, tx; s.sp = [s.island(i) for i in range(13)]; s.stones = [s.road(i) for i in range(12)]; r = np.random.default_rng(7); s.gl = r.random((520, 4)); s.dark = {}
    def el(s, n, i, h, flip=False): a = WO.tint(s.E, n, i, h, TOP, .02, 0, flip); return a
    def base(s, i, sand=False, hill=0):
        im = np.zeros((S, S, 4), F); cx = S / 2; r = np.random.default_rng(i + 3)
        for k, a in ((58, .10), (34, .16), (14, .30)): poly(im, ell(cx, GY + 62, RX + k, RY + k * .42, wob=.03, seed=i), FOAM, a)
        top = ell(cx, GY, RX, RY, wob=.03, seed=i); low = ell(cx, GY + 74, RX * .93, RY * .92, wob=.05, seed=i + 1); poly(im, cv2.convexHull(F(np.vstack([top, low])))[:, 0], CLIFD); 
        for k in range(9):   # facets of the rock
            a = math.radians(154 - 16 * k + r.uniform(-3, 3)); x = cx + RX * .95 * math.cos(a); y = GY + RY * .95 * math.sin(a); poly(im, [(x - 34, y - 4), (x + 30, y - 6), (x + 14, y + 52 + 18 * r.random()), (x - 20, y + 44)], CLIFF, .9)
        poly(im, top, SANDC if sand else TOP); poly(im, ell(cx - 40, GY - 14, RX * .8, RY * .66, wob=.05, seed=i + 2), SANDL if sand else TOPL, .8); line(im, ell(cx, GY, RX, RY, 0, 360, wob=.03, seed=i), EDGE, 5, .55)
        return im
    def island(s, i):
        im = s.base(i, i in (6,)); c = S / 2; e = s.el; o = lambda a, x, y: over(im, a, x, y); g = GY
        if i == 0: o(e("trees", 2, 250), c - 300, g - 20); o(e("trees", 0, 230), c + 300, g - 20); o(e("city", 0, 440), c, g + 20); o(e("trees", 4, 80), c - 210, g + 58); o(e("garden", 2, 90), c + 220, g + 62)
        if i == 1:   # the pen, the ink, the letter
            o(e("trees", 1, 260), c - 290, g - 10); o(e("trees", 5, 270), c + 290, g - 16); poly(im, ell(c + 190, g + 44, 62, 18), hx("#0A2B22")); poly(im, [(c + 128, g - 26), (c + 252, g - 26), (c + 262, g + 42), (c + 118, g + 42)], hx("#12402F")); poly(im, ell(c + 190, g - 26, 62, 17), GOLD); poly(im, ell(c + 190, g - 26, 50, 12), hx("#081C16"))
            line(im, [(c + 196, g - 30), (c + 300, g - 330)], hx("#8A5A2B"), 17); line(im, [(c + 192, g - 34), (c + 294, g - 328)], hx("#C98F4C"), 6); poly(im, ell(c - 60, g + 44, 170, 30), hx("#E9DDB8")); poly(im, ell(c - 60, g + 34, 170, 30), CREAM)
        if i == 2:   # the springs
            for x, h, w in ((-190, 330, 240), (90, 430, 330)):
                poly(im, soft([(c + x - w * .6, g + 10), (c + x - w * .38, g - h * .55), (c + x - w * .1, g - h), (c + x + w * .16, g - h * .93), (c + x + w * .42, g - h * .5), (c + x + w * .6, g + 16)]), hx("#47695A")); poly(im, soft([(c + x - w * .6, g + 10), (c + x - w * .38, g - h * .55), (c + x - w * .1, g - h), (c + x - w * .02, g - h * .5), (c + x - w * .16, g + 14)]), hx("#6F8C75"))
                poly(im, [(c + x - w * .05, g - h * .72), (c + x + w * .06, g - h * .72), (c + x + w * .13, g + 34), (c + x - w * .12, g + 34)], hx("#8FE0D2")); line(im, [(c + x, g - h * .7), (c + x + 4, g + 28)], CREAM, 5, .8); poly(im, ell(c + x + 6, g + 40, w * .34, 20), hx("#4FB8A6")); line(im, ell(c + x + 6, g + 40, w * .34, 20), CREAM, 3, .6)
            o(e("trees", 0, 210), c + 310, g + 4); o(e("lake", 1, 150), c - 330, g + 44); o(e("trees", 4, 80), c + 280, g + 62)
        if i == 3: o(e("trees", 3, 320), c - 220, g); o(e("trees", 3, 260), c + 250, g - 14); o(e("garden", 4, 330), c + 20, g + 14); o(e("garden", 2, 130), c - 150, g + 70); o(e("garden", 3, 120), c + 200, g + 66); o(e("garden", 1, 130), c + 320, g + 46)
        if i == 4:   # the old bridge, with a gap to mend
            th = np.linspace(np.pi, 0, 40); out_ = np.stack([c + 300 * np.cos(th), g + 26 - 210 * np.sin(th)], 1); inn = np.stack([c + 205 * np.cos(th), g + 40 - 128 * np.sin(th)], 1); poly(im, ell(c, g + 44, 210, 34), hx("#2E8F82")); poly(im, np.vstack([out_, inn[::-1]]), hx("#B9A67C")); line(im, out_, CREAM, 9)
            for k in range(3, 38, 3): line(im, [out_[k], inn[k]], hx("#7E6C49"), 4, .8)
            m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(c + 52, g - 215), (c + 122, g - 200), (c + 92, g - 98), (c + 66, g - 112), (c + 74, g - 160)])], 255, cv2.LINE_AA); im *= 1 - F(m)[..., None] / 255; o(e("trees", 1, 240), c - 320, g - 6); o(e("lake", 6, 70), c + 330, g + 44)
        if i == 5:   # the pool of the noon
            poly(im, ell(c, g + 16, 300, 58), hx("#0F5A58")); poly(im, ell(c, g + 10, 286, 50), hx("#2C9A90")); line(im, ell(c, g + 16, 300, 58), CREAM, 7); o(e("trees", 0, 270), c - 330, g - 20); o(e("trees", 0, 230), c + 335, g - 14); o(e("city", 5, 230), c + 235, g - 26); o(e("lake", 0, 90), c - 190, g + 42); o(e("lake", 0, 70), c + 170, g + 48)
        if i == 6:   # long dunes, the long line of the madd
            for x, h, w, q in ((-120, 190, 330, 0), (160, 130, 280, 1)): xx = np.linspace(-w, w, 60); poly(im, np.vstack([np.stack([c + x + xx, g + 20 - h * np.exp(-(xx / (w * .45)) ** 2)], 1), [(c + x + w * .7, g + 40), (c + x - w * .7, g + 40)]]), SANDL if q else hx("#D8AB60")); 
            o(e("trees", 2, 330), c + 290, g + 6); o(e("trees", 2, 250), c - 310, g + 26)
        if i == 7:   # three stones for the three vowels
            for x, h in ((-210, 210), (0, 250), (210, 210)): poly(im, [(c + x - 76, g + 40), (c + x - 66, g - h + 40), (c + x - 40, g - h), (c + x + 40, g - h), (c + x + 66, g - h + 40), (c + x + 76, g + 40)], hx("#CDBE93")); poly(im, [(c + x + 30, g + 40), (c + x + 30, g - h), (c + x + 40, g - h), (c + x + 66, g - h + 40), (c + x + 76, g + 40)], hx("#A3936A"))
            o(e("trees", 4, 90), c - 320, g + 48); o(e("trees", 4, 80), c + 320, g + 44)
        if i == 8: o(e("city", 3, 330), c - 60, g + 10); o(e("trees", 2, 270), c + 290, g + 6); s.lamps(im, c - 330, c + 250, g - 250, 5); o(e("garden", 1, 120), c + 180, g + 62)
        if i == 9: o(e("city", 4, 360), c, g + 16); o(e("trees", 0, 220), c - 320, g); o(e("trees", 0, 220), c + 320, g); poly(im, [(c - 60, g + 20), (c + 60, g + 20), (c + 120, g + 92), (c - 120, g + 92)], hx("#CDB57C"))
        if i == 10: o(e("city", 2, 430), c + 210, g + 4); o(e("city", 2, 350), c - 250, g - 6); o(e("trees", 4, 84), c - 100, g + 60)
        if i == 11:   # the open Mushaf
            o(e("trees", 5, 300), c - 300, g - 14); o(e("trees", 5, 260), c + 310, g - 14); poly(im, [(c - 90, g + 60), (c + 90, g + 60), (c + 40, g - 60), (c - 40, g - 60)], hx("#7A4E27"))
            for q in (-1, 1): xx = np.linspace(0, 1, 30); up = np.stack([c + q * 250 * xx, g - 270 - 46 * np.sin(np.pi * np.minimum(1, xx * 1.2)) + 20 * xx], 1); lo = up + (0, 200); poly(im, np.vstack([up + (0, 14), (lo + (0, 16))[::-1]]), hx("#0E5A3E")); poly(im, np.vstack([up, lo[::-1]]), CREAM if q < 0 else hx("#E9DDB8")); [line(im, up[4:26] + (0, 36 + 28 * k), hx("#9C8A5C"), 5, .8) for k in range(5)]
        if i == 12:   # the mountain, step by step
            poly(im, [(c - 330, g + 24), (c - 190, g - 190), (c - 120, g - 230), (c - 20, g - 400), (c + 60, g - 400), (c + 150, g - 230), (c + 220, g - 160), (c + 335, g + 24)], hx("#48695A")); poly(im, [(c - 330, g + 24), (c - 190, g - 190), (c - 120, g - 230), (c - 20, g - 400), (c + 10, g - 400), (c - 30, g - 210), (c - 90, g + 24)], hx("#6B8B76")); 
            z = [(c - 170, g + 26), (c + 130, g - 60), (c - 90, g - 160), (c + 80, g - 250), (c - 10, g - 330), (c + 20, g - 398)]; line(im, z, GOLD, 12, .9); o(e("city", 5, 200), c + 20, g - 386); o(e("trees", 0, 190), c + 300, g + 40); o(e("trees", 4, 80), c - 290, g + 62)
        T = s.tx
        if T and i == 1: over(im, T("i1", 330), c - 60, g + 52)
        if T and i == 5: over(im, T("i5", 420), c, g + 62)
        if T and i == 6: over(im, T("i6", 290), c + 40, g - 90)
        if T and i == 7: [over(im, T(k, 128), c + x, g - 62 - d) for k, x, d in (("i7a", 210, 0), ("i7b", 0, 30), ("i7c", -210, 0))]
        if T and i == 10: over(im, T("i10", 330), c - 10, g + 30)
        return im
    def lamps(s, im, x0, x1, y, n):
        xx = np.linspace(0, 1, 50); line(im, np.stack([x0 + (x1 - x0) * xx, y + 70 * np.sin(np.pi * xx)], 1), hx("#B98A42"), 4)
        for k in range(n): v = (k + .5) / n; a = s.E.img("hall") if 0 else s.el("hall", k % 3, 230); a = a[a.shape[0] // 2:]; over(im, a, x0 + (x1 - x0) * v, y + 70 * math.sin(math.pi * v) + a.shape[0] - 8)
    def road(s, i):   # stones from the shore of i to the shore of i+1
        a, b = F(POS[i][:2]), F(POS[i + 1][:2]); d = b - a; f = lambda k: np.array([.80, .22]) * RX * POS[k][2]; side = abs(d[0]) > 400; n = F((0, 1)) if side else F((1, 0)); bend = (70 if side else (150 if a[0] > 1920 else -150))
        L = []; N = 60; u = np.linspace(0, 1, N); c = a[None] * (1 - u[:, None]) + b[None] * u[:, None] + n[None] * bend * np.sin(np.pi * u)[:, None]; c[:, 1] += 40 * (1 - np.abs(2 * u - 1))
        inside = lambda p, k: ((p[0] - POS[k][0]) / (RX * POS[k][2] * 1.10)) ** 2 + ((p[1] - POS[k][1] - 40 * POS[k][2]) / (150 * POS[k][2])) ** 2 < 1
        q = [p for p in c if not inside(p, i) and not inside(p, i + 1)]; g = [q[0]] if q else []
        for p in q[1:]:
            if np.hypot(*(p - g[-1]) * (1, 1.6)) > 74: g.append(p)
        return np.array(g)
    def draw(s, out, cam, t, p, only=None):
        cx, cy, z = cam; sx = lambda x: (x - cx) * z + W / 2; sy = lambda y: (y - cy) * z + H / 2
        v = np.linspace(0, 1, H)[:, None, None]; out[:] = SEA0 * (1 - v) + SEA1 * v
        for a, b, c, d in s.gl:   # small waves
            x, y = sx(a * 5200 - 700 + 26 * math.sin(t * .4 + d * 6)), sy(b * 3200 - 500); w = (26 + 60 * c) * z ** .7; k = .10 + .10 * math.sin(t * .9 + d * 20)
            if -90 < x < W + 90 and 0 < y < H: xx = np.linspace(-w, w, 9); line_(out, np.stack([x + xx, y + 4 * z * np.cos(xx / w * np.pi)], 1), FOAM, max(1, int(3 * z)), k)
        for i in sorted(range(13), key=lambda k: POS[k][1]):
            on = ez((p - i + .12) / .12)
            for j in (i - 1, i):
                if 0 <= j < 12 and (POS[j][1] <= POS[j + 1][1]) == (j == i): s.path(out, j, sx, sy, z, p, t)
            X, Y_, k = POS[i]; q = S * k * z; x, y = sx(X) - q / 2, sy(Y_ + 4 * math.sin(t * .7 + i)) - q * GY / S
            if x > W or y > H or x + q < 0 or y + q < 0: continue
            im = cv2.resize(s.sp[i], None, fx=k * z, fy=k * z, interpolation=cv2.INTER_AREA if k * z < 1 else cv2.INTER_LINEAR)
            if on > .01: glow(out, x + q / 2, y + q * (GY - 60) / S, q * .62, GOLD, .30 * on)
            if on < .99: g = im[..., :3] @ F((.2, .6, .2)); f = np.stack([g * .50, g * .60, g * .42], 2) + F((.13, .16, .05)) * im[..., 3:]; im = np.dstack([im[..., :3] * on + f * (1 - on), im[..., 3]])
            WO.put(out, im.astype(F), x, y)
    def path(s, out, j, sx, sy, z, p, t):
        g = s.stones[j]; n = len(g); k_ = np.clip((p - j - .12) / .76, 0, 1) * n
        q = np.array([[sx(x), sy(y)] for x, y in g]) if n else np.zeros((0, 2))
        if k_ > .3 and n > 1 and (np.abs(q - (W / 2, H / 2)) < (1400, 900)).any():   # the thread, hopping from stone to stone
            u = np.linspace(0, min(k_ - .5, n - 1), max(2, int(k_ * 14))) if k_ > .5 else np.zeros(2); f = u % 1; a = np.minimum(u.astype(int), n - 1); b = np.minimum(a + 1, n - 1); l = q[a] * (1 - f[:, None]) + q[b] * f[:, None]; l[:, 1] -= 34 * z * np.sin(np.pi * f)
            line_(out, l, GOLD, max(5, int(16 * z)), .22); line_(out, l, CREAM * .5 + GOLD * .5, max(2, int(5 * z)), .95)
        for k, (x, y) in enumerate(g):
            X, Y_ = sx(x), sy(y); on = ez((p - j - .12 - .76 * (k + .5) / n) / .05); r = 27 * z
            if not (-60 < X < W + 60 and -60 < Y_ < H + 60): continue
            put_e(out, X, Y_ + 7 * z, r * 1.25, r * .62, FOAM, .22); put_e(out, X, Y_ + 5 * z, r, r * .50, hx("#2C4438")); put_e(out, X, Y_, r, r * .46, STONE * (1 - on) + GOLD * on)
            if on > .02: glow(out, X, Y_, r * 3.2, GOLD, .34 * on)
def line_(out, p, c, w, a):
    x0, y0 = np.floor(p.min(0)).astype(int) - w - 2; x1, y1 = np.ceil(p.max(0)).astype(int) + w + 2; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.polylines(m, [np.int32(np.round((p - (x0, y0)) * 16))], False, 255, w, cv2.LINE_AA, 4); m = F(m)[..., None] / 255 * a; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
def put_e(out, x, y, rx, ry, c, a=1.):
    x0, y0, x1, y1 = max(0, int(x - rx - 2)), max(0, int(y - ry - 2)), min(W, int(x + rx + 3)), min(H, int(y + ry + 3))
    if x1 <= x0 or y1 <= y0: return
    r = np.hypot((WO.X[None, x0:x1] - x) / rx, (WO.Y[y0:y1] - y) / ry); m = (np.clip((1 - r) * ry + .5, 0, 1) * a)[..., None]; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
def glow(out, x, y, r, c, a):
    x0, y0, x1, y1 = max(0, int(x - r)), max(0, int(y - r)), min(W, int(x + r)), min(H, int(y + r))
    if x1 <= x0 or y1 <= y0: return
    d = np.clip(1 - np.hypot(WO.X[None, x0:x1] - x, WO.Y[y0:y1] - y) / r, 0, 1); m = (d * d * a)[..., None]; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
