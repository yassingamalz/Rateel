"""The shared sign of the khayshum: a head cut in half, looking left, so that the way of the sound is seen.
Anatomy traced from the app's own picture (branch lesson-production, src/assets/images/guided/illustrations/khayshum-head.webp).
The tip of the tongue closes the mouth on the gum of the upper teeth (the place of the noon); the sound rises from the throat,
passes behind the soft palate, fills the cavity of the nose and comes out of the nostril as the three golden threads."""
import cv2, math, numpy as np, world as WD
F = np.float32; W, H = WD.W, WD.H; hx = WD.hx; ez = WD.ez; TIP = (529, 326); SS = 3
def curve(p, closed=False, n=14):
    p = np.asarray(p, float); k = len(p); q = p if closed else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(k if closed else k - 1):
        a, b, c, d = (q[i - 1], q[i], q[(i + 1) % k], q[(i + 2) % k]) if closed else q[i:i + 4]
        for u in np.arange(n) / n: o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(o if closed else o + [q[-2]])
FACE = [(47, 680), (75, 612), (95, 545), (98, 482), (80, 420), (48, 360), (24, 300), (18, 240), (28, 172), (60, 106), (112, 55), (180, 27), (257, 20), (330, 32), (398, 70), (444, 122), (466, 170), (474, 206), (470, 234), (488, 266), (516, 303), (529, 325), (519, 343), (493, 351), (486, 364), (493, 382), (494, 396), (481, 407), (491, 420), (489, 436), (475, 449), (476, 474), (485, 495), (476, 519), (450, 533), (402, 533), (364, 537), (343, 558), (338, 590), (324, 625), (316, 680)]
CAV = [(513, 337), (504, 318), (484, 284), (458, 252), (428, 232), (390, 226), (350, 230), (326, 244), (312, 266), (292, 286), (262, 300), (242, 320), (234, 352), (232, 392), (254, 398), (258, 378), (276, 352), (308, 337), (350, 331), (400, 330), (446, 333), (480, 342), (498, 344)]   # nose down to the soft palate
THROAT = [(234, 380), (231, 440), (229, 500), (216, 575), (176, 690), (262, 690), (292, 610), (300, 566), (286, 520), (276, 480), (274, 430), (262, 402), (254, 380)]
MOUTH = [(262, 402), (282, 386), (302, 367), (342, 354), (392, 353), (430, 364), (450, 374), (462, 392), (466, 408), (460, 426), (444, 440), (424, 452), (400, 480), (350, 505), (288, 508), (275, 470), (272, 430)]
PALATE = [(262, 402), (257, 392), (262, 372), (280, 352), (310, 338), (352, 332), (400, 331), (446, 334), (474, 343), (482, 360), (478, 380), (466, 386), (450, 374), (430, 364), (392, 353), (342, 354), (302, 367), (282, 386), (270, 404)]
TONGUE = [(287, 512), (276, 474), (277, 440), (290, 413), (320, 396), (362, 387), (402, 378), (432, 369), (447, 371), (452, 382), (444, 396), (430, 412), (424, 438), (404, 474), (356, 502)]
UP, LOW = [(459, 380), (478, 378), (476, 395), (470, 409), (465, 400)], [(461, 434), (478, 434), (476, 420), (470, 412), (464, 420)]   # straight sides
WAY = [(222, 660), (252, 575), (254, 500), (250, 430), (246, 370), (262, 326), (306, 300), (352, 280), (404, 276), (452, 290), (488, 316), (512, 342), (556, 352)]
FLESH, DARK, SHADE, ROSE, ROSEL, CREAM, AMB, AMBL = map(hx, ("#1E6A50", "#0B2C21", "#175640", "#B9655A", "#D88A78", "#F6EBCB", "#B8752A", "#EBAA44"))
_C = {}
def _static(S, gold):
    if S in _C: return _C[S]
    w, h = int(590 * S), int(690 * S); z = S * SS; M = lambda p, c=True, n=14: curve(p, c, n) * [-z, z] + [570 * z, 0]
    img = np.zeros((h * SS, w * SS, 4), np.uint8)
    def fill(p, col, clip=None, n=14):
        m = np.zeros(img.shape[:2], np.uint8); cv2.fillPoly(m, [np.round(M(p, True, n)).astype(np.int32)], 255); m = m if clip is None else m & clip; img[m > 0] = (*[float(v) * 255 for v in col], 255); return m
    def line(p, col, wd, c=False): cv2.polylines(img, [np.round(M(p, c)).astype(np.int32)], c, (*[float(v) * 255 for v in col], 255), max(1, round(wd * z)), cv2.LINE_AA)
    f = fill(FACE, FLESH); sh = np.zeros_like(f); cv2.fillPoly(sh, [np.round(M(FACE) - [62 * z, 4 * z]).astype(np.int32)], 255); b = (f > 0) & (sh == 0); b[:, :int(320 * z)] = 0; img[b] = (*[float(v) * 255 for v in SHADE], 255)
    fill(THROAT, DARK, f); fill(MOUTH, DARK, f); fill(CAV, AMB, f); fill(PALATE, FLESH); fill(TONGUE, ROSE)
    line([(300, 432), (322, 412), (364, 401), (404, 391), (434, 381)], ROSEL, 5); fill(UP, CREAM, None, 1); fill(LOW, CREAM, None, 1)
    line(PALATE, gold, 3.2, True); line(TONGUE, hx("#8C463E"), 2.4, True); line(CAV[:14], gold, 3.4); line([(234, 380), (231, 440), (229, 500), (216, 575), (176, 690)], gold, 3.4); line([(288, 512), (300, 566), (292, 610), (262, 690)], gold, 3.4); line(FACE, gold, 7.5)
    a = img.astype(F) / 255; a[..., :3] *= a[..., 3:]; a = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA); a *= np.clip((h - np.arange(h, dtype=F)) / (110 * S), 0, 1)[:, None, None]
    c = np.zeros(img.shape[:2], np.uint8); cv2.fillPoly(c, [np.round(M(CAV)).astype(np.int32)], 255); c = cv2.resize(c.astype(F) / 255, (w, h), interpolation=cv2.INTER_AREA)
    _C[S] = a, c; return _C[S]
