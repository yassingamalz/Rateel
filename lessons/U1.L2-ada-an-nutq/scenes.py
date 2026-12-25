"""The painted places and pieces of U1.L2 (ChatGPT: tools/u1l2bg.list, pezzi2.sh). The helpers come from U1.L1."""
import importlib.util as _u, os, sys
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l6scenes", os.path.join(_d, "../U1.L1-al-huruf-al-arabiyya/scenes.py")); L6 = _u.module_from_spec(_s); _s.loader.exec_module(L6)
globals().update({k: v for k, v in vars(L6).items() if not k.startswith("_")})
import organs as O, headpaint as P
_rec = L6._rec; _q = {}; new = lambda: np.zeros((H, W, 3), F)
DISC = (959.5, 494.2, 399.5)   # the hole of the large mirror in l7b_room: centre, radius
ROUND = ((37, 212, 503, 508), (582, 212, 502, 508), (1125, 212, 503, 508)); PLAQUE = ((389, 58, 901, 251), (389, 346, 901, 252), (388, 637, 903, 251)); TEETH, TONGUE, DATE = (264, 9, 1150, 926), (224, 15, 806, 1227), (322, 379, 252, 133)
def cam(z, cx, cy): return (z, 0, 0, 960 - cx * z, 540 - cy * z)   # the point cx, cy of the place in the middle of the screen
def between(a, b, e):
    """camera from a to b, (z, cx, cy); the size changes by ratios and the point one goes to stays on its line"""
    z = math.exp(math.log(a[0]) * (1 - e) + math.log(b[0]) * e); w = e if abs(math.log(b[0] / a[0])) < .05 else (1 / z - 1 / a[0]) / (1 / b[0] - 1 / a[0]); return z, a[1] + (b[1] - a[1]) * w, a[2] + (b[2] - a[2]) * w
# ---- the room with the mirror
def room(o, t, c, glass, day=0.):
    """c = (z, cx, cy); glass(o) paints the whole frame as it is seen in the mirror"""
    k = cam(*c); f = at(*k); X, Y = f(*DISC[:2]); glass(o)
    if DISC[2] * c[0] > 1250 and abs(X - 960) < 60: return
    lay(o, "l7b_room", *k, tone=1. if day <= 0 else F((1 - .02 * day, 1 + .05 * day, 1 + .14 * day))); x, y = f(287, 838); I.glow(o, x, y, 210 * c[0], GOLD, (.20 + .03 * math.sin(t * 7) * math.sin(t * 2.3)) * (1 - .6 * day))
def _noise():
    if "fog" not in _q: r = np.random.default_rng(7); n = sum(cv2.resize(cv2.GaussianBlur(r.random((h, w)).astype(F), (0, 0), 1.), (W, H), interpolation=cv2.INTER_CUBIC) * a for h, w, a in ((10, 17, .5), (24, 42, .32), (70, 124, .18))); _q["fog"] = (n - n.min()) / (n.max() - n.min())
    return _q["fog"]
sm = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))
def fog(o, x, y, grow, clear, k=.80):
    """breath on the glass: it spreads from x, y; then it goes away from the middle outwards"""
    if grow <= 0 or clear >= 1: return
    d = np.hypot(WO.X[None] - x, (WO.Y - y) * 1.15) / 420 + .55 * (_noise() - .5); m = sm((grow * 1.75 - d) / .45 + .0)
    if clear > 0: m = m * sm((np.hypot(WO.X[None] - 960, WO.Y - 540) / 420 + .5 * (_noise() - .5) - clear * 1.9 + .35) / .4)
    o += (F((.76, .82, .74)) * (.86 + .14 * _noise()[..., None]) - o) * (m * k)[..., None]
def inside(o): lay(o, "l7b_inside")
# ---- the roof at dawn, the town
def roof(o, t, c, u=0., man=1.):
    """u 0..1 = the camera goes out over the parapet: the town takes its own place"""
    lay(o, "l7b_town", 1.02 - .02 * u, 960, 540, 0, -215 * (1 - u)); k = cam(*c); f = at(*k); lay(o, "l7b_roof", *k); a = _man(); X, Y = f(1545, 1012)
    if Y - 760 * c[0] < H: shadow(o, X, Y - 15, 270 * c[0], 30 * c[0], .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], X, Y, 500 * c[0] / a[0].shape[1])
def _man():
    if "man" not in _q: _q["man"] = [np.ascontiguousarray(b[:, ::-1]) for b in _rec()]
    return _q["man"]
