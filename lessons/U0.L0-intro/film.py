"""The introduction, whole. film.py times | still 12 30.5 .. | render <k> <n> [parts] | assemble [parts]      (film.sh does it all)"""
import sys; A_ = sys.argv[1:]; sys.argv = ["story.py"]
from story import *
import subprocess, re
ez = WO.ez; cl = lambda x: min(1., max(0., x)); win = lambda t, a, b, d0=.5, d1=.45: ez((t - a) / d0) * (1 - ez((t - b) / d1))
AL = json.load(open("align.json")); bare = lambda w: re.sub("[\u064b-\u0652]", "", w)
# ---- the clock. Every island has its own sentence: its name and its little event come when they are said
R0, RA, RB = 2.3, 2.93, 7.35; T0 = {}; END = {}; AU = [(R0, "audio/husary-073004.mp3", "voice", (RA, RB))]; R1 = R0 + RB - RA
def nar(s, t): T0[s] = t; AU.append((t, f"audio/orus-{s}-n.wav", "voice", None)); END[s] = t + AL[f"orus-{s}-n"]["dur"]; return END[s]
def at(s, w, d=0.): return T0[s] + d + next(a for v, a, b in AL[f"orus-{s}-n"]["words"] if bare(v) == w)
e_ = nar("s02", R1 + 1.6); LOGO = at("s02", "رتل", .1); FLY = at("s02", "هنا", -.1); LAND = at("s02", "نتعلم", .35)
KEY = ("بالحروف", "المخارج", "الصفات", "الأخطاء", "أحكام", "المدود", "الحركات", "أبحاث", "الوقف", "الهمزات", "رسم", "حفظ"); HOLD = {5: .4, 6: .3, 7: .3, 8: .5, 9: .5, 10: .6, 11: .9}; ARR = {0: LAND}; HOP = 1.5
for i in range(1, 13): e_ = nar(f"k{i:02d}", e_ + .85 + HOLD.get(i - 1, 0)); ARR[i] = at(f"k{i:02d}", KEY[i - 1], -.1)
e6 = nar("s06", e_ + 2.4); B0, B1 = T0["s06"] - .5, e6 + .5
e7 = nar("s07", e6 + 1.6); e8 = nar("s08", e7 + 1.3); GO = T0["s08"] - 1.2; UP = e8 + .35; TOTAL = UP + 4.6
ACT = {0: LAND + .1, 1: T0["k01"] + .5, 2: at("k02", "يخرج", -.5), 3: at("k03", "ما", -.1), 4: at("k04", "نصلحها", -1.85), 7: ARR[7], 8: ARR[8], 9: at("k09", "نقف", -1.75), 11: at("k11", "كيف", -.1), 12: ARR[12] + .2}; GO9 = at("k09", "نبدأ", -.35) - ACT[9]
SHOW, HIDE, LONG, HOPS = at("k05", "تظهر"), at("k05", "تختفي"), at("k06", "نطيل", -.1), at("k10", "الهمزات")
bed = lambda f, v: [(k * 38., f"audio/{f}.wav", v, (0, min(40, TOTAL - k * 38.))) for k in range(int(TOTAL // 38) + 1)]; ch = lambda t, v=".30": (t, "audio/chime.wav", v, None); sw = lambda t, v=".55": (t, "audio/swish.wav", v, None)
AU += bed("night", ".7") + bed("water", ".45") + [ch(ARR[i] - .1) for i in range(1, 13)] + [sw(ARR[i] - HOP + .1) for i in range(1, 13)] + [ch(1.25, ".25"), sw(R1 + .1, ".7"), ch(R1 + .95, ".3"), ch(LOGO - .1, ".7"), sw(FLY, ".8"), ch(LAND, ".5"), sw(B0, ".8"), sw(GO, ".8"), sw(UP, ".8"), ch(UP + 1.3, ".7")] + [ch(at("s06", w), ".22") for w in ("صورة", "وآيات", "وأسئلة")] + [ch(ACT[4] + 2.3, ".25"), sw(HIDE, ".4"), ch(SHOW, ".2")]
# ---- the camera
SEA = (3120, 1950, 1.5); ALL = (2550, 1410, .355); CAM = [(-1, .1, SEA), (FLY - .1, 2.2, on(0, 1.0, 0, 45))] + [(ARR[i] - HOP, HOP + .15, on(i, .88 if i == 2 else 1.0 if i in (3, 5) else 1.08, 0, 40 if i not in (2, 12) else -30)) for i in range(1, 13)] + [(B0 - 1.6, 3., ALL), (GO, 2.6, on(0, 1.0, 0, 45))]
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
SAY = [("va", 2.98, 4.15), ("vb", 4.35, 5.75), ("vc", 5.95, 7.15)]; ws = [T(k).shape[1] for k, *_ in SAY]; GAPW = 58; xr = 960 + (sum(ws) + 2 * GAPW) / 2; XS = []
for w_ in ws: XS.append(xr - w_ / 2); xr -= w_ + GAPW
BASE = 640; inkb = {k: T(k).shape[0] for k, *_ in SAY}
d_ = lambda n, x, y, r_: np.clip(r_ - np.hypot(np.arange(n)[None] - x, np.arange(n)[:, None] - y) + .5, 0, 1); MOON = F(d_(300, 150, 150, 104) * (1 - d_(300, 192, 126, 88)))
def moon(o, t, a):
    if a < .01: return
    r = 1.15 + .9 * math.exp(-max(0, t - 1.25) * 1.3) * (t > 1.25); yy = np.arange(300, dtype=F); sh = r * (2.2 * np.sin(yy * .16 - t * 2.4) + 1.6 * np.sin(yy * .37 + t * 3.1)) * (.5 + yy / 260); m = cv2.remap(MOON, (np.arange(300, dtype=F)[None] + sh[:, None]).astype(F), np.repeat(yy[:, None], 300, 1), cv2.INTER_LINEAR); gap = np.clip(.5 + 6 * (np.sin(yy * .22 - t * 1.7) * .5 + .5 - .10 * r), 0, 1); al = (m * a * (.25 + .75 * gap)[:, None])[..., None]; glow(o, 960, 235, 430, GOLD, .26 * a); WO.put(o, np.dstack([al * GOLD, al]).astype(F), 810, 85)
    for j in range(3): u = (t * .22 + j / 3) % 1; I.ring(o, 960, 262, 150 + 190 * u, 90 + 110 * u, I.FOAM, .22 * a * (1 - u), 2)
def opening(o, t):
    k = 1 - ez((t - FLY) / 1.4)
    if k < .01: return
    o *= 1 - .50 * k * np.exp(-((WO.X[None] - 960) / 900) ** 4 - ((WO.Y - 560) / 420) ** 4)[..., None]; moon(o, t, ez(t / 1.2) * (1 - ez((t - R1 - .1) / 1.)))
    if .55 < t < 1.3: u = (t - .55) / .72; y = 330 + 250 * u * u; glow(o, 960, y, 60, CREAM, .9); put_e(o, 960, y, 7, 11, CREAM)   # a drop of light: the sea wakes up
    for j in range(4):
        u = (t - 1.27 - .28 * j) / 2.6
        if 0 < u < 1: I.ring(o, 960, 585, 60 + 1050 * u, 24 + 400 * u, GOLD, .55 * (1 - u) ** 1.5, 3)
    f = t - R0 + RA; out_ = ez((t - R1) / .4)
    for (key, b, e), x in zip(SAY, XS):
        a = ez((f - b + .32) / .5)
        if a < .01 or (key == "va" and t > R1): continue
        gold = cl((f - b) / (e - b)); s = T(key); h, w = s.shape[:2]; al = s[..., 3:] * a * (1 - out_); q = np.clip((np.arange(w, dtype=F) - w * (1 - gold) * 1.03 + 30 * gold) / 46 , 0, 1)[None, :, None] if gold < 1 else 1.; col = CREAM * (1 - q) + GOLD * q; y = 640 + 34 * (1 - a) - 26 * out_ - h / 2 - 75
        WO.put(o, np.dstack([al * col, al]).astype(F), x - w / 2, y); u = (f - b + .3) / 1.5
        if 0 < u < 1: I.ring(o, x, 700, w * (.3 + .4 * u), 22 + 34 * u, I.FOAM, .5 * (1 - u), 2)
    al = ez((t - 1.6) / .8) * (1 - out_); al > .01 and text(o, "ref", 960, 815, None, al, 0)
    if t > R1:   # the word of the verse becomes the word of the logo; the drop of light becomes its ball and draws the rest
        e = ez((t - R1 - .15) / 1.); x, y = XS[0] * (1 - e) + WORD[0] * e, 565 * (1 - e) + WORD[1] * e - 40 * math.sin(math.pi * e); up = ez((t - R1 - .95) / (LOGO - R1 - .95)); fl = ez((t - FLY) / (LAND - FLY)); by = LY + 640 * .5 - 20
        if t < FLY: q_ = ez((t - R1 - .75) / .4); al = np.clip(aff(WR, e) * (1 - q_) + WB * q_ + WAW * (1 - ez((t - R1) / .4)), 0, 1)[..., None]; col = GOLD * (1 - e) + LWC * e; up > 0 and emblem(o, LX, LY, 1., 1., up, 0); WO.put(o, np.dstack([al * col, al]).astype(F), x - CW / 2, y - CHH / 2)
        if R1 + .45 < t < R1 + 1.35: u = (t - R1 - .45) / .5; yb = WORD[1] + 120 + (by - WORD[1] - 120) * min(1, u) ** 2; glow(o, 960, yb, 70, CREAM, .95); put_e(o, 960, yb, 8, 13, CREAM)
        u = (t - LOGO) / 1.4
        if 0 < u < 1: glow(o, LX, LY, 760, GOLD, .45 * ez(u / .22) * (1 - u) ** 2)
def frame(t):
    c, p = cam(t), light(t); X = lambda x: 960 + (x - c[0]) * c[2]; Yy = lambda y: 540 + (y - c[1]) * c[2]
    M.act = {i: t - a for i, a in ACT.items()}; M.go9 = GO9; u = t - HOPS; M.fx = {5: (1 - .92 * ez((t - HIDE) / .8) * (1 - ez((t - ARR[6] + .2) / .5)), 1 + .10 * math.sin(math.pi * cl((t - SHOW) / .8))), 6: (1., 1 + .40 * ez((t - LONG) / 1.5)), 10: (1., 1., 62 * abs(math.sin(math.pi * u / .5)) * math.exp(-1.3 * u) if 0 < u < 1.5 else 0.)}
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
            g = o.copy(); dy = 40 * (1 - a); arch(g, x, 470 + dy, 400, 640); text(g, lb, x, 910 + dy, None, 1, 0)
            if j != 1: s = I.flat(T("i5" if j == 0 else "q", 300 if j == 0 else 330), GOLD); WO.put(g, s, x - s.shape[1] / 2, 480 + dy + 6 * math.sin(t * 1.3 + j) - s.shape[0] / 2)
            else: glow(g, 890, 505 + dy, 190, GOLD, .30 + .06 * math.sin(t * 2)); WO.put(g, REC, 960 - REC.shape[1] / 2, 330 + dy)
            if j == 0:   # the noon with its ghunna, three threads
                for h in range(3): xx = np.linspace(x - 140, x + 140, 60); u = (xx - x) / 140; f = cl((t - s0 - .8) / 1.2); n_ = max(2, int(60 * f)); f > 0 and line_(g, np.stack([xx, 690 + dy + (h - 1) * 13 * np.sqrt(1 - u * u) + 7 * np.sin(u * 5 - t * 3.4 + h * .9)], 1)[::-1][:n_], GOLD, 4, .9)
            o[:] = o * (1 - a) + g * a
    g = ez((t - T0["s08"] + .3) / 1.)
    if g > .01: glow(o, X(POS[0][0]), Yy(POS[0][1] - 50), 330 + 260 * ez((t - e8) / 1.6), GOLD, (.4 + .25 * ez((t - e8) / 1.2)) * g); M.name(o, "go", 960, 1010 + 30 * (1 - g), t, 165, g * (1 - ez((t - UP) / .5)), GOLD)
    if t > UP:   # and the mosque becomes the logo again
        e = ez((t - UP) / 1.3); b = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .3 + 3 * e), (W, H)); q = min(1, e * 4); o[:] = (b * q + o * (1 - q)) * (1 - .66 * e); emblem(o, mx * (1 - e) + 960 * e, my * (1 - e) + 520 * e, .70 + .36 * e, ez((t - UP) / .5)); u = (t - UP - 1.2) / 1.4; 0 < u < 1 and glow(o, 960, 520, 760, GOLD, .4 * ez(u / .22) * (1 - u) ** 2)
    k = min(1, t / .8) * (1 - ez((t - TOTAL + 1.1) / 1.)); return np.uint8(np.clip((o + GR[int(t * 12) % 6]) * k, 0, 1) * 255)
REC = E.img("reciter"); REC = cv2.resize(REC, None, fx=430 / REC.shape[0], fy=430 / REC.shape[0], interpolation=3)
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
            for q in range(N * j // P, N * (j + 1) // P): p.stdin.write(frame(q / 25).tobytes())
            p.stdin.close(); assert p.wait() == 0; os.replace("clips/tmp%d.mp4" % j, f); print("done", j, flush=True)
    if c == "assemble": E.AU, E.TOTAL = AU, TOTAL; E.assemble(int(A_[1]) if len(A_) > 1 else 24)
