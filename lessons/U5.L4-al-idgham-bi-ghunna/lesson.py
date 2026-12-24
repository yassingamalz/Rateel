"""U5.L4 «الإِدْغَامُ بِغُنَّةٍ»: the stream enters the lake, its gold stays on the water. Story and table: NOTES.md; the place: valley.py"""
import cv2, math, re, numpy as np, world as WD
from kit import Stage, ez, cl, ribbon, bare
from valley import Valley, STREAM, way, hx
F = np.float32; W, H = 1920, 1080; LEAF, LEAFD, STONE, STONED = hx("#1F6142"), hx("#0B3324"), hx("#41594F"), hx("#1D2F28")
class Body:
    """a letter without its dot: the body of the noon"""
    rel = 1
    def __init__(s, E, T): s.E, s.T, s.m = E, T, None
    def cut(s):
        if s.m is None:
            cv = np.zeros((H, W, 4), F); s.T.draw(cv, 0.); n, l, st, ce = cv2.connectedComponentsWithStats((cv[..., 3] > .05).astype(np.uint8)); o = sorted(range(1, n), key=lambda i: -st[i][4]); s.dot = tuple(ce[o[1]]); s.m = cv * (l == o[0])[..., None]
        return s.m
    def draw(s, cv, t): m = s.cut(); cv *= 1 - m[..., 3:]; cv += m
def ink(E, T):
    """a text as a picture, and only its largest piece (the letter without its marks)"""
    cv = np.zeros((H, W, 4), F); T.draw(cv, 0.); n, l, st, _ = cv2.connectedComponentsWithStats((cv[..., 3] > .5).astype(np.uint8)); return cv, l == max(range(1, n), key=lambda i: st[i][4])
class Flow:
    """the merging. From t0 the letter runs like water, the near side first, in a thread that ends inside the stroke of the letter it enters: there is never a second letter over the first"""
    rel = 1
    def __init__(s, E, T, into, t0, d, col, col2, body=None): s.E, s.T, s.into, s.t0, s.d, s.col, s.col2, s.body, s.P = E, T, into, t0, d, col, col2, body, None
    def draw(s, cv, t):
        if t <= s.t0: return (s.body or s.T).draw(cv, t)
        if t >= s.t0 + s.d: return
        if s.P is None:
            A = s.body.cut() if s.body else ink(s.E, s.T)[0]; big = cv2.resize(A[..., 3], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); c, _ = cv2.findContours((big > .5).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); s.P = [q[:, 0].astype(F) / 2 for q in c if len(q) > 12]; al = np.vstack(s.P); m = al.mean(0); y, x = np.where(cv2.erode(ink(s.E, s.into)[1].astype(np.uint8), np.ones((9, 9), np.uint8))); i = np.argmin(np.hypot(x - m[0], y - m[1])); s.to = F((x[i], y[i])); s.x0, s.x1 = al[:, 0].min(), al[:, 0].max()
        p = (t - s.t0) / s.d; Q = []
        for q in s.P:
            u = (q[:, 0] - s.x0) / (s.x1 - s.x0); e = np.clip(p * 1.9 - .9 * u, 0, 1); a = e * e * (3 - 2 * e); b = np.clip(e * 1.35, 0, 1); b = b * b * (3 - 2 * b); wide = 14 * (1 - e) + 5; my = s.to[1]; y = q[:, 1] * (1 - b) + (my + np.clip((q[:, 1] - s.P[0][:, 1].mean()) / 90, -1, 1) * wide) * b + 26 * np.sin(np.pi * a); Q.append((np.stack([q[:, 0] * (1 - a) + s.to[0] * a, y], 1) * 8).astype(np.int32))
        m = np.zeros((H, W), F); cv2.fillPoly(m, Q, 1., cv2.LINE_AA, 3); k = cl(p * 1.6); k = k * k * (3 - 2 * k); c = s.col * (1 - k) + s.col2 * k; cv *= 1 - m[..., None]; cv[..., :3] += c * m[..., None]; cv[..., 3] += m
class Swell:
    """a letter that comes up by itself on the water at t_in (it is not born from another letter), and grows a little while another one flows into it (t0, d)"""
    rel = 1
    def __init__(s, T, t_in, t0=1e9, d=1.): s.T, s.t_in, s.t0, s.d, s.x, s.y = T, t_in, t0, d, T.x, T.y
    def draw(s, cv, t):
        q, p = ez((t - s.t_in) / .9), (t - s.t0) / s.d
        if q >= 1 and not 0 < p < 1: return s.T.draw(cv, t)
        if q <= 0: return
        a = np.zeros((H, W, 4), F); s.T.draw(a, t); k = (.88 + .12 * q) * (1 + .07 * math.sin(math.pi * cl(p)) ** 1.5); a = cv2.warpAffine(a, F([[k, 0, s.x * (1 - k)], [0, k, s.y * (1 - k)]]), (W, H)) * q; cv *= 1 - a[..., 3:]; cv += a
