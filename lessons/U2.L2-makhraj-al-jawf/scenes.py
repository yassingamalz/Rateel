"""Places and pieces of U2.L2. The helpers of the unit come from U2.L1 (valley, head, doves, slab, ribbon, hollow ...)."""
import importlib.util as _u, os
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l9scenes", os.path.join(_d, "../U2.L1-al-makharij-al-khamsa/scenes.py")); L9 = _u.module_from_spec(_s); _s.loader.exec_module(L9)
globals().update({k: v for k, v in vars(L9).items() if not k.startswith("_")}); _rec = L9._rec
# ---- the places of this lesson (ChatGPT: tools/u2l2bg.list, u2l2.list): the same valley in the evening, down at the water
_bk = {}
def kept(o, key, fn):
    """a still background, painted once"""
    if key not in _bk:
        while len(_bk) > 6: _bk.pop(next(iter(_bk)))
        c = new(); fn(c); _bk[key] = c.copy()
    o[:] = _bk[key]
def evening(o, t, n=0., up=0):
    """the evening sky; n 0..1 = how far the night has come; up = how much its light stands higher, over the hills of the valley"""
    kept(o, ("sky", round(n, 2), up), lambda c: lay(c, "l10b_sky", 1.04, 960, 540, 0, 20 - up, tone=(1 - .38 * n) * F((1, 1, 1)) + F((.10, .02, -.10)) * n)); n > .01 and stars(o, t, n)
def valley10(o, t, c=(1., 960, 540), n=0.): evening(o, t, n, 430); lay(o, "l9b_valley", *cam(*c), tone=(1 - .3 * n) * F((.92, 1.0, 1.16)))   # the valley of U2.L1 in the light of the evening
def _bank4(n, jars):
    k = ("bank", round(n, 2), jars)
    if k not in _bk: a = img("l10b_bank").astype(F); a = a if jars else np.concatenate([a[:, :1400], a[:, 880:1400][:, ::-1]], 1); b = a * np.append((1 - .3 * n) * F((1, 1, 1)), 1.).astype(F); _bk[k] = b
    return _bk[k]
def bank(o, t, n=0., jars=False):
    """the bank of the channel; without the jars where the channel stands before them"""
    evening(o, t, n); a = _bank4(n, jars)[540:]; v = o[540:]; v *= 1 - a[..., 3:]; v += a[..., :3]
def hollow10(o): lay(o, "l10b_hollow")
def basin(o): lay(o, "l10b_basin")
def arbour(o, t, n=.7): evening(o, t, n); lay(o, "l10b_arbour", tone=(1 - .22 * n) * F((1, 1, 1))); a = [np.ascontiguousarray(b[:, ::-1]) for b in _rec()]; shadow(o, 1585, 872, 190, 20, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], 1580, 886, 370 / a[0].shape[1])
# ---- the covered channel, cut open: roof = palate, bed = floor of the mouth, stone = tongue, the two stones at the left = lips. Water runs from right to left like the voice
ROOF, BED, STONE, LIPS10, SLAB10 = (192, 293, 1728, 143), (192, 663, 1728, 94), (132, 332, 1656, 440), ((346, 114, 1217, 309), (344, 690, 1224, 298)), ((459, 73, 1003, 279), (459, 401, 1003, 280), (459, 732, 1003, 280))
RT, BB, EXIT = 470., 800., 300.   # under the roof, top of the bed, middle of the lips
# shape of the way: height of the stone, where its top is, how wide the hump, how far each lip comes in
SHAPES = dict(alif=(74., 1000., 560., 0.), yaa=(212., 940., 300., 0.), waa=(212., 1400., 270., 76.), yal=(302., 940., 300., 0.), wawl=(262., 1400., 270., 141.))
mixs = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
XS = np.arange(W, dtype=np.float64)
def _hump(s):
    h, c, w, _ = s; d = (XS - c) / np.where(XS < c, w * 1.25, w); b = np.exp(-np.abs(d) ** 2.2 * 1.6); z = np.clip((XS - 432) / 330, 0, 1), np.clip((1858 - XS) / 330, 0, 1); base = 60. * np.sin(z[0] * math.pi / 2) ** .8 * np.sin(z[1] * math.pi / 2) ** .8; b = b * np.sin(np.clip((XS - 432) / 160, 0, 1) * math.pi / 2); return base + np.maximum(0, h - base) * b * (base > 0)
