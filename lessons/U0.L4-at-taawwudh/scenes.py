"""The painted places of U0.L4 (ChatGPT: tools/u0l4bg.list, u0l4.list). The helpers come from U0.L3."""
import importlib.util as _u, os
_s = _u.spec_from_file_location("l3scenes", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../U0.L3-hukm-at-tajwid/scenes.py")); L3 = _u.module_from_spec(_s); _s.loader.exec_module(L3)
globals().update({k: v for k, v in vars(L3).items() if not k.startswith("_")})
_c = {}
# ---- parts (x, y, w, h in the painted sheet)
LAMP, FLAME, OFF, ON = (133, 29, 273, 801), (597, 665, 74, 164), (904, 344, 224, 486), (1292, 345, 226, 485)
TOWER, DECK, PLATE = (529, 29, 613, 890), (115, 207, 1446, 210), ((343, 38, 985, 249), (343, 341, 985, 248), (343, 645, 985, 247))
def flame(o, x, y, h, bend=0., k=1.):
    """the flame, its foot at x, y; bend = how far the wind pushes its tip"""
    if k <= .004: return
    I.glow(o, x + bend * h * .3, y - h * .4, h * 1.9, GOLD, .6 * k); f = mip("l4lamp", FLAME, 1., 1.); q = h / FLAME[3]; spr(o, f, FLAME[2] / 2, FLAME[3], x, y, q, bend * .75, k)
def lantern(o, x, top, w, bend=0., swing=0., k=1.):
    """the lantern hanging from above the frame; swing = angle of the chain, bend = the flame"""
    q = w / LAMP[2]; L = mip("l4lamp", LAMP, .9, .95); a, b = LAMP[2] / 2, 6; X, Y = x + math.sin(swing) * (top + 400), -400 + math.cos(swing) * (top + 400); I.line_(o, F([(x, -400), (X, Y)]), GOLD * .75, 5, .9)
    spr(o, L, a, b, X, Y, q, -swing, k); fy = LAMP[3] * q * .765; flame(o, X + math.sin(swing) * fy, Y + fy, w * .62, bend, k)
def wind(o, t, k=1.):
    if k <= .01: return
    r = np.random.default_rng(2)
    for i in range(10):
        a, b, c, d = r.random(4); l = 260 + 300 * b; x0 = W + 300 - ((a * 2600 + t * (520 + 260 * c)) % 2600); u = np.linspace(0, 1, 70); y = 250 + 640 * d + 18 * np.sin(u * 5 + i + t * 1.3)
        for g, z in ((0, .5), (.25, .75), (.5, 1)): j = (u >= g) & (u <= z); I.line_(o, F(np.stack([x0 + l * u, y], 1))[j], CREAM * .8, 3, (.12, .24, .12)[int(g * 4)] * k)
def book(o, x, yb, w, k=1.):
    I.glow(o, x, yb - w * .25, w * .9, GOLD, .4 * k); b = ob("u0mushaf", (0, 0, 1100, 619), w, .95, .9); stamp(o, b, x, yb - b.shape[0] / 2, k)
def court(o, z=1., px=960, py=700, dx=0., dy=0., t=0., mushaf=1.):
    lay(o, "l2b_sky"); stars(o, t); lay(o, "l4b_court", z, px, py, dx, dy)
    if mushaf > .01: x, y = at(z, px, py, dx, dy)(960, 945); shadow(o, x, y - 8, 240 * z, 26 * z, .45); book(o, x, y, 400 * z, mushaf)
GO = (956, 860)   # the middle of the gate, on the ground
def gate(o, t=0., z=1., grass=1., q=None, by=None, moon=1., bx=0.):
    """outside; z > 1 = the camera goes towards the gate; through it one sees the court with the Mushaf"""
    f = at(z, GO[0], 640); lay(o, "l2b_sky"); stars(o, t); moon > .01 and crescent(o, *f(1560, 150), 46 * z, moon); r = np.zeros((H, W, 3), F); court(r, t=t); q = .36 * z ** .8 if q is None else q; s = warp(r, q, 960, 945, f(956, 868)[0] + bx, f(956, 868)[1] if by is None else by); m = np.zeros((H, W, 1), F); (x0, y0), (x1, y1) = f(690, 420), f(1222, 890); m[max(int(y0), 0):max(int(y1), 0), max(int(x0), 0):max(int(x1), 0)] = 1; o[:] = o * (1 - m) + s * m
    lay(o, "l4b_gate", z, GO[0], 640); grass > .01 and lay(o, "l4b_grass", 1 + (z - 1) * 2.2, 960, 540, 0, 0)
def iwan(o, t=0., z=1., px=960, py=540, dx=0., dy=0., back=True, moon=1.):
    """the pavilion; back = with the night behind the arch"""
    f = at(z, px, py, dx, dy)
    if back: lay(o, "l2b_sky"); stars(o, t); crescent(o, *f(470, 330), 30 * z, moon); lay(o, "l2b_city", .5 * z, *f(360, 760), 0, 0)
    lay(o, "l4b_iwan", z, px, py, dx, dy); a = _rec(); Z = z ** 1.45; x, y = 700 - 315 * Z, 150 + 850 * Z   # he is nearer than the arch: when the camera goes out it passes beside him
    if x > -300 * Z: shadow(o, x, y - 14, 280 * Z, 30 * Z, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], x, y, 520 * Z / a[0].shape[1])
