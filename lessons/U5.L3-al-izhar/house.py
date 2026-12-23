"""The house of the six lamps: three arches one inside the other = the throat. One real perspective, the camera walks in and out (only this lesson).
Measures are pixels at distance 1; view = (d, gx, gy): distance of the nearest arch, where the vanishing point is on the screen."""
import cv2, math, numpy as np, world as WD
F = np.float32; W, H = WD.W, WD.H; ez, cl = WD.ez, WD.clamp; hx = WD.hx
GOLD, CREAM, AMB = WD.GOLD, WD.CREAM, WD.AMB; INK = hx("#0A2A1D"); BRONZE = hx("#D9982F"); GLASS = hx("#0D3B2B"); CORAL = F((.42, .47, .96))
R, TOP, BASE, SPRING = 800., -500., 480., -58.; DEPTH = (0., .54, 1.96, 3.6)          # the three arches, then the night beyond them
WALLC = [hx("#0C3527"), hx("#124534"), hx("#195641")]; REVEAL = [hx("#1C5A43"), hx("#1F5F47"), hx("#226650")]; FLOORC = [hx("#0A2E22"), hx("#0F3D2D"), hx("#154B38")]
LAMPS = [("ء", 2, .50), ("هـ", 2, -.50), ("ع", 1, .67), ("ح", 1, -.67), ("غ", 0, .82), ("خ", 0, -.82)]                                        # letter, arch, side

def roi(p): x0, y0 = np.floor(p.min(0)).astype(int) - 2; x1, y1 = np.ceil(p.max(0)).astype(int) + 3; return max(0, x0), max(0, y0), min(W, x1), min(H, y1)
def poly(out, p, col, a=1.):
    """a flat shape; out may be BGR (picture) or premultiplied BGRA (foreground)"""
    p = np.asarray(p, float); x0, y0, x1, y1 = roi(p)
    if x1 <= x0 or y1 <= y0 or a <= .004: return
    m = np.zeros((y1 - y0, x1 - x0), F); cv2.fillPoly(m, [np.round((p - [x0, y0]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); m = (m * a)[..., None]; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - m) + (col(y0, y1) if callable(col) else F(col)) * m
    if out.shape[2] == 4: o[..., 3:] = o[..., 3:] * (1 - m) + m
def line(out, a, b, w, col, k=1.): a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6) * w / 2; poly(out, [a + n, b + n, b - n, a - n], col, k)
def circle(x, y, r, n=90): t = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1)
def prof(u):
    """height of the arch at u (pixels at distance 1)"""
    d = np.abs(u) / R; return np.where(d < 1, TOP + (BASE - TOP) * .46 * (1 - np.sqrt(np.clip(1 - np.minimum(d, 1) ** 1.7, 0, 1))) - 34 * np.clip(1 - d * 4, 0, 1) ** 1.5, 1e5)
def outline(k=1., n=120):
    """closed outline of the opening, k = larger around its spring line"""
    u = np.linspace(-1, 1, n) * R * .9999; y = SPRING + (prof(u) - SPRING) * k; return np.vstack([np.stack([u * k, y], 1), [[R * k, BASE], [-R * k, BASE]]])
# half width of a hanging mosque lamp, from the rim to the foot
_Y = [-.95, -.90, -.62, -.38, -.18, .0, .18, .34, .50, .58, .64, .70]; _X = [.37, .34, .20, .38, .475, .5, .475, .39, .23, .14, .15, .28]
def body(ya=-.95, yb=.70, n=60):
    from scipy.interpolate import PchipInterpolator
    y = np.linspace(ya, yb, n); return y, PchipInterpolator(_Y, _X)(y)
_b = {}
def lamp_poly(x, y, w, ky=1., ya=-.95, yb=.70, e=0.):
    if (ya, yb) not in _b: _b[ya, yb] = body(ya, yb)
    v, h = _b[ya, yb]; return np.vstack([np.stack([x + h * w + e, y + v * w * ky], 1), np.stack([x - h * w - e, y + v * w * ky], 1)[::-1]])