def _ribbon(p, wd): d = np.gradient(p, axis=0); n = np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-6; o = np.stack([-d[:, 1], d[:, 0]], 1) / n * wd[:, None]; return np.vstack([p + o, (p - o)[::-1]])
def head(out, L, x, y, t, k=1., lit=1., grow=1., reach=None, S=.98, name="head"):
    """x, y = tip of the nose. lit 0..1 = the cavity shines; grow 0..1 = how far the sound has come, from the throat to the end;
    reach = (x, y) where the threads end outside, None = they stop inside the nose"""
    if k <= .01: return
    a, c = _static(S, L.GOLD); h, w = a.shape[:2]; x0, y0 = int(x - (570 - TIP[0]) * S), int(y - TIP[1] * S)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h); s = np.s_[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; o = out[Y0:Y1, X0:X1]
    L.glow(out, x + 130 * S, y - 40 * S, 200 * S, 120 * S, .32 * lit * k)
    A = a[s][..., 3:] * k; o[..., :3] = o[..., :3] * (1 - A) + a[s][..., :3] * k
    if o.shape[2] == 4: o[..., 3:] = o[..., 3:] * (1 - A) + A
    m = c[s][..., None] * k * lit * .8; o[..., :3] = o[..., :3] * (1 - m) + AMBL * m
    if L.PROBE is not None and k > .4: q = np.zeros((H, W), F); q[Y0:Y1, X0:X1] = a[s][..., 3] > .5; L.probe(name, mask=q)
    if grow <= .01: return
    p = curve(WAY if reach else WAY[:-2], n=16); p = (p - TIP) * [-S, S] + [x, y]
    if reach is not None:
        e = p[-1]; d = np.array(reach, float) - e; v = np.linspace(0, 1, 70)[1:, None]; p = np.vstack([p, e + d * v + np.array([0, 26.]) * np.sin(np.pi * v) * (1 - v)])
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; n = 240; u = np.linspace(0, d[-1] * min(1., grow), n); p = np.stack([np.interp(u, d, p[:, i]) for i in (0, 1)], 1)
    g = np.gradient(p, axis=0); nn = np.stack([-g[:, 1], g[:, 0]], 1) / (np.hypot(g[:, 0], g[:, 1])[:, None] + 1e-6); out_ = np.clip((x + 20 - p[:, 0]) / 160, 0, 1); end = np.clip((u[-1] - u) / 60, 0, 1) ** .7 * np.clip(u / 60, 0, 1)
    for j in (-1, 0, 1):
        q = j * (7 * S + 12 * out_) + (2.5 + 9 * out_) * np.sin(u / 62 - t * 3.4 + j * .9); r = _ribbon(p + nn * (q * (.35 + .65 * end))[:, None], (2.3 + 1.6 * out_) * end + .2); z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [np.round(r * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        L.paint(out, z.astype(F) / 255, hx("#FFE59A") * (1 - out_.mean() * .3) + L.GOLD * out_.mean() * .3 if j == 0 else L.GOLD, k * (1. if j == 0 else .85))
