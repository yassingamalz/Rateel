"""Shapes of U5.L1, all flat and drawn in code: the fountain, the long pool, the jets, the hanging drops, the orange branch, the profile.
Every function gets the picture `out` (float, 3 or 4 channels) and the Stage L; `name` makes a shape visible to check_gaps.py."""
import cv2, math, numpy as np, world as WD
F = np.float32; W, H = WD.W, WD.H; hx = WD.hx; ez = WD.ez; cl = WD.clamp; PI = math.pi
LIT, MIDC, SHD, DEEP = map(hx, ("#E9DDBA", "#C6BB95", "#8D9A7A", "#3F604B")); RIM = hx("#E3BE6B"); WAT, WATL, FOAM = map(hx, ("#1B6655", "#2F8D76", "#CDEFD8")); BARK, BARKL = hx("#5A4128"), hx("#8A673C"); LEAFD, LEAFL = hx("#1C6243"), hx("#2F8A59"); WALLC, WALLT, NICHE = hx("#11432F"), hx("#1C5E44"), hx("#0A2E21")

def P(out, pts, col, a=1., L=None, name=None):
    """smooth flat polygon"""
    if a <= .01: return
    pts = np.asarray(pts, float); x0, y0 = np.floor(pts.min(0)).astype(int) - 2; x1, y1 = np.ceil(pts.max(0)).astype(int) + 3; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.round((pts - [x0, y0]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(F)[..., None] / 255 * a; o = out[y0:y1, x0:x1]
    o[..., :3] = o[..., :3] * (1 - m) + col * m
    if o.shape[2] == 4: o[..., 3:] = o[..., 3:] * (1 - m) + m
    if L is not None and L.PROBE is not None and name and a > .3: q = np.zeros((H, W), F); q[y0:y1, x0:x1] = m[..., 0] > .15; L.probe(name, mask=q)
def rib(x, y, wd): dx, dy = np.gradient(x), np.gradient(y); n = np.hypot(dx, dy) + 1e-6; return np.vstack([np.stack([x - dy / n * wd, y + dx / n * wd], 1), np.stack([x + dy / n * wd, y - dx / n * wd], 1)[::-1]])
def ell(x, y, rx, ry, a0=0., a1=2 * PI, n=90): a = np.linspace(a0, a1, n); return np.stack([x + rx * np.cos(a), y + ry * np.sin(a)], 1)
def dot(out, x, y, r, col, a=1.): P(out, ell(x, y, r, r, n=26), col, a)
def cat(p, n=12):
    """smooth closed curve through points"""
    p = np.asarray(p, float); o = []; k = len(p)
    for i in range(k):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % k], p[(i + 2) % k]
        for u in np.arange(n) / n: o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(o)

# ------------------------------------------------------------ stone and water
def water_top(out, x, y, rx, ry, t, wake=0., ring=None):
    """the water seen inside a rim; wake = how much it moves; ring = seconds since something fell in"""
    P(out, ell(x, y, rx, ry), WAT); P(out, np.vstack([ell(x, y, rx, ry, 0, PI), ell(x, y - ry * .1, rx, ry * .62, PI, 0)]), WATL, .55)
    for j in range(3):   # calm glints
        q = .25 + .26 * j; u = np.linspace(-.26, .26, 30); s = math.sin(t * .9 + j * 2.1) * .12; P(out, rib(x + rx * (u + (.32 - .3 * j) + s), y + ry * (q - .55) + 0 * u, (1.1 + 1.1 * ry / 40) * np.cos(u / .26 * PI / 2) + .2), FOAM, .35 + .2 * wake)
    if ring is not None and 0 < ring < 4:
        for j in range(3):
            r = ez((ring - j * .28) / 1.9)
            if .02 < r < .97: a = np.linspace(0, 2 * PI, 90); P(out, np.vstack([ell(x, y, rx * r, ry * r), ell(x, y, rx * r - 5, max(1, ry * r - 2.2))[::-1]]), FOAM, .75 * (1 - r) + .1)
def arcade(out, x0, x1, ytop, h, step, front, a=1.):
    """a row of small carved arches along the front of a basin; front(x) -> how far down the stone comes there"""
    n = int((x1 - x0) / step); off = (x1 - x0 - n * step) / 2
    for i in range(n):
        c = x0 + off + (i + .5) * step; u = np.linspace(-1, 1, 16); w = step * .30; yb = front(c) + ytop; top = yb + h * .42 * (1 - np.sqrt(np.clip(1 - np.abs(u) ** 1.7, 0, 1))); P(out, np.vstack([np.stack([c + u * w, top], 1), [[c + w, yb + h], [c - w, yb + h]]]), DEEP, .55 * a); P(out, rib(c + u * w, top, np.full(16, 1.7)), RIM, .8 * a)
def fountain(out, L, x, y, t, wake=0., ring=None, over=0.):
    """the fountain of the court: bowl on a stem, in a wide round basin. x, y = middle of the rim of the bowl; over = the bowl runs over"""
    if not -760 < x < W + 760 or y > H + 60: return
    py = y + 158; rx, ry = 640, 40
    f = lambda c: py + ry * math.sqrt(max(0, 1 - ((c - x) / (rx + 26)) ** 2)); a = np.linspace(0, PI, 90); wall = np.vstack([ell(x, py, rx + 26, ry + 8, 0, PI), [[x - rx - 14, py + 150], [x + rx + 14, py + 150]]])
    P(out, wall, MIDC); P(out, np.vstack([np.stack([x + (rx + 26) * np.cos(np.linspace(0, 1.05, 30)), py + (ry + 8) * np.sin(np.linspace(0, 1.05, 30))], 1), [[x + 330, py + 150], [x + rx + 14, py + 150]]]), SHD, .75); arcade(out, x - rx, x + rx, 34, 70, 80, f)
    P(out, ell(x, py, rx + 30, ry + 12), LIT); P(out, ell(x, py + 1, rx + 6, ry + 1), SHD); water_top(out, x, py + 3, rx, ry - 2, t, wake)
    st = np.array([(0, 58), (12, 40), (34, 26), (62, 34), (84, 54), (104, 74), (118, 82)], float); u = np.linspace(0, 1, 40); yy = np.interp(u, np.linspace(0, 1, 7), st[:, 0]); ww = np.interp(u, np.linspace(0, 1, 7), st[:, 1]); ww = np.convolve(np.pad(ww, 4, "edge"), np.ones(9) / 9, "valid"); Y0 = y + 62
    P(out, np.vstack([np.stack([x - ww, Y0 + yy], 1), np.stack([x + ww, Y0 + yy], 1)[::-1]]), MIDC); P(out, np.vstack([np.stack([x + ww * .25, Y0 + yy], 1), np.stack([x + ww, Y0 + yy], 1)[::-1]]), SHD, .85); P(out, ell(x, Y0 + 118, 84, 9, 0, PI), SHD)
    bowl(out, x, y, t, 262, 27, 78, wake, ring)
    if over > .01:   # the bowl runs over: the sound goes on
        for i, q in enumerate((-.93, -.62, -.24, .24, .62, .93)):
            x0 = x + 262 * q; y0 = y + 27 * math.sqrt(1 - q * q) + 4; v = np.linspace(0, over, 30); X = x0 + 30 * q * v ** .6 ; Y = y0 + (py + 8 - y0) * v ** 1.6; P(out, rib(X, Y, 3.6 + 1.3 * np.sin(v * 16 - t * 9 + i)), FOAM, .8); P(out, np.vstack([ell(X[-1], py + 10, 26 + 6 * math.sin(t * 5 + i), 5), ell(X[-1], py + 10, 21, 3)[::-1]]), FOAM, .6 * over ** 4)
def bowl(out, x, y, t, rx, ry, h, wake=0., ring=None, lobes=9):
    """a shallow stone bowl with carved lobes"""
    u = np.linspace(-1, 1, 80); b = np.stack([x + (rx + 14) * u, y + 6 + (h + ry * .3) * np.clip(1 - np.abs(u) ** 2.3, 0, 1) ** .72], 1); P(out, b, MIDC)
    s = u[u > .30]; P(out, np.vstack([np.stack([x + (rx + 14) * s, y + 6 + (h + ry * .3) * np.clip(1 - np.abs(s) ** 2.3, 0, 1) ** .72], 1), [[x + (rx + 14) * .62, y + 10]]]), SHD, .8)
    for i in range(1, lobes): q = -1 + 2 * i / lobes; v = np.linspace(.12, .93, 20); P(out, rib(x + (rx + 8) * q * (1 - .55 * v ** 2), y + 8 + (h + ry * .3) * v * (1 - abs(q) ** 2.3) ** .72, np.full(20, 1.5)), DEEP, .5)
    P(out, ell(x, y, rx + 18, ry + 8), LIT); P(out, ell(x, y + 1, rx + 3, ry), SHD); water_top(out, x, y + 2, rx, ry - 1, t, wake, ring); P(out, ell(x, y + 1, 15, 5), RIM); P(out, ell(x, y - 2, 9, 3), hx("#7A5A2A"))
def low_fountain(out, L, x, y, t, wake=0.):
    """indoor fountain on the floor of the hall"""
    P(out, ell(x, y + 112, 200, 17), WD.FLOOR * .55, .7); P(out, [[x - 62, y + 60], [x + 62, y + 60], [x + 118, y + 112], [x - 118, y + 112]], MIDC); P(out, [[x + 18, y + 60], [x + 62, y + 60], [x + 118, y + 112], [x + 40, y + 112]], SHD, .85); P(out, ell(x, y + 110, 124, 9), LIT); bowl(out, x, y, t, 285, 30, 72, wake, None, 11)
POOL_Y, POOL_F = 878, 912   # nozzles, front edge
def pool(out, L, dx, dy, t, xl=-260):
    """the long pool with its row of nozzles, as far as the eye can see; dx = where its zero is on the screen, xl = where it begins"""
    y = dy; X0 = max(0., dx + xl)
    if X0 >= W or y > H - 830: return
    P(out, [[X0, 842 + y], [W, 842 + y], [W, 858 + y], [X0, 858 + y]], LIT); P(out, [[X0, 856 + y], [W, 856 + y], [W, 861 + y], [X0, 861 + y]], SHD); P(out, [[X0, 860 + y], [W, 860 + y], [W, 914 + y], [X0, 914 + y]], WAT); P(out, [[X0, 890 + y], [W, 890 + y], [W, 914 + y], [X0, 914 + y]], WATL, .5)
    for j in range(14):
        X_ = (j * 191 + dx + 26 * math.sin(t * .7 + j)) % 2300 - 190; u = np.linspace(-1, 1, 24)
        X_ < X0 + 70 or P(out, rib(X_ + 58 * u, 868 + 13 * (j % 3) + y + 0 * u, 2. * np.cos(u * PI / 2) + .2), FOAM, .4)
    P(out, [[X0, 912 + y], [W, 912 + y], [W, 932 + y], [X0, 932 + y]], LIT); P(out, [[X0, 932 + y], [W, 932 + y], [W, 1012 + y], [X0, 1012 + y]], MIDC); P(out, [[X0, 932 + y], [W, 932 + y], [W, 939 + y], [X0, 939 + y]], SHD); q = max(dx + xl + 10, dx % 96 - 192); arcade(out, q, q + 96 * 24, 0, 58, 96, lambda c: 948 + y); P(out, [[X0, 1004 + y], [W, 1004 + y], [W, 1012 + y], [X0, 1012 + y]], SHD)
def court_wall(out, x, dy=0., y=812, half=1725):
    """low garden wall with niches, on both sides of the fountain: quiet. x = the fountain"""
    a, b = x - half, x + half; y += dy
    if b < 0 or a > W or y > H: return
    P(out, [[a, y], [b, y], [b, 985 + dy], [a, 985 + dy]], WALLC); P(out, [[a - 8, y - 12], [b + 8, y - 12], [b + 8, y + 2], [a - 8, y + 2]], WALLT); P(out, [[a - 8, y - 13], [b + 8, y - 13], [b + 8, y - 10], [a - 8, y - 10]], RIM, .55)
    for i in range(23):
        c = a + 75 + i * 150; u = np.linspace(-1, 1, 24); top = y + 34 + 44 * (1 - np.sqrt(np.clip(1 - np.abs(u) ** 1.7, 0, 1)))
        if -60 < c < W + 60: P(out, np.vstack([np.stack([c + 42 * u, top], 1), [[c + 42, 985 + dy], [c - 42, 985 + dy]]]), NICHE); P(out, rib(c + 42 * u, top, np.full(24, 1.2)), RIM, .35)
def far_fountain(out, L, x, y, t, k=.42):
    """the same fountain, small, at the end of the avenue"""
    if not -400 < x < W + 400 or y > H: return
    ly = np.zeros((H, W, 4), F); fountain(ly, L, 960, 500, t); ly = cv2.resize(ly[440:830, 260:1660], None, fx=k, fy=k, interpolation=cv2.INTER_AREA); ly[-8:] *= np.linspace(1, 0, 8)[:, None, None]; WD.put(out, ly, x - ly.shape[1] / 2, y - 60 * k)

# ------------------------------------------------------------ jet = ghunna
def spray(out, L, x, y, h, t, k=1., s=1., wake=1.):
    """the water of a jet falling back on both sides, from the top to the basin"""
    if h < 30 or k < .02: return
    for sg in (-1, 1):
        for j, w in enumerate((62, 112, 168)):
            w = w * s * (.55 + .45 * min(1, h / 330)); v = np.linspace(0, 1, 46); X = x + sg * (6 + w * v); Y = y - h + 10 + (h - 6) * (1.16 * v ** 2 - .16 * v) - 16 * s * np.sin(PI * np.clip(v * 2.6, 0, 1)); keep = Y < y + 2; X, Y = X[keep], Y[keep]
            if len(X) < 6: continue
            P(out, rib(X, Y, (3.2 - .7 * j) * s ** .5 * np.sin(PI * np.linspace(.06, 1, len(X)) ** .6) ** .5 + .4), FOAM, (.72 - .17 * j) * k, L, "water" if j == 2 else None)
            for m in range(3): q = (t * .55 + m / 3 + j * .13 + (sg > 0) * .2) % 1; i = int(q * (len(X) - 1)); dot(out, X[i] + sg * 7 * s, Y[i] - 3, (3.6 - .6 * j) * s ** .5 + .6, FOAM, .85 * k)
    P(out, np.vstack([ell(x, y + 3, 46 * s + 5 * math.sin(t * 6), 8 * s), ell(x, y + 3, 38 * s, 5.4 * s)[::-1]]), FOAM, .7 * k)
def threads(out, L, X, Y, t, k, gap, thick, col=None, wave=3.):
    """three threads of gold, apart from each other for the whole way, along the line X, Y"""
    v = np.linspace(0, 1, len(X)); dx, dy = np.gradient(X), np.gradient(Y); n = np.hypot(dx, dy) + 1e-6; e = np.clip(v / .07, 0, 1) ** .6
    for j in (0, 2, 1): o = ((j - 1) * gap * (.80 + .20 * np.cos(v * 9 - t * 2.6)) + wave * np.sin(v * 8 - t * 3.4 + j * 1.3)) * e; P(out, rib(X - dy / n * o, Y + dx / n * o, thick * np.sin(PI * np.clip(v, .06, .95)) ** .35), L.GOLD if col is None else col, k * (1. if j == 1 else .85), L, "jet")
def jet(out, L, x, y, h, t, k=1., s=1., sway=0., col=None, water=1.):
    """THE sign of the ghunna standing up: three golden threads as the jet of the fountain. Straight and calm; sway > 0 = the mistake"""
    if h < 12 or k < .02: return
    if water: spray(out, L, x, y, h, t, k * water, s)
    L.glow(out, x, y - h * .5, 60 * s, h * .62, .22 * k); v = np.linspace(0, 1, 100); gap = 19 * max(s, .6) * min(1, .55 + h / 400)
    threads(out, L, x + 60 * sway * np.sin(v * 13 - t * 9) * v ** .7, y - h * v, t, k, gap, 4.6 * max(s, .62), col, 2.5 * s)
def palm(out, L, x, y, h, dx, t, k=1.):
    """one jet that opens in two at the top and holds two letters at the same height"""
    if h < 12 or k < .02: return
    L.glow(out, x, y - h * .4, 90, h * .55, .30 * k); v = np.linspace(0, 1, 110)
    for sg in (-1, 1):
        e = np.clip((v - .30) / .70, 0, 1); threads(out, L, x + sg * dx * (e * e * (1.9 - .9 * e)), y - h * np.sin(v * PI / 2) ** .92, t, k, 17 * sg, 4.4, None, 2.)
        w = np.linspace(0, 1, 40)
        for j, a in enumerate((46, 92)): X = x + sg * (dx + a * w); Y = y - h + 12 + (h + 100) * (1.2 * w ** 2 - .2 * w); q = Y < y + 150; P(out, rib(X[q], Y[q], (2.8 - .6 * j) * np.sin(PI * np.linspace(.08, 1, q.sum()) ** .6) ** .5 + .4), FOAM, (.62 - .18 * j) * k, L, "water")

# ------------------------------------------------------------ drops, crown, branch
def drop_poly(x, y, R, e=0., a=None):
    a = np.linspace(0, 2 * PI, 120) if a is None else a; return np.stack([x + (R + e) * 1.07 * np.sin(a) * np.abs(np.sin(a / 2)) ** .85, y - (R * 1.2 + e * (1 + .9 * np.cos(a / 2) ** 40)) * np.cos(a)], 1)
def drop(out, L, x, y, R, t, k=1., hot=0., dim=0., rot=0., name="drop"):
    """a hanging drop of water, dark and calm inside, so that the word in it is clear. x, y = its middle"""
    if k <= .01: return
    c, s = math.cos(rot), math.sin(rot); pv = np.array([x, y - R * 1.2]); T = lambda p: (np.asarray(p) - pv) @ np.array([[c, s], [-s, c]]) + pv; a = k * (1 - .7 * dim)
    if hot > 0: L.glow(out, x, y + .2 * R, R * 1.5, R * 1.7, .5 * hot * k)
    P(out, T(drop_poly(x, y, R, 7)), FOAM * (1 - hot) + L.MINT * hot, a); body = drop_poly(x, y, R); P(out, T(body), WAT * (.62 - .12 * dim) + F((.02, .10, .04)) * hot, min(1., a * 1.5))
    inn = lambda a0, a1, n, z: (lambda q: (x + (q[:, 0] - x) * z, y + .2 * R + (q[:, 1] - y - .2 * R) * z))(drop_poly(x, y, R, 0, np.linspace(a0, a1, n)))
    X, Y = inn(1.75, 3.1, 40, .87); P(out, T(rib(X, Y, R * .034 * np.sin(PI * np.linspace(.02, .98, 40)) + .3)), WATL, .9 * a); X, Y = inn(5.02, 5.42, 24, .85); P(out, T(rib(X, Y, R * .034 * np.sin(PI * np.linspace(.05, .95, 24)) ** .5 + .3)), FOAM, .7 * a)   # high on the shoulder: beside a word it looked like a bracket
    if L.PROBE is not None and k > .4: L.probe(name, mask=_rim(T(drop_poly(x, y, R, 7)), T(body)))
def _rim(a, b): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(a).astype(np.int32)], 1); cv2.fillPoly(m, [np.round(b).astype(np.int32)], 0); return m.astype(F)
_CR = [(-60, 14), (-96, -2), (-112, -40), (-134, -86), (-160, -126), (-160, -140), (-147, -140), (-118, -104), (-86, -64), (-56, -46), (-32, -66), (-17, -112), (-8, -152), (0, -162)]
_CR = _CR + [(-x, y) for x, y in _CR[-2::-1]] + [(0, 20)]
TIPS = ((-163, -176), (0, -200), (163, -176))
def crown_poly(x, y, k=1., g=1., thin=0.):
    """crown of water: full base, three thin round points, the shape of the shadda. x, y = middle of its base; k = size, g = how far it has risen, thin 0..1 = the base becomes a thin line, as in the written shadda"""
    return cat([(a, b - 40 * thin * (1 if b > -20 else 0)) if b > -30 else (a, b + 12 * thin) for a, b in _CR], 8) * [k, k * g] + [x, y]