def pool(out, x, y, r, k=1., hot=0., bad=0.):
    """the place of a letter: a round pool of light with a clean edge"""
    if k <= .01: return
    c = np.array([x, y]); m = hx("#1D6146") * (1 - bad) + hx("#3A3B2C") * bad; poly(out, circle(x, y, r), m, .92 * k); poly(out, circle(x, y, r * .80), m * .72 + AMB * .20 * (1 - .6 * bad), .9 * k)
    ring = np.vstack([circle(x, y, r), circle(x, y, r)[:1], circle(x, y, r - 5)[:1], circle(x, y, r - 5)[::-1]]); poly(out, ring, GOLD * (1 - bad) + CORAL * bad, .9 * k)
def glow(out, x, y, r, k):
    x0, y0, x1, y1 = [int(v) for v in (max(0, x - r * 2), max(0, y - r * 2), min(W, x + r * 2), min(H, y + r * 2))]
    if x1 > x0 and y1 > y0 and k > .01: WD.lit_(out[y0:y1, x0:x1], k * np.exp(-((WD.X[None, x0:x1] - x) ** 2 + (WD.Y[y0:y1] - y) ** 2) / r ** 2))
def flame(out, x, y, h, k=1., t=0.):
    """one rising of the voice: a small flame that stands at y"""
    if k <= .01: return
    s = h * (.35 + .65 * k); a = np.linspace(0, 2 * np.pi, 60); f = lambda q: np.stack([x + q * s * .30 * np.sin(a) * (1 - .55 * np.cos(a / 2) ** 6) + q * s * .05 * math.sin(t * 5 + x) * np.clip(np.cos(a), 0, 1), y - q * s * (.42 + .42 * np.cos(a) + .16 * np.cos(a / 2) ** 40 * 0 + .22 * np.exp(-(np.minimum(a, 2 * np.pi - a) / .42) ** 2))], 1)
    poly(out, f(1.), BRONZE, k); poly(out, f(.78), GOLD, k); poly(out, f(.42), CREAM, k)
def puff(out, x, y, w, col, edge, k=1., e=7):
    """a flat cloud of the same family as those of the sky, larger: three rounded bars"""
    for c, g in ((edge, e), (col, 0)):
        for dx, dy, L_, h in ((-.10, -.20, .62, .155), (.0, .0, 1., .17), (.10, .20, .66, .155)):
            r = h * w / 2 + g; a, b = x + (dx - L_ / 2) * w + h * w / 2, x + (dx + L_ / 2) * w - h * w / 2; q = np.linspace(-np.pi / 2, np.pi / 2, 24); p = np.vstack([np.stack([b + r * np.cos(q), y + dy * w * .72 + r * np.sin(q)], 1), np.stack([a - r * np.cos(q), y + dy * w * .72 - r * np.sin(q)], 1)]); poly(out, p, c, k)

