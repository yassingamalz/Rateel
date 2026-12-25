"""The introduction, whole. film.py times | still 12 30.5 .. | render <k> <n> [parts] | assemble [parts]      (film.sh does it all)"""
import sys; A_ = sys.argv[1:]; sys.argv = ["story.py"]
from story import *
import subprocess, re
ez = WO.ez; cl = lambda x: min(1., max(0., x)); win = lambda t, a, b, d0=.5, d1=.45: ez((t - a) / d0) * (1 - ez((t - b) / d1))
AL = json.load(open("align.json")); bare = lambda w: re.sub("[\u064b-\u0652«».،:؟]", "", w)
# ---- the clock. Every island has its own sentence: its name and its little event come when they are said
# only «wa-rattili l-qur'ana tartila» (owner), from the very beginning of its first letter: 2.03 s, read on the spectrogram; the clock starts OFF seconds before 0
R0, RA, RB = 1.4, 2.03, 7.35; T0 = {}; END = {}; OFF = 2.4; AU = [(R0, "audio/husary-073004.mp3", "voice", (RA, RB))]; R1 = R0 + RB - RA
def nar(s, t): T0[s] = t; AU.append((t, f"audio/orus-{s}-n.wav", "voice", None)); END[s] = t + AL[f"orus-{s}-n"]["dur"]; return END[s]
def at(s, w, d=0.): return T0[s] + d + next(a for v, a, b in AL[f"orus-{s}-n"]["words"] if bare(v) == w)
e_ = nar("s02", R1 + 1.6); LOGO = at("s02", "رتل", .1); FLY = at("s02", "هنا", -.1); LAND = at("s02", "نتعلم", .35)
KEY = ("بالحروف", "المخارج", "الصفات", "الأخطاء", "أحكام", "المدود", "الحركات", "أبحاث", "الوقف", "الهمزات", "رسم", "حفظ"); HOLD = {5: .4, 6: .3, 7: .3, 8: .5, 9: .5, 10: .6, 11: .9}; ARR = {0: LAND}; HOP = 1.5
for i in range(1, 13): e_ = nar(f"k{i:02d}", e_ + .85 + HOLD.get(i - 1, 0)); ARR[i] = at(f"k{i:02d}", KEY[i - 1], -.1)
e6 = nar("s06", e_ + 2.4); B0, B1 = T0["s06"] - .5, e6 + .5
e7 = nar("s07", e6 + 1.6); e8 = nar("s08", e7 + 1.3); GO = T0["s08"] - 1.2; UP = e8 + 1.0; TOTAL = e8 + 4.95
ACT = {0: LAND + .1, 1: T0["k01"] + .5, 2: at("k02", "يخرج", -.5), 3: at("k03", "ما", -.1), 4: at("k04", "نصلحها", -1.85), 7: ARR[7], 8: ARR[8], 9: at("k09", "نقف", -1.75), 11: at("k11", "كيف", -.1), 12: ARR[12] + .2}; ACT[13] = T0["s08"] - .75; GO13 = at("s08", "بسم", -.1) - ACT[13]; GO9 = at("k09", "نبدأ", -.35) - ACT[9]
SHOW, HIDE, LONG, HOPS = at("k05", "تظهر"), at("k05", "تختفي"), at("k06", "نطيل", -.1), at("k10", "الهمزات")
M0, M1 = R1 + .95, LOGO - .1   # the verse stays a second after the recitation, then it becomes the logo
bed = lambda f, v: [(k * 38., f"audio/{f}.wav", v, (0, min(40, TOTAL - k * 38.))) for k in range(int(TOTAL // 38) + 1)]; ch = lambda t, v=".30": (t, "audio/chime.wav", v, None); sw = lambda t, v=".55": (t, "audio/swish.wav", v, None)
part = lambda f, v, a, b: [(t0, f"audio/{f}.wav", v, (0, min(45, b - t0) if b - t0 > .5 else .5)) for t0 in np.arange(a, b, 44.7)]
AU += part("night", "1.6", -OFF, TOTAL) + part("water", ".8", -OFF, TOTAL) + part("birds", ".35", -OFF, FLY) + part("birds", ".75", FLY, TOTAL) + [(t0, "audio/bird.wav", v, None) for t0, v in ((LAND + .4, ".8"), (ARR[3] + .2, ".8"), (ARR[5] - .4, ".55"), (ARR[10] + .3, ".6"), (GO + 1., ".7"))] + [sw(ARR[i] - HOP + .1, ".12") for i in range(1, 13)] + [sw(M0, ".45"), ch(M1, ".6"), sw(FLY, ".5"), sw(B0, ".4"), sw(GO, ".45"), sw(UP, ".45"), ch(UP + 1.3, ".6")]   # the owner: only two soft bells (the logo), the birds are heard
# ---- the sounds of things (owner, 2026-12-24): the way of stones, the island that opens, what happens on it; always under the voice
fx = lambda t, n, v, b=None: (t, f"audio/sfx/{n}.wav", f"{v}", (0, b) if b else None)
LEAPS = [(75.75, 2600, 1990, 1, 1.), (76.75, 3700, 2000, -1, .9)] + [(B1 + d_, x, y, s_, k) for d_, x, y, s_, k in ((.3, 2650, 1065, -1, 1.), (1.5, 1420, 1990, 1, 1.05), (1.85, 1130, 2010, 1, .8), (3.3, 3700, 2000, -1, 1.1), (4.6, 2050, 1060, 1, .95), (5.6, 2560, 1995, -1, 1.), (5.95, 2860, 2015, -1, .75), (7.0, 1450, 2000, 1, 1.05))]
# ---- the camera
SEA = (3120, 1950, 1.5); ALL = (2550, 1410, .355); CAM = [(-1, .1, SEA), (FLY - .1, 2.2, on(0, 1.0, 0, 45))] + [(ARR[i] - HOP, HOP + .15, on(i, .88 if i == 2 else 1.0 if i in (3, 5) else 1.08, 0, 40 if i not in (2, 12) else -30)) for i in range(1, 13)] + [(B0 - 1.6, 3., ALL), (GO, 2.2, on(0, 1.0, 0, 45)), (at("s08", "نبدأ"), 2.4, on(0, 1.5, 0, 25))]
def cam(t):
    c = CAM[0][2]
    for t0, d, q in CAM[1:]:
        e = ez((t - t0) / d)
        if e > 0: z = math.exp(math.log(c[2]) * (1 - e) + math.log(q[2]) * e); w = e if abs(z / c[2] - 1) < .2 and abs(q[2] / c[2] - 1) < .2 else (1 / z - 1 / c[2]) / (1 / q[2] - 1 / c[2]); c = (c[0] * (1 - w) + q[0] * w, c[1] * (1 - w) + q[1] * w, z)
    k = 1 - ez((t - FLY) / 2); return c[0] + 9 * t * k, c[1] - 5 * t * k, c[2] * (1 + .008 * math.sin(t * .35))
def light(t):
    p = -.3 + .15 * ez((t - LAND + 1.1) / 1.) + .15 * cl((t - LAND + .2) / .9); p += .14 * ez((t - ARR[1] + HOP + .3) / .6)
    for i in range(1, 13): p += (1.0 if i < 12 else .98) * ez((t - ARR[i] + HOP) / (HOP + .1))
    return p
def when(p):   # the second at which the light has come to p
    a, b = 0., ARR[12] + 1
    for _ in range(40): m = (a + b) / 2; a, b = (m, b) if light(m) < p else (a, m)
    return a
for j in range(12):   # a soft step on the stones when they light up (the long ways: one stone in two)
    n_ = len(M.stones[j]); q_ = 2 if n_ > 8 else 1
    for k in range(0, n_, q_): AU.append(fx(when(j + .14 + .72 * (k + .3) / n_) - .02, f"step{(j + k // q_) % 4 + 1}", ".42")); k % 2 == 0 and AU.append(fx(when(j + .14 + .72 * (k + .3) / n_), "drop", ".10"))
for i in range(13): AU += [fx(ARR[i] - .30, "air", ".50"), fx(ARR[i] - .1, "leaves", ".26")]
AU += [fx(ACT[0] + .15, "wings", ".34"), fx(ACT[1] + .7, "quill", ".55", 1.55), fx(ARR[2] - .5, "fall", ".40"), fx(ACT[2], "bubbles", ".30"), fx(ACT[2] + .9, "bubbles", ".26"), fx(ACT[3], "leaves", ".45"), fx(ACT[4] + 1.66, "slide", ".30"), fx(ACT[4] + 2.26, "stone", ".75"),
    fx(SHOW, "drop", ".40"), fx(HIDE + .1, "bubbles", ".45"), fx(ARR[6] - .3, "wind", ".50"), fx(LONG - .2, "wind", ".35"), fx(ACT[9] + .5, "latch", ".22")] + [fx(ACT[7] + d_ + .5 * k, "stone", v) for d_ in (.05, .4, .75) for k, v in ((1, ".50"), (2, ".25"))] + [fx(ACT[8] + .3 + .28 * k, "flame", ".50") for k in range(5)] + [fx(HOPS + .5 * k, "stone", v) for k, v in ((1, ".50"), (2, ".26"), (3, ".13"))]
AU += [fx(ACT[9] + math.pi / 7 * k, f"step{k % 4 + 1}", ".50") for k in range(2, 6)] + [fx(ACT[9] + GO9 + math.pi / 7 * k, f"step{k % 4 + 1}", ".45") for k in range(1, 4)]
AU += [fx(ARR[11] - .15, "page", ".55"), fx(ACT[11] + .3, "quill", ".45", 2.7), fx(ARR[12] - .4, "wind", ".40")] + [fx(ACT[13] + math.pi / 7 * k, f"step{k % 4 + 1}", ".50") for k in range(1, 5)] + [fx(ACT[13] + GO13 - .05, "latch", ".40"), fx(ACT[13] + GO13, "door", ".50")]
AU += [fx(t0 + d_, f"fish{(j + (d_ > 0)) % 3 + 1}", round((.30 if d_ == 0 else .50) * k, 2)) for j, (t0, x, y, s_, k) in enumerate(LEAPS) for d_ in (0., 1.0)]
# ---- the narrator is never lost (owner, 2026-12-25): the surroundings at half, as in the lessons, and lower still while somebody speaks. Only the sound: the pictures do not change
AU = [q if q[2] == "voice" or (q[1].endswith("chime.wav") and float(q[2]) >= .6) else (q[0], q[1], f"{float(q[2]) * .5:.3f}", q[3]) for q in AU]; DUCK = 12.
# ---- the logo of the app: assets/ui/splash/emblem.webp, made larger and flat. Its gold is drawn by the light from the ball at the bottom up to the tip; its word is born from the word of the verse
def logo_():
    from PIL import Image; a = np.asarray(Image.open("emblem.webp").convert("RGBA")).astype(F) / 255; K = 4; h, w = a.shape[:2]; big = lambda m: np.clip((cv2.GaussianBlur(cv2.resize(m, (w * K, h * K), interpolation=cv2.INTER_CUBIC), (0, 0), 2.6) - .5) * 5 + .5, 0, 1)
    y, x = np.mgrid[0:h, 0:w]; cream = (a[..., 2] > .42) & (x > 80) & (x < 235) & (y > 60) & (y < 232); return big(a[..., 3] * ~cream), big(a[..., 3] * cream * (a[..., 2] > .62))
LGC, LWC = I.hx("#F0B10C"), I.hx("#F9F2D0"); LG, LW = logo_(); LH = LG.shape[0]; ys_ = np.where((LG > .5).any(1))[0]; YB, YT = ys_.max(), ys_.min()
CW, CHH = 1000, 700
def cen(a, s, ay=None):   # a mask on the middle of a common sheet
    a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); o_ = np.zeros((CHH, CW), F); ys, xs = np.where(a > .4); cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; return cv2.warpAffine(a, F([[1, 0, CW / 2 - cx], [0, 1, CHH / 2 - cy]]), (CW, CHH)), (cx, cy)
LS = 640 / (YB - YT)   # the logo is 640 high
WA, _ = cen(T("va")[..., 3], 1.); WB, WC = cen(LW, LS); 
def split(m):   # the و of the verse (it goes away) and رَتِّلِ (it becomes the logo's word)
    n, lb, st, ce = cv2.connectedComponentsWithStats(np.uint8(m > .35)); k = [j for j in range(1, n) if st[j][4] > 12]; big = sorted((j for j in k if st[j][4] > 300), key=lambda j: -(st[j][0] + st[j][2]))[0]; x0 = st[big][0]; w_ = [j for j in k if ce[j][0] > x0 + 4]; g = cv2.dilate(np.uint8(np.isin(lb, w_)), np.ones((3, 3), np.uint8)); return m * g, m * (1 - g)
def box(m): ys, xs = np.where(m > .4); return F([xs.min(), ys.min(), xs.max(), ys.max()])
WAW, WR = split(WA); b0, b1 = box(WR), box(WB); kx, ky = (b1[2] - b1[0]) / (b0[2] - b0[0]), (b1[3] - b1[1]) / (b0[3] - b0[1])
def aff(m, e):   # the word of the verse on its way to the box of the logo's word
    X_, Y_ = 1 + (kx - 1) * e, 1 + (ky - 1) * e; cx, cy = (b0[:2] + b0[2:]) / 2 * (1 - e) + (b1[:2] + b1[2:]) / 2 * e; ox, oy = (b0[:2] + b0[2:]) / 2; return cv2.warpAffine(m, F([[X_, 0, cx - X_ * ox], [0, Y_, cy - Y_ * oy]]), (CW, CHH))
LX, LY = 960, 505   # middle of the logo on the screen
WORD = (LX + WC[0] - LG.shape[1] * LS / 2, LY + WC[1] - (YB + YT) / 2 * LS)   # where its word stands
def emblem(o, x, y, s, a=1., up=1., word=1.):
    """the logo, middle at x, y; s = size (1 = 640 high); up 0..1 = how much is drawn"""
    if a < .01: return
    k = LS * s; g = cv2.resize(LG, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = g.shape; x0, y0 = x - w / 2, y - (YB + YT) / 2 * k; front = YB * k - (YB - YT) * k * up - 4; q = np.clip((np.arange(h, dtype=F) - front) / 10, 0, 1) if up < 1 else np.ones(h, F); hot = np.exp(-(np.maximum(np.arange(h, dtype=F) - front, 0) / 46) ** 2) * (up < 1); col = LGC[None, None] * (1 - .45 * hot[:, None, None]) + CREAM * .45 * hot[:, None, None]
    glow(o, x, y, 560 * s, GOLD, .20 * a * up); al = (g * q[:, None] * a)[..., None]; WO.put(o, np.dstack([al * col, al]).astype(F), x0, y0)
    if 0 < up < 1:   # the light at the tips of the line
        r = int(min(h - 1, max(0, front + 6))); on_ = g[r] > .5; e = np.flatnonzero(np.diff(np.r_[0, on_.astype(int), 0])); [glow(o, x0 + (b + c) / 2, y0 + r, 62, CREAM, .75 * a) for b, c in zip(e[::2], e[1::2])]
    if word > 0: al = (cv2.resize(LW, (w, h), interpolation=cv2.INTER_AREA) * a * word)[..., None]; WO.put(o, np.dstack([al * LWC, al]).astype(F), x0, y0)
# ---- the opening: the moon in the water; the words of the verse come up when they are recited
SAY = [(2.03, 3.74), (3.8, 5.34), (5.38, 7.15)]   # the three words in the recording (energy and whisper)
v_ = cv2.imread("txt/vv.png", -1).astype(F) / 255; ys_, xs_ = np.where(v_[..., 3] > .2); v_ = v_[ys_.min():ys_.max() + 1, xs_.min():xs_.max() + 1]
KC = F([(1, 0, 0), (0, 1, 0), (0, 0, 1)])[:, ::-1]; lab = ((v_[..., None, :3] - KC) ** 2).sum(-1).argmin(-1)   # every word was drawn in a colour of its own, only to know which ink is whose
half = lambda m: cv2.resize(m, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); WS = [half(v_[..., 3] * (lab == k)) for k in range(3)]; A3 = half(v_[..., 3]); VH, VW = A3.shape; VX, VY = 960 - VW / 2, 565 - VH / 2; SPAN = [(np.where((m > .3).any(0))[0].min(), np.where((m > .3).any(0))[0].max() + 1) for m in WS]
from morph import Morph
def full(m, x, y): o_ = np.zeros((H, W), F); WO_ = np.dstack([m] * 4).astype(F); q = np.zeros((H, W, 3), F); WO.put(q, WO_, x, y); return q[..., 0]
waw, word = split(WS[0]); FR = full(np.clip(A3 - word, 0, 1), VX, VY); WD0 = full(word, VX, VY)
def shot(up, w):
    q = np.zeros((H, W, 3), F); k = LS; g_ = cv2.resize(LG if not w else LW, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); return full(g_, LX - g_.shape[1] / 2, LY - (YB + YT) / 2 * k)
MF, MW = Morph(FR, shot(1, 0), 4200, "frame"), Morph(WD0, shot(1, 1), 1500, "word")
d_ = lambda n, x, y, r_: np.clip(r_ - np.hypot(np.arange(n)[None] - x, np.arange(n)[:, None] - y) + .5, 0, 1); MOON = F(d_(300, 150, 150, 104) * (1 - d_(300, 192, 126, 88)))
def moon(o, t, a):
    if a < .01: return
    r = 1.15 + .9 * math.exp(-max(0, t - 1.25) * 1.3) * (t > 1.25); yy = np.arange(300, dtype=F); sh = r * (2.2 * np.sin(yy * .16 - t * 2.4) + 1.6 * np.sin(yy * .37 + t * 3.1)) * (.5 + yy / 260); m = cv2.remap(MOON, (np.arange(300, dtype=F)[None] + sh[:, None]).astype(F), np.repeat(yy[:, None], 300, 1), cv2.INTER_LINEAR); gap = np.clip(.5 + 6 * (np.sin(yy * .22 - t * 1.7) * .5 + .5 - .10 * r), 0, 1); al = (m * a * (.25 + .75 * gap)[:, None])[..., None]; glow(o, 960, 235, 430, GOLD, .26 * a); WO.put(o, np.dstack([al * GOLD, al]).astype(F), 810, 85)
    for j in range(3): u = (t * .22 + j / 3) % 1; I.ring(o, 960, 262, 150 + 190 * u, 90 + 110 * u, I.FOAM, .22 * a * (1 - u), 2)
def opening(o, t):
    k = 1 - ez((t - FLY) / 1.4)
    if k < .01: return
    o *= 1 - .50 * k * np.exp(-((WO.X[None] - 960) / 900) ** 4 - ((WO.Y - 560) / 420) ** 4)[..., None]; moon(o, t + .8, ez((t + OFF) / 1.2) * (1 - ez((t - M0) / 1.)))
    v = t + .8   # before the drop: a quiet second and a half, only nature (owner)
    if .55 < v < 1.3: u = (v - .55) / .72; y = 330 + 250 * u * u; glow(o, 960, y, 60, CREAM, .9); put_e(o, 960, y, 7, 11, CREAM)   # a drop of light: the sea wakes up
    for j in range(4):
        u = (v - 1.27 - .28 * j) / 2.6
        if 0 < u < 1: I.ring(o, 960, 585, 50 + 230 * u, 20 + 80 * u, GOLD, .55 * (1 - u) ** 1.5, 3)
    f = t - R0 + RA
    if t < M0:
        for (b, e), (xa, xb), m_ in zip(SAY, SPAN, WS):
            a = ez((f - b + .32) / .5)
            if a < .01: continue
            xa, xb = int(xa), int(xb); gold = cl((f - b) / (e - b)); w = xb - xa; al = m_[:, xa:xb, None] * a; q = np.clip((np.arange(w, dtype=F) - w * (1 - gold) * 1.03 + 30 * gold) / 46, 0, 1)[None, :, None] if gold < 1 else 1.; col = CREAM * (1 - q) + GOLD * q
            WO.put(o, np.dstack([al * col, al]).astype(F), VX + xa, VY + 34 * (1 - a)); u = (f - b + .3) / 1.5
            if 0 < u < 1: I.ring(o, VX + (xa + xb) / 2, 700, w * (.3 + .4 * u), 22 + 34 * u, I.FOAM, .5 * (1 - u), 2)
    al = ez((v - 1.8) / .8) * (1 - ez((t - M0 + .1) / .6)); al > .01 and text(o, "ref", 960, 815, None, al, 0)
    if t >= M0:   # the whole verse becomes the logo: its رَتِّلِ is the word, all the other letters flow around it and are the frame
        u = (t - M0) / (M1 - M0)
        if t < FLY:
            if u < 1:
                e = ez(u); glow(o, LX, LY, 620, GOLD, .10 + .16 * math.sin(math.pi * u))
                mw = MW(u, 0.); mf = MF(u, 1.) * (1 - math.sin(math.pi * u) ** .5 * np.clip(cv2.GaussianBlur(cv2.dilate(mw, np.ones((13, 13), np.uint8)), (0, 0), 2.5), 0, 1))   # the word passes in front, with a clean edge around it
                for m, c0, c1 in ((mf, GOLD, LGC), (mw, GOLD, LWC)): m = m[..., None]; o[:] = o * (1 - m) + (c0 * (1 - e) + c1 * e) * m
            else: emblem(o, LX, LY, 1.)
        u = (t - M1) / 1.4
        if 0 < u < 1: glow(o, LX, LY, 760, GOLD, .45 * ez(u / .22) * (1 - u) ** 2)
def frame(t):
    c, p = cam(t), light(t); X = lambda x: 960 + (x - c[0]) * c[2]; Yy = lambda y: 540 + (y - c[1]) * c[2]
    M.open = {i: t - ARR[i] + .30 for i in range(13)}; M.leaps = [(a + 3, *b) for a, *b in LEAPS];   # the map has its own clock, t + 3
    M.act = {i: t - a for i, a in ACT.items()}; M.go9 = GO9; M.go13 = GO13; u = t - HOPS; M.fx = {5: (1 - .92 * ez((t - HIDE) / .8) * (1 - ez((t - ARR[6] + .2) / .5)), 1 + .10 * math.sin(math.pi * cl((t - SHOW) / .8))), 6: (1., 1 + .40 * ez((t - LONG) / 1.5)), 10: (1., 1., 62 * abs(math.sin(math.pi * u / .5)) * math.exp(-1.3 * u) if 0 < u < 1.5 else 0.)}
    M.draw(o, c, t + 3, p); opening(o, t); mx, my = X(POS[0][0]), Yy(POS[0][1] - 215)
    if FLY <= t < LAND + .5: e = ez((t - FLY) / (LAND - FLY)); emblem(o, LX * (1 - e) + mx * e, LY * (1 - e) + my * e - 60 * math.sin(math.pi * e), 1 - .30 * e, 1 - ez((t - LAND + .15) / .6))   # the logo comes down on the first island and becomes its mosque
    if LAND - .3 < t < LAND + 1.4: glow(o, mx, my, 620, CREAM * .5 + GOLD * .5, .75 * ez((t - LAND + .3) / .4) * (1 - ez((t - LAND - .1) / 1.2)))
    for i in range(1, 13):   # the names of the islands, when they are said
        t1 = ARR[i + 1] - HOP + .35 if i < 12 else B0 - 1.4; a = win(t, ARR[i] - .12, t1, .4)
        if a > .01: M.name(o, f"n{i}", X(POS[i][0]) - (350 if i in (4, 9) else 0), Yy(POS[i][1] + 40 + 425 / 1.08) + 34 * (1 - ez((t - ARR[i] + .12) / .6)) - (30 if i == 12 else 0), t, 130 if i != 10 else 124, a)
    k = ez((t - B0) / 1.) * (1 - ez((t - B1) / 1.))
    if k > .01:   # what there is in a lesson
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .3 + 2 * k), (W, H)); q = min(1, k * 4); o[:] = (b * q + o * (1 - q)) * (1 - .58 * k)
        for j, (x, lb, w) in enumerate(((1500, "w1", "صورة"), (960, "w2", "وآيات"), (420, "w3", "وأسئلة"))):
            s0 = at("s06", w); a = ez((t - s0 + .35) / .7) * (1 - ez((t - B1) / .8))
            if a < .01: continue
            g = o.copy(); dy = 40 * (1 - a); glow(g, x, 470, 460, GOLD, .20); m = np.zeros((H, W, 4), F); xx = np.linspace(-1, 1, 60); I.poly(m, np.vstack([[(x - 150, 118 + dy + AH * .92)], np.stack([x + 150 * xx, 118 + dy + AH * (.12 + .30 * np.abs(xx) ** 2.2)], 1), [(x + 150, 118 + dy + AH * .92)]]), I.hx("#0C3B2F")); g[:] = g * (1 - m[..., 3:]) + m[..., :3]; WO.put(g, ARCH, x - ARCH.shape[1] / 2, 118 + dy); text(g, lb, x, 915 + dy, None, 1, 0)
            if j != 1: s = I.flat(T("i5" if j == 0 else "q", 250 if j == 0 else 280), GOLD); WO.put(g, s, x - s.shape[1] / 2, 480 + dy + 6 * math.sin(t * 1.3 + j) - s.shape[0] / 2)
            else: glow(g, 890, 600 + dy, 170, GOLD, .30 + .06 * math.sin(t * 2)); WO.put(g, REC, 960 - REC.shape[1] / 2, 445 + dy)
            if j == 0:   # the noon with its ghunna, three threads
                for h in range(3): xx = np.linspace(x - 112, x + 112, 60); u = (xx - x) / 112; f = cl((t - s0 - .8) / 1.2); n_ = max(2, int(60 * f)); f > 0 and line_(g, np.stack([xx, 690 + dy + (h - 1) * 13 * np.sqrt(1 - u * u) + 7 * np.sin(u * 5 - t * 3.4 + h * .9)], 1)[::-1][:n_], GOLD, 4, .9)
            o[:] = o * (1 - a) + g * a
    g = ez((t - T0["s08"] + .3) / 1.)
    if g > .01: glow(o, X(POS[0][0]), Yy(POS[0][1] - 50), 330 + 260 * ez((t - e8) / 1.6), GOLD, (.4 + .25 * ez((t - e8) / 1.2)) * g); M.name(o, "go", 960, max(1018, Yy(POS[0][1] + 490)) + 30 * (1 - g), t, 165, g * (1 - ez((t - at("s08", "بسم", .35)) / .45)), GOLD)
    if t > UP:   # and the mosque becomes the logo again
        e = ez((t - UP) / 1.3); b = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .3 + 3 * e), (W, H)); q = min(1, e * 4); o[:] = (b * q + o * (1 - q)) * (1 - .66 * e); emblem(o, mx * (1 - e) + 960 * e, my * (1 - e) + 520 * e, .70 + .36 * e, ez((t - UP) / .5)); u = (t - UP - 1.2) / 1.4; 0 < u < 1 and glow(o, 960, 520, 760, GOLD, .4 * ez(u / .22) * (1 - u) ** 2)
    k = min(1, (t + OFF) / .8) * (1 - ez((t - TOTAL + 1.1) / 1.)); return np.uint8(np.clip((o + GR[int((t + OFF) * 12) % 6]) * k, 0, 1) * 255)