def pillar(o, x, w=760):
    """a round tower of the fortress seen from near: it stands between two rooms while the camera passes"""
    if not -w < x < W + w: return
    if "pil" not in _c: a = img("l4b_gate")[400:800, 330:606]; a = cv2.resize(a, (w, H + 40), interpolation=cv2.INTER_CUBIC); u = np.linspace(-1, 1, w, dtype=F); a = a.copy(); a[..., :3] *= (.62 + .30 * np.clip(1 - np.abs(u + .25) ** 2, 0, 1))[None, :, None]; a[..., 3] = 1.; _c["pil"] = a.astype(F)
    m = F([[1, 0, x - w / 2], [0, 1, -20]]); b = cv2.warpAffine(_c["pil"], m, (W, H), flags=cv2.INTER_LINEAR); o *= 1 - b[..., 3:]; o += b[..., :3]
def _rec():
    if "rec" not in _c:
        L = [matte(E.img("reciter"), .95, .95)]
        while min(L[-1].shape[:2]) > 60 and len(L) < 5: L.append(cv2.resize(L[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
        _c["rec"] = L
    return _c["rec"]
GX, GY = (1603, 916), 770   # the two gates (start of the surah, middle), their ground
def wall(o, t=0., z=1., px=960, py=540, dx=0., dy=0., on=(1., 1.), back=True, fill=(1., 1.)):
    """the garden wall with the two gates; on = how much light is in them; fill = how closed is the dark behind them (0 = one sees through)"""
    f = at(z, px, py, dx, dy); back and (lay(o, "l2b_sky"), stars(o, t))
    for x, k, c in zip(GX, on, fill):
        (a, b), (e, d) = f(x - 130, 380), f(x + 130, 775); x0, y0, x1, y1 = (int(np.clip(v, 0, n)) for v, n in ((a, W), (b, H), (e, W), (d, H)))
        if x1 > x0 and y1 > y0 and c > .004: q = o[y0:y1, x0:x1]; q[:] = q * (1 - c) + F((.20, .27, .07)) * (.6 + .5 * k) * c; k * c > .01 and I.glow(o, *f(x, 660), 190 * z, GOLD, .8 * k * c)
    lay(o, "l4b_wall", z, px, py, dx, dy)
def small(o, x, yb, h, on):
    """a garden lamp = an ayah; on 0..1"""
    q = h / OFF[3]; shadow(o, x, yb - 4, h * .34, h * .07, .5); spr(o, mip("l4lamp", OFF, .9, .9), OFF[2] / 2, OFF[3], x, yb, q); on > .01 and I.glow(o, x, yb - h * .42, h * .9, GOLD, .5 * on); spr(o, mip("l4lamp", ON, .95, 1.), ON[2] / 2, ON[3], x, yb, q, 0., on)
TX, TW, TT = (1560, 960, 360), 330, 390   # three towers, width, top
def orb(o, x, y, k=1.): I.glow(o, x, y, 120, GOLD, .9 * k); WO.disc(o, x, y, 17, CREAM, k)
def tower(o, x, name=None, col=CREAM, top=TT, w=TW):
    q = w / TOWER[2]; yb = top + TOWER[3] * q; shadow(o, x, yb, w * .75, 26, .55); spr(o, mip("l4tower", TOWER, .82, .84), TOWER[2] / 2, 0, x, top, q)
    for j in (0, 1, 2): u = np.linspace(-1, 1, 60); I.line_(o, F(np.stack([x + u * w * (.56 + .11 * j), yb - 6 + 9 * j + 6 * np.sqrt(np.clip(1 - u * u, 0, 1))], 1)), CREAM * .8, 3, .4 - .11 * j)
    if name: text(o, name, x, top + TOWER[3] * q * .555, None, col, 1., .40)
YD, YL = TT + 118, TT + 66   # the bridge, the light
def deck(o, xr, xl, down, dy=0., s=1.):
    """drawbridge hinged on the tower at the right; down 0..1"""
    q = (xr - xl) / DECK[2]; spr(o, mip("l4bridge", DECK, .85, .85), DECK[2] - 48, DECK[3] / 2, xr - 48 * q, YD + dy, q, (1 - down) * 1.12)
def group(o, a, b, dx=0., dy=0., s=1., x0=960, top=None):
    """three towers and two bridges; s = size, x0 = the middle one, top = its top. Returns the places of the light and of the names"""
    X = [x0 + (x - 960) * s + dx for x in TX]; T = (TT if top is None else top) + dy; g = TW * s / 2; e = 52 * s
    for i, d in enumerate((a, b)): xr, xl = X[i] - g + e, X[i + 1] + g - e; q = (xr - xl) / DECK[2]; spr(o, mip("l4bridge", DECK, .85, .85), DECK[2] - 48, DECK[3] / 2, xr - 48 * q, T + 118 * s, q, (1 - d) * 1.12)
    for x in X: -300 < x < W + 300 and tower(o, x, None, CREAM, T, TW * s)
    return X, T + 66 * s, T + TOWER[3] * TW * s / TOWER[2] * .555
def towers(o, t=0., a=0., b=0., names=("t0", "t1", "t2")):
    lay(o, "l4b_sea"); X, _, y = group(o, a, b)
    for x, n in zip(X, names): text(o, n, x, y, None, CREAM, 1., .40)
def plate(o, x, y, w, h, kind=0, k=1.):
    """0 normal, 1 right, 2 wrong; the ends keep their shape"""
    c = ("plate", w, h, kind)
    if c not in _c: b = PLATE[kind]; a = matte(pic(E, "l4plate", b, b[2], None, 1.), (.8, .7, .7)[kind], (.88, .92, .72)[kind]); q = h / a.shape[0]; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); e = int(150 * q); m = cv2.resize(a[:, e:-e], (w - 2 * e, a.shape[0]), interpolation=cv2.INTER_LINEAR); _c[c] = np.hstack([a[:, :e], m, a[:, -e:]]).astype(F)
    stamp(o, _c[c], x, y, k)