class House:
    def __init__(s, L): s.L, s.v, s.lit, s.rest, s.swell = L, [], {q[0]: [] for q in LAMPS}, [], {q[0]: [] for q in LAMPS}
    def go(s, t0, dur, d, gx, gy): s.v.append((t0, dur, d, gx, gy))
    def view(s, t):
        d, x, y = s.v[0][2:]
        for t0, dur, d1, x1, y1 in s.v[1:]:
            k = ez((t - t0) / dur)
            if k > 0:
                # walking: the picture grows evenly while the arches are in front of us
                d = math.exp(math.log(d + 2.) * (1 - k) + math.log(d1 + 2.) * k) - 2.; x += (x1 - x) * k; y += (y1 - y) * k
        o = s.outside(t); return d, x, y + o
    def outside(s, t): return 420 * .85 * (1 - ez(t / 3.2))   # the opening: the view comes down from the sky, with the city
    @staticmethod
    def level(keys, t, v=0.):
        for t0, dur, k in sorted(keys, key=lambda q: q[0]): v += (k - v) * ez((t - t0) / dur)
        return v
    def lamp_at(s, c, t):
        """where the lamp of a letter is: x, y, width"""
        d, gx, gy = s.view(t); _, i, sd = [q for q in LAMPS if q[0] == c][0]; z = d + DEPTH[i]
        if z < .2: return None
        return gx + sd * R / z, gy - 60 / z, min(215., 210 / z ** .4) * min(1., 1.2 / max(d, .1)) ** .9 * (1 + .10 * s.level(s.swell[c], t))
    def lamp(s, out, x, y, w, on, k=1., key=None, top=None, ky=1., size=.98, name=None, dim=0.):
        """a hanging mosque lamp. on 0..1 = lit; key = label written on its glass"""
        if k <= .01 or x < -w or x > W + w: return
        a, c = k * (1 - .6 * dim), BRONZE * (.62 + .38 * on); top = -30 if top is None else top; hy = max(y - 1.55 * w * ky, top)
        if hy > top: line(out, (x, top), (x, hy), max(2., w * .016), BRONZE * .7, a)
        for q in (-.42, .42, 0): line(out, (x, hy), (x + q * w, y + (-.30 if q else -.93) * w * ky), max(1.6, w * .012), BRONZE * .8, a)
        if on > 0: glow(out, x, y, w * 1.05, .42 * on * a)
        g = lambda y0, y1: (GLASS * (1 - on) + (GOLD * .94 + AMB * .06) * on)[None, None] * (1 - .16 * on * np.clip(np.abs(np.arange(y0, y1, dtype=F) - y) / (w * .55), 0, 1.4))[:, None, None]
        poly(out, lamp_poly(x, y, w, ky, e=max(2.5, w * .018)), c, a); poly(out, lamp_poly(x, y, w, ky), g, a)
        for ya, yb in ((-.95, -.86), (-.66, -.58), (.50, .70)): poly(out, lamp_poly(x, y, w, ky, ya, yb, e=max(2., w * .014)), c, a)
        if s.L.PROBE is not None and a > .4 and name: m = np.zeros((H, W), F); p = np.round(lamp_poly(x, y, w, ky) * 8).astype(np.int32); cv2.polylines(m, [p], True, 1., 4, cv2.LINE_AA, 3); s.L.probe(name, mask=m)
        if key: s.word(out, key, x, y - .01 * w * ky, w * min(size, s.fit(key)), INK * on + CREAM * .60 * (1 - on), a)
    def fit(s, key, wd=.80, ht=.80):
        """largest size (for a lamp 1 wide) with the ink of the letter well inside the glass"""
        A, m = s.L.E.tp(s.L.LAB[key]); a = A > .3; h, w = np.ptp(np.where(a.any(1))[0]) / 2, np.ptp(np.where(a.any(0))[0]) / 2; return s.L.sizes[key] / math.hypot(w / wd, h / ht)
    def word(s, out, key, x, y, size, col, a=1., rows=None, wipe=1.):
        """a label at any size, its ink centred on x, y (sub-pixel, for a moving camera). size: 100 = as the label was drawn at 100 px"""
        A, m = s.L.E.tp(s.L.LAB[key]); q = size / s.L.sizes[key] / 2; ys, xs = np.where((A > .3).any(1))[0], np.where((A > .3).any(0))[0]; cx, cy = (xs[0] + xs[-1]) / 2, (ys[0] + ys[-1]) / 2; w, h = (xs[-1] - xs[0]) * q, (ys[-1] - ys[0]) * q
        x0, y0, x1, y1 = int(max(0, x - w / 2 - 4)), int(max(0, y - h / 2 - 4)), int(min(W, x + w / 2 + 5)), int(min(H, y + h / 2 + 5))
        if x1 <= x0 or y1 <= y0 or a <= .01: return
        B = cv2.GaussianBlur(A, (0, 0), max(.01, .42 / q - .3)) if q < .8 else A; M = F([[q, 0, x - cx * q - x0], [0, q, y - cy * q - y0]]); al = cv2.warpAffine(B, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
        if rows: v = (np.arange(y0, y1) - (y - h / 2)) / h; al = al * ((v >= rows[0]) & (v < rows[1]))[:, None]
        if s.L.PROBE is not None and a > .4: s.L.PROBE.append(("text", key, (al, x0, y0)))
        al = (al * a)[..., None]; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - al) + F(col) * al
        if out.shape[2] == 4: o[..., 3:] = o[..., 3:] * (1 - al) + al
    # ------------------------------------------------------------------ the picture
    def covers(s, t): d, gx, gy = s.view(t); return d < .02 or (d < 1.45 and gx - 3000 / d < 0 and gx + 3000 / d > W and gy - 1500 / d < 0)   # the wall fills the picture: no city behind
    def draw(s, out, t):
        """from the farthest thing to the nearest"""
        d, gx, gy = s.view(t); first = min(i for i in range(3) if d + DEPTH[i] > .12); P = lambda p, z: np.asarray(p, float) / z + [gx, gy]; inner = np.empty_like(out); s.night(inner, d + DEPTH[3], gx, gy, t)
        for i in (2, 1, 0)[:3 - first]:
            z = d + DEPTH[i]; yb = gy + BASE / z
            if i == 0: pic = out; s.facade(pic, d, gx, gy, t)
            else: pic = np.empty_like(out); pic[:] = WALLC[i]
            if i or d < 1.6: s.floor(pic, z, gx, yb, FLOORC[i])
            a_, b_ = outline(1.13), outline(1.); n = 13; j = np.linspace(0, 119, n + 1).round().astype(int)
            for c in range(n): poly(pic, P(np.vstack([a_[j[c]:j[c + 1] + 1], b_[j[c]:j[c + 1] + 1][::-1]]), z), WALLC[i] * (1.75 if c % 2 else 1.32) + F((.01, .03, .03)))   # the stones of the arch, two greens in turn
            poly(pic, P(outline(1.014), z), BRONZE * .9); poly(pic, P(b_, z), REVEAL[i]); poly(pic, np.vstack([P([[-R, BASE], [R, BASE]], z), P([[R, BASE], [-R, BASE]], z + .13 * min(1., z))]), FLOORC[i] * 1.5)   # golden rim, thickness of the wall, threshold
            M = np.zeros((H, W), F); cv2.fillPoly(M, [np.round(P(b_, z + .13 * min(1., z)) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); M = M[..., None]; pic[:] = pic * (1 - M) + inner * M; inner = pic
        if first: out[:] = inner; s.floor(out, d + DEPTH[first - 1] + .54, gx, gy + BASE / max(.4, d + DEPTH[first] - .3), FLOORC[first] * .85) if .75 < d + DEPTH[first] < 1.2 else None
        k = s.level(s.rest, t, 1.)
        for c, i, sd in LAMPS:
            q = s.lamp_at(c, t); z = d + DEPTH[i]
            if q and z > .3: on = s.level(s.lit[c], t); s.lamp(out, *q, on, max(k, s.level(s.swell[c], t)), "l" + c, gy + float(prof(np.array([sd * R]))[0]) / z + 4, name="lamp")
    def floor(s, pic, z, gx, yb, col):
        if yb > H: return
        poly(pic, [[-20, yb], [W + 20, yb], [W + 20, H + 20], [-20, H + 20]], col)
        for q in range(-12, 13): poly(pic, [[gx + q * 230 / z - 1, yb], [gx + q * 230 / z + 1, yb], [gx + q * 700 / z + 5, yb + 960 / z], [gx + q * 700 / z - 5, yb + 960 / z]], col * 1.5, .5)
        poly(pic, [[-20, yb - 3], [W + 20, yb - 3], [W + 20, yb + 3], [-20, yb + 3]], BRONZE * .6, .8)
    def night(s, out, z, gx, gy, t):
        """beyond the last arch: the same night, a low glow on the horizon"""
        y = (WD.Y - gy) * z; g = np.clip((y + 520) / 1000, 0, 1); c = WD.SKY * (.80 + .75 * g)[..., None] ; g_ = (.40 * np.exp(-((y - 330) / 170) ** 2) * (.45 + .55 * np.exp(-((WD.X[None] - gx) * z / 1500) ** 2)))[..., None]; c = c * (1 - g_) + AMB * .85 * g_; hl = 330 + 40 * np.sin((WD.X - gx) * z / 300 + 1); m = np.clip((y - hl[None]) / z + .5, 0, 1)[..., None]; c = c * (1 - m) + WD.MID * m; out[:] = c
        r = np.random.default_rng(8).random((26, 3))
        for a, b, e in r:
            x_, y_ = int(gx + (a - .5) * 2300 / z), int(gy + (b * 640 - 480) / z)
            if 2 < x_ < W - 3 and 2 < y_ < H - 3: WD.disc(out, x_, y_, 1.2 + 2 * e, CREAM, .35 + .5 * (.5 + .5 * math.sin(t * (1 + e) + a * 9)))
    def facade(s, out, d, gx, gy, t):
        P = lambda p: np.asarray(p, float) / d + [gx, gy]; box = lambda x0, y0, x1, y1: P([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]); C = WALLC[0]; kk = float(np.clip((d - 1.5) / .5, 0, 1)); q = np.linspace(0, np.pi, 50)
        if gy - 1500 / d > -2000 and d > .6:
            dm = lambda k, o=0: np.vstack([np.stack([o - k * 380 * np.cos(q) * (1 + .10 * np.sin(q) ** 2), -800 - k * 310 * np.sin(q) ** .92], 1), [[o + k * 380, -790], [o - k * 380, -790]]]); poly(out, P(dm(1.)), hx("#B9AF8C")); poly(out, P(dm(.86, -56)), hx("#D8CDA6")); line(out, P([0, -1100]), P([0, -1180]), 12 / d + 1, BRONZE); poly(out, P(circle(0, -1190, 22)), BRONZE); poly(out, box(-420, -870, 420, -770), C * 1.3)
        for sg in (-1, 1):   # the two wings
            poly(out, box(*sorted((sg * 1000, sg * 1680))[:1], -470, sorted((sg * 1000, sg * 1680))[1], BASE), C * (1 - .08 * kk)); poly(out, box(min(sg * 1000, sg * 1700), -500, max(sg * 1000, sg * 1700), -455), C * 1.55, kk); poly(out, box(*sorted((sg * 1000, sg * 3000))[:1], -1500, sorted((sg * 1000, sg * 3000))[1], BASE), C, 1 - kk)
            for u in (1190, 1490):
                w = np.linspace(-1, 1, 30); n_ = lambda e: np.vstack([np.stack([sg * u + w * (90 + e), -150 - e - 110 * np.sqrt(1 - np.abs(w) ** 1.7)], 1), [[sg * u + 90 + e, 190 + e], [sg * u - 90 - e, 190 + e]]]); poly(out, P(n_(9)), BRONZE * .55, kk); poly(out, P(n_(0)), C * .62, kk)
            for u in range(1040, 1700, 88): poly(out, P([[sg * u - 30, -500], [sg * u, -548], [sg * u + 30, -500]]), C * 1.55, kk)
        poly(out, box(-1010, -770, 1010, BASE), C); poly(out, box(-1040, -800, 1040, -748), C * 1.6, kk); poly(out, box(-1010, -742, 1010, -735), BRONZE * .7, kk)
        for u in range(-990, 1000, 99): poly(out, P([[u - 34, -800], [u, -856], [u + 34, -800]]), C * 1.05)
        for sg in (-1, 1):
            a = np.arange(16) * math.pi / 8; k = np.where(np.arange(16) % 2, .62, 1); st = np.stack([sg * 800 + 78 * k * np.sin(a), -560 - 78 * k * np.cos(a)], 1); poly(out, P(st), BRONZE * .8, kk); poly(out, P((st - [sg * 800, -560]) * .72 + [sg * 800, -560]), C * 1.25, kk)
        poly(out, box(-1760, BASE, 1760, BASE + 60), C * 1.5, kk); poly(out, box(-1860, BASE + 60, 1860, BASE + 130), C * 1.15, kk)
        if gy + (BASE + 130) / d < H and s.covers_ground(d, gx): poly(out, [[-20, gy + (BASE + 128) / d], [W + 20, gy + (BASE + 128) / d], [W + 20, H + 20], [-20, H + 20]], WD.NEAR)
    def covers_ground(s, d, gx): return d < 2.6