def crown(out, L, x, y, k=1., g=1., col=None, a=1., name="crown"):
    """the crown with a drop over each point; col None = water, otherwise one flat colour"""
    if a <= .01 or g <= .03: return
    q = lambda p: np.asarray(p, float) * [k, k * g] + [x, y]
    if col is None: P(out, q(cat([(-92, -6), (-104, -50), (-62, -96), (-30, -58), (0, -40), (30, -58), (62, -96), (104, -50), (92, -6), (0, -26)], 8)), WATL, .9 * a)   # the far side
    P(out, crown_poly(x, y, k, g), FOAM * .90 if col is None else col, a, L, name)
    if col is None:
        P(out, q(cat([(20, 19), (62, 12), (94, -4), (110, -42), (134, -92), (156, -132), (122, -94), (84, -44), (56, -8)], 8)), WATL * 1.45, .75 * a)
        for sg in (-1, 0): v = np.linspace(0, 1, 20); X, Y = (-98 - 44 * v ** 1.3, -34 - 80 * v) if sg else (-8 + 6 * v, -40 - 88 * v); P(out, q(rib(X, Y, 3.6 * np.sin(PI * np.clip(v, .05, .95)) ** .6)), hx("#F7FFF6"), a)
    for i, (dx, dy) in enumerate(TIPS): P(out, ell(x + dx * k, y + dy * k * g - 8 * k * g, 13 * k, 15 * k, n=30), FOAM if col is None else col, a)
