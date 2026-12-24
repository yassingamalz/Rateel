"""What is drawn only for U5.L2: the crossroads, the lanterns on posts, the line of the water, the jetty."""
import cv2, math, numpy as np, world as WD
from kit import CORAL, MINT, W, H, F, ez, cl
GOLD, WOOD, WOODL, RIM = WD.GOLD, WD.hx("#143E30"), WD.hx("#1E5A45"), WD.hx("#D9A94E")
CY = 130.                                    # the camera of the whole lesson stays this much lower: more water, more ground
PZ, XI = (960, 926, 370, 136), (1680, 1200, 720, 262)   # the round square where the ways part (centre, radii); the ends of the four paths, right to left
WAYS = [((1243, 847), (1400, 826), (1620, 790), (1680, 636)), ((1059, 798), (1150, 752), (1100, 702), (1200, 636)), ((824, 806), (850, 740), (640, 730), (720, 636)), ((654, 871), (540, 862), (470, 740), (374, 636))]
COMING = ((1210, 1016), (1300, 1040), (1400, 1040), (1560, 1130))   # the way by which the noon arrives
POST = [1530, 1050, 594, 200]                 # feet of the four lanterns
CREST = 630

def mask(polys, w=W, h=H):
    m = np.zeros((h, w), F)
    for p in polys: cv2.fillPoly(m, [(np.asarray(p, F) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
    return m
def lay(out, m, col, k=1.):
    m = (m * k)[..., None]; out[..., :3] = out[..., :3] * (1 - m) + col * m
    if out.shape[2] == 4: out[..., 3:] = out[..., 3:] * (1 - m) + m
def shift(m, dx):
    """a full-screen mask moved sideways by whole pixels"""
    dx = int(round(dx)); o = np.zeros_like(m)
    if abs(dx) >= W: return o
    if dx >= 0: o[:, dx:] = m[:, :W - dx]
    else: o[:, :dx] = m[:, -dx:]
    return o

# ---------------------------------------------------------------- lantern on a post
_l = {}
def lantern(E, h, lit):
    """the lantern of the hall without its chain; dark when it is off"""
    k = (h, round(lit * 12))
    if k not in _l:
        a = WD.sheet(E, "hall")[2][470:]; q = h / a.shape[0]; a = np.clip(cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA), 0, 1); v = k[1] / 12
        off = np.dstack([(a[..., :3].mean(2, keepdims=True) * F((.36, .50, .34))), a[..., 3:]]); _l[k] = (off * (1 - v) + a * v).astype(F)
    return _l[k]
def post(E, out, x, y, h, t, lit=0., col=None, lh=104, side=-1):
    """a post with its foot in x, y and a lantern hanging from the hook on one side; lit 0..1; col = colour of the light when it is not gold"""
    if x < -165 or x > W + 165: return
    top = y - h; s = side; w = max(4.5, h * .026); hook = h * .20; lx = x + s * hook
    u = np.linspace(0, 1, 26); arm = np.stack([x + s * hook * (1 - np.cos(u * math.pi)) / 2, top - hook * .42 * np.sin(u * math.pi)], 1)
    P = [np.array([[x - w, y], [x - w * .7, top], [x + w * .7, top], [x + w, y]]), np.array([[x - w * 2.6, y + 4], [x - w * 1.7, y - 16], [x + w * 1.7, y - 16], [x + w * 2.6, y + 4]])]
    x0, y0, x1, y1 = int(max(0, x - 170)), int(max(0, top - 80)), int(min(W, x + 170)), int(min(H, y + 10)); sub = out[y0:y1, x0:x1]
    if sub.size == 0: return
    o = F([x0, y0]); m = mask([p - o for p in P], x1 - x0, y1 - y0); cv2.polylines(m, [((arm - o) * 8).astype(np.int32)], False, 1., int(w * 1.7), cv2.LINE_AA, 3); lay(sub, m, WD.hx("#2A6B50"))
    e = np.zeros_like(m); cv2.line(e, tuple(int(v) for v in ((x - w * .55 - x0) * 8, (y - 16 - y0) * 8)), tuple(int(v) for v in ((x - w * .35 - x0) * 8, (top - y0) * 8)), 1., 2, cv2.LINE_AA, 3); cv2.polylines(e, [((arm - o - [0, w * .7]) * 8).astype(np.int32)], False, 1., 2, cv2.LINE_AA, 3); lay(sub, e, RIM, .8)
    yl = top + 6 + lh / 2; an = math.sin(t * 1.2 + x * .01) * 2
    if lit > .01:
        c = 1.6 * lh; q = (.62 if col is None else .30) * lit * (.94 + .06 * math.sin(t * 3 + x)); X0, Y0, X1, Y1 = int(max(0, lx - 2.2 * c)), int(max(0, yl - 2.2 * c)), int(min(W, lx + 2.2 * c)), int(min(H, yl + 2.2 * c))
        if X1 > X0 and Y1 > Y0:
            g = q * np.exp(-((WD.X[None, X0:X1] - lx) ** 2 + (WD.Y[Y0:Y1] - yl) ** 2) / c ** 2); r = out[Y0:Y1, X0:X1]
            WD.lit_(r, g) if col is None else r.__setitem__(slice(None), r * (1 - g[..., None]) + col * g[..., None])
    a = lantern(E, lh, lit)
    if col is not None: a = np.dstack([a[..., :3] * (1 - .8 * lit) + col * a[..., :3].mean(2, keepdims=True) * 1.3 * .8 * lit, a[..., 3:]])
    WD.put(out, a, lx - a.shape[1] / 2 + an, yl - lh / 2)
    return lx, yl

def big_lantern(L, out, x, y, k, hot=0., dim=0., foot=0., s=1.):
    """an answer: a large lantern on its post; the text stands on the dark glass"""
    if k < .01: return
    c = np.array([x, y], F); S = lambda *p: np.array(p, F) * s + c; a = k * (1 - .6 * dim); br = WD.hx("#8A5A22") * (1 - dim * .4); hi = (GOLD * (1 - hot) + MINT * hot)
    if foot > y: lay(out, mask([np.array([[x - 9 * s, y + 150 * s], [x + 9 * s, y + 150 * s], [x + 12 * s, foot], [x - 12 * s, foot]])]), WD.hx("#2A6B50"), k); lay(out, mask([np.array([[x - 9 * s, y + 150 * s], [x - 5 * s, y + 150 * s], [x - 8 * s, foot], [x - 12 * s, foot]])]), RIM, .7 * a)
    u = np.linspace(-1, 1, 40); dome = np.stack([u * 96, -172 - 48 * (1 - np.abs(u) ** 2.2) - 16 * np.clip(1 - np.abs(u) * 5, 0, 1)], 1); solid = [S(*np.vstack([dome, [[96, -172], [-96, -172]]])), S((-150, -172), (150, -172), (172, -140), (-172, -140)), S((-132, 134), (132, 134), (96, 158), (-96, 158))]
    glass = lambda e: S((-172 - e, -140 - e), (172 + e, -140 - e), (214 + e, -46), (136 + e, 134 + e), (-136 - e, 134 + e), (-214 - e, -46))
    m = mask(solid); L.frame(out, glass(0), glass(7), k, hot, dim); lay(out, m, br, a)
    rim = np.clip(m - cv2.erode(m, np.ones((7, 7), np.uint8)), 0, 1); lay(out, rim, hi, .9 * a); lay(out, cv2.GaussianBlur(mask([S(*[(9 * math.sin(i), -243 + 9 * math.cos(i)) for i in np.linspace(0, 6.3, 20)])]), (0, 0), .6), hi, a)

# ---------------------------------------------------------------- the crossroads
class Crossroads:
    def __init__(s, E): s.E, s.c = E, None
    @staticmethod
    def bez(p, u): p = np.array(p, F); u = u[:, None]; q = (1 - u) ** 3 * p[0] + 3 * (1 - u) ** 2 * u * p[1] + 3 * (1 - u) * u * u * p[2] + u ** 3 * p[3]; return q[:, 0], q[:, 1]
    @staticmethod
    def band(x, y, half):
        dx, dy = np.gradient(x), np.gradient(y); n = np.hypot(dx, dy) + 1e-6; nx, ny = -dy / n * half, dx / n * half * .62; return lambda k: np.vstack([np.stack([x + nx * k, y + ny * k], 1), np.stack([x - nx * k, y - ny * k], 1)[::-1]])
    def build(s):
        """winding roads that grow thinner towards the crest: wide near the square, thin far away"""
        s.c, s.cuts = [], []; u = np.linspace(0, 1, 140)
        for p in WAYS:
            x, y = s.bez(p, u); R = s.band(x, y, 37 - 27 * u ** .8); g = np.zeros((H, W), F); o = R(1.35); n = len(x)
            for j in range(n - 1): cv2.fillPoly(g, [np.round(np.array([o[j], o[j + 1], o[2 * n - 2 - j], o[2 * n - 1 - j]])).astype(np.int32)], float(u[j]) + .01)   # g = how far along the path
            cut = np.zeros((H, W), F); n_ = 11 if abs(p[3][0] - 960) > 400 else 8   # the joints between the flat stones
            for v in 1 - (1 - np.linspace(0, 1, n_ + 1)[1:-1]) ** 1.35: j = int(v * (n - 1)); q = R(.74); cv2.line(cut, tuple(int(c * 8) for c in q[j]), tuple(int(c * 8) for c in q[2 * n - 1 - j]), 1., 3, cv2.LINE_AA, 3)
            s.cuts.append(cut); s.c.append((mask([R(1.)]), cv2.dilate(g, np.ones((5, 5), np.uint8)), mask([R(.74)])))
        x, y = s.bez(COMING, u); R = s.band(x, y, 40 + 26 * u); s.stem, s.stemi = mask([R(1.)]), mask([R(.80)])
        th = np.linspace(0, 2 * math.pi, 120); E_ = lambda e: np.stack([PZ[0] + (PZ[2] + e) * np.cos(th), PZ[1] + (PZ[3] + e * .5) * np.sin(th)], 1); s.plaza, s.plazai = mask([E_(0)]), mask([E_(-12)]); s.ring = mask([E_(-26)]) - mask([E_(-32)])
        a = np.arange(16) * math.pi / 8; k = np.where(np.arange(16) % 2, .765, 1); st = lambda r: np.stack([PZ[0] + r * k * np.sin(a), PZ[1] - r * k * np.cos(a) * PZ[3] / PZ[2]], 1); s.tile = mask([st(324)]) - mask([st(316)])
        k = np.where(np.arange(16) % 2, .62, 1); s.star = mask([np.stack([PZ[0] + 40 * k * np.sin(a), PZ[1] + 8 - 19 * k * np.cos(a)], 1)])
        B = np.zeros((H, W, 4), F); dark, edge = WD.hx("#1B5541"), WD.hx("#2F7459")   # the ground with nothing lit, once for all
        for (m, g, inn), cut in zip(s.c, s.cuts): lay(B, m, edge); lay(B, inn, dark); lay(B, cut, edge, .8)
        lay(B, s.stem, edge); lay(B, s.stemi, dark); lay(B, s.plaza, edge); lay(B, s.plazai, WD.hx("#154836")); lay(B, s.ring, RIM, .55); lay(B, s.tile, edge, .55); s.base = B
        for sp, i, x, yb, h, fl in (("garden", 3, 942, 775, 54, 0), ("garden", 3, 1370, 762, 50, 1), ("garden", 3, 640, 800, 50, 0), ("trees", 4, 1800, 752, 70, 0), ("garden", 3, 310, 775, 44, 1)): q = WD.tint(s.E, sp, i, h, WD.NEAR, .10, 0, bool(fl)); s.E.put(B, q, x - q.shape[1] / 2, yb - q.shape[0])
    def draw(s, out, t, ox, oy, paths, lamps, star=1.):
        """paths = [(progress 0..1, brightness 0..1, colour or None)] and lamps = [(lit, colour or None)], right to left"""
        if abs(ox) > W + 300: return
        if s.c is None: s.build()
        E = s.E; u = WD.X - ox
        for sp, i, x, h, fl in (("trees", 0, 1908, 250, 0), ("trees", 0, 8, 230, 0)): q = WD.tint(E, sp, i, h, WD.NEAR, .12, 0, bool(fl)); WD.put(out, q, x + ox - q.shape[1] / 2, CREST + 48 + oy - q.shape[0])
        y = CREST + oy + 26 * ((u - 960) / 960) ** 2 + 5 * np.sin(u / 170 + 1); WD.fill(out, y, WD.hx("#0C3628"))
        M = lambda m: shift(m, ox) if round(ox) else m
        b_ = M(s.base); out *= 1 - b_[..., 3:]; out += b_[..., :3]
        if star < .99: lay(out, M(np.clip(s.ring * 1.6 + s.tile + (s.plaza - s.plazai) * 1.2, 0, 1)), WD.hx("#154836"), 1 - star)   # the ornaments of the square give way to a word
        any_ = 0.
        for (m, g, inn), cut, (pr, br, col) in zip(s.c, s.cuts, paths):
            if pr <= .01 or br <= .01: continue
            any_ = max(any_, br * min(1, pr * 5)); lm = M(m * np.clip((pr * 1.12 - g) / .08, 0, 1)) * br * (1 - (1 - star) * np.clip((WD.Y - oy - 838) / 34, 0, 1)); gl = cv2.resize(cv2.GaussianBlur(lm[::4, ::4], (0, 0), 9), (W, H)); WD.lit_(out, gl * .5) if col is None else out.__setitem__(slice(None), out * (1 - .45 * gl[..., None]) + col * .45 * gl[..., None])
            lay(out, lm, F((.33, .70, .96)) if col is None else col * .92); lay(out, M(inn) * lm, F((.50, .84, 1.)) if col is None else col); lay(out, M(cut) * lm, F((.26, .58, .84)) if col is None else col * .75, .75)
        lay(out, M(s.star), WD.hx("#C79A48") * (.75 + .25 * any_) + F((.05, .10, .12)) * any_, star)
        for sp, i, x, yb, h, fl in (("garden", 3, 1822, 880, 120, 0), ("garden", 3, 118, 860, 110, 1), ("trees", 4, 1742, 1020, 150, 0), ("trees", 4, 205, 1020, 160, 1), ("garden", 2, 268, 1046, 104, 0), ("garden", 3, 1640, 896, 84, 1)): q = WD.tint(E, sp, i, h, WD.NEAR, .08, 0, bool(fl)); WD.put(out, q, x + ox - q.shape[1] / 2, yb + oy - q.shape[0])
        for x, (lit, col) in zip(POST, lamps): post(E, out, x + ox, 764 + oy, 172, t, lit, col, 114, -1)
def lane(E, out, t, ox, oy, xs, lamps):
    """the lane of the four lanterns, seen from the side"""
    if abs(ox) > W + 300: return
    u = WD.X - ox; y0 = 872 + oy + 6 * np.sin(u / 260); WD.fill(out, y0 - 14, WD.hx("#0C3628")); WD.fill(out, y0 + 34, WD.hx("#2F7459"), 0.); WD.fill(out, y0 + 41, WD.hx("#1B5541"), 0.); WD.fill(out, y0 + 112, WD.hx("#2F7459"), 0.); WD.fill(out, y0 + 119, WD.hx("#082A1E"), 0.)
    for x, (lit, col) in zip(xs, lamps):
        if lit > 0: WD.lit_(out, .42 * lit * np.exp(-((WD.X[None] - x - ox + 40) / 170) ** 2 - ((WD.Y - 945 - oy) / 34) ** 2))
        post(E, out, x + ox, 890 + oy, 306, t, lit, col, 150, -1)

# ---------------------------------------------------------------- the lake
def shore(E, out, yw, ox, last=False):
    """the far bank, just over the line of the water"""
    u = WD.X - ox * .5; y = yw - 22 - 7 * np.sin(u / 210 + 1) - 4 * np.sin(u / 83); I = (("trees", 5, 90, 150), ("trees", 1, 250, 120), ("city", 5, 395 if last else 690, 150), ("trees", 0, 505, 150), ("trees", 4, 330 if last else 800, 46), ("trees", 4, 1560 if last else 1340, 48), ("trees", 1, 1400, 110), ("trees", 0, 1500, 170), ("city", 5, 1660 if last else 1236, 150), ("trees", 5, 1830, 165))
    for sp, i, x, h in I: q = WD.tint(E, sp, i, h, WD.MID, .22); WD.put(out, q, x + ox * .5 - q.shape[1] / 2, yw - 16 - q.shape[0])
    a = int(max(0, y.min() - 2)); b = int(min(H, yw + 4))
    if b > a: m = (np.clip(WD.Y[a:b] - y[None] + .5, 0, 1))[..., None]; out[a:b] = out[a:b] * (1 - m) + WD.MID * m
def mirror(out, yw, t, k=.42):
    """the bank and the sky seen in the water"""
    y0 = int(yw) + 6; n = min(H - y0, 230, int(yw) - 4)
    if n < 10: return
    d = np.arange(n, dtype=F); src = np.clip(yw - d * 1.0 - 4 + 2.2 * np.sin(d / 5.5 - t * 2.), 0, H - 1); mx = np.repeat(WD.X[None], n, 0) + (2 + d[:, None] * .03) * np.sin(d[:, None] / 7 + t * 1.8); r = cv2.remap(out, mx.astype(F), np.repeat(src[:, None], W, 1).astype(F), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    q = (k * np.exp(-d / 95))[:, None, None]; out[y0:y0 + n] = out[y0:y0 + n] * (1 - q) + r * F((.95, .95, .80)) * q
def ripple(fg, yw, t, k=1.):
    """everything that is under the line of the water trembles a little, and thin lines of water pass over it"""
    y0 = int(yw) + 6
    if y0 >= H - 4 or k <= .01: return
    s = fg[y0:].copy()
    if s[..., 3].max() < .02: return
    d = np.arange(H - y0, dtype=F)[:, None]; mx = WD.X[None] + k * (1.2 + d * .005) * np.sin(d / 8.5 + t * 2.4) + k * 1.4 * np.sin(d / 23 - t * 1.3); r = cv2.remap(s, np.broadcast_to(mx, s.shape[:2]).astype(F), np.broadcast_to(d, s.shape[:2]).astype(F), cv2.INTER_LINEAR)
    st = np.clip(1.25 - np.abs(((d + 5 * np.sin(WD.X[None] / 70 + t)) % 34) - 17) / 1.8, 0, 1) * .42 * k; fg[y0:] = r * (1 - st)[..., None]
def jetty(out, x0, y, x1=2300):
    """boards on poles over the water; x0 = its end on the left"""
    if x0 > W + 40: return
    for x in range(int(x0) + 70, int(min(x1, W + 200)), 250): lay(out, mask([np.array([[x - 15, y + 30], [x + 15, y + 30], [x + 15, H], [x - 15, H]])]), WD.hx("#0C2F24")); lay(out, mask([np.array([[x - 15, y + 30], [x - 10, y + 30], [x - 10, H], [x - 15, H]])]), WOODL)
    lay(out, mask([np.array([[x0 + 26, y], [x1, y], [x1, y + 34], [x0, y + 34]])]), WOODL); lay(out, mask([np.array([[x0, y + 34], [x1, y + 34], [x1, y + 62], [x0, y + 62]])]), WOOD)
    g = np.zeros((H, W), F)
    for x in range(int(x0) + 130, int(min(x1, W + 200)), 118): cv2.line(g, (int(x), int(y) + 2), (int(x) - 12, int(y) + 62), 1., 3, cv2.LINE_AA)
    lay(out, g, WD.hx("#0F3427")); g[:] = 0; cv2.line(g, (int(x0 + 26), int(y)), (int(min(x1, W + 50)), int(y)), 1., 4, cv2.LINE_AA); cv2.line(g, (int(x0), int(y) + 34), (int(min(x1, W + 50)), int(y) + 34), .5, 3, cv2.LINE_AA); lay(out, g, RIM)
