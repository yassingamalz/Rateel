"""The painted places of U0.L3 (ChatGPT: tools/u0l3bg.list, u0l3.list) and the balance. The helpers come from U0.L2."""
import cv2, json, math, numpy as np, core as E, world as WO, islands as I
from painted import pic
F = np.float32; W, H = 1920, 1080; GOLD, CREAM = I.GOLD, I.CREAM; ez = WO.ez; cl = WO.clamp
_c = {}
def img(n):
    if n not in _c:
        try: a = cv2.imread(E.path(f"img/{n}.png"), -1).astype(F) / 255; a[..., :3] *= a[..., 3:]
        except AttributeError: a = cv2.imread(E.path(f"img/{n}.jpg")).astype(F) / 255
        _c[n] = a
    return _c[n]
def lay(o, n, z=1., px=960, py=540, dx=0., dy=0., tone=1.):
    """a painted layer, enlarged z times round the point px, py of the screen, then moved"""
    a = img(n)
    m = F([[z, 0, px * (1 - z) + dx], [0, z, py * (1 - z) + dy]])
    if a.shape[2] == 3: o[:] = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * F(tone)
    else: b = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR); o *= 1 - b[..., 3:]; o += b[..., :3] * tone
def at(z, px, py, dx=0., dy=0.): return lambda x, y: (px * (1 - z) + dx + z * x, py * (1 - z) + dy + z * y)
def stamp(o, a, x, y, k=1.):
    """premultiplied picture, centre at x, y (fractions of a pixel)"""
    WO.put(o, a if k >= 1 else (a * k).astype(F), x - a.shape[1] / 2, y - a.shape[0] / 2)
def fade(o, k, fn, dy=0.):
    """fn(out, dy) painted k strong (0..1), coming up from dy pixels lower"""
    if k >= .998: return fn(o, 0.)
    if k <= .004: return
    c = o.copy(); fn(c, dy * (1 - k)); o += (c - o) * k
