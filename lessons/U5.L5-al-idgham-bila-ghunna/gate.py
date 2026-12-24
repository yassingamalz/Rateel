"""The object of this lesson: the wall of the old city at night and its gates. Flat shapes in the colours and line of engine/img/city.png.
Wall(...) and Gate(...) are drawn once at double size, then only placed; what moves is the two leaves (op 1 open .. 0 shut) and the light (li 0..1)."""
import cv2, math, numpy as np, world as WD
F = np.float32; hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (5, 3, 1))
STONE, STONE2, LINE, DEEP, PORTAL, PORTAL2 = map(hx, ("#164C39", "#1A5641", "#0F3A2B", "#0A2C20", "#1E614A", "#246C53")); IVORY, ROSE, EDGE = map(hx, ("#D9C9A0", "#B08E6C", "#E3BE6B"))
WOOD, WOOD2, WOODL, STUD, PANEL = map(hx, ("#3A291A", "#2C1F14", "#5A4027", "#B98A45", "#33241A")); BASE = 942; S = 2   # BASE = where the wall meets the street
class Pad:
    """a small drawing board at double size; points in final pixels"""
    def __init__(s, w, h): s.w, s.h = int(w), int(h); s.c = np.zeros((s.h * S, s.w * S, 3), np.uint8); s.a = np.zeros((s.h * S, s.w * S), np.uint8)
    def poly(s, p, col): p = [(np.asarray(p, F) * S * 8).astype(np.int32)]; m = np.zeros_like(s.a); cv2.fillPoly(m, p, 255, cv2.LINE_AA, 3); s.mask(m, col)
    def mask(s, m, col):
        x, y, w, h = cv2.boundingRect(m)
        if w: q = np.s_[y:y + h, x:x + w]; k = m[q][..., None] / 255.; s.c[q] = (s.c[q] * (1 - k) + np.array(col) * k).astype(np.uint8); s.a[q] = np.maximum(s.a[q], m[q])
    def rect(s, x0, y0, x1, y1, col): cv2.rectangle(s.c, (int(x0 * S), int(y0 * S)), (int(x1 * S) - 1, int(y1 * S) - 1), col, -1); cv2.rectangle(s.a, (int(x0 * S), int(y0 * S)), (int(x1 * S) - 1, int(y1 * S) - 1), 255, -1)
    def line(s, p, col, wd=2.): cv2.polylines(s.c, [(np.asarray(p, F) * S * 8).astype(np.int32)], False, col, max(1, int(round(wd * S))), cv2.LINE_AA, 3)
    def dot(s, x, y, r, col): cv2.circle(s.c, (int(x * S * 8), int(y * S * 8)), int(r * S * 8), col, -1, cv2.LINE_AA, 3)
    def ring(s, x, y, r, col, wd): cv2.circle(s.c, (int(x * S * 8), int(y * S * 8)), int(r * S * 8), col, int(wd * S), cv2.LINE_AA, 3)
    def done(s):
        a = s.a.astype(F) / 255; q = np.dstack([s.c.astype(F) / 255 * a[..., None], a]); return cv2.resize(q, (s.w, s.h), interpolation=cv2.INTER_AREA)
def star(x, y, R): a = np.arange(16) * math.pi / 8; k = np.where(np.arange(16) % 2, .62, 1); return np.stack([x + k * R * np.sin(a), y - k * R * np.cos(a)], 1)
def bricks(p, x0, y0, x1, y1, col, light, seed, bh=46, bw=118):
    r = np.random.default_rng(seed); j = 0; y = y0
    while y < y1:
        o = (j % 2) * bw / 2
        for i in range(int((x1 - x0) / bw) + 2):
            x = x0 - o + i * bw; q = r.random()
            if q < .10 and min(x1, x + bw) - max(x0, x) > 6: p.rect(max(x0, x), y, min(x1, x + bw), min(y1, y + bh), light)
            if x0 < x < x1 and q > .35: p.line([(x, y + 3), (x, min(y1, y + bh) - 3)], col, 1.4)
        if y > y0: p.line([(x0, y), (x1, y)], col, 1.4)
        y += bh; j += 1
def merlons(p, x0, x1, y, w, h, col, gap=.55):
    n = max(1, round((x1 - x0 + w * gap) / (w * (1 + gap)))); st = (x1 - x0 + w * gap) / n; mw = st - w * gap
    for i in range(n):
        x = x0 + i * st; u = np.linspace(math.pi, 0, 24); p.poly([(x, y + 1), *zip(x + mw / 2 - -np.cos(u) * mw / 2, y - h + mw * .38 - np.sin(u) * mw * .38), (x + mw, y + 1)], col)
        p.line(list(zip(x + mw / 2 + np.cos(u[:14]) * mw / 2, y - h + mw * .38 - np.sin(u[:14]) * mw * .38)), EDGE, 1.6)
