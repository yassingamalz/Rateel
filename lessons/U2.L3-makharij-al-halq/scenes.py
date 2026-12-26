"""Places and pieces of U2.L3. The helpers of the unit come from U2.L2 (and through it U2.L1: valley, head, doves, lamp, stream ...)."""
import importlib.util as _u, os
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l10scenes", os.path.join(_d, "../U2.L2-makhraj-al-jawf/scenes.py")); L10 = _u.module_from_spec(_s); _s.loader.exec_module(L10)
globals().update({k: v for k, v in vars(L10).items() if not k.startswith("_")}); _rec = L10._rec
# the three places of the throat on the painted head (pixels of the painting; book pp. 98-100): the folds, the tip of the epiglottis with the back wall, the back of the tongue with the end of the soft palate
AT = dict(aqsa=(1174, 849), wasat=(1272, 622), adna=(1246, 424)); FX, FY, FR = 350, 800, 178   # the folds seen from above, beside the head
def place_light(o, n, k, t=0., x=HX, y=HY, s=HS, r=100.): k > .01 and lamp(o, *px_(AT[n], x, y, s), r * s / 5.5 * (1 + .05 * math.sin(t * 3)), k)
def folds_view(o, p, t, k=1., x=FX, y=FY, r=FR):
    if k > .01: P.folds_top(o, x, y, r, p, t, k); I.ring(o, x, y, r * 1.02, r * 1.02, GOLD, .9 * k, 5)
# ---- the places of this lesson (ChatGPT: tools/u2l3bg.list, u2l3.list): the well of the valley just after sunrise, and its inside
BUCKET, LAMPS, TRAYS = (535, 10, 427, 818), ((237, 283, 409, 380), (1029, 212, 409, 451)), ((465, 21, 750, 278), (464, 325, 751, 278), (464, 630, 751, 279))
_bk = L10._bk
def dawn(o, t, up=0): kept(o, ("dawn", up), lambda c: lay(c, "l11b_dawn", 1.06, 960, 540, 0, -up))
def well_top(o, t, c=(1., 960, 540)): dawn(o, t, 380); lay(o, "l11b_topcut", *cam(*c))
def rim(o): lay(o, "l11b_rim")
def shade(o, t): dawn(o, t, 300); lay(o, "l11b_shade"); a = [np.ascontiguousarray(b[:, ::-1]) for b in _rec()]; shadow(o, 1085, 893, 170, 18, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], 1085, 905, 360 / a[0].shape[1])
# the inside: three floors, one 1080 px under the other, and the water just under the lowest. y of the shaft: 0 = top of the highest floor
PITCH, RINGY, SILL, NX = 1080, 828, 826, (1491, 422); FLOORY = dict(adna=0, wasat=PITCH, aqsa=2 * PITCH); SHAFT_H = 2 * PITCH + 422 + 1080
def shaft():
    if "shaft" not in _bk:
        a = img("l11b_floor"); b = img("l11b_bottom"); s = np.zeros((SHAFT_H, W, 3), F)
        for i in (0, 1, 2): y = i * PITCH; n = min(1080, SHAFT_H - y); s[y:y + n] = a[:n]
        for i in (1, 2):   # the joins, on the plain wall between two floors
            y = i * PITCH; d = (s[y] - s[y - 1])[None]; d = cv2.GaussianBlur(d, (0, 0), 20); r = np.linspace(.5, 0, 200)[:, None, None].astype(F); s[y - 160:y] += d * np.linspace(0, .5, 160)[:, None, None].astype(F); s[y:y + 200] -= d * r
        y = 2 * PITCH + 422; r = np.clip((np.arange(1080) - 500) / 70., 0, 1)[:, None, None].astype(F); base = np.concatenate([s[y:3 * PITCH], np.repeat(s[3 * PITCH - 1:3 * PITCH], SHAFT_H - 3 * PITCH, 0)]); s[y:] = base * (1 - r) + b * r
        _bk["shaft"] = s
    return _bk["shaft"]
def inside_well(o, y):
    """the camera in the shaft, its upper edge at y (0 .. 2 * PITCH + 90)"""
    s = shaft(); o[:] = cv2.warpAffine(s[max(0, int(y) - 2):int(y) + 1084], F([[1, 0, 0], [0, 1, max(0, int(y) - 2) - y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def section(o, x, y0, w, k=1.):
    """the whole well small, cut open: middle x, upper edge y0, w wide; returns the function place(px, py) of the shaft -> screen"""
    q = w / W; h = int(3420 * q); key = ("sec", round(w))
    if key not in _bk:
        a = cv2.resize(shaft()[:3420], (int(w), h), interpolation=cv2.INTER_AREA); X_ = np.arange(int(w)); e = np.clip(np.minimum(X_, X_[::-1]) / 5., 0, 1); m = np.repeat(e[None], h, 0) * np.clip(np.arange(h) / 90., 0, 1)[:, None]; m = m.astype(F)[..., None]; a = np.dstack([a * m, m]).astype(F)
        st = cv2.rotate(img("l11b_floor")[838:884, 640:1280], cv2.ROTATE_90_CLOCKWISE); b = max(14, int(w * .045)); st = cv2.resize(st, (b, int(640 * b / 46)), interpolation=cv2.INTER_AREA); st = np.tile(st, (h // st.shape[0] + 1, 1, 1))[:h] * .82; g = np.clip(np.arange(h) / 40., 0, 1)[:, None, None].astype(F)   # the wall of the well cut open: its own painted stones
        c = np.zeros((h, int(w) + 2 * b, 4), F); c[:, b:-b] = a; c[:, :b] = np.dstack([st * g, np.repeat(g, b, 1)]); c[:, -b:] = np.dstack([st[:, ::-1] * g, np.repeat(g, b, 1)]); _bk[key] = c
    stamp(o, _bk[key], x, y0 + h / 2, k); return lambda px, py: (x + (px - 960) * q, y0 + py * q)
def bucket(o, x, y, w, rope=0., k=1.):
    """its foot at y; the rope goes up to rope"""
    a = piece("l11bucket", BUCKET, w); top = y - a.shape[0]
    if rope < top: r = a[4:int(a.shape[0] * .16), :]; c = r[:, int(w * .45):int(w * .57)]; n = c.shape[0]; yy = top + 6; m = int(math.ceil((yy - rope) / n)); [stamp(o, c, x - w / 2 + w * .51, yy - n * (i + .5) + i, k) for i in range(m)]
    stamp(o, a, x, y - a.shape[0] / 2, k)
def oil_lamp(o, x, y, w, breath, t=0., k=1.):
    a = piece("l11lamps", LAMPS[breath], w); breath or I.glow(o, x, y - a.shape[0] * .75, w * (.85 + .04 * math.sin(t * 7)), GOLD, .5 * k); stamp(o, a, x, y - a.shape[0] / 2, k)
def folds_at_rest(v, t=0., voice=0.): p = O.act([(0, "rest", 1)], t, [(1e5, 1e5 + 1)]); p["folds"] = v; p["voice"] = voice; return p
def tray11(o, x, y, w, kind, k=1.): stamp(o, piece("l11trays", TRAYS[kind], w), x, y, k)