def warp(src, z, ax, ay, bx, by):
    """the picture z times larger, its point ax, ay at bx, by of the screen"""
    return cv2.warpAffine(src, F([[z, 0, bx - z * ax], [0, z, by - z * ay]]), (W, H), flags=cv2.INTER_LINEAR if z >= 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
def ring(o, x, y, r, a, w=4, c=GOLD, a0=0., a1=2 * math.pi, wob=0., t=0.):
    """a circle of light or a piece of it; wob = it is not steady"""
    if a < .01 or r < 2: return
    u = np.linspace(a0, a1, 90); q = r + wob * np.sin(u * 9 + t * 11) + wob * .6 * np.sin(u * 17 - t * 17); I.line_(o, F(np.stack([x + q * np.cos(u), y + q * np.sin(u)], 1)), c, w, a)
def shadow(o, x, y, rx, ry, k=.4): o *= 1 - (np.exp(-(((WO.X[None] - x) / rx) ** 2 + ((WO.Y - y) / ry) ** 2) * 1.6) * k)[..., None]
def dark(o, x, y, rx, ry, k): o *= 1 - k * np.exp(-(((WO.X[None] - x) / rx) ** 4 + ((WO.Y - y) / ry) ** 4))[..., None]
def crescent(o, x, y, R, k=1.):
    I.glow(o, x, y, R * 3.4, GOLD, .22 * k); m, (a, b) = E.moon(x, y, R)(0); WO.put(o, (np.dstack([m[..., None] * CREAM, m]) * k).astype(F), a, b)
def stars(o, t, k=1., dx=0.):
    r = np.random.default_rng(5).random((46, 4))
    for x, y, s, p in r: WO.disc(o, x * W + dx, y * 520, .9 + 1.3 * s * s, CREAM, k * (.25 + .5 * (.5 + .5 * math.sin(t * (.8 + p) + p * 40))))
def matte(a, s=.80, v=.90):
    """the first painted objects are brighter than the places: less colour, a little darker, towards the teal of the course"""
    al = np.maximum(a[..., 3:], 1e-3); c = a[..., :3] / al; g = c.mean(2, keepdims=True); c = (g + (c - g) * s) * v; return np.dstack([np.clip(c * F((.96, 1., 1.02)), 0, 1) * a[..., 3:], a[..., 3]]).astype(F)
def ob(n, box, w, s=.80, v=.90):
    k = (n, box, round(w, 1), s, v)
    if k not in _c: _c[k] = matte(pic(E, n, box, w, None, 1.), s, v)
    return _c[k]
def text(o, i, x, y, h=None, col=CREAM, k=1., q=.5):
    a = E.tp(i)[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f = h / a.shape[0] if h else q; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)[..., None] * k; stamp(o, np.dstack([a * col, a]).astype(F), x, y)
CORAL, AMBER = F((.36, .42, .92)), F((.30, .66, .96))
# ---- places
def sky(o, t, mx, my, R=50, day=0., k=1.):
    lay(o, "l2b_sky")
    if day > .01: d = np.empty_like(o); lay(d, "l2b_dawn", dy=-300); o += (d - o) * day
    stars(o, t, 1 - day); day < .99 and k > .01 and crescent(o, mx, my, R, (1 - day) * k)
def quay(o, t=0., z=1.):
    """the harbour; through the door one sees the house of weights with its balance"""
    sky(o, t, 1560, 190, 58); r = np.zeros((H, W, 3), F); house(r, t); balance(r, 1000, 1010, 1.15); q = .32; s = warp(r, q, 1000, 1010, 960, 742); m = np.zeros((H, W, 1), F); m[360:750, 820:1090] = 1; o[:] = o * (1 - m) + s * m; lay(o, "l3b_quay", z, 960, 700)
def house(o, t=0., z=1., ax=960, ay=540, bx=None, by=None, out=0.):
    """z times larger, its point ax, ay at bx, by of the screen; out 0..1 = the camera flies out of the window"""
    dx, dy = (ax if bx is None else bx) - ax, (ay if by is None else by) - ay; f = lambda x, y: (ax * (1 - z) + dx + z * x, ay * (1 - z) + dy + z * y)
    if out <= 0: sky(o, t, *f(1690, 330), 44 * z); lay(o, "l3b_sea", .7 * z, 0, 0, *f(510, 54))
    lay(o, "l3b_house", z, ax, ay, dx, dy)
def doors(o, t=0.): sky(o, t, -300, 0); lay(o, "l3b_sea", 1., dy=60); lay(o, "l3b_doors")
def stairs(o, t=0.): sky(o, t, 1640, 200, 58); lay(o, "l3b_sea", 1., dy=40); lay(o, "l3b_stairs")
def seawall(o, t=0.): sky(o, t, 0, 0, day=1.); lay(o, "l3b_sea", 1., dy=60, tone=1.08); lay(o, "l3b_wall")
# ---- the balance: every part drawn from its own picture at any size and angle, only where it stands
STAND, BEAM, PAN = (77, 25, 192, 569), (330, 25, 719, 133), (521, 188, 329, 398); DIAL, NEEDLE, WEIGHT = (56, 130, 943, 508), (1181, 44, 45, 387), (1113, 503, 180, 222)
TILE = dict(cream=(32, 210, 286, 367), green=(382, 210, 286, 367), coral=(732, 210, 286, 367), amber=(1082, 210, 286, 367)); INK = F((.16, .24, .06))
SIGN = ((249, 38, 900, 209), (249, 281, 900, 209), (249, 525, 900, 210))
_m = {}
def mip(n, box, s, v, cut=None):
    """the painted part (premultiplied) and its halves, for clean small sizes"""
    k = (n, box, s, v, cut)
    if k not in _m:
        a = matte(pic(E, n, box, box[2], None, 1.), s, v); a = cv2.copyMakeBorder(a, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)
        if cut == "front": h, w = a.shape[:2]; X = (np.arange(w) - w / 2) / 161; lip = 283 + 26 * np.sqrt(np.clip(1 - X * X, 0, 1)); a = (a * np.clip(np.arange(h)[:, None] - lip[None] + .5, 0, 1)[..., None]).astype(F)
        L = [a]
        while min(L[-1].shape[:2]) > 24 and len(L) < 5: L.append(cv2.resize(L[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
        _m[k] = L
    return _m[k]
def spr(o, L, px, py, x, y, s, th=0., k=1.):
    """part L, s times its painted size, turned by th round its point px, py, which goes to x, y"""
    if k <= .004 or s <= .01: return
    j = 0
    while j + 1 < len(L) and s * 2 ** (j + 1) <= 1.02: j += 1
    a = L[j]; h, w = a.shape[:2]; fx, fy = w / L[0].shape[1], h / L[0].shape[0]; c, n = math.cos(th) * s, math.sin(th) * s; px, py = px + 2, py + 2
    m = np.array([[c / fx, -n / fy, x - c * px + n * py], [n / fx, c / fy, y - n * px - c * py]]); q = m @ np.array([[0, w, 0, w], [0, 0, h, h], [1, 1, 1, 1.]]); x0, y0 = np.maximum(np.floor(q.min(1)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(q.max(1)).astype(int) + 2, (W, H))
    if x1 <= x0 or y1 <= y0: return
    m[:, 2] -= (x0, y0); b = cv2.warpAffine(a, F(m), (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR) * F(k); d = o[y0:y1, x0:x1]; d *= 1 - b[..., 3:]; d += b[..., :3]
CW, CH = 424, 440
def glyph(job):
    """how far every point is from the edge of the letter (inside +), the letter centred in one box: two of these can be mixed, so a letter flows into another"""
    if ("gl", job) not in _m:
        a = E.tp(job)[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(CW / a.shape[1], CH / a.shape[0]); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC); p = 20
        c = np.zeros((CH + 2 * p, CW + 2 * p), F); y, x = (c.shape[0] - a.shape[0]) // 2, (c.shape[1] - a.shape[1]) // 2; c[y:y + a.shape[0], x:x + a.shape[1]] = a; b = (c > .5).astype(np.uint8); _m["gl", job] = cv2.distanceTransform(b, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - b, cv2.DIST_L2, 5)
    return _m["gl", job]
def letter(o, job, x, y, w, h, col, k=1., to=None, u=0., col2=None):
    """a letter that stays inside w x h; to, u = it is u of the way (0..1) to another letter"""
    if k <= .004: return
    d = glyph(job); col = F(col)
    if to is not None and u > 0: d = d + (glyph(to) - d) * u; col = col + (F(col2) - col) * u
    q = min(w / CW, h / CH); a = np.clip(d + .5, 0, 1); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_LINEAR); a = cv2.copyMakeBorder(a, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)
    spr(o, [np.dstack([a[..., None] * col, a]).astype(F)], a.shape[1] / 2 - 2, a.shape[0] / 2 - 2, x, y, 1., 0., k)
def ink(kind): return CREAM if kind == "green" else INK
def tile(o, x, yb, w, kind, job, k=1., kind2=None, job2=None, u=0.):
    """a letter on its tablet, standing on yb; kind2, job2, u = it is u of the way to another tablet and letter"""
    s = w / 286; h = 367 * s; spr(o, mip("l3tile", TILE[kind], .85, .92), 143, 367, x, yb, s, 0., k); kind2 and u > 0 and spr(o, mip("l3tile", TILE[kind2], .85, .92), 143, 367, x, yb, s, 0., k * u)
    job and letter(o, job, x, yb - h * .50, w * .72, h * .60, ink(kind), k, job2, u, ink(kind2 or kind))
def weight(o, x, yb, w, k=1.): spr(o, mip("l3dial", WEIGHT, .85, .85), 90, 222, x, yb, w / 180, 0., k)
def dial(o, x, y, w, th, col=GOLD, k=1.):
    """dial with its pivot at x, y; the needle out of its mark by th; the gap is filled with colour"""
    if k <= .004: return
    q = w / 943; spr(o, mip("l3dial", DIAL, .85, .85), 471.5, 488, x, y, q, 0., k); r = 388 * q
    if abs(th) > .004: u = np.linspace(0, th, 30); p = np.concatenate([np.stack([x + r * np.sin(u), y - r * np.cos(u)], 1), [[x, y]]]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(p * 16)], 255, cv2.LINE_AA, 4); m = m[..., None] / F(255) * .55 * k; o *= 1 - m; o += m * col
    spr(o, mip("l3dial", NEEDLE, .95, 1.), 22.5, 368, x, y, q * 1.05, th, k)
def balance(o, x, yb, q=1.2, th=0., left=None, right=None, needle=None, col=GOLD, k=1., top=0.):
    """yb = its foot; th = lean of the beam (+ = the right pan goes down); left, right = functions(out, x, y, q) that stand something on the pan at x, y; top = the dial stands in front of the beam (seen from near)"""
    if k <= .004: return
    if k < .998: c = o.copy(); balance(c, x, yb, q, th, left, right, needle, col, 1., top); o += (c - o) * k; return
    yb < H + 200 and shadow(o, x, yb - 6, 170 * q, 26 * q, .5); y0 = yb - 569 * q; spr(o, mip("u0scale", STAND, .8, .9), 96, 0, x, y0, q); py = y0 + 62 * q
    needle is not None and top < 1 and dial(o, x, py - 26 * q, 250 * q, needle, col); spr(o, mip("u0scale", BEAM, .8, .9), 357, 78, x, py, q, th); P, R = mip("u0scale", PAN, .8, .9), mip("u0scale", PAN, .8, .9, "front")
    for sd, fn in ((-1, left), (1, right)):
        dx, dy = sd * 344 * q, 44 * q; hx = x + dx * math.cos(th) - dy * math.sin(th); hy = py + dx * math.sin(th) + dy * math.cos(th) - 2 * q; spr(o, P, 166, 0, hx, hy, q)
        if fn: fn(o, hx, hy + 292 * q, q); spr(o, R, 166, 0, hx, hy, q)
    needle is not None and top > 0 and dial(o, x, py - 26 * q, 250 * q, needle, col, top)
def pivot(yb, q): return yb - 569 * q + 36 * q   # where the needle turns
def sign(o, x, y, w, h, kind=0, k=1.):
    """the hanging sign of an answer: 0 normal, 1 right, 2 wrong; the ends keep their shape"""
    c = ("sign", w, h, kind)
    if c not in _c:
        b = SIGN[kind]; a = matte(pic(E, "l3plate", b, b[2], None, 1.), (.8, .55, .7)[kind], (.9, .95, .72)[kind]); q = h / a.shape[0]; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); e = int(150 * q); m = cv2.resize(a[:, e:-e], (w - 2 * e, a.shape[0]), interpolation=cv2.INTER_LINEAR); _c[c] = np.hstack([a[:, :e], m, a[:, -e:]]).astype(F)
    stamp(o, _c[c], x, y, k)