def town(o): lay(o, "l7b_town")
# ---- pieces
def piece(n, b, w):
    k = (n, b, round(w)); 
    if k not in _q: a = img(n)[b[1]:b[1] + b[3], b[0]:b[0] + b[2]]; q = w / b[2]; _q[k] = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC).astype(F)
    return _q[k]
def glass3(o, x, y, w, kind, k=1.): stamp(o, piece("l7round", ROUND[kind], w), x, y, k)
def plaque(o, x, y, w, kind, k=1.): stamp(o, piece("l7plaque", PLAQUE[kind], w), x, y, k)
TC = ((909, 99), (1021, 126), (1107, 174), (1170, 273), (1218, 367), (1254, 500), (1291, 655), (1323, 813)); KIND = dict(thanaya=(0,), rabaiyat=(1,), anyab=(2,), dawahik=(3,), tawahin=(4, 5, 6), nawajidh=(7,))   # from the middle outwards
TQ, TY = .52, (302, 800)   # size, middle of the upper and of the lower row
def tooth(i, side, low):
    """middle of a tooth on the screen: side 1 right, -1 left; low = in the lower row (the same row turned over)"""
    x, y = TC[i]; X = (x - TEETH[0] - TEETH[2] / 2) * TQ * side; Y = (y - TEETH[1] - TEETH[3] / 2) * TQ; return np.array([960 + X, TY[low] + Y * (-1 if low else 1)])
def _lower(a):
    """in the lower row there is no palate: inside it lie the floor of the mouth and the tongue (picture turned over, as the row is)"""
    if "tl" not in _q:
        h, w = a.shape[:2]; P_ = []
        for i, (x, y) in enumerate(TC): p = np.array([(x - TEETH[0]) * TQ, (y - TEETH[1]) * TQ]); c = np.array([w / 2, h * .92]); d = c - p; P_.append(p + d / np.hypot(*d) * (52, 48, 46, 44, 44, 50, 50, 48)[i])
        P_ = np.array(P_); P_[-1] = (P_[-1][0], h + 60); q = np.vstack([P_[::-1], np.stack([w - P_[:, 0], P_[:, 1]], 1)]); q = O.curve(q, True, 8); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); d = cv2.distanceTransform(np.uint8(np.pad(m, ((0, 80), (0, 0)), mode="edge") > 127), cv2.DIST_L2, 5)[:h]
        _q["tl"] = cv2.GaussianBlur(m, (0, 0), 1.).astype(F)[..., None] / 255; T = img("l7tongue")[TONGUE[1]:TONGUE[1] + TONGUE[3], TONGUE[0]:TONGUE[0] + TONGUE[2]][::-1]; tw = 372; T = cv2.resize(T, None, fx=tw / TONGUE[2], fy=tw / TONGUE[2] * .86, interpolation=cv2.INTER_AREA); L = np.zeros((h, w, 4), F); y0 = int(P_[0][1] + 16); n = min(h - y0, T.shape[0]); x0 = w // 2 - T.shape[1] // 2; L[y0:y0 + n, x0:x0 + T.shape[1]] = T[:n]
        floor = np.dstack([np.ones((h, w, 1), F) * F((.16, .13, .42)) * np.clip(1.15 - d / 60, .35, 1)[..., None], np.ones((h, w, 1), F)]); sh = cv2.GaussianBlur(L[..., 3], (0, 0), 7)[..., None]; floor[..., :3] *= 1 - .5 * sh; f = floor * (1 - L[..., 3:]) + L; f[..., 3:] = 1; _q["tlo"] = (f * a[..., 3:]).astype(F)
    return _q["tlo"]
