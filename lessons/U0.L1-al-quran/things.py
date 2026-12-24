"""The things of U0.L1: oil lamps, sheets, pens, Mushafs, camel are painted (engine/img/l1_*.png, Codex), light and movement are made here. There is never writing on them: only lines.
Every picture is placed with stamp(): sub-pixel, without steps when it moves or grows."""
import cv2, math, os, numpy as np, world as WD
from kit import ez, cl, ribbon, CORAL, MINT
F = np.float32; W, H = WD.W, WD.H; hx = WD.hx; GOLD, CREAM = WD.GOLD, WD.CREAM
PAPER, SH, INK, COVER, COVER2, WOOD = map(hx, ("#F1E4BF", "#D9C793", "#7C5A25", "#14563F", "#1F7355", "#8A5A2B"))
def poly(out, p, col, k=1.):
    p = np.asarray(p, F)
    if k < .01 or not len(p): return
    x0, y0 = np.maximum(np.floor(p.min(0)) - 2, 0).astype(int); x1, y1 = np.minimum(np.ceil(p.max(0)) + 3, (W, H)).astype(int)
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [((p - (x0, y0)) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = (m.astype(F) * (k / 255))[..., None]; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - m) + F(col) * m
def path(out, pts, col, w, k=1.):
    """a line; its edges are smooth only if it is drawn on 8 bits"""
    if k < .01 or len(pts) < 2: return
    p = np.asarray(pts, F); e = int(w) + 3; x0, y0 = np.maximum(np.floor(p.min(0)) - e, 0).astype(int); x1, y1 = np.minimum(np.ceil(p.max(0)) + e, (W, H)).astype(int)   # only the part of the picture where the line is: many times faster
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.polylines(m, [(p * 16).astype(np.int32) - np.int32((x0 * 16, y0 * 16))], False, 255, max(1, int(w + .5)), cv2.LINE_AA, 4); m = (m.astype(F) * (k / 255))[..., None]; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - m) + F(col) * m
def glow(out, x, y, r, k):
    if k < .01: return
    x0, x1, y0, y1 = int(max(0, x - 2.6 * r)), int(min(W, x + 2.6 * r)), int(max(0, y - 2.6 * r)), int(min(H, y + 2.6 * r))
    if x1 > x0 and y1 > y0: o = out[y0:y1, x0:x1].copy(); WD.lit_(o, k * np.exp(-((WD.X[None, x0:x1] - x) ** 2 + (WD.Y[y0:y1] - y) ** 2) / r ** 2)); out[y0:y1, x0:x1] = o
def curve(a, b, up, n=120, u1=1.):
    u = np.linspace(0, 1, n)[:max(2, int(n * u1))]; return np.stack([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - up * np.sin(np.pi * u)], 1)
def light(out, p, k=1., w=5, col=None, head=True):
    """a road of light; its head shines"""
    if k < .01 or len(p) < 2: return
    c = GOLD if col is None else col; path(out, p, WD.AMB if col is None else col, w * 3.4, .16 * k); path(out, p, c, w, .95 * k)
    if head: glow(out, *p[-1], 34 + 6 * w, .8 * k); poly(out, circ(*p[-1], w * 1.5), CREAM, k)
def voice(p, t, amp=20, wl=58):
    """the same road, but heard: it moves like a wave"""
    p = np.asarray(p, F); d = np.gradient(p, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-6); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); e = np.clip(s / 90, 0, 1) * np.clip((s[-1] - s) / 60, 0, 1); return p + n * (amp * e * np.sin(s / wl * 2 - t * 5) * (.62 + .38 * np.sin(s / 150 + 1.3)))[:, None]
circ = lambda x, y, r, ry=None, n=48: np.stack([x + r * np.cos(np.linspace(0, 2 * np.pi, n)), y + (ry or r) * np.sin(np.linspace(0, 2 * np.pi, n))], 1)
IMG = os.path.join(os.path.dirname(os.path.abspath(WD.__file__)), "img"); _raw, _sp = {}, {}
def raw(name, box, part=None):
    """a piece of a painted sheet, premultiplied; part = (x, y) of a pixel: only the piece joined to it (two things whose boxes touch)"""
    k = (name, box, part)
    if k not in _raw:
        a = cv2.imread(f"{IMG}/{name}.png", -1).astype(F) / 255
        if part: n, m = cv2.connectedComponents((a[..., 3] > .2).astype(np.uint8)); m = cv2.dilate((m == m[part[1], part[0]]).astype(np.uint8), np.ones((3, 3))); a[..., 3] *= m
        x, y, w, h = box; a = a[y:y + h, x:x + w]; a[..., :3] *= a[..., 3:] * F((.93, .93, .90)); _raw[k] = a
    return _raw[k]