def splash(out, L, x, y, p, t):
    """the crown of water rises out of the bowl where the two drops fell, and sinks again; p 0..1"""
    if not 0 < p < 1: return
    g = math.sin(PI * min(1., p / .9) ** .62) ; g = max(0., g); a = 1 - ez((p - .8) / .2)
    P(out, np.vstack([ell(x, y + 6, 150 + 50 * p, 17), ell(x, y + 6, 138 + 50 * p, 13.5)[::-1]]), FOAM, .7 * a); crown(out, L, x, y - 2, .84, g, None, a, "splash")
    for i, (dx, v) in enumerate(((-1.3, .7), (1.3, .75), (-.62, .9), (.62, .85))): dot(out, x + dx * (105 + 130 * p), y - 30 - 330 * v * p * (1.25 - p), 6 - (i % 2), FOAM, a)
def leaf(out, x, y, l, an, k=1., tone=0):
    v = np.linspace(0, 1, 22); w = l * .23 * np.sin(PI * v ** .8); c, s = math.cos(an), math.sin(an); q = lambda b: np.stack([x + v * l * c - b * s, y + v * l * s + b * c], 1); A, B = (LEAFD, LEAFL) if tone else (LEAFD * .8, LEAFD * 1.15); P(out, np.vstack([q(-w), q(w)[::-1]]), A, k); P(out, np.vstack([q(-w), q(0 * w)[::-1]]), B, k)