def teeth(o, k, lit):
    """the two rows, 16 and 16; lit = {name: 0..1}"""
    a = piece("l7teeth", TEETH, TEETH[2] * TQ)
    if "tm" not in _q:
        h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; C = [((x - TEETH[0]) * TQ, (y - TEETH[1]) * TQ, i) for i, (x, y) in enumerate(TC)]; C += [(w - x, y, i) for x, y, i in C]; D = np.stack([(np.hypot(xx - x, yy - y)) for x, y, _ in C]); n = D.argmin(0); iv = cv2.GaussianBlur(np.uint8((a[..., 1] > .47) & (a[..., 3] > .5)) * 255, (0, 0), 1.6).astype(F) / 255; iv = cv2.GaussianBlur(cv2.morphologyEx(np.uint8(iv * 255), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), (0, 0), 1.2).astype(F) / 255 * (D.min(0) < 62); _q["tm"] = {nm: iv * np.isin(n, [j for j, c in enumerate(C) if c[2] in ix]) for nm, ix in KIND.items()}
    lo = _lower(a); b = a.copy(); any_ = max(list(lit.values()) + [0.]); b[..., :3] *= 1 - .30 * any_
    for nm, v in lit.items():
        if v > .01: m = (_q["tm"][nm] * v)[..., None]; g = np.minimum(a[..., :3] * F((.62, 1.0, 1.18)) + F((.0, .06, .10)), 1.); b[..., :3] = b[..., :3] * (1 - m) + g * m
    u = _q["tl"]; lo = lo.copy(); lo[..., :3] *= 1 - .30 * any_; b2 = b * (1 - u) + lo * u; stamp(o, b, 960, TY[0], k); stamp(o, np.ascontiguousarray(b2[::-1]).astype(F), 960, TY[1], k)
TGQ, TGY = .93, -128   # tongue from above: size, top (its root stays outside the frame)
def edge(y, side):
    """the side of the tongue at the height y of the screen"""
    a = piece("l7tongue", TONGUE, TONGUE[2] * TGQ)[int(y - TGY), :, 3]; x = np.where(a > .5)[0]; return 960 - TONGUE[2] * TGQ / 2 + (x[-1] - 14 if side > 0 else x[0] + 14)
def above(o, k, run, t=0.):
    """the tongue from above; run 0..1 = how far the light has gone along its two sides, from the root to the front"""
    a = piece("l7tongue", TONGUE, TONGUE[2] * TGQ)
    if "te" not in _q: d = cv2.distanceTransform(np.uint8(cv2.copyMakeBorder(a[..., 3], 2, 2, 2, 2, cv2.BORDER_CONSTANT) > .5), cv2.DIST_L2, 5)[2:-2, 2:-2]; h, w = d.shape; y = np.arange(h, dtype=F)[:, None]; x = abs(np.arange(w, dtype=F)[None] - w / 2); _q["te"] = np.exp(-((d - 16) / 26) ** 2) * a[..., 3] * np.clip((h - 95 - y) / 60, 0, 1) * np.clip((x - 40) / 60, 0, 1), y
    b = a; m, y = _q["te"]
    if run > .01: m = m * np.clip((run * (a.shape[0] - 60) - y) / 90, 0, 1); m = m[..., None] * (.86 + .08 * math.sin(t * 2.4)); b = a.copy(); b[..., :3] = b[..., :3] * (1 - m) + (GOLD * .55 + b[..., :3] * .55) * m * a[..., 3:]
    stamp(o, b.astype(F), 960, TGY + a.shape[0] / 2, k)
def date(view, x, y, w, th, k):
    """the date that is swallowed, at x, y of the painting of the head; w = its length there"""
    a = img("l7date")[DATE[1] - 6:DATE[1] + DATE[3] + 6, DATE[0] - 6:DATE[0] + DATE[2] + 6]; q = w * view.k / DATE[2]; (X, Y), = view.px((x, y)); n = int(a.shape[1] * q * 1.1) + 4; h, w_ = a.shape[:2]; c, s = math.cos(th) * q, math.sin(th) * q; a = cv2.GaussianBlur(a, (0, 0), max(.3, .4 / q)); m = cv2.warpAffine(a, F([[c, -s, n / 2 - c * w_ / 2 + s * h / 2], [s, c, n / 2 - s * w_ / 2 - c * h / 2]]), (n, n), flags=cv2.INTER_LINEAR); stamp(view.o, (m * k).astype(F), X, Y)
def lens(o, x, y, w, k, fn):
    """a small round mirror; fn(c) paints what is seen in it, on a square of its size"""
    if k <= .01: return
    n = int(w * .84); c = np.zeros((n, n, 3), F); b = img("l7b_inside"); c[:] = cv2.resize(b[200:880, 620:1300], (n, n), interpolation=cv2.INTER_AREA); fn(c); r = np.hypot(np.arange(n)[None] - n / 2 + .5, np.arange(n)[:, None] - n / 2 + .5); m = np.clip(n / 2 - 1 - r, 0, 1).astype(F)[..., None]; glass3(o, x, y, w, 1, k); m = m * np.clip((w * .405 - r) + .5, 0, 1).astype(F)[..., None]; stamp(o, np.dstack([c * m, m]).astype(F), x, y, k)