def small(key, a, q):
    """the picture a made q times its size, kept: steps of 12%, the rest is done by stamp() while placing it"""
    n = math.ceil(math.log(max(q, 1e-3)) / math.log(1.12) - 1e-6); g = min(1., 1.12 ** n) if q < 1 else 1.
    if (key, g) not in _sp: _sp[key, g] = a if g == 1 else np.clip(cv2.resize(a, None, fx=g, fy=g, interpolation=cv2.INTER_AREA), 0, 1)
    b = _sp[key, g]; return b, b.shape[1] / a.shape[1], b.shape[0] / a.shape[0]
def stamp(out, key, a, x, y, sx, sy=None, piv=(.5, .5), th=0., k=1., col=None, shear=0.):
    """a painted with its point piv (0..1) at x, y; sx, sy = scale, th = turn, shear = how much the top leans; col = light on it (one number or three)"""
    if k < .01 or sx < 1e-3: return
    sy = sx if sy is None else sy; b, gx, gy = small(key, a, max(sx, sy)); h, w = b.shape[:2]; fx, fy = sx / gx, sy / gy; c, s = math.cos(th), math.sin(th); M = np.array([[c * fx, -s * fy + shear * fy], [s * fx, c * fy]]); P = np.array([piv[0] * w - .5, piv[1] * h - .5]); q = (np.array([[0, 0], [w, 0], [w, h], [0, h]]) - .5 - P) @ M.T + (x, y); x0, y0 = np.maximum(np.floor(q.min(0)) - 1, 0).astype(int); x1, y1 = np.minimum(np.ceil(q.max(0)) + 2, (W, H)).astype(int)
    if x1 <= x0 or y1 <= y0: return
    T = np.array([x - x0, y - y0]) - M @ P; m = cv2.warpAffine(b, F([[M[0, 0], M[0, 1], T[0]], [M[1, 0], M[1, 1], T[1]]]), (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR) * k
    if col is not None: m = np.concatenate([np.minimum(m[..., :3] * F(col), m[..., 3:]), m[..., 3:]], 2)
    o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - m[..., 3:]) + m[..., :3]
def shadow(out, x, y, rx, ry, k=.35):
    """soft shadow where a thing touches the ground"""
    x0, x1, y0, y1 = int(max(0, x - 1.7 * rx)), int(min(W, x + 1.7 * rx + 1)), int(max(0, y - 1.7 * ry)), int(min(H, y + 1.7 * ry + 1))
    if x1 > x0 and y1 > y0 and k > .01: d = ((WD.X[None, x0:x1] - x) / rx) ** 2 + ((WD.Y[y0:y1] - y) / ry) ** 2; m = (k * np.exp(-1.6 * d) * np.clip((2.8 - d) / 1.2, 0, 1))[..., None]; out[y0:y1, x0:x1, :3] = out[y0:y1, x0:x1, :3] * (1 - m) + hx("#04160F") * m
LAMP, FLAME = (181, 88, 416, 635), (963, 209, 175, 335)
def lamp(out, x, y, s, lit, k, t, bad=0.):
    """an oil lamp; x, y = the heart of its flame, s = its measure (the glass is .62 s wide). lit 0..1: the flame grows on the wick and trembles, its light comes a little after it"""
    if k < .01: return
    a = raw("l1_lamp", LAMP); q = .62 * s / LAMP[2]; ph = x * .37 + y * .23; trem = .55 * math.sin(t * 6.1 + ph) + .3 * math.sin(t * 9.7 + 2 * ph) + .15 * math.sin(t * 15.3 + ph); g = lit * (1 - bad); Y = y + .16 * s; shadow(out, x, Y + .95 * s, .30 * s, .07 * s, .40 * k)
    glow(out, x, y, s * 1.5, .60 * g ** 1.5 * k * (1 + .07 * trem)); stamp(out, "lamp", a, x, Y, q, piv=(.51, 0.), k=k, col=.62 + .38 * lit * (1 - .45 * bad))
    if lit > .02: f = raw("l1_lamp", FLAME); e = .47 * s / FLAME[3]; h = lit ** .7; stamp(out, "flame", f, x, Y + .075 * s, e * h * (1 - .05 * trem), e * h * (1 + .10 * trem), (.48, 1.), k=k * min(1., 3 * lit), shear=.10 * math.sin(t * 2.3 + ph) + .06 * trem, col=F((1, 1, 1)) * (1 - bad) + F((.62, .52, .92)) * bad); glow(out, x, Y + .62 * s, .34 * s, .30 * g * k)
