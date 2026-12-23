"""the shell that hides the meem: one object that opens a breath more, closes on its hinge, bounces, breathes light with the ghunna"""
import cv2, numpy as np, math
F = np.float32; W, H = 900, 1090; OF = 90; HI = 595. + OF; CY = 350 + OF; RC = 345.
cl = lambda x: max(0., min(1., x)); ez = lambda x: (lambda v: v * v * (3 - 2 * v))(cl(x)); over = lambda b, s: b * (1 - s[..., 3:]) + s
_s = {}
def fill(PO, pearl, Y, X):   # the inside of the valve goes on behind the pearl
    cr = PO[int(HI) - 330:int(HI) - 300, 440:460, :3].mean((0, 1)); d = np.clip((Y - HI + 215) / 215, 0, 1)[..., None]; a = np.clip(pearl, 0, 1) * (Y < HI)[..., None]; m = np.clip(170 - np.hypot(X - 450, Y - 604 - OF), 0, 1)[..., None] * (Y < HI)[..., None]
    b = np.dstack([cr[None, None] * (1 - .22 * d), np.ones_like(d)]).astype(F); return PO * (1 - m) + b * m
def prep():
    import mF as E
    Y, X = np.mgrid[0:H, 0:W].astype(F); K = lambda n: (lambda a: a[4:-4, 4:-4])(E.img(n)); O, C = K("hopen"), K("hclosed"); O, C = [cv2.resize(a, (W, int(a.shape[0] * W / a.shape[1])), interpolation=cv2.INTER_AREA) for a in (O, C)]
    top = lambda a: np.where((a[..., 3] > .5).any(0), (a[..., 3] > .5).argmax(0), a.shape[0]).astype(F); sm = lambda v: cv2.GaussianBlur(v[None], (0, 0), 3)[0]; pad = lambda a, y: np.pad(a, ((y, H - a.shape[0] - y), (0, 0), (0, 0)))
    TO, TC = np.minimum(sm(top(O)) + OF, HI - 6), np.minimum(sm(top(C)), 325.); PO, PC = pad(O, OF), pad(C, CY); pm = np.hypot(X - 450, Y - 604 - OF); pearl = np.clip(166 - pm, 0, 1)[..., None] * (Y < 772 + OF)[..., None]
    low = PO * np.clip(Y - (HI - 22), 0, 1)[..., None]; low = np.where(((Y < HI) & (pm > 166) & (np.abs(X - 450) < 250))[..., None], low * 0, low); _s.update(Y=Y, X=X, C=C, TO=TO, TC=TC, PO=PO, PC=PC, pearl=pearl, low=low, up=fill(PO, pearl, Y, X))
def pose(p):
    """p 0 open .. 1 closed (p < 0: opens a little more)"""
    if not _s: prep()
    Y, X, C, TO, TC, PO, PC = [_s[k] for k in ("Y", "X", "C", "TO", "TC", "PO", "PC")]; r = p * 1.12; out = np.zeros((H, W, 4), F); k1 = min(1., r / .5); k2 = cl((r - .5) / .5)
    c = 1 - .60 * k1 - .25 * k2; w = 1 + .03 * k1 - .16 * k2; I = cv2.remap(_s["up"], (450 + (X - 450) / w).astype(F), (HI - (HI - Y) / c).astype(F), cv2.INTER_AREA, borderValue=0) * (Y < HI)[..., None]; I[..., :3] *= 1 - .45 * max(0, p); I *= 1 - ez((k2 - .35) / .4); out = over(out, I)
    out = over(out, _s["low"]); out = over(out, PO * _s["pearl"])
    if k2 > 0:
        T0 = HI - (HI - TO) * .40; Tk = T0 * (1 - k2) + (TC + CY) * k2; Rk = np.maximum((T0 + 16) * (1 - k2) + (RC + CY) * k2, Tk + 12); v = (Y - Tk[None]) / (Rk - Tk)[None]
        D = cv2.remap(C, X, (TC[None] + v * (RC - TC)[None]).astype(F), cv2.INTER_LINEAR, borderValue=0) * (np.clip(Rk[None] - Y + .5, 0, 1) * np.clip(Y - Tk[None] + 1.5, 0, 1))[..., None]
        g = np.exp(-np.maximum(Y - Rk[None], 0) / 26) * (Y > Rk[None]) * .45; out[..., :3] *= 1 - g[..., None]; out = over(out, D)
    q = ez((p - .80) / .20); return out * (1 - q) + PC * q