ARCH = painted.pic(E, "p_arch", (569, 41, 535, 855), 445); AH = ARCH.shape[0]
REC = E.img("reciter"); REC = cv2.resize(REC, None, fx=330 / REC.shape[0], fy=330 / REC.shape[0], interpolation=3)
g_ = np.random.default_rng(5).normal(0, 1, (H, W)).astype(F); GR = [np.roll(g_, (i * 97, i * 53), (0, 1))[..., None] * .008 for i in range(6)]
if __name__ == "__main__":
    c = A_[0]; cv2.setNumThreads(1); os.makedirs("clips", exist_ok=True); os.makedirs("out", exist_ok=True); os.makedirs("stills", exist_ok=True)
    if c == "times": print({i: round(v, 1) for i, v in ARR.items()}, {k: round(v, 1) for k, v in T0.items()}, "arches", round(B0, 1), round(B1, 1), "go", round(GO, 1), "TOTAL", round(TOTAL, 1))
    if c == "still":
        for t in map(float, A_[1:]): cv2.imwrite(f"stills/{t:06.2f}.jpg", cv2.resize(frame(t), (960, 540), interpolation=cv2.INTER_AREA), [1, 90])
    if c == "render":
        k, n, P = int(A_[1]), int(A_[2]), int(A_[3]) if len(A_) > 3 else 24; N = round(TOTAL * 25)
        for j in range(k, P, n):
            f = f"clips/c{j}.mp4"
            if os.path.exists(f): continue
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "25", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-threads", "1", "-pix_fmt", "yuv420p", "clips/tmp%d.mp4" % j], stdin=subprocess.PIPE)
            for q in range(N * j // P if j else -round(OFF * 25), N * (j + 1) // P): p.stdin.write(frame(q / 25).tobytes())
            p.stdin.close(); assert p.wait() == 0; os.replace("clips/tmp%d.mp4" % j, f); print("done", j, flush=True)
    if c == "assemble": E.DUCK = DUCK; E.AU, E.TOTAL = [(a + OFF, *b) for a, *b in AU], TOTAL + OFF; E.assemble(int(A_[1]) if len(A_) > 1 else 24)