SHEET, PILE = (68, 41, 557, 338), (795, 68, 543, 301)
def row(w, h, rows, i, v):
    """the line of writing number i, from its right end (v = 0) to its left end (v = 1), about the middle of the sheet"""
    L = w * (.78 if i < rows - 1 else .5); v = np.asarray(v, float); return np.stack([w * .39 - L * v, -h / 2 + h * (i + 1.) / (rows + 1) + h * .16 / rows * np.sin(v * L / (h * .55 / rows) + i) * (.6 + .4 * np.sin(v * 9 + i))], -1)
def nib(rows, upto):
    """where the pen is when upto 0..1 of the sheet is written: (row, v, lifted 0..1). A third of the time goes in carrying it, lifted, from the end of a line to the next"""
    u = cl(upto) * rows; i = min(rows - 1, int(u)); f = u - i; return (i, min(1., f / .66), 0.) if f < .66 or i == rows - 1 else (i, 1., (f - .66) / .34)
def sheet(out, x, y, w, h, k=1., rows=5, upto=1., ang=0., col=INK, seed=0, gap=None, fix=0.):
    """a sheet of parchment; its lines are written from the right, upto 0..1; gap = (row, from, to) = something missing, fix 0..1 = put right. Gives the place of the nib"""
    if k < .01: return None
    c, s_ = math.cos(ang), math.sin(ang); R = lambda p: np.stack([x + (p[..., 0] * c - p[..., 1] * s_), y + (p[..., 0] * s_ + p[..., 1] * c)], -1); a = raw("l1_sheet", SHEET); key = "sheet"
    if h > w: a, key = np.ascontiguousarray(a.transpose(1, 0, 2)[:, ::-1]), "sheetv"
    shadow(out, x, y + h * .06, w * .58, h * .60, .30 * k); stamp(out, key, a, x, y, w / a.shape[1], h / a.shape[0], th=ang, k=k); wd = max(2, h * .055 / rows * 2); n, vn, up = nib(rows, upto)
    for i in range(rows):
        q = 1. if i < n else vn if i == n and upto > 0 else 0.
        if q <= 0: continue
        v = np.linspace(0, q, max(3, int(70 * q)))
        if gap and gap[0] == i:
            a_, e = gap[1], gap[2]; path(out, R(row(w, h, rows, i, v[v <= a_])), col, wd, k); path(out, R(row(w, h, rows, i, v[v >= e])), col, wd, k)
            if fix > 0: path(out, R(row(w, h, rows, i, np.linspace(a_, a_ + (e - a_) * fix, 24))), hx("#D08A1E"), wd * 1.25, k)
        else: path(out, R(row(w, h, rows, i, v)), col, wd, k)
    p = R(row(w, h, rows, n, vn))
    if up > 0: b = R(row(w, h, rows, min(rows - 1, n + 1), 0.)); e = ez(up); p = p * (1 - e) + b * e - (0, .16 * h * math.sin(math.pi * e))
    return p
