"""the shell that hides the meem: one object that opens a breath more, closes on its hinge, bounces, breathes light with the ghunna"""
import cv2, numpy as np, math
F = np.float32; W, H = 900, 1090; OF = 90; HI = 595. + OF; CY = 350 + OF; RC = 345.
cl = lambda x: max(0., min(1., x)); ez = lambda x: (lambda v: v * v * (3 - 2 * v))(cl(x)); over = lambda b, s: b * (1 - s[..., 3:]) + s
_s = {}
def low_fill(PO, pearl, Y, X):   # the empty lower valve: cream floor where the pearl was, darker towards the hinge
    m = np.clip((225 - np.hypot(X - 450, Y - 604 - OF)) / 55, 0, 1)[..., None] * ((Y >= HI - 24) & (Y < 772 + OF))[..., None]; d = np.clip((Y - HI) / 170, 0, 1)[..., None]; cr = F((.70, .84, .93)); b = np.dstack([cr * (.90 + .10 * d), np.ones_like(d)]).astype(F); return PO * (1 - m) + b * m
def fill(PO, pearl, Y, X):   # the inside of the valve goes on behind the pearl
    cr = PO[int(HI) - 330:int(HI) - 300, 440:460, :3].mean((0, 1)); d = np.clip((Y - HI + 215) / 215, 0, 1)[..., None]; a = np.clip(pearl, 0, 1) * (Y < HI)[..., None]; m = np.clip((225 - np.hypot(X - 450, Y - 604 - OF)) / 55, 0, 1)[..., None] * (Y < HI)[..., None]
    b = np.dstack([cr[None, None] * (1 - .07 * d), np.ones_like(d)]).astype(F); return PO * (1 - m) + b * m
def prep():
    import core as E
    Y, X = np.mgrid[0:H, 0:W].astype(F); K = lambda n: (lambda a: a[4:-4, 4:-4])(E.img(n)); O, C = K("hopen"), K("hclosed"); O, C = [cv2.resize(a, (W, int(a.shape[0] * W / a.shape[1])), interpolation=cv2.INTER_AREA) for a in (O, C)]
    top = lambda a: np.where((a[..., 3] > .5).any(0), (a[..., 3] > .5).argmax(0), a.shape[0]).astype(F); sm = lambda v: cv2.GaussianBlur(v[None], (0, 0), 3)[0]; pad = lambda a, y: np.pad(a, ((y, H - a.shape[0] - y), (0, 0), (0, 0)))
    TO, TC = np.minimum(sm(top(O)) + OF, HI - 6), np.minimum(sm(top(C)), 325.); PO, PC = pad(O, OF), pad(C, CY); pm = np.hypot(X - 450, Y - 604 - OF); pearl = np.clip(166 - pm, 0, 1)[..., None] * (Y < 772 + OF)[..., None]
    lo_ = low_fill(PO, pearl, Y, X); low = lo_ * np.clip(Y - (HI - 22), 0, 1)[..., None]; low = np.where(((Y < HI) & (pm > 166) & (np.abs(X - 450) < 250))[..., None], low * 0, low); _s.update(Y=Y, X=X, C=C, TO=TO, TC=TC, PO=PO, PC=PC, pearl=pearl, low=low, up=fill(PO, pearl, Y, X))
