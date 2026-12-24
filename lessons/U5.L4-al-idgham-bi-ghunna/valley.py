"""The place of U5.L4: a valley seen from above, before dawn. A spring under the mountains, a stream that goes down through a ford, a lake.
One big flat picture (the "plane", X to the right, Y down, Y=0 is the horizon) under one camera (X, Y, zoom), with sky and mountains behind it.
It takes the place of engine/places.py for this lesson and offers what kit.Stage asks for (cam, spot, visible, first, moves, stops, background, front)."""
import cv2, math, types, numpy as np, world as WD, focus as FO
F = np.float32; ez, cl = WD.ez, WD.clamp; W, H = WD.W, WD.H
X0, Y0, PW, PH = -700, -320, 6300, 3400
hx = WD.hx; DEEP, MIDW, SHAL = hx("#0C4237"), hx("#125245"), hx("#1C6E59"); LAND = [hx(c) for c in ("#17543C", "#144C36", "#114430", "#0F3D2B", "#0D3727", "#0B3123", "#0A2C1F", "#08271B", "#072217")]
def spline(P, n=60):
    """smooth line through the points (Catmull-Rom)"""
    P = np.asarray(P, F); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.vstack(o + [P[-1:]])
# the stream: X, Y, half width
STREAM = spline([(4300, 190, 16), (4235, 330, 34), (4420, 500, 52), (4830, 640, 76), (4960, 830, 110), (4640, 985, 200), (4100, 1010, 252), (3560, 1020, 246), (3190, 1180, 200), (2960, 1420, 205), (2720, 1600, 300)])
SHORE = spline([(420, 350), (1200, 300), (2050, 360), (2500, 620), (2640, 1050), (2860, 1300), (2960, 1720), (2990, 2050), (2830, 2420), (2350, 2640), (1650, 2720), (1000, 2640), (430, 2440), (60, 2120), (-160, 1650), (-120, 1050), (90, 600), (420, 350)], 30)
def way(a, b, dx=0.):
    """a piece of the stream (0 = spring, 1 = mouth) as points of the plane"""
    n = len(STREAM); return STREAM[int(a * (n - 1)):int(b * (n - 1)) + 1, :2]
# what stands on the land: (sheet, element, X, Y of the foot, height[, "f"])
THINGS = [("trees", 0, 3560, 40, 170), ("trees", 5, 3820, 60, 190), ("trees", 1, 4720, 70, 210), ("trees", 0, 4900, 60, 200), ("trees", 5, 5150, 90, 230), ("trees", 1, 3350, 60, 160), ("trees", 0, 3150, 50, 150),
 ("lake", 6, 4400, 225, 130), ("lake", 6, 4200, 250, 105, "f"), ("lake", 7, 4300, 178, 80), ("trees", 4, 4600, 260, 110), ("trees", 4, 3960, 290, 120), ("trees", 3, 3740, 420, 300), ("trees", 1, 5230, 520, 340), ("garden", 3, 4120, 430, 90), ("lake", 1, 4600, 520, 170),
 ("trees", 1, 200, 200, 230), ("trees", 0, 460, 190, 230), ("trees", 5, 680, 210, 240), ("trees", 0, 850, 180, 200), ("trees", 3, 1930, 205, 230), ("trees", 0, 2080, 200, 220), ("trees", 5, 2220, 260, 260), ("trees", 1, 2560, 330, 300), ("trees", 0, 2760, 380, 290), ("trees", 4, 1500, 285, 70), ("trees", 4, 1060, 280, 70), ("trees", 1, -60, 330, 280), ("trees", 0, -230, 420, 300),
 ("trees", 3, 3050, 700, 400), ("trees", 4, 2880, 860, 170), ("trees", 0, 3330, 640, 360), ("garden", 3, 3080, 930, 110), ("lake", 1, 2790, 1170, 230), ("lake", 6, 3420, 760, 90), ("garden", 2, 3360, 830, 130), ("trees", 4, 4760, 480, 130), ("garden", 3, 4520, 760, 100),
 ("lake", 6, 3420, 1490, 130), ("garden", 3, 3680, 1430, 130), ("trees", 3, 3860, 1660, 420), ("trees", 1, 4250, 1700, 480), ("garden", 2, 3850, 2230, 170), ("trees", 4, 4640, 1560, 200), ("lake", 1, 5050, 1400, 260), ("trees", 0, 4760, 1800, 480),
 ("lake", 1, 2700, 2650, 260), ("garden", 3, 3560, 2520, 140), ("trees", 4, 3960, 2420, 230), ("garden", 3, 2960, 2700, 170), ("trees", 1, 4080, 2620, 620), ("trees", 0, 3800, 2780, 560),
 ("lake", 1, -190, 1900, 270), ("trees", 1, -420, 1700, 520), ("garden", 2, 40, 2560, 190), ("garden", 3, 560, 2700, 170), ("lake", 1, 1050, 2790, 270, "f"), ("lake", 7, 1420, 2860, 140), ("garden", 3, 1900, 2860, 170), ("lake", 1, 2330, 2770, 270), ("trees", 4, 2700, 2830, 260), ("trees", 3, -420, 2500, 620)]