def pile(out, x, y, w, k=1.): shadow(out, x, y + w * .25, w * .56, w * .09, .45 * k); stamp(out, "pile", raw("l1_sheet", PILE), x, y, w / PILE[2], k=k)
def bone(out, x, y, w, k=1., th=0.): shadow(out, x, y + w * .3, w * .45, w * .16, .35 * k); stamp(out, "bone", raw("l1_sheet", (31, 445, 306, 298), (150, 560)), x, y, w / 306, k=k, th=th)
def palm(out, x, y, w, k=1., th=0.): shadow(out, x, y + w * .16, w * .45, w * .12, .35 * k); stamp(out, "palm", raw("l1_sheet", (269, 494, 404, 223), (430, 640)), x, y, w / 404, k=k, th=th)
PEN = (727, 563, 639, 52)
def pen(out, x, y, s, k=1., lean=0.):
    """a reed pen whose nib is exactly at x, y; lean = it follows the hand a little"""
    if k < .01: return
    th = -1.02 + lean; a = raw("l1_sheet", PEN); q = 1.12 * s / PEN[2]; sh = np.concatenate([a[..., :3] * 0 + hx("#3A2A10") * a[..., 3:], a[..., 3:]], 2).astype(F); stamp(out, "pensh", sh, x + 2, y + 2, q, piv=(.002, .74), th=th + .16, k=.22 * k); stamp(out, "pen", a, x, y, q, piv=(.002, .74), th=th, k=k)
CLOSED, OPEN = (81, 36, 525, 697), (21, 15, 1358, 760)
def closed(out, x, y, w, h, k=1., hot=0., t=0.):
    """a closed Mushaf seen from the front, spine on the right; hot = light on its covers"""
    if k < .01: return
    glow(out, x, y, max(w, h) * .62, .55 * hot * k * (1 + .08 * math.sin(t * 1.9))); shadow(out, x, y + h * .5, w * .55, h * .05, .5 * k); stamp(out, "closed", raw("l1_closed", CLOSED), x, y, w / CLOSED[2], h / CLOSED[3], k=k, col=1 + .30 * hot)
XT = np.array([0, .10, .30, .56, .80, 1.]); TOP, BOT = np.array([149, 131, 122, 126, 147, 187.]), np.array([706, 682, 671, 675, 684, 694.])   # the frame of the left page in the picture, from its outer side to the spine
def page(u, v): x = 148 + 528 * u; return x, np.interp(u, XT, TOP) * (1 - v) + np.interp(u, XT, BOT) * v
def opened(out, x, y, w, k=1., hot=0., rows=5, grid=0., wide=1., t=0.):
    """an open Mushaf, w = its whole width; x, y = its middle. wide 0..1 = its pages open from the spine; hot = the light on them"""
    if k < .01: return
    q = w / OPEN[2]; a = raw("l1_open", OPEN); h = a.shape[0] * q; cx = 679; e = .16 + .84 * wide; shadow(out, x, y + h * .47, w * .5 * e, h * .10, .5 * k); glow(out, x, y - h * .1, w * .62, .7 * hot * k * (1 + .06 * math.sin(t * 1.7)))
    lift = .10 * h * math.sin(math.pi * min(1, wide)); kl = 1 - .28 * (1 - wide) + .05 * hot
    if wide > .995: stamp(out, "open", a, x, y, q, k=k, col=kl)
    else:
        for sg, b, key in ((-1, a[:, :cx], "openl"), (1, a[:, cx:], "openr")): stamp(out, key, b, x, y - lift * .3, q * e, q, (1. if sg < 0 else 0., .5), k=k, col=kl)
    lw = max(1.4, w * .010); lk = k * cl((wide - .5) / .5)
    if lk < .01: return
    for sg in (1, -1):
        for i in range(rows):
            v = .17 + .62 * i / max(1, rows - 1); u = np.linspace(.13 if 0 < i < rows - 1 else .20, .87 if 0 < i < rows - 1 else .80, 34); X, Y = page(u, v); X = (X - 21 - cx) * e; p = lambda dy=0.: np.stack([x + sg * -X * q * 1., y + (Y - 15 - a.shape[0] / 2 + dy) * q + h * .008 * np.sin(u * 40 + i)], 1); path(out, p(), INK, lw, k * lk)
            if grid > 0 and w < 700: path(out, p(26.), hx("#C0392B"), max(1.4, lw * .7), k * grid * .8 * lk)