def setup(E):
    L = Stage(E); job0 = L.job; L.job = lambda h, size, lh=1.5: job0(h.replace("\u0652", "\u06e1"), size, lh);   # one sukoon in the whole lesson: the head of a khaa (book p. 278). Verses: quran.py screen, never converted here
    at, tx, pl, S, M, B, C, X = L.at, L.tx, L.pl, L.S, L.M, L.B, L.C, L.X; GOLD, CREAM, MM, BB, CC = L.GOLD, L.CREAM, L.MM, L.BB, L.CC
    # ---------------------------------------------------------------- 1. the clock
    MAP = 3.7; L.nar("s01", MAP + .5); L.nar("s02", .9); L.nar("s03", .9); L.nar("s04"); L.nar("s05", 1.2, .9); L.nar("s06", 1.0, .9)
    L.nar("s07", 1.0, .5); r7 = L.recite("s07", "099007", .80, 10.3, 1.); L.nar("s08", 1.0, .5); r8 = L.recite("s08", "002107", 13.80, 26.5, 1.); L.nar("s09", 1.0, 1.2); qa, qb = L.quiz("s10")
    L.nar("s11", 1.4, 1.6); L.nar("s12", 1.2, 1.2); L.nar("s13", 1.0, .5); r13 = L.recite("s13", "068001", .3, 11.62, 1.); L.nar("s14", 1.2, 3.4); ra, rb = L.quiz("s15"); L.nar("s16", 1., 4.4)
    # ---------------------------------------------------------------- 2. the way: from the sky down the stream to the lake, and back to the moon
    drop0 = at("s01", "الدَّرْسِ") - .5; hit = drop0 + 1.15; c = {k: S[k] - .1 for k in S}
    V = Valley(E, L, [("sky", 0, 4300, -60, 1., 0), ("ford", at("s01", "مَوْضُوعُنَا") - .5, 3900, 1000, 1., 2.8), ("mouth", c["s02"], 2700, 1400, 1., 2.4), ("open", at("s03", "أَتَى"), 1700, 1700, 1., 2.2), ("mouth2", c["s05"], 2330, 1500, .74, 2.4), ("deep", c["s06"], 1250, 1300, 1., 2.4),
        ("shore", c["s07"], 650, 2250, 1., 2.4), ("wide", c["s08"], 1500, 1780, .86, 2.4), ("sign", c["s09"], 1600, 1250, 1., 2.2), ("cove", c["s10"], 2060, 1950, .9, 2.2), ("ford2", c["s11"], 3930, 1000, 1., 2.8), ("bank", c["s12"], 2960, 1960, 1., 2.6), ("shore2", c["s13"], 2700, 2300, 1., 2.), ("brooks", c["s14"], 2680, 2010, 1., 2.2), ("cove2", c["s15"], 820, 1320, .9, 2.4), ("end", c["s16"], 1300, -40, .8, 3.)])
    from opening import opening
    L.world = V; assert opening(L, E, 5, d=MAP, moon=(960, 330)) == MAP   # the map of the islands: after L.world, because it lies over this valley
    L.spot = V.spot; f_ = lambda t0, t1, d0=.6, d1=.5: (lambda t: ez((t - t0) / d0) * (1 - ez((t - t1) / d1)))
    # ---------------------------------------------------------------- drawing on the water
    say0 = L.say
    def say(cv, key, x, y, a=1., *q, **k):
        if a > .01: w, h = L.label_size(key); V.now.append((a, x - w / 2 + 40, y - h / 2 + 50, x + w / 2 - 40, y + h / 2 - 40))
        say0(cv, key, x, y, a, *q, **k)
    L.say = say
    def ring(out, x, y, r, t, k, col=None, n=3, flat=.62, open_=.22):
        """rings on the water around a letter that moves (r = the smallest one, larger than the letter: a line never crosses it). A still letter (sakin) has none"""
        if k < .01: return
        for j in range(n):
            p = (j + (t * .22) % 1) / n; a = r * (1 + open_ * p); b = a * flat; o = k * math.sin(math.pi * p) ** .7 * .55; th = np.linspace(0, 2 * math.pi, 90); w = 2.4 * (.55 + .45 * np.sin(th + .6)) + .5; Q = np.vstack([np.stack([x + (a + w) * np.cos(th), y + (b + w) * np.sin(th)], 1), np.stack([x + (a - w) * np.cos(th), y + (b - w) * np.sin(th)], 1)[::-1]]); m = np.zeros((H, W), F); cv2.fillPoly(m, [(Q * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); L.paint(out, m, F((.70, .92, .84)) if col is None else col, o); L.probe("ring", mask=m)
    def threads(out, P, t, k=1., grow=1., wide=26, thick=4.2, wave=9., col=None, start=0.):
        """the sign of the ghunna (same three threads as kit.ghunna) along a curved way P, screen points"""
        if k < .01 or grow - start < .02: return
        P = np.asarray(P, F); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = 220; u = np.linspace(s[-1] * start, s[-1] * cl(grow), n); x, y = np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1]); kk = np.ones(31) / 31; pad = lambda v: np.convolve(np.pad(v, 15, mode="edge"), kk, "valid"); x, y = pad(x), pad(y); dx, dy = np.gradient(x), np.gradient(y); q = np.hypot(dx, dy) + 1e-6; nx, ny = -dy / q, dx / q; e = np.clip(np.sin(np.pi * np.linspace(0, 1, n)) * 2.6, 0, 1) ** .8
        glow = np.zeros((H // 4, W // 4), F); every = np.zeros((H, W), F)
        for j in range(3):
            o = ((j - 1) * wide + wave * np.sin(u / 62 - t * 3.2 + j * .9)) * (.35 + .65 * e); w = (thick - .6 * abs(j - 1)) * e + .25; m = np.zeros((H, W), F); R = ribbon((x + nx * o, y + ny * o), w); cv2.fillPoly(m, [R], 1., cv2.LINE_AA, 3); every = np.maximum(every, m); cv2.fillPoly(glow, [(R / 4).astype(np.int32)], 1., cv2.LINE_AA, 3); L.paint(out, m, GOLD if col is None else col, k * (.98 - .16 * abs(j - 1)))
        if k > .4: L.probe("threads", mask=every)
        if col is None: WD.lit_(out, cv2.resize(cv2.GaussianBlur(glow, (0, 0), 7), (W, H)) * .42 * k)
    def dot(out, x, y, r, k=1.):
        """the golden drop that is the dot of the noon"""
        if k < .02: return
        L.glow(out, x, y, r * 3.2, r * 3.2, .35 * k); m = np.zeros((H, W), F); a = np.arange(4) * math.pi / 2; cv2.fillPoly(m, [(np.stack([x + r * np.cos(a), y + r * np.sin(a)], 1) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); L.paint(out, cv2.GaussianBlur(m, (0, 0), 1.), GOLD, k)
    def shade(out, x, y, rx, ry, k): out *= 1 - k * np.exp(-((WD.X[None] - x) / rx) ** 4 - ((WD.Y - y) / ry) ** 4)[..., None]
    def blob(x, y, rx, ry, seed=0, p=2.6, wob=.03): th = np.linspace(0, 2 * math.pi, 120, endpoint=False); q = 1 + wob * np.sin(3 * th + seed) + wob * .7 * np.sin(5 * th + 2 * seed); return np.stack([x + rx * np.sign(np.cos(th)) * np.abs(np.cos(th)) ** (2 / p) * q, y + ry * np.sign(np.sin(th)) * np.abs(np.sin(th)) ** (2 / p) * q], 1)
    def mask(P): m = np.zeros((H, W), F); cv2.fillPoly(m, [(np.asarray(P) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); return m
    def leaf(out, x, y, rx, ry, k, hot, dim, notch=-.62, t=0., name="leaf"):
        """a lily leaf seen from above: a notch towards its heart, thick rim, veins only near the edge so that no line touches the words"""
        if k < .02: return
        def P(e): th = np.linspace(notch + .15, notch + 2 * math.pi - .15, 110); q = 1 + .005 * np.sin(8 * th); return np.vstack([np.stack([x + (rx + e) * np.cos(th) * q, y + (ry + e) * np.sin(th) * q], 1), [[x + rx * .74 * math.cos(notch), y + ry * .74 * math.sin(notch)]]])
        V.now.append((k, x - rx - 20, y - ry - 20, x + rx + 20, y + ry + 30)); a = k * (1 - .72 * dim); L.paint(out, mask(P(4) + [0, 16]), LEAFD * .55, .8 * a); L.frame(out, P(0), P(7), k, hot, dim, name); L.paint(out, mask(P(-1)), LEAF * (.86 + .25 * hot), .90 * a); L.paint(out, np.clip(mask(P(-1)) - mask(P(-1) * .93 + F((x, y)) * .07), 0, 1), LEAF * 1.35, .8 * a)
        for th in np.linspace(notch + .35, notch + 2 * math.pi - .35, 15): c0, s0 = math.cos(th), math.sin(th); m = np.zeros((H, W), F); cv2.fillPoly(m, [(ribbon((np.linspace(x + rx * .84 * c0, x + rx * .965 * c0, 6), np.linspace(y + ry * .84 * s0, y + ry * .965 * s0, 6)), np.linspace(.4, 2.6, 6)))], 1., cv2.LINE_AA, 3); L.paint(out, m, LEAF * 1.7, .7 * a)
    def flower(out, x, y, h, k):
        if k > .02: q = WD.tint(E, "lake", 0, int(h), CREAM, 0.); q = cv2.resize(q, None, fx=max(.1, k), fy=max(.1, k), interpolation=cv2.INTER_AREA); WD.put(out, q * min(1, k * 1.5), x - q.shape[1] / 2, y - q.shape[0] / 2)
    def stone(out, x, y, rx, ry, k, seed):
        """a flat stone of the ford: top, side, moss, foam line of the water that goes around it"""
        if k < .02: return
        V.now.append((k, x - rx - 20, y - ry, x + rx + 20, y + ry + 30)); T = blob(x, y, rx, ry, seed); L.paint(out, mask(blob(x, y + 40, rx + 26, ry + 20, seed)), hx("#2C8068"), .75 * k); L.paint(out, mask(blob(x, y + 34, rx + 2, ry + 4, seed)), STONED, k); m = mask(T); L.paint(out, m, STONE, k); rim = np.clip(m - mask(blob(x + 3, y + 5, rx - 3, ry - 4, seed)), 0, 1); L.paint(out, rim, F((.62, .82, .84)), .75 * k); L.paint(out, np.clip(m - mask(blob(x - 14, y - 12, rx, ry, seed)), 0, 1), STONED, .55 * k); L.probe("stone", mask=np.clip(mask(blob(x, y, rx + 3, ry + 3, seed)) - m, 0, 1))
        for i in range(3): a = 3.75 + .2 * i + .2 * math.sin(seed * 3 + i); L.paint(out, mask(blob(x + rx * .97 * math.cos(a), y + 30 - ry * 1.02 * math.sin(a), 24 + 8 * (i % 2), 13, i)), hx("#4C8B4A"), k)
    def keep(a, b, x0, y0, x1, y1): V.calmbox.append((a, b, x0, y0, x1, y1))
    # ================================================================ s01 the drop of the moon
    a = at("s01", "الإِدْغَامُ") - .7; b = at("s01", "بِغُنَّةٍ") - .7; e = c["s02"]
    M += [(0, 0, pl(L.moon())), (a, 1.5, pl(tx("الإِدْغَامُ", 230, 1290, 430)))]; B += [(b, 1.1, pl(tx("بِغُنَّةٍ", 230, 640, 430, GOLD)), MM), (e + .2, 1.1, None, MM)]; M.append((e + .1, 1.3, pl(tx("الإِدْغَامُ", 230, 600, 430))))   # the whole word on the lake
    path = way(0, 1)
    def s01(out, fg, t):
        if t > e + 2.4: return
        p = (t - drop0) / 1.15
        if 0 < p < 1:   # the drop: born on the horn of the moon, falls faster and faster
            x, y = 905 + 55 * ez(p * 1.2), 440 + 345 * p * p; r = 26 * (1 - .25 * p); th = np.linspace(0, 2 * math.pi, 60); q = np.stack([x + r * np.sin(th) * (1 - .3 * np.cos(th / 2) ** 8), y - r * np.cos(th) * (1 + 1.3 * np.exp(-(np.minimum(th, 2 * np.pi - th) / .35) ** 2))], 1); L.glow(out, x, y, 90, 90, .5); L.paint(out, mask(q), GOLD, ez(p * 5))
        k = ez((t - hit) / .5) * (1 - ez((t - hit - 5) / 2))
        if k > 0: x, y = V.scr((4300, 235), t); ring(out, x, y, 110, t, k, GOLD, flat=.5, open_=.8); L.glow(out, x, y, 170, 90, .5 * k)
        g = cl((t - hit - .1) / 4.2)   # the gold runs down the stream
        if 0 < g: z = V.scr(path, t); u_ = np.clip((np.arange(len(z)) / len(z) - .40) / .12, 0, 1); z = z + np.stack([0 * u_, 165 * u_ * u_ * (3 - 2 * u_)], 1); threads(out, z, t, 1 - ez((t - e + .1) / .5), .03 + .77 * g, 22 + 14 * ez(g * 2 - .6), 4.4, 11, start=max(0., .8 * g - .45))
    # ================================================================ s02 what idgham is: two letters, one
    n_, m_, one, sh_ = [at("s02", w) for w in ("سَاكِنٍ", "مُتَحَرِّكٍ", "يَصِيرَانِ", "مُشَدَّدًا")]
    mim = tx("مَ", 330, 640, 520); M += [(at("s02", "إِيصَالُ") - .5, 1.3, pl(Flow(E, tx("نْ", 330, 1380, 370, GOLD), mim, one - .1, 1.6, GOLD, CREAM)))]; B += [(m_ - .8, 0, pl(Swell(mim, m_ - .8, one + .6, 1.2))), (sh_ - .3, .9, pl(tx("مّ", 360, 640, 520, GOLD)))]
    L.label("one", "حَرْفٌ وَاحِدٌ مُشَدَّدٌ", 110); x2 = c["s03"]
    def s02(out, fg, t):
        if not e < t < x2 + 1: return
        k = f_(m_ - .3, x2)(t); ring(out, 640, 584, 348, t, k); L.say(out, "one", 640, 930, f_(sh_ + .3, x2, .1)(t), CREAM, wipe=cl((t - sh_ - .4) / 1.1))
    # ================================================================ s03 the noon, the tanween, six letters
    M.append((at("s03", "النُّونُ") - .5, 1.2, pl(tx("نْ", 330, 1380, 370, GOLD)), BB)); B += [(at("s03", "النُّونُ") - .4, 1.2, None, MM)]
    B.append((at("s03", "التَّنْوِينُ") - .6, 1.1, pl(tx("ـٌ", 330, 900, 500, GOLD)), MM)); y6 = at("s03", "يَرْمُلُونَ") - .5; six = list(zip("يرملون", (1610, 1350, 1090, 830, 570, 310), (330, 450, 350, 470, 350, 450))); G = ("ي", "ن", "م", "و")
    M.append((y6, 1.5, pl(*[tx("يـ" if h == "ي" else h, 260, x, y) for h, x, y in six]))); B.append((y6 + .1, 1.5, None, MM)); L.label("yr", "يَرْمُلُونَ", 170); y4 = at("s04", "بِغُنَّةٍ") - .6; ylr = at("s04", "بِلَا") - .4
    M.append((y4, 1.5, pl(tx("يَنْمُو", 340, 1270, 400, GOLD)))); B.append((y4, 1.3, pl(tx("ل", 220, 470, 400), tx("ر", 220, 270, 400)), MM)); L.label("bi", "بِغُنَّةٍ", 120); L.label("bila", "بِلَا غُنَّةٍ", 110); x5 = c["s05"]
    def s03(out, fg, t):
        if not x2 < t < x5 + 2: return
        k = f_(y6 + 1., y4)(t)
        for i, (h, x, y) in enumerate(six): ring(out, x, y + (194, 186, 266, 188, 216, 186)[i], 62, t + i * .7, k, flat=.24, open_=.7)
        L.say(out, "yr", 960, 880, f_(y6 + 1.6, y4, .1)(t), GOLD, wipe=cl((t - y6 - 1.6) / 1.2)); out *= 1 - .34 * np.exp(-((WD.X[None] - 370) / 330) ** 2 - ((WD.Y - 480) / 260) ** 2)[..., None] * ( f_(ylr, x5)(t))
        threads(out, [(1930, 590), (1700, 650), (1400, 675), (1100, 672), (800, 690), (690, 700)], t, f_(y4 + 1., x5 + .3, .4)(t), cl((t - y4 - 1.) / 2.), 24)
        L.say(out, "bi", 1270, 840, f_(y4 + 1.4, x5, .1)(t), GOLD, wipe=cl((t - y4 - 1.4) / .9)); L.say(out, "bila", 370, 640, f_(ylr + .3, x5, .1)(t), CREAM * .8, wipe=cl((t - ylr - .3) / .9))
    # ================================================================ s05 the two halves of the noon: the body goes in, the gold stays (the picture to remember)
    h0 = at("s05", "نِصْفَانِ") - .7; go = at("s05", "يَتَحَوَّلُ") - .2; stay = at("s05", "وَتَبْقَى") - .3; x6 = c["s06"]; NX, NY = 1500, 370; body = Body(E, tx("ن", 330, NX, NY))
    yaa = tx("يَـ", 400, 700, 470); M.append((h0 - .5, 1.5, pl(Flow(E, body.T, yaa, go, 1.9, CREAM, CREAM, body)))); B += [(h0 - .4, 1.5, None, MM), (at("s05", "الإِدْغَامِ") - .3, 0, pl(Swell(yaa, at("s05", "الإِدْغَامِ") - .3, go + .7, 1.5)))]
    for k, h in dict(li="اللِّسَانِيُّ", gh="الْغُنَّةُ").items(): L.label(k, h, 110)
    L.label("st", "الْغُنَّةُ ظَاهِرَةٌ مُطَوَّلَةٌ", 110); no = at("s05", "الإِدْغَامِ") - .5; LX = [(1130, 690), (880, 760), (600, 775), (330, 755), (60, 725), (-60, 715)]
    def s05(out, fg, t):
        if not x5 < t < x6 + 2.4: return
        P = np.vstack([V.scr(way(.80, .97), t), LX]); ln = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; ln /= ln[-1]; g0 = .24; on = [np.interp(g0, ln, P[:, i]) for i in (0, 1)]   # the drop waits above while the body goes in, then lies on the water and opens into the threads
        k = f_(h0 + .4, stay + .3)(t); d = ez((t - go) / 1.4); d2 = ez((t - go - 1.9) / 1.3); body.cut(); xy = [(body.dot[0] - 170 * d) * (1 - d2) + on[0] * d2, (body.dot[1] + 125 * d) * (1 - d2) + on[1] * d2]; dot(out, *xy, 30 + 3 * math.sin(t * 3), k)
        ring(out, 700, 515, 318, t, f_(no + 1., x6)(t))
        L.say(out, "li", 1190, 420, f_(at("s05", "لِسَانِيٌّ") - .1, no, .1, .4)(t), CREAM, wipe=cl((t - at("s05", "لِسَانِيٌّ") + .1) / .7)); L.say(out, "gh", 1000, 260, f_(at("s05", "الْغُنَّةُ") - .1, no, .1, .4)(t), GOLD, wipe=cl((t - at("s05", "الْغُنَّةُ") + .1) / .7))
        g = cl((t - stay) / 2.6); threads(out, P, t, f_(stay, x6 + .6, .5, 1.)(t), g0 + (1 - g0) * g, 30, 5.2, 12, start=g0 * (1 - ez(g * 1.6)))
        L.say(out, "st", 760, 945, f_(at("s05", "ظَاهِرَةً") - .1, x6, .1)(t), GOLD, wipe=cl((t - at("s05", "ظَاهِرَةً") + .1) / 1.2))
    # ================================================================ s06 how it is read
    y_ = at("s06", "يَاءً") - .45; lon = at("s06", "مُطَوَّلَةٌ") - .5; stop = at("s06", "انْقَطَعَتِ"); x7 = c["s07"]
    M.append((at("s06", "فَتُقْرَأُ") - 1., 1.3, pl(tx("فَمَن يَعْمَلْ", 210, 960, 250)), BB)); B += [(at("s06", "فَتُقْرَأُ") - .9, 1.3, None, MM), (y_, 1.5, pl(tx("فَمَيـــــــــيَعْمَلْ", 225, 860, 610, GOLD)), MM)]; L.label("ap", "لِلتَّقْرِيبِ", 92); L.label("ya", "يَاءٌ بِغُنَّةٍ مُطَوَّلَةٍ", 110)
    def s06(out, fg, t):
        if not x6 < t < x7 + 2: return
        p = L.kash = getattr(L, "kash", (1157, 662)); threads(out, [(p[0], 770), ((p[0] + p[1]) / 2, 776), (p[1], 770)], t, f_(lon, x7, .4)(t), cl((t - lon) / 1.6), 20, 4.6, 8)
        if t > stop: q = f_(stop, x7, .3)(t); y0 = 770; L.glow(out, p[1], y0, 60, 60, .5 * q); m = np.zeros((H, W), F); cv2.line(m, (p[1] - 14, y0 - 42), (p[1] - 14, y0 + 42), 1., 7, cv2.LINE_AA); L.paint(out, m, CREAM, q)   # here the ghunna stops
        L.say(out, "ap", 1690, 640, f_(y_ + .7, x7, .1)(t), CREAM, wipe=cl((t - y_ - .7) / .7))   # the book's way to write the sound (p. 284), not the Mushaf
        L.say(out, "ya", (p[0] + p[1]) / 2, 910, f_(lon + .2, x7, .1)(t), CREAM, wipe=cl((t - lon - .2) / 1.2))
    # ================================================================ s07 the shaykh on the left shore; s08 the verse alone on the lake
    bx, by = L.shaykh("shore", 330, 730, 520, flip=True, page=(x7 + 1.6, c["s08"])); I = lambda s: f"<i>{s}</i>"
    w7 = ["فَمَن", "يَعۡمَلۡ", "مِثۡقَالَ", "ذَرَّةٍ", "خَيۡرٗا", "يَرَهُۥ"]; hide = lambda ws, on: " ".join(f"<w>{on.get(i, I(w))}</w>" for i, w in enumerate(ws)); seg7 = [(.85, 1.75), (1.75, 3.55), (3.55, 5.38), (5.38, 7.2), (7.2, 8.95), (8.95, 10.15)]
    V7 = L.verse(w7, 130, 1235, 400, r7, .80, seg7, [(hide(w7, {0: I("فَمَ") + "ن"}), 1.35, 2.3), (hide(w7, {1: "يَ" + I("عْمَلْ")}), 1.35, 2.3), (hide(w7, {4: I("خَيْ") + "رٗا"}), 8.5, 9.5), (hide(w7, {5: "يَ" + I("رَهُۥ")}), 8.5, 9.5)], (1.35, 2.2))
    M += [(x7 - .15, .95, None, BB), (x7 + .85, 1.6, pl(L.stars([(bx, by, 26)])), BB), (at("s07", "الزَّلْزَلَةِ") - .4, 1.6, pl(V7))]; B.append((x7 + .95, 1.6, None, MM)); keep(x7, c["s08"], 740, 300, 1860, 560)
    w8 = ["وَمَا", "لَكُم", "مِّن", "دُونِ", "ٱللَّهِ", "مِن", "وَلِيّٖ", "وَلَا", "نَصِيرٍ"]; seg8 = [(13.85, 14.88), (14.88, 16.), (16., 17.6), (17.6, 18.4), (18.4, 20.03), (20.03, 20.7), (20.7, 22.75), (22.75, 24.33), (24.33, 26.2)]; x8, x9 = c["s08"], c["s09"]; sg = 20.25   # from the spectrogram: the ghunna of noon + waw sounds from 20.25 to 21.1 of the file
    V8 = L.verse(w8, 134, 960, 420, r8, 13.80, seg8, [(hide(w8, {5: I("مِ") + "ن"}), sg, sg + 1.15), (hide(w8, {6: "وَ" + I("لِيّٖ")}), sg, sg + 1.15)], (sg, sg + .85)); M.append((at("s08", "وَهٰذِهِ") - .3, 1.6, pl(V8))); keep(x8, x9, 200, 300, 1720, 600)
    def s08(out, fg, t):
        t0 = r8 + sg - 13.80; threads(out, [(1000, 740), (760, 765), (520, 745), (280, 765), (60, 750), (-60, 755)], t, f_(t0, x9, .5)(t), cl((t - t0) / 1.2), 30, 5., 12)
    # ================================================================ s09 the sign in the Mushaf
    sk = at("s09", "السُّكُونِ") - .3; tn = at("s09", "وَتَتَتَابَعُ") - .2; km = at("s09", "كَامِلٌ") - 1.2; nq = at("s09", "نَاقِصٌ") - 1.2; x10 = c["s10"]
    M += [(x9 + .5, 1.3, pl(tx("نْ", 400, 1330, 470, GOLD))), (sk, .9, pl(tx("ن", 400, 1330, 470, GOLD))), (km, 1.4, pl(tx("مِن مَّالٖ", 230, 1390, 390), tx("<i>مِن</i> مَّ<i>الٖ</i>", 230, 1390, 390, GOLD)))]
    B += [(tn - .9, 1.0, pl(tx("ـٌ", 400, 640, 470, GOLD)), MM), (tn + .8, .9, pl(tx("ـٞ", 400, 640, 470, GOLD))), (nq, 1.4, pl(tx("مِن وَلِيّٖ", 230, 520, 390), tx("<i>مِن</i> وَ<i>لِيّٖ</i>", 230, 520, 390, GOLD)))]
    L.label("km", "إِدْغَامٌ كَامِلٌ<br><small>الْحَرْفُ التَّالِي مُشَدَّدٌ</small>", 110); L.label("nq", "إِدْغَامٌ نَاقِصٌ<br><small>بِلَا تَشْدِيدٍ</small>", 110)
    def s09(out, fg, t):
        if not x9 < t < x10 + 2: return
        for k, x, t0 in (("km", 1390, km), ("nq", 520, nq)): q = f_(t0 + 1., x10, .1)(t); L.say(out, k, x, 830, q, CREAM, wipe=cl((t - t0 - 1.) / 1.1)); threads(out, [(x + 300, 652), (x, 662), (x - 300, 652)], t + x, q, cl((t - t0 - .9) / 1.4), 17, 4.2, 6)
    # ================================================================ the leaves: two quizzes, never laid out the same way
    def quiz(st, q0, qt, ask, size, qy, pos, rx, ry, texts, ts, right, ty, big, end):
        xe = at(st, 1, "x") - .4; qs = L.quizzes[st]; L.answers(st, [(x, y, rx, ry) for x, y in pos]); i0 = "abc".index(right)
        for i, h in zip("abc", texts): L.label(st + i, h, ts)
        M.append((q0 + .7, 1.6, pl(tx(ask, size, 960, qy)))); M.append((xe, 1.4, big))
        def f(out, fg, t):
            if not q0 < t < end + 1: return
            for i, (x, y) in enumerate(pos):
                r_ = i == i0; hot = ez((t - qs[1]) / .5) * r_; dim = ez((t - qs[1]) / .6) * (not r_); k = ez((t - q0 - 1.7 - .3 * i) / .8) * (1 - ez((t - xe) / .8)); X_ = x + (1 - ez((t - q0 - 1.7 - .3 * i) / 1.2)) * -160 + 5 * math.sin(t * .7 + i); Y_ = y + 4 * math.sin(t * .9 + 2 * i); hot > .01 and ring(out, X_, Y_, rx * 1.12, t, hot * k, GOLD, flat=.68, open_=.14)
                leaf(out, X_, Y_, rx, ry, k, hot, dim, (-.62, -2.5, -.75)[i], t, st + "leaf" + "abc"[i]); L.say(out, st + "abc"[i], X_, Y_ + 4, k * (1 - .6 * dim), GOLD if r_ and t > qs[1] else CREAM); flower(out, X_ + rx * .60, Y_ - ry * .98, 120, hot * k)
        L.behind.append(f); L.over.append(lambda fg, t: L.think(fg, st, ty, t))
    x11 = c["s11"]; quiz("s10", x10, 0, "فِي أَيِّ مِثَالٍ إِدْغَامٌ بِغُنَّةٍ<q>؟</q>", 125, 170, [(1430, 500), (900, 690), (370, 500)], 262, 172, ("مِن وَلِيّٖ", "مِن رَّبِّكَ", "مَنْ ءَامَنَ"), 140, "a", 960, pl(tx("مِن وَلِيّٖ", 300, 960, 440, GOLD)), x11); B.append((x10 + 1.0, 1.4, None, MM))
    def s10(out, fg, t): t0 = at("s10", 1, "x") + .8; threads(out, [(1600, 745), (1100, 765), (700, 745), (260, 760), (-60, 745)], t, f_(t0, x11, .5)(t), cl((t - t0) / 2.4), 28, 5., 11)
    # ================================================================ s11 one word, one stone: nothing enters
    wa, yy = at("s11", "الْوَاوِ"), at("s11", "الْيَاءِ"); T4 = [wa - .3, wa + .25, yy - .1, yy + .45]   # two words with the waw, two with the ya, each on its stone when its letter is heard
    w4 = ["قِنۡوَانٞ", "صِنۡوَانٞ", "ٱلدُّنۡيَا", "بُنۡيَٰنٞ"]; on4 = [I("قِ") + "نْوَ" + I("انٞ"), I("صِ") + "نْوَ" + I("انٞ"), I("ٱلدُّ") + "نْيَ" + I("ا"), I("بُ") + "نْيَٰ" + I("نٞ")]; pos4 = [(1640, 455), (1185, 590), (725, 455), (270, 590)]; x12 = c["s12"]
    M.append((x11 + .7, 1.5, pl(tx("فِي كَلِمَةٍ وَاحِدَةٍ", 120, 960, 130)))); C.append((T4[0], 0, pl(*[Swell(q, T4[i]) for i, (w, o, (x, y)) in enumerate(zip(w4, on4, pos4)) for q in (tx(w, 150, x, y), tx(o, 150, x, y, L.MINT))])))
    def s11(out, fg, t):
        if not x11 < t < x12 + 1.5: return
        for i, (x, y) in enumerate(pos4): stone(out, x, y, 200, 124, f_(T4[i] - .3, x12 + .4, .7, .8)(t), i + 1.)
    # ================================================================ s12 the noon on the bank, the waw on the lake
    ws = at("s12", "يَاسِينَ") - .6; wq = at("s12", "وَالْقَلَمِ") - .6; x13 = c["s13"]; C.append((x12 + .25, 1.3, None, MM))
    M.append((x12 + .2, 1.2, pl(tx("نْ", 330, 1400, 300, GOLD)))); B.append((at("s12", "الْوَاوِ") - .5, 0, pl(Swell(tx("و", 330, 540, 330), at("s12", "الْوَاوِ") - .5)))); HALF = [("ya", "يسٓ", 1500, 672, ws, GOLD, 145), ("yr", "يَا سِينْ", 1190, 682, ws + .3, CREAM, 88), ("yb", "وَٱلۡقُرۡءَانِ", 540, 672, ws + .5, CREAM, 145), ("na", "نٓۚ", 1500, 906, wq, GOLD, 145), ("nr", "نُونْ", 1190, 916, wq + .3, CREAM, 88), ("nb", "وَٱلۡقَلَمِ", 540, 906, wq + .5, CREAM, 145)]   # large = the Mushaf (36:1-2, 68:1), small = how the name of the letter is read
    for k, h, *_, z in HALF: L.label("s12" + k, h, z)
    def s12(out, fg, t):
        """what is read on the bank, the waw on the water: the shore stays between them and nothing crosses it"""
        if not x12 < t < x13 + 1.5: return
        ring(out, 540, 425, 190, t, f_(at("s12", "الْوَاوِ"), x13)(t))
        for k, h, x, y, t0, col, _ in HALF: L.say(out, "s12" + k, x, y, f_(t0, x13, .1)(t), col, wipe=cl((t - t0) / .8))
    bx, by = L.shaykh("shore2", 1500, 715, 560, page=(x13 + 1.4, c["s14"])); w13 = ["نٓۚ", "وَٱلۡقَلَمِ", "وَمَا", "يَسۡطُرُونَ"]   # the whole aya: he does not stop after «وَٱلۡقَلَمِ» (the short silence at 9.0-9.2 of the file is the ط of «يَسۡطُرُونَ»)
    V13 = L.verse(w13, 138, 610, 400, r13, .3, [(.33, 3.45), (5.54, 7.13), (7.13, 8.42), (8.42, 11.3)], [(hide(w13, {0: "نٓۚ"}), .6, 3.4)]); M += [(x13 + .4, 1.6, pl(L.stars([(bx, by, 26)]))), (at("s13", "الْقَلَمِ") - .6, 1.6, pl(V13))]; B.append((x13 + .5, 1.6, None, MM)); keep(x13, c["s14"], 200, 250, 900, 560)
    st0 = at("s13", "يَقِفُ") - .2; L.label("stop", "يَقِفُ هُنَا", 110)
    def s13(out, fg, t):
        """the pause of the reciter after the noon (3.45-5.54 s of the file) is shown: said once by the voice, then again while it happens"""
        q = f_(st0, st0 + 2.6, .1)(t) + f_(r13 + 3.2, r13 + 5.2, .1, .3)(t)
        if q > .01: L.say(out, "stop", 700, 725, q, CREAM, wipe=cl((t - (st0 if t < r13 else r13 + 3.2)) / .7))
    # ================================================================ s14 four brooks of ghunna
    x14, x15 = c["s14"], c["s15"]; best = at("s14", "أَكْمَلُ") - .4; bad = at("s14", "أَبْرَزِ") - .6; Q4 = list(zip(("أَكْمَلُ", "كَامِلَةٌ", "نَاقِصَةٌ", "أَنْقَصُ"), (190, 370, 550, 730), (1150, 860, 570, 300)))
    for i, (h, *_) in enumerate(Q4): L.label(f"g{i}", h, 120)
    M.append((x14 + .3, 1.5, pl(tx("أَكْمَلُ", 120, 1560, 190, GOLD)))); M.append((bad, 1.4, pl(tx("مِن وَلِيّٖ", 300, 620, 420, L.CORAL)))); L.label("bad", "مِنْ غَيْرِ غُنَّةٍ", 120)
    cut = at("s14", "غَيْرِ") - .3; fx = L.n0["s14"] + L.dur("s14") + .25; M.append((fx, .9, pl(tx("مِن وَلِيّٖ", 300, 620, 420, GOLD))))   # the mistake: the ghunna goes out; then it is put right
    def s14(out, fg, t):
        if not x14 < t < x15 + 1.5: return
        for i, (h, y, ln) in enumerate(Q4):
            k = f_(x14 + 1.8 + .25 * i, bad, .5)(t); hi = ez((t - best) / .6); g = cl((t - x14 - 1.8 - .25 * i) / 1.8); r0 = 1222 - 12 * (i == 3); threads(out, [(r0, y + 6), (r0 - ln * .5, y + 14), (r0 - ln, y + 4)], t + i, k * (1 if i == 0 else 1 - .55 * hi), g, 22, 5., 9, None if i == 0 else CREAM * .8); i and L.say(out, f"g{i}", 1560, y, k * (1 - .4 * hi), CREAM)
        way_ = [(1150, 718), (850, 730), (550, 715), (250, 730), (-60, 718)]; threads(out, way_, t, f_(bad + 1.1, cut, .4, .7)(t), cl((t - bad - 1.1) / 1.6), 22, 4.8, 9); threads(out, way_, t, f_(fx + .3, x15, .3)(t), cl((t - fx - .3) / 1.5), 26, 5.2, 10)
        L.say(out, "bad", 620, 850, f_(cut, fx, .1, .4)(t), L.CORAL, wipe=cl((t - cut) / .8))
    x16 = c["s16"]; quiz("s15", x15, 0, "كَيْفَ تُدْغَمُ النُّونُ السَّاكِنَةُ وَالتَّنْوِينُ فِي الْوَاوِ وَالْيَاءِ<q>؟</q>", 92, 130, [(1400, 408), (960, 768), (520, 408)], 330, 165, ("بِلَا غُنَّةٍ", "بِغُنَّةٍ مُطَوَّلَةٍ", "لَا يُدْغَمَانِ<br>بَلْ يُظْهَرَانِ"), 105, "b", 985, pl(tx("بِغُنَّةٍ مُطَوَّلَةٍ", 260, 960, 420, GOLD)), x16)
    def s15(out, fg, t): t0 = at("s15", 1, "x") + .5; threads(out, [(1980, 660), (1500, 690), (960, 665), (420, 690), (-60, 665)], t, f_(t0, x16 + .5, .5)(t), cl((t - t0) / 2.4), 30, 5., 12)
    # ================================================================ s16 the lake under the moon, the gold still on the water
    def s16(out, fg, t): threads(out, [(1990, 985), (1500, 1000), (960, 985), (420, 1000), (-70, 985)], t, ez((t - x16 - 2.2) / 1.), cl((t - x16 - 2.2) / 4), 20, 4., 9)
    L.behind += [s01, s02, s03, s05, s06, s08, s09, s10, s11, s12, s13, s14, s15, s16]
    V.calmbox += [(x7, c["s08"] + 2, 60, 380, 620, 1080), (x13, c["s14"] + 2, 1180, 380, 1860, 1080)]
    L.YS = (92, 210, 328, 446)   # a little more air than the common one: two lines with marks above and below touched
    L.closing("s16", [("الإِدْغَامُ بِغُنَّةٍ فِي أَحْرُفِ يَنْمُو", at("s16", "أَوَّلًا")), ("تَبْقَى الْغُنَّةُ ظَاهِرَةً أَكْمَلَ مَا تَكُونُ", at("s16", "ثَانِيًا")), ("لَا إِدْغَامَ فِي الْوَاوِ وَالْيَاءِ دَاخِلَ الْكَلِمَةِ", at("s16", "ثَالِثًا")), ("تُظْهَرُ النُّونُ فِي أَوَّلِ يَاسِينَ وَالْقَلَمِ", at("s16", "رَابِعًا"))], at("s16", "بَارَكَ") - .3, praise=at("s16", "أَحْسَنْتَ"), size=72)
    # the bank, the second shaykh and the brooks are near each other: he comes and goes softly while the camera travels, never in one frame, and only when the words have left
    lay0, soft = L._shaykh_layer, f_(x13 + .55, x14 + .05, .9, .7)
    def lay(q, t):
        z = lay0(q, t); k = soft(t) if q["place"] == "shore2" else 1.
        return z if not z or k > .995 else None if k < .005 else (z[0] * k, z[1], z[2])
    L._shaykh_layer = lay
    # ================================================================ the sound: night and the swish of every change come from the engine; here the water of the valley and what happens in it
    t0 = hit
    while t0 < L.t - 1: d = min(40., L.t - .2 - t0); L.AU.append((t0, "audio/water.wav", "0.4", (0, d + .12))); t0 += d
    L.sound(hit, "sfx/drop", "0.6"); L.sound(hit + .2, "flow", "0.6")
    for t0 in (one - .1, go): L.sound(t0, "flow", "0.9")                        # the body of the noon goes in
    for t0 in (m_ - .8, at("s05", "الإِدْغَامِ") - .3, at("s12", "الْوَاوِ") - .5): L.sound(t0, "sfx/drop", "0.2")   # a letter comes up on the water
    L.sound(stay, "sfx/drop", "0.45"); L.sound(at("s06", "انْقَطَعَتِ"), "sfx/drop", "0.22"); L.sound(sk, "sfx/drop", "0.22"); L.sound(best, "flow", "0.5"); L.sound(fx + .3, "flow", "0.6")   # the gold opens; the ghunna stops; the sukoon leaves; the longest brook
    for t0 in T4: L.sound(t0, "sfx/stone", "0.25")                                # each stone comes with its word
    for t0 in (x7 + 2.2, x13 + 1.9): L.sound(t0, "sfx/page", "0.3")              # the light reaches the open Mushaf
    L.behind.append(V.strokes); return L
