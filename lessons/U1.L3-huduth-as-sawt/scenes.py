"""The painted places and pieces of U1.L3 (ChatGPT: tools/u1l3bg.list, u1l3.list). The helpers come from U1.L1."""
import importlib.util as _u, os, sys
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l6scenes", os.path.join(_d, "../U1.L1-al-huruf-al-arabiyya/scenes.py")); L6 = _u.module_from_spec(_s); _s.loader.exec_module(L6)
globals().update({k: v for k, v in vars(L6).items() if not k.startswith("_")})
import organs as O, headpaint as P
_rec = L6._rec; _q = {}; new = lambda: np.zeros((H, W, 3), F)
BOWL, PLAIN, MALLET = (168, 137, 571, 369), (940, 137, 571, 291), (211, 603, 1262, 246); POSTS = ((115, 120, 181, 729), (1379, 120, 181, 729)); FILE, BAR = (55, 207, 1570, 154), (388, 604, 903, 215); SHEETS = ((63, 114, 633, 717), (958, 114, 659, 717)); EAR = (559, 21, 552, 902); TRAY = ((413, 50, 855, 262), (413, 342, 855, 261), (413, 634, 855, 260))
HX, HY, HS = 1128, 440, 5.0   # the head in the large niche: edge of the upper tooth, size
SMALL = (342, 750, 355, 484)   # the small niche: middle, width, height
FLOOR, TOP = 985, 786          # where things stand: floor of the court, top of the bench
def cam(z, cx, cy): return (z, 0, 0, 960 - cx * z, 540 - cy * z)
def piece(n, b, w):
    k = (n, b, round(w))
    if k not in _q: a = img(n)[b[1]:b[1] + b[3], b[0]:b[0] + b[2]]; q = w / b[2]; _q[k] = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC).astype(F)
    return _q[k]
def turn(o, n, b, w, px, py, x, y, deg, k=1.):
    """a piece w wide, turned deg clockwise round its point px, py (fractions of the piece), that point at x, y"""
    a = img(n)[b[1]:b[1] + b[3], b[0]:b[0] + b[2]]; q = w / b[2]; c, s = math.cos(math.radians(deg)) * q, math.sin(math.radians(deg)) * q; u, v = px * b[2], py * b[3]; a = cv2.GaussianBlur(a, (0, 0), max(.3, .35 / q)) if q < .8 else a
    m = cv2.warpAffine(a, F([[c, -s, x - c * u + s * v], [s, c, y - s * u - c * v]]), (W, H), flags=cv2.INTER_LINEAR) * F(k); o *= 1 - m[..., 3:]; o += m[..., :3]
# ---- places
def court(o, t, c=(1., 960, 540), night=0.):
    """the court at dusk; night 0..1 = darker, with stars"""
    lay(o, "l8b_dusk", 1.03, 960, 540, 0, 26, tone=1. if night <= 0 else F((1 - .42 * night, 1 - .52 * night, 1 - .60 * night))); night > 0 and stars(o, t, night); lay(o, "l8b_court", *cam(*c), tone=1. if night <= 0 else F((1 - .22 * night, 1 - .30 * night, 1 - .38 * night)))
def bench(o, c=(1., 960, 540)): lay(o, "l8b_bench", *cam(*c))
def inside(o): lay(o, "l7b_inside")
def niche(o, small=1.):
    """the wall with the niches; small 0..1 = the small one is there"""
    if small >= 1: return lay(o, "l8b_niche")
    if small <= 0: return lay(o, "l8b_niche1")
    b = o.copy(); lay(o, "l8b_niche1"); lay(b, "l8b_niche"); o += (b - o) * small
def riwaq(o, t):
    lay(o, "l8b_dusk", 1.15, 960, 540, 500, 120, tone=F((.72, .66, .58))); crescent(o, 1640, 330, 30); lay(o, "l8b_riwaq"); a = [np.ascontiguousarray(b[:, ::-1]) for b in _rec()]; shadow(o, 1500, 1010, 270, 30, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], 1490, 1030, 500 / a[0].shape[1])
# ---- things
def bowl(o, x, y, w, k=1., stand=True):
    b = BOWL if stand else PLAIN; a = piece("l8bowl", b, w); shadow(o, x, y - 4, w * .56, w * .05, .5 * k); stamp(o, a, x, y - a.shape[0] / 2, k)
def mallet(o, x, y, w, deg, k=1.):
    """x, y = the lower face of its head, where it strikes; deg > 0 = raised, handle down to the right"""
    turn(o, "l8bowl", MALLET, w, .057, 1., x, y, deg, k)