def band(p, x0, x1, y, h, seed=0):
    """the cream course with small stars, as on the houses of the city"""
    p.rect(x0, y, x1, y + h, DEEP); p.rect(x0, y, x1, y + 5, IVORY); p.rect(x0, y + h - 4, x1, y + h, IVORY); n = max(1, int((x1 - x0) / (h * 1.5)))
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n; p.poly(star(x, y + h / 2, h * .25), IVORY)
def wall(top, seed=1, w=2150, windows=()):
    """a stretch of wall: top = y of the walk (merlons rise 62 px above it)"""
    p = Pad(w, BASE - top + 80); o = 78; p.rect(0, o, w, p.h, STONE); bricks(p, 0, o + 40, w, p.h, LINE, STONE2, seed); merlons(p, 8, w - 8, o + 2, 58, 62, STONE); band(p, 0, w, o, 38); p.rect(0, p.h - 40, w, p.h, DEEP); p.rect(0, p.h - 42, w, p.h - 39, LINE); return p.done(), top - 78
def arch(kind, w, h, e=0., n=72):
    """outline from the right foot over the top to the left foot, y upwards from the threshold; e = that many pixels outside"""
    if kind != "ra": rise = (.80 if kind == "lam" else .52) * w; cx = (rise * rise - w * w / 4) / w; r = cx + w / 2 + e; th = np.linspace(0, math.acos(cx / r), n // 2); x = -cx + r * np.cos(th); y = h - rise + r * np.sin(th)
    else: R = .56 * w + e; yc = h - .56 * w; a0 = -math.acos(min(1., (w / 2 + e) / R)); th = np.linspace(a0, math.pi / 2, n // 2); x = R * np.cos(th); y = yc + R * np.sin(th)
    x = np.r_[w / 2 + e, x]; y = np.r_[0, y]; return np.r_[x, -x[::-1]], np.r_[y, y[::-1]]

class Gate:
    def __init__(s, E, spot, w=440, h=640, kind="lam", side=.40, up=.34, lit=True):
        """spot(t) -> x of the middle, y of the threshold. The lam has the tall pointed arch, the ra the round one"""
        s.E, s.spot, s.w, s.h, s.kind = E, spot, w, h, kind; s.side = side * w; s.up = up * w; s.op = lambda t: 1.; s.li = lambda t: 1.; s.lamps = s.li; s.lk = 1.; s.lit = lit; s._build()
    def _build(s):
        w, h = s.w, s.h; W2 = w / 2 + s.side; M = 14; k = w / 440; p = Pad(2 * W2 + 2 * M, h + s.up + 74 * k + 10); cx, by = p.w / 2, p.h; T = by - h - s.up; s.top = h + s.up + 66 * k; s.half = W2
        p.rect(cx - W2, T, cx + W2, by, PORTAL); bricks(p, cx - W2, T + 46 * k, cx + W2, by, STONE, PORTAL2, 5, 44 * max(.7, k), 104 * max(.7, k)); merlons(p, cx - W2, cx + W2, T + 2, 60 * k, 62 * k, PORTAL); band(p, cx - W2 - M, cx + W2 + M, T, 42 * k)
        p.line([(cx - W2 + 1, T + 42 * k), (cx - W2 + 1, by)], EDGE, 1.6); p.rect(cx - W2 - 8, by - 34 * k, cx + W2 + 8, by, DEEP)
        x0, y0 = arch(s.kind, w, h, 0); x1, y1 = arch(s.kind, w, h, .115 * w); P0, P1 = np.stack([cx + x0, by - y0], 1), np.stack([cx + x1, by - y1], 1)
        xo, yo = arch(s.kind, w, h, .15 * w); p.poly(np.stack([cx + xo, by - yo], 1), DEEP)   # voussoirs, cream and rose
        p.poly(P1, IVORY); m = len(P0) // 2; n = 9; idx = np.linspace(1, m - 1, n + 1).astype(int)
        for side in (0, 1):
            f = (lambda i: i) if not side else (lambda i: len(P0) - 1 - i)
            for j in range(0, n, 2): a = [f(i) for i in range(idx[j], idx[j + 1] + 1)]; p.poly(np.vstack([P0[a], P1[a][::-1]]), ROSE)
            for j in range(1, n + 1): p.line([P0[f(idx[j])], P1[f(idx[j])]], DEEP, 1.2)
            hs = y0[1]; nb = max(2, int(hs / (62 * k)))
            for j in range(nb):
                q = lambda v: [(P0[f(0)][0], by - v), (P1[f(0)][0], by - v)]; a, b = q(hs * j / nb), q(hs * (j + 1) / nb)
                if (nb - j) % 2 == 0: p.poly([a[0], a[1], b[1], b[0]], ROSE)
                p.line(b, DEEP, 1.2)
        q = p.done(); hole = np.zeros((p.h * S, p.w * S), np.uint8); cv2.fillPoly(hole, [(P0 * S * 8).astype(np.int32)], 255, cv2.LINE_AA, 3); hole = cv2.resize(hole, (p.w, p.h), interpolation=cv2.INTER_AREA).astype(F) / 255
        s.frame = q * (1 - hole[..., None]); s.hole = hole; s.cx, s.by = cx, by
        # the two leaves, drawn shut as one picture
        X0 = int(max(np.abs(x0))) + 1; d = Pad(2 * X0, h + 2); c = X0; d.rect(0, 0, d.w, d.h, WOOD); y_ = lambda v: d.h - v * h
        for i in range(-6, 7): d.line([(c + i * w / 9, 0), (c + i * w / 9, d.h)], WOOD2, 2)
        hi, lo = {'lam': (.67, .14), 'ra': (.76, .17), 'plain': (.76, .17)}[s.kind]; s.panel = (hi + lo) / 2 * h
        for v in (hi + .045, .035): d.rect(0, y_(v) - 15 * k, d.w, y_(v) + 15 * k, WOODL); [d.dot(c + (i + .5) * w / 9, y_(v), 7.5 * k, STUD) for i in range(-6, 6)]
        x_ = w * .43; d.rect(c - x_, y_(hi), c + x_, y_(lo), WOODL); d.rect(c - x_ + 9 * k, y_(hi) + 9 * k, c + x_ - 9 * k, y_(lo) - 9 * k, PANEL)
        d.line([(c, 0), (c, y_(hi))], WOOD2, 5); d.line([(c, y_(lo)), (c, d.h)], WOOD2, 5)   # the plain panel has no seam: two leaves, one letter
        for g in (-1, 1): d.dot(c + g * 30 * k, y_(lo) + 17 * k, 7 * k, STUD); d.ring(c + g * 30 * k, y_(lo) + 31 * k, 12 * k, STUD, 3.6 * k)
        s.leaf = d.done()[..., :3]; s.X0 = X0
    def inside(s, li):
        """what is seen through the open gate: a lit lane that goes away under a second arch"""
        key = round(li * 40)
        if getattr(s, "_ik", None) != key:
            h, w = s.leaf.shape[:2]; y = np.linspace(1, 0, h, dtype=F)[:, None]; x = np.abs(np.linspace(-1, 1, w, dtype=F))[None]; dk = F(hx("#0B1F17")) / 255; am = F(hx("#A8702A")) / 255; go = F(hx("#F2BE5E")) / 255; g = np.exp(-(x / .85) ** 2 - ((y - .16) / .50) ** 2)[..., None]; c = am * (.42 + .58 * g) + (go - am) * (g ** 3) * .55
            p = Pad(w, h); a, b = arch(s.kind, s.w * .52, s.h * .60); p.poly(np.stack([w / 2 + a, h * .90 - b], 1), (0, 0, 0)); q = p.done()[..., 3:]; far = am * .55 + (go - am * .55) * np.exp(-((y - .2) / .30) ** 2)[..., None] * .95; far = np.broadcast_to(far, c.shape); c = c * .74 * (1 - q) + far * q
            fl = np.clip((.10 - y) * h, 0, 1)[..., None]; c = c * (1 - fl) + (go * .80) * fl; s._in = (dk * .55 * (1 - li) + c * li).astype(F); s._ik = key
        return s._in
    def draw(s, out, t):
        x, y = s.spot(t)
        if not -s.half - 60 < x < WD.W + s.half + 60: return
        op, li, la = s.op(t), s.li(t) * s.lk, s.lamps(t) * s.lk; h, w = s.leaf.shape[:2]; pic = s.inside(li).copy(); hw = w / 2; ops = op if isinstance(op, tuple) else (op, op); op = max(ops)   # op may be (left leaf, right leaf)
        if 1:
            for g in (0, 1):
                th = ops[g] * 1.31; c, sn = math.cos(th), math.sin(th)
                src = F([[0, 0], [hw, 0], [hw, h], [0, h]]) + F([[hw * g, 0]]); fx = hw * c; tp, bt = .10 * h * sn, h - .075 * h * sn
                dst = F([[0, 0], [fx, tp], [fx, bt], [0, h]]) if not g else F([[w - fx, tp], [w, 0], [w, h], [w - fx, bt]])
                M = cv2.getPerspectiveTransform(src, dst); lf = s.leaf if ops[g] < .02 else s.leaf * (1 - .35 * sn) + F((.03, .10, .17)) * sn * li; m = np.zeros((h, w), F); m[:, int(hw * g):int(hw * (g + 1))] = 1; q = cv2.warpPerspective(np.dstack([lf * m[..., None], m]), M, (w, h), flags=cv2.INTER_LINEAR); pic = pic * (1 - q[..., 3:]) + q[..., :3]
        cv = np.zeros(s.frame.shape, F); X = int(round(s.cx - w / 2)); Y = s.by - h; Y0 = max(0, Y); x0, x1 = max(0, X), min(cv.shape[1], X + w); cv[Y0:Y0 + h, x0:x1, :3] = pic[:cv.shape[0] - Y0, x0 - X:x1 - X]; cv[..., 3] = 1; cv *= s.hole[..., None]
        sh = cv2.GaussianBlur(1 - s.hole, (0, 0), 11 * s.w / 440)[..., None]; cv[..., :3] *= 1 - .55 * np.clip(sh, 0, 1) ; cv = cv * (1 - s.frame[..., 3:]) + s.frame; WD.put(out, cv, x - s.cx, y - s.by)
        a = li * min(1., op * 1.5)
        if a > .01:   # the light on the street and on the stones around
            m = np.zeros((WD.H // 4, WD.W // 4), F); z = s.w / 2; q = np.array([[x - z * .9, y], [x + z * .9, y], [x + z * 1.75, y + 150], [x - z * 1.75, y + 150]]) / 4; cv2.fillPoly(m, [(q * 8).astype(np.int32)], 1., cv2.LINE_8, 3); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 6), (WD.W, WD.H)); m *= np.clip(1 - (WD.Y - y) / 190, 0, 1) * (WD.Y > y - 2); WD.lit_(out, m * .55 * a)
        if s.lit:
            for g in (-1, 1): s.lamp(out, x + g * (s.w / 2 + s.side * .60), y - s.h * .62, s.w / 440, la)
    def lamp(s, out, x, y, k, on):
        q = WD.tint(s.E, "hall", 2, int(330 * k), WD.COL, .0); cut = int(q.shape[0] * .30); q = q[cut:]
        q = q * F((1, 1, 1, 1)) if on > .98 else np.dstack([q[..., :3] * (.24 + .76 * on) * (F((1.25, 1.05, .8)) * (1 - on) + on), q[..., 3]]).astype(F)
        if on > .02: WD.lit_(out, np.exp(-((WD.X[None] - x) ** 2 + (WD.Y - y) ** 2) / (118 * k) ** 2) * .55 * on)
        WD.put(out, q, x - q.shape[1] / 2, y + 55 * k - q.shape[0]); yb = y + 55 * k - q.shape[0]; q = np.empty((max(2, int(6 * k)), int(48 * k), 4), F); q[..., :3] = F(STUD) / 255 * (.45 + .55 * on); q[..., 3] = 1; WD.put(out, q, x - 24 * k, yb - 3 * k)
def street(out, cx, y=BASE):
    """the paved street at the foot of the wall"""
    y = min(y, WD.H - 8); a = out[y:]; g = np.linspace(0, 1, a.shape[0], dtype=F)[:, None, None]; a[:] = F(hx("#123F30")) / 255 * (1 - .55 * g); out[y:y + 4] = F(EDGE) / 255 * .55
    L = np.zeros((WD.H - y, WD.W), np.uint8)
    for j, yy in enumerate((26, 66, 122)): cv2.line(L, (0, yy), (WD.W, yy), 255, 2, cv2.LINE_AA)
    for i in range(-12, 13):   # joints of the slabs, towards one point, moving with the street
        for j, (ya, yb) in enumerate(((0, 26), (26, 66), (66, 122), (122, 138))): u = i * 190 + (j % 2) * 95 - (cx * .85) % 190; f = lambda v: 960 + u * (1 + v / 170); cv2.line(L, (int(f(ya)), ya), (int(f(yb)), yb), 255, 2, cv2.LINE_AA)
    a[:] = a * (1 - L[..., None] / 255. * .35)