# ---- the camel: the painted body, the painted legs cut out at shoulder and knee and turned; the steps follow the way that is made
CA, CB = (139, 31, 455, 314), (815, 30, 436, 315); Z1, Z2 = (lambda x, y: (x / 3.2 + 120 - 139, y / 3.2 + 20 - 31)), (lambda x, y: (x / 3.2 + 800 - 815, y / 3.2 + 20 - 30))   # my measures were taken on an enlarged picture
def cutout(a, pts, Z, dark=None, soft=1.2, yd=1e9):
    m = np.zeros(a.shape[:2], F); cv2.fillPoly(m, [np.int32([[int(v * 16) for v in Z(*p)] for p in pts])], 1., cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), soft); c = a[..., 2] / np.maximum(a[..., 3], .05)
    if dark is not None: g = cv2.GaussianBlur((((c < .60) & (a[..., 2] > a[..., 1] * 1.25)) if dark else (c > .60)).astype(F), (0, 0), .7); g = np.where(np.arange(a.shape[0])[:, None] < Z(0, yd)[1], g, 1.); m = m * np.clip(g * 1.6, 0, 1)
    return (a * m[..., None]).astype(F)
_cam = {}
def rig():
    if _cam: return _cam
    A, B = raw("l1_camel", CA), raw("l1_camel", CB)
    # (picture, hip, knee, sole), measured on the pictures; order: far front, far hind, near front, near hind
    G = dict(ff=(A, Z1, (712, 598), (785, 772), (808, 1034), [(640, 560), (800, 560), (806, 700), (828, 750), (828, 800), (790, 815), (748, 800), (748, 740), (700, 660)], [(785, 735), (830, 750), (836, 900), (872, 960), (875, 1050), (735, 1050), (735, 1008), (800, 965), (795, 850), (742, 800), (745, 750)], True),
             fh=(A, Z1, (1235, 590), (1395, 765), (1455, 1034), [(1190, 540), (1300, 560), (1350, 672), (1425, 735), (1428, 800), (1390, 812), (1340, 795), (1290, 735), (1190, 660)], [(1395, 725), (1430, 745), (1445, 850), (1500, 945), (1530, 1050), (1390, 1050), (1390, 1008), (1435, 975), (1370, 830), (1350, 770)], True),
             nf=(B, Z2, (632, 560), (560, 765), (490, 1036), [(548, 545), (600, 520), (700, 500), (715, 590), (640, 640), (606, 700), (602, 780), (560, 802), (516, 780), (518, 735), (545, 690)], [(560, 725), (604, 745), (604, 790), (578, 880), (562, 960), (562, 1050), (415, 1050), (415, 1000), (510, 945), (512, 760)], False),
             nh=(B, Z2, (1130, 590), (1155, 765), (1060, 1036), [(1040, 540), (1205, 540), (1190, 620), (1175, 660), (1202, 740), (1196, 790), (1150, 805), (1106, 785), (1112, 735), (1072, 650)], [(1150, 725), (1200, 745), (1194, 790), (1160, 860), (1130, 960), (1128, 1050), (990, 1050), (990, 1000), (1062, 945), (1106, 780)], False))
    for n, (a, Z, hip, kn, so, up, lo, dk) in G.items(): _cam[n] = dict(up=cutout(a, up, Z, dk), lo=cutout(a, lo, Z, dk, yd=930), hip=np.array(Z(*hip)), kn=np.array(Z(*kn)), so=np.array(Z(*so)))
    body = A.copy(); c = body[..., 2] / np.maximum(body[..., 3], .05); keep = cutout(np.ones_like(A), [(0, 0), (1600, 0), (1600, 1100), (1395, 700), (1340, 672), (1300, 640), (1195, 560), (1195, 638), (1035, 640), (1020, 655), (725, 655), (725, 605), (640, 622), (560, 590), (520, 560), (430, 575), (0, 575)], Z1, soft=.8)[..., :1]
    leg = np.zeros(A.shape[:2], bool); q = lambda x0, y0, x1, y1: (slice(*[int(v) for v in (Z1(0, y0)[1], Z1(0, y1)[1])]), slice(*[int(v) for v in (Z1(x0, 0)[0], Z1(x1, 0)[0])])); r = q(664, 604, 1040, 660); leg[r] = c[r] < .60; r = q(1196, 560, 1345, 700); leg[r] = c[r] < .55
    body = body * keep * (1 - cv2.GaussianBlur(leg.astype(F), (0, 0), .6))[..., None]
    tail = cutout(A, [(1300, 395), (1345, 440), (1480, 560), (1500, 700), (1430, 700), (1380, 600), (1330, 470)], Z1); body = body * (1 - cutout(np.ones_like(A), [(1338, 470), (1360, 440), (1500, 560), (1500, 700), (1400, 700), (1345, 520)], Z1, soft=.8)[..., :1]); _cam["tail"] = (tail, np.array(Z1(1315, 420)))
    lan = [(1052, 162), (1090, 162), (1094, 215), (1135, 290), (1128, 420), (1070, 468), (1002, 420), (1000, 290), (1050, 215)]; _cam["lan"] = (cutout(A, lan, Z1), np.array(Z1(1070, 175))); m = cutout(np.ones_like(A), [(1040, 150), (1100, 150), (1105, 210), (1146, 280), (1140, 430), (1070, 478), (992, 430), (990, 280), (1040, 215)], Z1)[..., :1]; d = 107 / 3.2; sh = cv2.warpAffine(body, F([[1, 0, d], [0, 1, 0]]), body.shape[1::-1]); y0 = int(Z1(0, 232)[1]); sh[:y0] = cv2.warpAffine(body, F([[1, 0, -40 / 3.2], [0, 1, 0]]), body.shape[1::-1])[:y0]; s2 = cv2.warpAffine(body, F([[1, 0, 2 * d], [0, 1, 0]]), body.shape[1::-1]); xb = int(Z1(1106, 0)[0]); sh[y0:, xb:] = s2[y0:, xb:]; body = body * (1 - m) + sh * m
    bare = body.copy(); yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]].astype(F); X0, Y0 = Z1(935, 262); top = Z1(0, 234)[1]; bare[:int(top) + 1, int(Z1(748, 0)[0]):int(Z1(1130, 0)[0])] = 0   # without the box: the cloth on its hump
    e = ((xx - X0) / (178 / 3.2)) ** 2 + ((yy - Y0) / (92 / 3.2)) ** 2; hu = np.clip((1 - e) * 10, 0, 1) * (yy < Z1(0, 262)[1]); sd = np.clip((xx - X0) / 60 + (yy - Y0) / 60 + .55, 0, 1)[..., None]; col = F((178, 214, 236)) / 255 * (1 - sd) + F((132, 172, 205)) / 255 * sd; hu = hu[..., None]; bare = np.concatenate([bare[..., :3] * (1 - hu) + col * hu, bare[..., 3:] * (1 - hu) + hu], 2).astype(F)
    _cam["body"], _cam["bare"] = body.astype(F), bare; return _cam