class Shell:
    rel = 0
    def __init__(s, x, y, w, t0, d=1.15): s.x, s.y, s.w, s.t0, s.d, s.hit = x, y, w, t0, d, t0 + d * .80; s.c = {}
    def p(s, t):
        u = (t - s.t0) / s.d
        if u <= 0: return -.03 * (.5 + .5 * math.sin(t * 2.2)) * cl((t - s.t0 + .8) / .4) * 0
        if u < .26: return -.10 * ez(u / .26)                         # it opens a breath more: we see it is about to close
        if u < .80: v = (u - .26) / .54; return -.10 + 1.10 * v ** 2.1    # and falls shut, faster and faster
        q = (t - s.hit); b = .075 * math.exp(-q * 5) * abs(math.sin(q * 9.5)); return 1 - b - .028 * (1 - math.exp(-q * 2)) * (.5 + .5 * math.sin(q * 4.2 - 1.2))   # small bounce, then it breathes with the sound inside
    def body(s, t):
        q = t - s.hit; k = math.exp(-max(q, 0) * 4.2) * math.sin(max(q, 0) * 13) if q > 0 else 0.; pre = ez((t - s.t0) / .3) * (1 - ez((t - s.t0 - .3) / .5)); return 16 * k - 10 * pre + 5 * math.sin(t * 1.5), 1 - .055 * k + .02 * pre, 1 + .035 * k - .008 * pre
    def draw(s, cv, t):
        a = pose(s.p(t)); k = s.w / W; dy, sy, sx = s.body(t); hh, ww = cv.shape[:2]; M = F([[k * sx, 0, s.x - 450 * k * sx], [0, k * sy, s.y + dy + 340 * k - (940 + OF) * k * sy + 0]]); im = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), .5), M, (ww, hh), flags=cv2.INTER_AREA)
        cv *= 1 - im[..., 3:]; cv += im
        q = t - s.hit; g = math.exp(-max(q, 0) * 3.2) * (q > -.02) + .22 * (q > 0) * (.6 + .4 * math.sin(q * 4.2 + 1.9)) * (1 - math.exp(-q * 2))
        if g > .02:   # the last light escapes from the slit
            Y, X = np.mgrid[0:hh, 0:ww].astype(F); yr = s.y + dy + (695 - 600) * k; m = np.exp(-((Y - yr) / (10 + 26 * g)) ** 2 - ((X - s.x) / (s.w * .47)) ** 4) * min(.85, g); al = im[..., 3]; cv[..., :3] = cv[..., :3] * (1 - (m * al)[..., None]) + F((.45, .85, 1.)) * (m * al)[..., None]
_b = np.random.default_rng(4).random((46, 6))
def burst(fg, sh, t, bubble):
    """the water squeezed out: bubbles shoot from the rim to both sides, slow down and rise; a puff of golden sand below"""
    q = t - sh.hit
    if q < 0: return
    a = min(1, q / .08) * (1 - ez((q - 1.2) / 1.0)); rgb = np.ascontiguousarray(fg[..., :3]); layer = np.zeros(fg.shape, F)
    for i, (r1, r2, r3, r4, r5, r6) in enumerate(_b):
        sg = 1 if i % 2 else -1; v = (130 + 330 * r1) * (1. if sg > 0 else .22); x = sh.x + sg * (sh.w * .40 + v * (1 - math.exp(-q * 3.0))) + 12 * math.sin(q * 5 + r5 * 6); y = sh.y + 57 + (r2 - .62) * 90 * (1 - math.exp(-q * 4)) - (60 + (190 if sg > 0 else 330) * r3) * q ** 1.6; R = (4 + 17 * r4 ** 2.2) * min(1, .4 + q * 3)
        c = (int(x * 8), int(y * 8)); cv2.circle(layer, c, int(R * 8), (.80 * .22 * a, .95 * .22 * a, .85 * .22 * a, .22 * a), -1, cv2.LINE_AA, 3); cv2.circle(layer, c, int(R * 8), (.80 * .8 * a, .97 * .8 * a, .90 * .8 * a, .8 * a), max(1, int(R * .16)), cv2.LINE_AA, 3); cv2.circle(layer, (int((x - R * .35) * 8), int((y - R * .4) * 8)), int(max(1, R * .17) * 8), (a, a, a, a), -1, cv2.LINE_AA, 3)
    fg *= 1 - layer[..., 3:]; fg += layer