def pose(p, inside=True):
    """p 0 open .. 1 closed (p < 0: opens a little more)"""
    if not _s: prep()
    Y, X, C, TO, TC, PO, PC = [_s[k] for k in ("Y", "X", "C", "TO", "TC", "PO", "PC")]; r = p * 1.12; out = np.zeros((H, W, 4), F); k1 = min(1., r / .5); k2 = cl((r - .5) / .5)
    c = 1 - .60 * k1 - .25 * k2; w = 1 + .03 * k1 - .16 * k2; I = cv2.remap(_s["up"], (450 + (X - 450) / w).astype(F), (HI - (HI - Y) / c).astype(F), cv2.INTER_AREA, borderValue=0) * (Y < HI)[..., None]; I[..., :3] *= 1 - .45 * max(0, p); I *= 1 - ez((k2 - .35) / .4); out = over(out, I)
    out = over(out, _s["low"]); out = over(out, PO * _s["pearl"]) if inside else out
    if k2 > 0:
        T0 = HI - (HI - TO) * .40; Tk = T0 * (1 - k2) + (TC + CY) * k2; Rk = np.maximum((T0 + 16) * (1 - k2) + (RC + CY) * k2, Tk + 12); v = (Y - Tk[None]) / (Rk - Tk)[None]
        D = cv2.remap(C, X, (TC[None] + v * (RC - TC)[None]).astype(F), cv2.INTER_LINEAR, borderValue=0) * (np.clip(Rk[None] - Y + .5, 0, 1) * np.clip(Y - Tk[None] + 1.5, 0, 1))[..., None]
        g = np.exp(-np.maximum(Y - Rk[None], 0) / 26) * (Y > Rk[None]) * .45; out[..., :3] *= 1 - g[..., None]; out = over(out, D)
    q = ez((p - .80) / .20); return out * (1 - q) + PC * q
class Shell:
    """it lies on the sea floor from the first moment under water; what it does always comes from what is being said.
    where(t) -> x, y of its foot on the screen; keys: peek (light at 'hidden'), blow (breathes out the bubble of the word), open, land (the meem has become the pearl), out (opens again)"""
    def __init__(s, where, w, peek, blow, op, land, out): s.where, s.w, s.peek, s.blow, s.op, s.land, s.out, s.hit = where, w, peek, blow, op, land, out, land + .78; s.c = {}
    def p(s, t):
        for t0, d, a in ((s.peek, 1.5, .24), (s.blow, .9, .34)):
            if t0 < t < t0 + d: return 1 - a * math.sin(math.pi * (t - t0) / d) ** 1.5
        if t < s.op: return 1.
        if t < s.op + .85: return 1 - 1.0 * ez((t - s.op) / .85)
        if t < s.land: return 0.
        if t < s.hit: v = (t - s.land) / .78; return -.08 * math.sin(math.pi * cl(v / .4)) if v < .4 else ((v - .4) / .6) ** 2.0
        q = t - s.hit
        if t < s.out: return 1 - .075 * math.exp(-q * 5) * abs(math.sin(q * 9.5)) - .03 * (1 - math.exp(-q * 2)) * (.5 + .5 * math.sin(q * 6 - 1.2))
        return .97 * (1 - ez((t - s.out) / .55)) + .74 * ez((t - s.out - .75) / .9)
    def full(s, t): return s.land <= t < s.out + .30
    def place(s, t):
        x, y = s.where(t); q = t - s.hit; k = math.exp(-max(q, 0) * 4.2) * math.sin(max(q, 0) * 13) if q > 0 else 0.; return x, y + 5 * k, 1 - .05 * k, 1 + .035 * k, s.w / W
    def pearl(s, t): x, y, sy, sx, k = s.place(t); return x, y - (940 - 604) * k * sy, 160 * k   # centre and radius on the screen
    def rim(s, t): x, y, sy, sx, k = s.place(t); return x, y - (940 - 695) * k * sy
    def draw(s, out, t):
        x, y, sy, sx, k = s.place(t); hh, ww = out.shape[:2]
        if y - H * k > hh + 20 or y < -40: return
        key = (round(s.p(t), 4), s.full(t))
        if s.c.get("k") != key: s.c = {"k": key, "a": cv2.GaussianBlur(pose(*key), (0, 0), .9)}
        a = s.c["a"]; Y0, X0 = np.mgrid[0:hh, 0:ww].astype(F) if False else (None, None)
        x0, x1, y0, y1 = int(max(0, x - s.w * .8)), int(min(ww, x + s.w * .8)), int(max(0, y - H * k * 1.1)), int(min(hh, y + 50))
        if x1 <= x0 or y1 <= y0: return
        Y, X = np.mgrid[y0:y1, x0:x1].astype(F); o = out[y0:y1, x0:x1]; o *= 1 - (.55 * np.exp(-((X - x) / (s.w * .36)) ** 4 - ((Y - y + 6) / 20) ** 2))[..., None]
        M = F([[k * sx, 0, x - 450 * k * sx - x0], [0, k * sy, y - (940 + OF) * k * sy - y0]]); im = cv2.warpAffine(a, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); o *= 1 - im[..., 3:]; o += im[..., :3]
        q = t - s.hit; hum = math.exp(-max(q, 0) * 3.2) * (-.02 < q) + .55 * cl(q / .4) * (.65 + .35 * math.sin(q * 12)) if t < s.out else 0; hum = max(hum, .8 * (1 - s.p(t)) / .24 if s.peek < t < s.peek + 1.5 else 0)
        if hum > .02:   # light from the slit
            yr = s.rim(t)[1]; m = (np.exp(-((Y - yr) / (8 + 20 * hum)) ** 2 - ((X - x) / (s.w * .47)) ** 4) * min(.9, hum))[..., None] * im[..., 3:]; o *= 1 - m; o += F((.45, .85, 1.)) * m