def blossom(out, x, y, r, k=1., rot=0.):
    for i in range(5): a = rot + i * 2 * PI / 5; P(out, ell(x + r * .62 * math.cos(a), y + r * .62 * math.sin(a), r * .46, r * .46, n=22), LIT if i % 2 else hx("#F6EBCB"), k)
    dot(out, x, y, r * .24, RIM, k)
def branch(out, L, y, t, k, tips, x1=1960, x0=250):
    """a branch of the orange tree, coming in from the right; tips = x of the drops that hang from it. returns the points from which they hang"""
    if k <= .01: return
    s = (1 - ez(k)) * 1900; f = lambda x: y + 16 * np.sin((x - 300) / 420.) - 26 * ((x - 960) / 960.) ** 2 * (x > 960) + 3 * math.sin(t * .8); xx = np.linspace(x1, x0, 120); wd = np.linspace(17, 3.5, 120)
    P(out, rib(xx + s, f(xx), wd), BARK, 1., L, "branch"); P(out, rib(xx + s, f(xx) - wd * .45, wd * .35), BARKL, .9); r = np.random.default_rng(8)
    for i, x in enumerate(np.linspace(x0 + 10, x1 - 60, 17)):
        up = i % 2; near = min([abs(x - q) for q in tips] + [999]); an = (-2.3 if up else 2.35) + .5 * (r.random() - .5) + .04 * math.sin(t + i)
        if not up and near < 95: continue
        leaf(out, x + s, float(f(x)), 60 + 18 * r.random(), an, 1., (i // 2) % 2)
    leaf(out, x0 + 14 + s, float(f(x0)), 74, PI + .15, 1., 1)
    for x, d in ((1790, -14), (1185, -20), (745, -16)): blossom(out, x + s, float(f(x)) + d, 25, 1., x)
    for q in tips: P(out, rib(np.full(12, q + s), np.linspace(float(f(q)), float(f(q)) + 26, 12), np.linspace(5, 2.5, 12)), BARK, 1.)

# ------------------------------------------------------------ profile: the sound comes from the nose
_HEAD = [(215, 400), (196, 300), (150, 236), (84, 226), (44, 196), (50, 158), (30, 132), (46, 108), (26, 82), (42, 50), (22, 34), (0, 14), (22, -34), (52, -96), (42, -136), (52, -212), (122, -300), (240, -346), (372, -306), (446, -190), (440, -62), (392, 48), (372, 170), (392, 290), (450, 400)]
def head(out, L, x, y, t, k=1., lit=1.):
    """a flat faceless profile looking left, with the cap of the shaykh; x, y = tip of the nose. The cavity of the nose shines"""
    if k <= .01: return
    p = cat(_HEAD); q = p + [x, y]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); fade = np.clip((y + 372 - WD.Y) / 150, 0, 1); M = m.astype(F) / 255 * fade
    big = np.zeros((H, W), np.uint8); g = q - q.mean(0); cv2.polylines(big, [np.round(q * 16).astype(np.int32)], True, 255, 9, cv2.LINE_AA, 4); R = big.astype(F) / 255 * fade
    L.paint(out, M, hx("#1E6A50"), k); sh = np.zeros((H, W), np.uint8); cv2.fillPoly(sh, [np.round((q - [64, 6]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); L.paint(out, M * (1 - sh.astype(F) / 255) * (WD.X[None] > x + 215), hx("#134A37"), .85 * k)
    ear = cat([(300, -18), (318, -50), (350, -52), (362, -22), (350, 10), (330, 40), (312, 34), (306, 8)]) + [x, y]; P(out, ear, hx("#2F8A66"), k); P(out, rib(x + np.array([318, 330, 344, 346, 334, 326.]), y + np.array([-22, -36, -30, -8, 6, 20.]), np.full(6, 2.2)), hx("#134A37"), k)
    cap = q[(p[:, 1] < -150)]; cap = cap[np.argsort(np.arctan2(cap[:, 1] - (y - 150), cap[:, 0] - (x + 245)))]; u = np.linspace(1, 0, 40); base = np.stack([x + 41 + 402 * u, y - 168 - 26 * np.sin(PI * u) + 14 * u], 1); c = np.zeros((H, W), np.uint8); cv2.fillPoly(c, [np.round(np.vstack([cap, base]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); L.paint(out, c.astype(F) / 255, MIDC, k); P(out, rib(base[:, 0], base[:, 1] - 8, np.full(40, 3.)), SHD, k)
    cav = cat([(26, 30), (48, 34), (110, 30), (196, 40), (238, 62), (250, 22), (214, -28), (150, -52), (92, -54), (54, -14)]) + [x, y]; L.glow(out, x + 140, y, 190, 110, .45 * lit * k); P(out, cav, hx("#8A5A1E"), k); P(out, cat([(40, 24), (110, 20), (190, 28), (232, 40), (208, -16), (150, -38), (98, -40), (62, -8)]) + [x, y], hx("#D9922E"), k * (.55 + .35 * lit)); L.paint(out, R, L.GOLD, k)