def strike(o, t, hits, x, y, w, down=-20., up=16., gone=1.):
    """the mallet turns round the hand at the end of its handle (it may be outside the picture) and strikes x, y exactly at the seconds `hits`; gone 0..1 = it is there"""
    if gone < .004: return
    k = max([(cl_((t - h + .30) / .30) ** 2 if t <= h else 1 - ez((t - h) / .42)) for h in hits if t > h - .4] + [0.]); a = up + (down - up) * k; h = MALLET[3] / MALLET[2] * w; v = np.array([-.943 * w, .5 * h]); R = lambda d: (lambda c, s: np.array([[c, -s], [s, c]]))(math.cos(math.radians(d)), math.sin(math.radians(d))); hand = np.array([x, y]) - R(down) @ v; q = hand + R(a) @ v; mallet(o, q[0] + 700 * (1 - gone), q[1] - 260 * (1 - gone), w, a, 1.)
cl_ = lambda x: min(1., max(0., x))
def ear(o, x, y, h, lit=0., k=1.):
    a = piece("l8ear", EAR, EAR[2] * h / EAR[3]); shadow(o, x, y - 3, h * .26, h * .035, .5 * k); lit > .01 and I.glow(o, x, y - h * .55, h * .8, GOLD, .42 * lit * k); stamp(o, a, x, y - a.shape[0] / 2, k)
def tray(o, x, y, w, kind, k=1.): stamp(o, piece("l8tray", TRAY[kind], w), x, y, k)
def paper(o, x, y, w, gap, k=1.):
    """a sheet w wide in two halves; gap 0 = whole"""
    for i, s in ((0, -1), (1, 1)): a = piece("l8paper", SHEETS[i], w / 2 * SHEETS[i][2] / 646); stamp(o, a, x + s * (a.shape[1] / 2 - 9 * w / 1290 + gap / 2) , y, k)
def cord(o, x, y, w, t, swing, h=None, k=1.):
    """the taut cord between its two posts (feet at y); swing = how wide it trembles, px"""
    h = h or w * .5; q = h / 729
    for b, s in zip(POSTS, (-1, 1)): a = piece("l8cord", b, b[2] * q); shadow(o, x + s * w / 2, y - 3, 90 * q * 1.4, 14, .5 * k); stamp(o, a, x + s * w / 2, y - h / 2, k)
    y0 = y - h + 66 * q; u = np.linspace(0, 1, 60); xs = x - w / 2 + 40 * q + u * (w - 80 * q)
    for g, al in ((1., .30), (.6, .22), (-.6, .22), (-1., .30)):
        if swing > .5: pl(o, np.stack([xs, y0 + np.sin(np.pi * u) * swing * g], 1), GOLD * .8, max(2, 5 * q), al * k)
    pl(o, np.stack([xs, y0 + np.sin(np.pi * u) * swing * math.sin(t * 9)], 1), GOLD, max(3, 9 * q), k)
def pl(o, p, c, w, k): r = o.copy(); cv2.polylines(r, [np.round(p * 16).astype(np.int32)], False, [float(v) for v in c], max(1, round(w)), cv2.LINE_AA, 4); o += (r - o) * k
def file(o, x, y, w, slide, k=1.):
    a = piece("l8file", BAR, w * .62); shadow(o, x, y - 3, w * .35, 14, .5 * k); stamp(o, a, x, y - a.shape[0] / 2, k); f = piece("l8file", FILE, w); stamp(o, f, x + w * .10 + slide, y - a.shape[0] - f.shape[0] * .30, k)
def head(o, p, t, lit={}, x=HX, y=HY, s=HS): P.head(o, x, y, s, p, t, lit=lit)
def grains(o, t, sx, sy, front, x0, x1, y0, y1, amp=34., lam=300., k=1.):
    """grains of dust in the light: each one only goes and comes back; what travels is the wave (front = how far it has come, px)"""
    r = np.random.default_rng(4); n = int((x1 - x0) * (y1 - y0) / 420); p = np.stack([r.uniform(x0, x1, n), r.uniform(y0, y1, n)], 1); d = p - (sx, sy); D = np.hypot(*d.T); u = d / D[:, None]; ph = 2 * np.pi * (D - front) / lam; e = np.clip((front - D) / 120, 0, 1); q = p + u * (np.sin(ph) * amp * e)[:, None]; den = .5 - .5 * np.cos(ph) * e   # crowded where they move towards each other
    ed = np.clip(np.minimum.reduce([(p[:, 0] - x0) / 120, (x1 - p[:, 0]) / 120, (p[:, 1] - y0) / 90, (y1 - p[:, 1]) / 90]), 0, 1)
    for (a, b), v, z, f in zip(q, den, r.random(n), ed): WO.disc(o, a, b, 1.6 + 1.9 * z, GOLD if v > .62 else CREAM, k * f * (.10 + .80 * v ** 2))
