"""Object of U5.L7: the mashrabiya. Flat wooden windows with cut-out openings, drawn in code (no picture).
A window sprite is RGBA (BGR premultiplied); alpha 0 = opening, through which the light behind is seen."""
import cv2, math, numpy as np, world as WD
F = np.float32; hx = WD.hx; H, W = WD.H, WD.W
WOOD, DARK, LITE, EDGE, DEEP = map(hx, ("#744624", "#4A2A15", "#A56A34", "#DDA658", "#2E1A0E"))
PANEL = hx("#56331A"); NIGHT = hx("#06231A"); STONE, STONE2, SEAMC = map(hx, ("#12452F", "#0E3A28", "#0A2C1F"))
SS = 2
class Cv:
    """a small canvas, drawn twice as large; a hole is drawn with col None"""
    def __init__(s, w, h): s.w, s.h = int(w), int(h); s.a = np.zeros((s.h * SS, s.w * SS, 4), F)
    def poly(s, p, col, al=1.):
        c = (0, 0, 0, 0) if col is None else tuple(float(v) for v in col) + (1.,); cv2.fillPoly(s.a, [(np.asarray(p, F) * SS * 8).astype(np.int32)], c, cv2.LINE_AA, 3)
    def rect(s, x0, y0, x1, y1, col): s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col)
    def disc(s, x, y, r, col): t = np.linspace(0, 2 * np.pi, 40); s.poly(np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1), col)
    def line(s, a, b, w, col): a, b = F(a), F(b); d = b - a; n = F([-d[1], d[0]]) / (np.hypot(*d) + 1e-6) * w / 2; s.poly([a + n, b + n, b - n, a - n], col)
    def out(s): return cv2.resize(s.a, (s.w, s.h), interpolation=cv2.INTER_AREA)
def star(x, y, R, k=.72, n=8): a = np.arange(2 * n) * math.pi / n; r = np.where(np.arange(2 * n) % 2, k * R, R); return np.stack([x + r * np.sin(a), y - r * np.cos(a)], 1)
def spindles(c, x0, y0, x1, y1, step, ball, rod, inside=None):
    """the turned wood: small balls joined by thin rods, on two crossed grids"""
    nx, ny = max(1, round((x1 - x0) / step)), max(1, round((y1 - y0) / step)); xs, ys = np.linspace(x0, x1, nx + 1), np.linspace(y0, y1, ny + 1); ok = inside or (lambda x, y: True)
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            if not ok(x, y): continue
            if i < nx and ok(xs[i + 1], y): c.line((x, y), (xs[i + 1], y), rod, WOOD)
            if j < ny and ok(x, ys[j + 1]): c.line((x, y), (x, ys[j + 1]), rod, WOOD)
    for x in xs:
        for y in ys:
            if ok(x, y): c.disc(x, y, ball, WOOD); c.disc(x - ball * .22, y - ball * .25, ball * .55, LITE)
def beam(c, x0, y0, x1, y1): c.rect(x0, y0, x1, y1, WOOD); c.rect(x0, y0, x1, y0 + 4, EDGE); c.rect(x0, y1 - 5, x1, y1, DARK)
def crown(c, x0, x1, y, n):
    """scalloped crest and cornice; the feet hang under the window"""
    w = (x1 - x0) / n
    for i in range(n):
        t = np.linspace(0, np.pi, 24); p = np.stack([x0 + w * (i + .5) + w * .46 * np.cos(t), y - 26 * np.sin(t)], 1); c.poly(p, EDGE); q = p.copy(); q[:, 1] = np.minimum(q[:, 1] + 5, y); c.poly(q, WOOD)
    beam(c, x0 - 14, y, x1 + 14, y + 20); beam(c, x0 - 4, y + 20, x1 + 4, y + 34)
def feet(c, x0, x1, y, n, h=62):
    beam(c, x0 - 10, y, x1 + 10, y + 20); w = (x1 - x0) / n
    for i in range(n):
        x = x0 + w * (i + .5); c.poly([(x - w * .40, y + 20), (x + w * .40, y + 20), (x + w * .22, y + 20 + h * .45), (x + w * .10, y + 20 + h * .6), (x, y + 20 + h), (x - w * .10, y + 20 + h * .6), (x - w * .22, y + 20 + h * .45)], DARK); c.poly([(x - w * .30, y + 20), (x + w * .30, y + 20), (x + w * .13, y + 20 + h * .42), (x, y + 20 + h * .62), (x - w * .13, y + 20 + h * .42)], WOOD); c.disc(x, y + 20 + h, 6, EDGE)