class Pearl:
    """the meem as a pearl: the same gold. While the shell is closed the shell itself draws it"""
    rel = 0
    def __init__(s, sh, t1): s.sh, s.t1 = sh, t1
    def draw(s, cv, t):
        if s.t1 + 1e-3 < t < s.sh.out + .29: return
        x, y, R = s.sh.pearl(t)
        if not _s: prep()
        k = 2 * R / 332; a = (_s["PO"] * np.clip(166 - np.hypot(_s["X"] - 450, _s["Y"] - 604 - OF), 0, 1)[..., None]); im = cv2.warpAffine(a, F([[k, 0, x - 450 * k], [0, k, y - (604 + OF) * k]]), (cv.shape[1], cv.shape[0]), flags=cv2.INTER_LINEAR); cv *= 1 - im[..., 3:]; cv += im
_b = np.random.default_rng(4).random((46, 6)); _b = np.array([q for i, q in enumerate(_b) if i % 2 or i % 6 == 0])
def burst(fg, sh, t, bubble):
    """the water squeezed out: bubbles shoot from the rim to both sides, slow down and rise; a puff of golden sand below"""
    q = t - sh.hit
    if q < 0: return
    sx_, sy_ = sh.rim(t)
    a = min(1, q / .08) * (1 - ez((q - 1.2) / 1.0)); rgb = np.ascontiguousarray(fg[..., :3]); layer = np.zeros(fg.shape, F)
    for i, (r1, r2, r3, r4, r5, r6) in enumerate(_b):
        sg = -1 if i % 4 == 0 else 1; v = (130 + 330 * r1) * (1. if sg > 0 else .10); x = sx_ + sg * (sh.w * .40 + v * (1 - math.exp(-q * 3.0))) + 12 * math.sin(q * 5 + r5 * 6); y = sy_ + (r2 - .62) * 90 * (1 - math.exp(-q * 4)) - (60 + (190 if sg > 0 else 330) * r3) * q ** 1.6; R = (4 + 17 * r4 ** 2.2) * min(1, .4 + q * 3)
        c = (int(x * 8), int(y * 8)); cv2.circle(layer, c, int(R * 8), (.80 * .22 * a, .95 * .22 * a, .85 * .22 * a, .22 * a), -1, cv2.LINE_AA, 3); cv2.circle(layer, c, int(R * 8), (.80 * .8 * a, .97 * .8 * a, .90 * .8 * a, .8 * a), max(1, int(R * .16)), cv2.LINE_AA, 3); cv2.circle(layer, (int((x - R * .35) * 8), int((y - R * .4) * 8)), int(max(1, R * .17) * 8), (a, a, a, a), -1, cv2.LINE_AA, 3)
    fg *= 1 - layer[..., 3:]; fg += layer