def _bounds(s): e = s[3] * np.exp(-(np.maximum(XS - EXIT, 0) / 105) ** 2); return RT + e, np.minimum(BB - _hump(s), BB - e)
Y0D, Y1D = 440, 830   # the rows of the water
_dk = {}
def _stone(): im = img("l10stone")[STONE[1]:STONE[1] + STONE[3], STONE[0]:STONE[0] + STONE[2]].astype(F); return im, np.array([(im[:, j, 3] > .5).sum() for j in range(im.shape[1])], float)
def duct(o, t, s, k=1.):
    """the channel in the shape s (SHAPES, or two of them mixed) at the time t"""
    up, lo = _bounds(s); y = np.arange(Y0D, Y1D, dtype=F)[:, None]
    g = np.clip((XS - 150) / 130., 0, 1); g = g * g * (3 - 2 * g); up = up * g + (RT + 34 + 2.5 * np.sin(XS / 34 - t * 2.2)) * (1 - g); lo = lo * g + BB * (1 - g)   # outside the lips the channel goes on under the open sky, full to the edge
    uf, lf = F(up), F(lo); d = np.maximum(lf - uf, 6.); m = np.clip(y - uf + .5, 0, 1) * np.clip(lf - y + .5, 0, 1); v = np.clip((y - uf) / d, 0, 1)
    w = F((.30, .33, .06)) * (1 - v[..., None] * .45) + F((.12, .14, .05)); fi = np.cumsum(d[::-1])[::-1] / 300.   # the same water passes everywhere: where the way is narrow it runs faster
    z = np.zeros_like(m)
    for i, f in enumerate(np.linspace(.09, .91, 8)):
        L_ = 330. + 47 * (i % 3); ph = ((fi - 300. * t + i * 137) % L_) / L_; q = np.clip(np.sin(math.pi * np.clip((ph - .12) / .62, 0, 1)), 0, 1) ** .8; yy = uf + d * f + 3 * np.sin(XS / 90 + t * 1.6 + i); a_, b_ = max(0, int(yy.min()) - Y0D - 14), min(len(y), int(yy.max()) - Y0D + 15); z[a_:b_] = np.maximum(z[a_:b_], F(np.exp(-((y[a_:b_] - F(yy)) / F(1.6 + d / 190)) ** 2) * F(q) * (.50 - .12 * (i % 2))))
    w += (F(CREAM) * .92 - w) * z[..., None]; a = np.dstack([w * m[..., None], m]).astype(F)
    if "st" not in _dk: _dk["st"] = _stone()
    im, hs = _dk["st"]; pk = int(hs.argmax()); H_ = _hump(s); xl, xr = 432., 1858.; c_ = min(max(s[1], xl + 80), xr - 80); u = np.where(XS < c_, pk * (XS - xl) / (c_ - xl), pk + (len(hs) - 1 - pk) * (XS - c_) / (xr - c_)); ok = H_ > 1.5; hu = np.maximum(np.interp(u, np.arange(len(hs)), hs), 8.)
    st = cv2.remap(im, np.repeat(np.where(ok, u, -9)[None], len(y), 0).astype(F), (STONE[3] - (BB - y) * F(hu / np.maximum(H_, 4.))).astype(F), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); a = a * (1 - st[..., 3:]) + st * F((.93, .93, .96, 1))
    q = o[Y0D:Y1D]; q *= 1 - a[..., 3:] * k; q += a[..., :3] * k
    r = piece("l10canal", ROOF, W - 300); stamp(o, r, 300 + r.shape[1] / 2, RT - r.shape[0] / 2 + 4, k); b = piece("l10canal", BED, W - 300); stamp(o, b, 300 + b.shape[1] / 2, BB + b.shape[0] / 2 - 5, k)
    top = F(np.exp(-((y - uf - 2) / 2.2) ** 2) * (1 - g)[None])[..., None] * .55 * k; q += (F(CREAM) - q) * top   # the light on the open water
    b2 = b[:, :int(b.shape[1] * 2 / 9)]; stamp(o, b2, 302 - b2.shape[1] / 2, BB + b.shape[0] / 2 - 5, k)
    lu, ll = piece("l10lips", LIPS10[0], 230), piece("l10lips", LIPS10[1], 230); e = s[3]; h0 = lu.shape[0]; lu, ll = [cv2.resize(p_, (p_.shape[1], max(8, int(h0 + 46 + e))), interpolation=cv2.INTER_CUBIC) for p_ in (lu, ll)]; stamp(o, lu, EXIT - 14 - .3 * e, RT + e + 5 - lu.shape[0] / 2, k); stamp(o, ll, EXIT - 14 - .3 * e, BB - e - 5 + ll.shape[0] / 2, k)   # they stay fastened to roof and bed, come near and forward
def new4(): return np.zeros((H, W, 4), F)
def over4(a, p, x, y):
    h, w = p.shape[:2]; M_ = F([[1, 0, x - w / 2], [0, 1, y - h / 2]]); q = cv2.warpAffine(p.astype(F), M_, (W, H), flags=cv2.INTER_LINEAR); a[:] = a * (1 - q[..., 3:]) + q
def small_duct(o, t, s, x, y, w, k=1.):
    """the same channel small, beside the head, on what is behind it"""
    q = w / 1740.; bw, bh = int(1740 * q), int(630 * q); X0, Y0 = int(x - bw / 2), int(y - bh / 2); bg = cv2.resize(o[Y0:Y0 + bh, X0:X0 + bw], (1740, 630)); a = new(); a[300:930, 180:] = bg; duct(a, t, s); c = cv2.resize(a[300:930, 180:], (bw, bh), interpolation=cv2.INTER_AREA)
    f = (np.clip((bw - np.arange(bw)) / 40., 0, 1) * np.clip(np.arange(bw) / 20., 0, 1)).astype(F)[None, :, None] * k; v = o[Y0:Y0 + bh, X0:X0 + bw]; v += (c - v) * f
def tray(o, x, y, w, kind, k=1.): stamp(o, piece("l10slab", SLAB10[kind], w), x, y, k)