def octa(x, y, a, b, e): return F([(x - a + e, y - b), (x + a - e, y - b), (x + a, y - b + e), (x + a, y + b - e), (x + a - e, y + b), (x - a + e, y + b), (x - a, y + b - e), (x - a, y - b + e)])
class Window:
    """one opening for the voice of the mouth (a plaque whose cut-out changes) and, above it, a fan that is never closed (the nose).
    s.op = centre of the plaque, s.fan = middle of the fan, s.box = the whole window, all from the top left corner of the sprite"""
    def __init__(s, w=500, plaque=(330, 320), fan=True, pad=30, band=0):
        pw, ph = plaque; top = 34; s.w = w + 2 * pad; x0, x1 = pad, pad + w; cx = s.w / 2; R = min(w / 2 - 34, 185) if fan else 0; yf = top + 34 + (R + 26 if fan else 12 + band); y0 = yf + 14; y1 = y0 + ph + 44; s.h = int(y1 + 100); c = Cv(s.w, s.h); s.plaque = plaque
        c.rect(x0, top + 34, x1, y1, WOOD)
        if fan:
            t = np.linspace(0, np.pi, 60); arc = lambda r: np.stack([cx + r * np.cos(t), yf - r * np.sin(t)], 1); c.poly(arc(R + 8), EDGE); c.poly(arc(R + 3), DARK); c.poly(arc(R - 6), None)
            for q in np.linspace(0, np.pi, 10)[1:-1]:
                p = lambda r: (cx + r * math.cos(q), yf - r * math.sin(q)); c.line(p(R * .34), p(R - 4), 6, WOOD); c.disc(*p(R * .66), 9, WOOD); c.disc(p(R * .66)[0] - 2, p(R * .66)[1] - 2, 5, LITE)
            c.poly(arc(R * .36), WOOD); c.poly(arc(R * .24), None); s.fan = (cx, yf - R * .62); s.R = R
            for sx in (-1, 1): c.poly(star(cx + sx * (w / 2 - 30), top + 62, 17), EDGE); c.poly(star(cx + sx * (w / 2 - 30), top + 62, 9), DARK)
        if band: c.rect(x0 + 22, top + 44, x1 - 22, yf - 8, None); spindles(c, x0 + 22, top + 44, x1 - 22, yf - 8, 29, 8, 4.5)
        beam(c, x0, yf, x1, yf + 14); oy = y0 + 22 + ph / 2; s.op = (cx, oy); a, b = cx - pw / 2, cx + pw / 2
        for q0, q1 in ((x0 + 14, a - 12), (b + 12, x1 - 14)):
            if q1 - q0 > 24: c.rect(q0, y0 + 16, q1, y1 - 16, None); spindles(c, q0, y0 + 16, q1, y1 - 16, 34, 9, 5)
        c.rect(a - 9, oy - ph / 2 - 9, b + 9, oy + ph / 2 + 9, DARK); c.rect(a, oy - ph / 2, b, oy + ph / 2, None)
        if band:   # an opening with eight sides, for the answers
            for sx in (-1, 1):
                for sy in (-1, 1): X, Y = cx + sx * pw / 2, oy + sy * ph / 2; c.poly([(X, Y), (X - sx * 44, Y), (X, Y - sy * 44)], WOOD); c.line((X - sx * 44, Y), (X, Y - sy * 44), 5, EDGE)
        for x in (x0, x1 - 6): c.rect(x, top + 34, x + 6, y1, EDGE if x == x0 else DARK)
        crown(c, x0, x1, top, max(4, round(w / 72))); feet(c, x0, x1, y1, max(3, round(w / 120))); s.spr = c.out(); s.box = (x0 - 14, 8, x1 + 14, s.h); s.in_ = (x0 + 8, top + 38, x1 - 8, y1 - 6)
def plaque(E, id, w, h, k=1., star_=False):
    """a wooden plaque with the shape of a letter cut through it (or the star of the empty opening)"""
    c = Cv(w, h); c.rect(0, 0, w, h, LITE); c.rect(7, 7, w - 7, h - 7, PANEL)
    for x in (24, w - 24):
        for y in (24, h - 24): c.poly(star(x, y, 13), EDGE); c.poly(star(x, y, 6), DARK)
    a = c.out(); m = np.zeros((h, w), F)
    if star_: q = Cv(w, h); q.poly(star(w / 2, h / 2, min(w, h) * .36), (1, 1, 1)); m = q.out()[..., 3]
    else:
        f = fit(E, id, k); z = min(1, (w - 60) / f.shape[1], (h - 60) / f.shape[0]); put1(m, cv2.resize(f, None, fx=z, fy=z, interpolation=cv2.INTER_AREA) if z < 1 else f, w / 2, h / 2)
    e = cv2.dilate(m, np.ones((9, 9), np.uint8)); e = np.maximum(e, cv2.warpAffine(e, F([[1, 0, -4], [0, 1, -5]]), (w, h))); a[..., :3] = a[..., :3] * (1 - e[..., None]) + DEEP * e[..., None]; a *= 1 - m[..., None]; return a, m