PADS = [("lake", 3, 420, 640, 90), ("lake", 3, 2260, 760, 110), ("lake", 0, 700, 720, 100), ("lake", 3, 1130, 2480, 150), ("lake", 0, 1360, 2560, 140), ("lake", 0, 40, 1800, 130), ("lake", 3, 300, 1960, 130)]   # flowers and small leaves on the water, near the banks only
NEARS = [("trees", 4, 4560, 1450, 420), ("lake", 1, 1230, 2690, 520), ("trees", 4, 2060, 2760, 420), ("lake", 1, 5000, 420, 460, "f"), ("lake", 1, 720, 520, 420), ("lake", 1, 2000, 520, 380, "f")]   # soft leaves near the lens, always from below the edge

class Valley:
    def __init__(s, E, stage, keys):
        """keys: (name, t0, X, Y, zoom, seconds of the move)"""
        s.E, s.L, s.k = E, stage, keys; s.moves = []; s.stops = [dict(name=n, kind="garden", t0=t0) for n, t0, *_ in keys]; s.first = {n: dict(kind="land") for n, *_ in keys}; s.at_ = {n: q for n, _, *q in keys}
        for (n, t0, x, y, z, d), p in zip(keys[1:], keys): s.moves.append((t0, d, n, (float(np.clip((x - p[2]) / 1500, -1, 1)), float(np.clip((y - p[3]) / 1000, -1, 1)))))
        s.moves = [(0, 0, keys[0][0], (0, 0))] + s.moves; s.cam = types.SimpleNamespace(at=lambda t: s.see(t)[:2] + (0.,)); s.P = None; s.gold = lambda t: []; r = np.random.default_rng(8); s.st = r.random((110, 5)); s.gl = r.random((520, 4)); s.calmbox, s.now = [], []   # now = (strength, box) of what the lesson has drawn in this frame
    def see(s, t):
        n, t0, x, y, z, *_ = s.k[0]
        for n, t0, X, Y, Z, d in s.k[1:]: e = ez((t - t0) / d); x, y, z = x + (X - x) * e, y + (Y - y) * e, z + (Z - z) * e
        return x + 9 * math.sin(t * .16), y + 5 * math.sin(t * .21), z      # it breathes, it does not travel by itself
    def scr(s, P, t): x, y, z = s.see(t); P = np.asarray(P, F); return np.stack([960 + (P[..., 0] - x) * z, 540 + (P[..., 1] - y) * z], -1)
    def spot(s, name, x, y, sp=1.):
        X, Y, Z = [q for q in s.k if q[0] == name][0][2:5]; P = (X + (x - 960) / Z, Y + (y - 540) / Z); return lambda t: tuple(float(v) for v in s.scr(P, t))
    def visible(s, name, t): return any(q[0] == name and q[1] - .1 < t < (n[1] + n[5] if n else 1e9) for q, n in zip(s.k, s.k[1:] + [None]))
    # ------------------------------------------------------------ the picture
    def plane(s):
        if s.P is not None: return s.P
        import hashlib, os; key = hashlib.md5(open(__file__, "rb").read()).hexdigest()[:10]; cache = f"cache/plane-{key}.npz"; os.makedirs("cache", exist_ok=True)
        if os.path.exists(cache): q = np.load(cache); s.P, s.wm = q["P"], q["wm"]; return s.P
        E = s.E; out = np.zeros((PH, PW, 4), F); X = np.arange(PW, dtype=F) + X0; Y = np.arange(PH, dtype=F)[:, None] + Y0
        for j, (y, a, c) in enumerate(zip((40, 120, 240, 430, 690, 1010, 1420, 1920, 2560), (26, 20, 22, 26, 34, 40, 46, 50, 52), LAND)):   # terraces of meadow
            yy = y + a * (.6 * np.sin(X / (330 + 60 * j) + j * 2.1) + .4 * np.sin(X / (150 + 25 * j) + j)); d = Y - yy[None]; m = np.clip(d + .5, 0, 1)[..., None]; e = (np.clip(1.6 - np.abs(d - 3) / 2, 0, 1) * (.30 if j < 5 else .16) * (.5 + .5 * np.sin(X / 700 + j)[None]))[..., None]; col = c * (1 + .22 * np.exp(-np.maximum(d, 0) / 130))[..., None]; col = col * (1 - e) + WD.GOLD * e
            out[..., :3] = out[..., :3] * (1 - m) + col * m; out[..., 3:] = np.maximum(out[..., 3:], m)
        wm = np.zeros((PH, PW), np.uint8); off = F([X0, Y0]); cv2.fillPoly(wm, [((SHORE - off) * 8).astype(np.int32)], 255, cv2.LINE_AA, 3)
        T = np.gradient(STREAM[:, :2], axis=0); T /= np.hypot(*T.T)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); wob = 1 + .07 * np.sin(np.arange(len(STREAM)) / 9.); hw = (STREAM[:, 2] * wob)[:, None]
        for a in range(0, len(STREAM) - 1, 6): b = min(len(STREAM), a + 8); q = np.vstack([STREAM[a:b, :2] + N[a:b] * hw[a:b], (STREAM[a:b, :2] - N[a:b] * hw[a:b])[::-1]]); cv2.fillConvexPoly(wm, cv2.convexHull(((q - off) * 8).astype(np.int32)), 255, cv2.LINE_AA, 3)
        wm = cv2.GaussianBlur(wm, (0, 0), 9); wm = np.clip((wm.astype(F) / 255 - .5) * 9 + .5, 0, 1); s.wm = wm; hard = (wm > .5).astype(np.uint8)
        lip = cv2.warpAffine(wm, F([[1, 0, 0], [0, 1, -20]]), (PW, PH)); k = np.clip(lip - wm, 0, 1)[..., None]; out[..., :3] = out[..., :3] * (1 - k) + hx("#2A6A4A") * k   # grassy edge above the water
        di = cv2.distanceTransform(hard, cv2.DIST_L2, 5); dy = cv2.warpAffine(wm, F([[1, 0, 0], [0, 1, 26]]), (PW, PH))
        w = np.empty((PH, PW, 3), F); w[:] = DEEP; a = np.clip(1.5 - np.abs(0) - di / 120, 0, 1)[..., None]; w = w * (1 - a) + MIDW * a; wav = 5 * np.sin(X[None] / 60 + Y / 45); b = np.clip((34 + wav - di) / 2 + .5, 0, 1)[..., None]; w = w * (1 - b) + SHAL * b; b = np.clip((78 + 2 * wav - di) / 2 + .5, 0, 1)[..., None] * .35; w = w * (1 - b) + SHAL * b
        sh = (np.clip(wm - dy, 0, 1) * .55)[..., None]; w = w * (1 - sh) + hx("#08271B") * sh; m = wm[..., None]; out[..., :3] = out[..., :3] * (1 - m) + w * m
        f = (np.clip(1.7 - np.abs(di - 4) / 1.6, 0, 1) * wm * .62)[..., None]; out[..., :3] = out[..., :3] * (1 - f) + WD.FOAM * f   # golden line of the shore
        for n, i, x, y, h, *o in sorted(THINGS + PADS, key=lambda q: q[3]):
            q = WD.tint(E, n, i, h, LAND[3], .34 if y < 420 else .16, 0, bool(o)); ax, ay = int(x - X0 - q.shape[1] / 2), int(y - Y0 - q.shape[0] + 8); 
            if n != "lake" or i in (1, 6, 7): cv2.ellipse(g := np.zeros((40, q.shape[1] + 40), F), (g.shape[1] // 2, 20), (int(q.shape[1] * .42), 12), 0, 0, 360, .34, -1, cv2.LINE_AA); s.over(out, np.dstack([g[..., None] * hx("#041A12"), g]), ax - 20, int(y - Y0) - 14)
            s.over(out, q, ax, ay)
        s.P = (np.clip(out, 0, 1) * 255).astype(np.uint8); s.wm = (wm > .9).astype(np.uint8); g = f"cache/tmp{os.getpid()}.npz"; np.savez(g, P=s.P, wm=s.wm); os.replace(g, cache); return s.P
    @staticmethod
    def over(cv, q, x, y):
        h, w = q.shape[:2]; a, b, c, d = max(0, x), max(0, y), min(cv.shape[1], x + w), min(cv.shape[0], y + h)
        if c <= a or d <= b: return
        p = q[b - y:d - y, a - x:c - x]; o = cv[b:d, a:c]; o *= 1 - p[..., 3:]; o += p
    def background(s, t):
        P = s.plane(); cx, cy, z = s.see(t); out = np.empty((H, W, 3), F); hy = 540 - cy * z
        if hy > -60:
            g = np.clip((WD.Y - hy + 620) / 640, 0, 1); out[:] = WD.SKY * (.50 + .62 * g)[..., None]; mx = 960 - (cx - 2700) * .05
            WD.lit_(out, .62 * np.exp(-((WD.X[None] - mx) / 900) ** 2 - ((WD.Y - hy + 40) / 190) ** 2) + .16 * np.exp(-((WD.Y - hy + 20) / 260) ** 2))   # the day is near: light behind the mountains
            for x, y, q, ph, v in s.st:
                Y_ = y * 760 - 60 + (hy - 600) * .3
                if Y_ < hy: WD.disc(out, (x * 2100 - cx * .06) % 2000 - 40, Y_, 1.2 + 1.8 * q * q, WD.CREAM, min(1., (.35 + .65 * (.5 + .5 * math.sin(t * (1 + v) + ph * 6.3))) * (1 - .6 * y)))
            for sp, hh, c, c2, sd, n in ((.10, 250, "#1C5F46", "#26735A", 3, 6), (.2, 165, "#154D38", "#1D5F47", 9, 8)): s.peaks(out, cx * sp, hy + 40, hh * (.6 + .4 * z), hx(c), hx(c2), sd, n)
        else: out[:] = LAND[-1]
        M = F([[z, 0, 960 + (X0 - cx) * z], [0, z, 540 + (Y0 - cy) * z]]); x0, x1 = int((0 - 960) / z + cx - X0) - 3, int(960 / z + cx - X0) + 4; y0, y1 = int(-540 / z + cy - Y0) - 3, int(540 / z + cy - Y0) + 4; x0, y0 = max(0, x0), max(0, y0); M[:, 2] += M[:, :2] @ F([x0, y0]); crop = P[y0:max(y0 + 1, y1), x0:x1]
        v = cv2.warpAffine(crop, M, (W, H), flags=cv2.INTER_AREA if z < .7 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if hy < -60 else cv2.BORDER_CONSTANT).astype(F) / 255; a = v[..., 3:]; out *= 1 - a; out += v[..., :3]
        return out
    def peaks(s, out, sh, base, hh, c, c2, sd, n):
        """mountains: flat, a dark side and a lit side"""
        r = np.random.default_rng(sd).random((n * 2, 4)); per = 2900
        for a, b, d, e in r:
            x = (a * per - sh) % per - 480; h = hh * (.55 + .6 * b) * (1 - .58 * math.exp(-((x - 990) / 330) ** 2));   # low in the middle: the moon has the sky behind it
            w = h * (1.3 + .8 * d)
            top = (x + 20 * e, base - h); L, R = (x - w, base + 60), (x + w, base + 60); mid = [(x + .05 * w, base - h * .62), (x - .06 * w, base - h * .3), (x + .1 * w, base + 60)]
            for p, col in (((L, top, R), c), ((top, *mid, L), c2)): cv2.fillPoly(out, [(F(p) * 8).astype(np.int32)], tuple(float(v) for v in col), cv2.LINE_AA, 3)
    def water(s, out, t, cx, cy, z):
        """small strokes of light that come and go on the lake, longer ones that run down the stream"""
        A = np.zeros((H // 2, W // 2), F)
        for a, b, c, d in s.gl:
            X, Y = -100 + a * 3050 + 12 * math.sin(t * .5 + d * 6), 380 + b * 2270; q = math.sin(t * (.5 + .5 * c) + d * 6.3)
            if q < .1: continue
            x, y = 960 + (X - cx) * z, 540 + (Y - cy) * z
            if not (-60 < x < W + 60 and -20 < y < H + 20): continue
            i, j = int(Y - Y0), int(X - X0)
            if not s.wm[i, j] or not s.wm[min(PH - 1, i + 30), j]: continue
            w = (16 + 46 * c) * (.45 + .55 * Y / 2400) * z; u = np.linspace(-1, 1, 14); v = 1.5 * z * (1 - u * u) + .3; yy = y + 3 * np.sin(u * 3 + t); cv2.fillPoly(A, [(np.vstack([np.stack([x + u * w, yy - v], 1), np.stack([x + u * w, yy + v], 1)[::-1]]) * 4).astype(np.int32)], .26 * q * s.quiet(x, y, t), cv2.LINE_AA, 3)
        n = len(STREAM); T = np.gradient(STREAM[:, :2], axis=0); T /= np.hypot(*T.T)[:, None]
        for a, b, c, d in s.gl[:150]:
            p = (a + t * (.020 + .012 * c)) % 1; i = int(p * (n - 30)); L_ = 6 + int(10 * c); q = STREAM[i:i + L_]; nn = np.stack([-T[i:i + L_, 1], T[i:i + L_, 0]], 1); pts = s.scr(q[:, :2] + nn * (q[:, 2:] * (b * 1.5 - .75)), t)
            if (pts[:, 0] < -50).all() or (pts[:, 0] > W + 50).all() or (pts[:, 1] < -50).all() or (pts[:, 1] > H + 50).all(): continue
            e = math.sin(math.pi * p) ** .4; cv2.polylines(A, [(pts * 4).astype(np.int32)], False, .34 * e * s.quiet(float(pts[0, 0]), float(pts[0, 1]), t), max(1, int(1.6 * z)), cv2.LINE_AA, 3)
        m = cv2.resize(A, (W, H))[..., None]; out *= 1 - m; out += F((.72, .93, .86)) * m
    def quiet(s, x, y, t):
        """strokes of water keep away from the words"""
        v = 1.
        for a, b, x0, y0, x1, y1 in s.calmbox:
            if a < t < b: g = max(x0 - x, x - x1, y0 - y, y - y1); v = min(v, 1 - ez((t - a) / .6) * (1 - ez((t - b + .6) / .6)) * (1 - ez((g - 30) / 60)))
        for a, x0, y0, x1, y1 in s.now: v = min(v, 1 - min(1., a) * (1 - ez((max(x0 - x, x - x1, y0 - y, y - y1) - 34) / 40)))
        return min(v, s.L.calm(t, x - 40, y - 8, x + 40, y + 8)) if s.L is not None else v
    def front(s, out, t):
        cx, cy, z = s.see(t); ly = np.zeros((H, W, 4), F); a, b = s.see(t - .02), s.see(t + .02)
        for n, i, X, Y, h, *o in NEARS:
            k = ("vf", n, i, h, bool(o))
            if k not in WD._t: q = WD.tint(s.E, n, i, h, WD.FRONT, 1., 0, bool(o)); WD._t[k] = FO.lens(cv2.copyMakeBorder(q, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=0), 11.).astype(F)
            q = WD._t[k]; x, y = 960 + (X - cx) * 1.45 * z - q.shape[1] / 2, 540 + (Y - cy) * 1.45 * z - q.shape[0] + 40
            if x > W or x + q.shape[1] < 0 or y > H or y + q.shape[0] < 0: continue
            sh = .02 * math.sin(t * 1.1 + X); q = cv2.warpAffine(q, F([[1, -sh, sh * q.shape[0]], [0, 1, 0]]), (q.shape[1], q.shape[0])); s.E.put_(ly, q, x, y)
        ly = FO.smear(ly, (b[0] - a[0]) * 1.1, (b[1] - a[1]) * 1.1); out *= 1 - ly[..., 3:]; out += ly[..., :3]; mv = min(1., math.hypot(b[0] - a[0], b[1] - a[1]) / 14.)
        if mv > .03: o = out.copy(); FO.drift(o, lambda q: (s.see(q)[0], s.see(q)[1] * .5, 0.), t, False); k = ez(mv * 1.6); out *= 1 - k; out += o * k   # petals only while the camera travels: at rest nothing passes over the words
    def strokes(s, out, fg, t):
        """last of the `behind` functions: it knows where the words, leaves and stones of this frame are"""
        s.water(out, t, *s.see(t)); s.now = []