HC = 1000 / 3.2; GR = Z1(0, 1034)[1]; MIDX = Z1(860, 0)[0]   # its height, the ground and its middle in the picture
def camel(out, x, y, s, t, k=1., flip=False, load=True, gone=None, slope=0., go=1.):
    """the camel; x, y = the ground under it, s = its height. gone = the way made up to now in px (the feet stand still on the ground while they carry it), slope = up/side of the road, go = 0 standing .. 1 walking. Nobody rides it"""
    if k < .01: return
    r = rig(); q = s / HC; g = -1 if flip else 1; gone = 0. if gone is None else gone; side = 1 / math.hypot(1, slope); am = .20 * s * max(.42, side); be = .62; st = 2 * am / be; ph = gone * max(side, .42) / st; S = 2; m = int(1.0 * s); w_, h_ = int(2.6 * m), int(1.55 * m); ox, oy = math.floor(x) - w_ // 2, math.floor(y) - int(1.30 * m); cv = np.zeros((h_ * S, w_ * S, 4), F)
    X, Y = x - ox, y - oy; bob = s * (.010 * math.cos(4 * math.pi * ph) * go + .004 * math.sin(t * 1.6) * (1 - go)); sl = max(-.09, min(.09, slope * .10)) * go
    def P(p): d = (np.asarray(p, float) - (MIDX, GR)) * q; return np.array([X + g * d[0], Y + d[1]])
    def part(a, piv, at, th, f=1., key=None, col=None):
        b, gx, gy = small(key, a, q * f * S); c, z = math.cos(th), math.sin(th); fx, fy = q * f * S / gx, q * f * S / gy; M = np.array([[g * c * fx, -g * z * fy], [z * fx, c * fy]]); p0 = np.array([piv[0] * gx - .5, piv[1] * gy - .5]); T = np.asarray(at) * S - .5 - M @ p0; w = cv2.warpAffine(b, F(np.c_[M, T]), cv.shape[1::-1], flags=cv2.INTER_LINEAR); w = w if col is None else w * F((col, col, col, 1)); cv[:] = cv * (1 - w[..., 3:]) + w
    def leg(n, of):
        L = r[n]; hip = P(L["hip"]) + (0, bob); f = (ph + of) % 1; ho = P((L["hip"][0], GR))
        if f < be: u = 1 - 2 * f / be; dx, up = am * u, 0.
        else: v = (f - be) / (1 - be); u = -math.cos(math.pi * v); dx, up = am * u, .085 * s * math.sin(math.pi * v) ** 1.2
        dx *= go; up *= go; fo = ho + (-g * dx, -up + max(-.10 * s, min(.10 * s, -dx * slope))); a, b = L["kn"] - L["hip"], L["so"] - L["kn"]; la, lb = np.hypot(*a) * q, np.hypot(*b) * q; d = fo - hip; D = math.hypot(*d); f_ = max(1., D / (la + lb) * 1.002); la, lb = la * f_, lb * f_; D = min(D, (la + lb) * .9999); ca = (la * la + D * D - lb * lb) / (2 * la * D); an = math.atan2(d[1], g * d[0]); bend = math.acos(max(-1, min(1, ca))) * (1 if n[1] == "f" else -1); a1 = an + bend; kn = hip + la * np.array([g * math.cos(a1), math.sin(a1)]); a2 = math.atan2(fo[1] - kn[1], g * (fo[0] - kn[0])); part(L["lo"], L["kn"], kn, a2 - math.atan2(b[1], b[0]), f_, n + "lo"); part(L["up"], L["hip"], hip, a1 - math.atan2(a[1], a[0]), f_, n + "up")
    glow(out, x, y - s * .5, s * .8, .30 * k); shadow(out, x, y, .52 * s, .07 * s, .55 * k); OF = dict(nh=0., nf=.22, fh=.5, ff=.72)
    leg("ff", OF["ff"]); leg("fh", OF["fh"]); leg("nh", OF["nh"]); mid = P((MIDX, GR - .55 * HC)) + (0, bob); swing = .5 * math.sin(2 * math.pi * 2 * ph - .8) * go + .35 * math.sin(t * 1.9)
    tl, tp = r["tail"]; part(tl, tp, P(tp) + (0, bob), .10 * math.sin(2 * math.pi * ph) * go + .05 * math.sin(t * 1.4), 1., "ctail"); part(r["body"] if load else r["bare"], (MIDX, GR - .55 * HC), mid, 0., 1., "cbody" if load else "cbare")
    leg("nf", OF["nf"])
    if load: la_, lp = r["lan"]; part(la_, lp, P(lp) + (0, bob), .11 * swing, 1., "clan"); 
    c = cv2.resize(cv, (w_, h_), interpolation=cv2.INTER_AREA) * k; WD.put(out, c, ox, oy)
    if load: glow(out, *(P((lp[0], lp[1] + 45)) + (ox, oy)), .16 * s, .45 * k * (1 + .08 * math.sin(t * 7)))
class Way:
    """a walk along a road p from second a to b: it starts and stops gently and goes at an even step between. at(t) = place, way made, slope, turned right?, how much it walks"""
    def __init__(s, p, a, b): s.p, s.a, s.b = np.asarray(p, float), a, b; s.d = np.r_[0, np.cumsum(np.hypot(*np.diff(s.p, axis=0).T))]
    def u(s, t):
        n = s.b - s.a; r = min(.7, n / 3); q = max(0., min(n, t - s.a)); v = 1 / (n - r); return v * (q * q / (2 * r) if q < r else q - r / 2 if q < n - r else n - r - (n - q) ** 2 / (2 * r))
    def at(s, t): d = s.u(t) * s.d[-1]; f = lambda e: np.array([np.interp(e, s.d, s.p[:, 0]), np.interp(e, s.d, s.p[:, 1])]); a, b = f(max(0, d - 16)), f(min(s.d[-1], d + 16)); h = b - a; go = min(ez((t - s.a) / .5), ez((s.b + .15 - t) / .5)); return f(d), d, h[1] / max(8., abs(h[0])), h[0] > 0, go