def fit(E, id, k):
    """ink of a text, scaled, cut to its ink (so that it can be centred on what is seen)"""
    A, _ = E.tp(id); ys, xs = np.where((A > .3).any(1))[0], np.where((A > .3).any(0))[0]; A = A[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; return cv2.resize(A, None, fx=k / 2, fy=k / 2, interpolation=cv2.INTER_AREA)
def put1(m, a, cx, cy):
    h, w = a.shape; x, y = int(cx - w / 2), int(cy - h / 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(m.shape[1], x + w), min(m.shape[0], y + h); m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], a[y0 - y:y1 - y, x0 - x:x1 - x])
def light(out, x0, y0, x1, y1, k, cx=None, cy=None, R=300):
    """what is behind the wood: night, or the light of the hidden noon (k 0..1)"""
    a, b, c, d = int(max(0, x0)), int(max(0, y0)), int(min(W, x1)), int(min(H, y1))
    if c <= a or d <= b: return
    cx, cy = (x0 + x1) / 2 if cx is None else cx, (y0 + y1) / 2 if cy is None else cy; g = np.exp(-(((WD.X[None, a:c] - cx) / R) ** 2 + ((WD.Y[b:d] - cy) / R) ** 2))[..., None]; hot = WD.AMB * .5 * (1 - g) + WD.GOLD * (.35 + .65 * g); out[b:d, a:c] = NIGHT * (1 - k) + np.clip(hot, 0, 1) * k
class Bay:
    """the great window with the fifteen openings, five for each row, from right to left"""
    def __init__(s, E, ids, k=1., cw=226, ch=184, pad=30):
        g = 16; w = 5 * cw + 6 * g; hh = 3 * ch + 4 * g; top = 34; s.w, s.h = w + 2 * pad, top + 34 + hh + 100; c = Cv(s.w, s.h); x0 = pad; y0 = top + 34; c.rect(x0, y0, x0 + w, y0 + hh, WOOD); s.c, s.m = [], []; L = []
        for i in range(15):
            r, q = divmod(i, 5); a = x0 + g + (4 - q) * (cw + g); b = y0 + g + r * (ch + g); L.append((a, b)); s.c.append((a + cw / 2, b + ch / 2)); c.rect(a - 4, b - 4, a + cw + 4, b + ch + 4, DARK); c.rect(a, b, a + cw, b + ch, None); spindles(c, a, b, a + cw, b + ch, 23, 6, 3.4)
        crown(c, x0, x0 + w, top, 17); feet(c, x0, x0 + w, y0 + hh, 9); a = c.out(); s.cw, s.ch = cw, ch
        for i, id in enumerate(ids):   # the plaque in the middle of each opening, an eight-sided wooden medallion with the letter cut through
            m = np.zeros(a.shape[:2], F); x, y = s.c[i]; p = Cv(s.w, s.h); dx, dy, e = 88, 78, 26; oc = lambda o: [(x - dx - o + e, y - dy - o), (x + dx + o - e, y - dy - o), (x + dx + o, y - dy - o + e), (x + dx + o, y + dy + o - e), (x + dx + o - e, y + dy + o), (x - dx - o + e, y + dy + o), (x - dx - o, y + dy + o - e), (x - dx - o, y - dy - o + e)]; p.poly(oc(4), EDGE); p.poly(oc(0), PANEL); p = p.out(); a = a * (1 - p[..., 3:]) + p
            f = fit(E, id, k); z = min(1, 152 / f.shape[1], 132 / f.shape[0]); f = cv2.resize(f, None, fx=z, fy=z, interpolation=cv2.INTER_AREA) if z < 1 else f; put1(m, f, x, y); d = cv2.dilate(m, np.ones((5, 5), np.uint8)); a[..., :3] = a[..., :3] * (1 - d[..., None]) + DEEP * d[..., None]; a *= 1 - m[..., None]
        s.spr = a; s.box = (x0 - 14, 8, x0 + w + 14, s.h)
def wall(out, x0, x1, y0=-1e4, k=1., rimL=True):
    """the side of a house, close up: large stones, a lit edge"""
    a, b, c = int(max(0, x0)), int(min(W, x1)), int(max(0, y0))
    if b <= a or c >= H: return
    yy = WD.Y[c:H]; base = STONE * (1.12 - .42 * yy / H)[..., None]; r = np.floor((yy - y0 % 135) / 135); ju = np.abs(((WD.X[None, a:b] - x0 + 130 * (r % 2)) % 260)); jv = (yy - y0 % 135) % 135; v = ((r * 7 + np.floor((WD.X[None, a:b] - x0 + 130 * (r % 2)) / 260) * 3) % 5) / 5
    s = np.clip(np.maximum(1.6 - ju / 1.6, 1.6 - jv / 1.6), 0, 1)[..., None]; col = base * (1 + .07 * (v[..., None] - .4)); out[c:H, a:b] = col * (1 - .55 * s) + SEAMC * .55 * s
    if rimL and x0 > -4: out[c:H, a:min(b, a + 26)] = STONE2 * .85; out[c:H, max(0, a):min(b, a + 5)] = WD.GOLD * .62
