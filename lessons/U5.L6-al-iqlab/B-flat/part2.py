"""second half of U5.L6 (s06-s15): the other kinds of iqlab, the sign, two quizzes, the lips, the ghunna, the closing. Shared by video A and B.
Same rule as the first half: nothing appears from nowhere, each change falls on its word, the same idea has the same sign."""
import json, math, cv2, numpy as np
F = np.float32; MINT = F((.74, 1., .62)); CORAL = F((.42, .47, .96)); INK = F((.105, .19, .05))
THINK = 6.
PROBE = None   # check_gaps.py puts a list here: every text and shape drawn is written in it
def times(g):   # the clock: called right after s05
    n, r, S, AU = g.nar, g.r, g.S, g.AU; off = g.OFFS
    def rec(s, f, a, b, tail): r[s] = g.clock(); AU.append((r[s], f"audio/husary-{f}.mp3", "voice", (a - .03, b))); g.clock(b - a + tail)
    g.clock(.9); n("s06", .5, .5); off["s06"] = .85; rec("s06", "002033", .85, 12.95, .7)
    n("s07", .5, .5); off["s07"] = 16.22; rec("s07", "022061", 16.22, 24.4, .8)
    n("s08", .5, 1.3); q = g.Q
    def quiz(s, lead): n(s, lead, .5); a = g.clock(); g.clock(THINK); b = g.clock(); g.clock(1.5); g.n0[s + "x"] = g.clock(); AU.append((g.clock(), f"audio/orus-{g.D[s]}-x.wav", "voice", None)); g.clock(g.dur(s, "x") + .8); q[s] = (a, b); AU.append((b + .05, "audio/chime.wav", "0.7", None))
    quiz("s09", 1.5); n("s10", .5, .7); n("s11", .7, .9); n("s12", 1.5, 1.0); n("s13", 1.6, .5); off["s13"] = 10.69; rec("s13", "005038", 10.69, 22.95, .9)
    quiz("s14", 1.7); n("s15", .7, 4.2)
def keys(g):
    """what the letters do"""
    E, tx, at, S, r = g.E, g.tx, g.at, g.S, g.r; M, B, C, MM = g.M, g.B, g.C, g.MM; pl = lambda *i: E.Plate(*i); GOLD, CREAM = E.GOLD, E.CREAM; X = lambda s, i: g.n0[s + "x"] + g.AL[f"orus-{g.D[s]}-x"]["words"][i][1]
    g.X = X; g.c6, g.c7, g.c8, g.c9 = S["s09"] - .2, S["s12"] - .2, S["s13"] - .2, S["s14"] - .2
    def verse(s, words, size, x, segs, fc, ls):   # fc: noon part, ba part (html); ls: when the ghunna sounds in the recording
        o = g.OFFS[s]; R_ = lambda t: t - r[s] + o; a, b = fc; f = [(a, R_(g.hl[s][0]), R_(g.hl[s][1])), (b, R_(g.hl[s][1]), R_(g.hl[s][2])), (a, ls[0], ls[1]), (b, ls[1], ls[1] + .7)]; return g.Verse(words, size, x, 400, r[s], o, segs, f, (ls[0], ls[1]))
    # s06: "this is a noon with sukoon - after it a ba - in the same word": the two letters flow into one word, the word opens into its verse
    g.hl = {"s06": (at("s06", 9) + .3, at("s06", 10) + .1, r["s06"]), "s07": (at("s07", 7), at("s07", 11), r["s07"]), "s13": (at("s13", 8), at("s13", 11), r["s13"])}
    M += [(at("s06", 1) - .55, 1.1, pl(tx("نۡ", 400, 920, 400, GOLD))), (at("s06", 5) - .1, 1.2, pl(tx("أَنۢبِئۡهُم", 225, 690, 410, GOLD)))]; B += [(at("s06", 4) - .75, 1.0, pl(tx("ب", 400, 420, 400)), MM), (at("s06", 5) - .1, 1.2, None, MM)]
    g.V6 = verse("s06", ["قَالَ", "يَٰٓـَٔادَمُ", "أَنۢبِئۡهُم", "بِأَسۡمَآئِهِمۡۖ"], 128, 640, [(.85, 1.76), (1.77, 5.01), (5.02, 7.86), (7.87, 12.5)], ("<w><i>قَالَ</i></w> <w><i>يَٰٓـَٔادَمُ</i></w> <w><i>أَ</i>نۢ<i>بِئۡهُم</i></w> <w><i>بِأَسۡمَآئِهِمۡۖ</i></w>", "<w><i>قَالَ</i></w> <w><i>يَٰٓـَٔادَمُ</i></w> <w><i>أَنۢ</i>بِ<i>ئۡهُم</i></w> <w><i>بِأَسۡمَآئِهِمۡۖ</i></w>"), (5.45, 6.6)); M += [(at("s06", 8) - .1, 1.5, pl(g.V6))]
    # s07: the tanween, then the ba; both flow into their verse
    M += [(at("s07", 1) - .65, 1.1, pl(tx("ـً ـٍ ـٌ", 250, 920, 420, GOLD)))]; B += [(at("s07", 3) - .75, 1.0, pl(tx("ب", 400, 380, 400)), MM), (at("s07", 4) - .05, 1.4, None, MM)]
    g.V7 = verse("s07", ["وَأَنَّ", "ٱللَّهَ", "سَمِيعُۢ", "بَصِيرٞ"], 160, 660, [(16.22, 17.96), (17.97, 19.40), (19.41, 22.01), (22.02, 24.10)], ("<w><i>وَأَنَّ</i></w> <w><i>ٱللَّهَ</i></w> <w><i>سَمِي</i>عُۢ</w> <w><i>بَصِيرٞ</i></w>", "<w><i>وَأَنَّ</i></w> <w><i>ٱللَّهَ</i></w> <w><i>سَمِيعُۢ</i></w> <w>بَ<i>صِيرٞ</i></w>"), (20.95, 22.0)); M += [(at("s07", 4) - .05, 1.4, pl(g.V7))]
    # s08: the sign: the sukoon of the noon becomes a small meem; the second damma of the tanween becomes a small meem
    M += [(at("s08", 1) - .1, 1.3, pl(tx("نۡ", 420, 900, 420, GOLD))), (at("s08", 8) - .1, 1.1, pl(tx("نۢ", 420, 900, 420, GOLD)))]; C += [(at("s08", 4) - .15, 1.0, pl(tx("م", 230, 420, 330, CREAM)), MM), (at("s08", 8) - .1, 1.1, None, MM), (at("s08", 11) - .55, 1.0, pl(tx("ـٌ", 420, 400, 470, GOLD)), MM), (at("s08", 14) - .1, 1.1, pl(tx("ـُۢ", 420, 400, 470, GOLD)))]
    # s09: both signs become the question; three answers breathed out by the shell
    q9 = g.n0["s09"] - .2; M += [(q9, 1.6, pl(tx("مَا عَلَامَةُ الإِقْلَابِ<q>؟</q>", 115, 960, 122, CREAM)))]; C += [(q9, 1.6, None, MM)]; g.q9 = q9
    M += [(X("s09", 1) - .4, 1.5, pl(tx("نۢ", 330, 960, 430, GOLD))), (X("s09", 7) - .1, 1.2, pl(tx("نۢ", 300, 1290, 420, GOLD)))]; C += [(X("s09", 7) - .1, 1.2, pl(tx("ـُۢ", 330, 620, 470, GOLD)), MM)]
    # s10: the meem that was a noon; it becomes the two lips that say it
    M += [(at("s10", 2) - .35, 1.2, pl(tx("م", 420, 960, 390, GOLD))), (at("s10", 6) - .5, 1.1, pl(E.Sh(lips(g), GOLD)))]; C += [(at("s10", 2) - .35, 1.2, None, MM)]
    # s12: out of the closed lips comes the thread of the ghunna; it is the second of four
    M += [(g.n0["s12"] - .7, 1.7, pl(E.Sh(thread(g, 1), GOLD)))]
    # s13: the sound goes into the Mushaf in the garden, and comes out as the verse
    M += [(g.c8 + .5, 1.7, pl(g.stars([(1376, 640, 30)])))]
    g.V13 = verse("s13", ["جَزَآءَۢ", "بِمَا", "كَسَبَا"], 200, 690, [(10.69, 14.10), (14.11, 15.15), (15.16, 16.87)], ("<w><i>جَزَآ</i>ءَۢ</w> <w><i>بِمَا</i></w> <w><i>كَسَبَا</i></w>", "<w><i>جَزَآءَۢ</i></w> <w>بِ<i>مَا</i></w> <w><i>كَسَبَا</i></w>"), (12.9, 14.1)); M += [(at("s13", 5) - .6, 1.5, pl(g.V13))]
    # s14: home, the city of the beginning
    q14 = g.n0["s14"] - .3; M += [(q14, 1.6, pl(tx("فِي أَيِّ مِثَالٍ إِقْلَابٌ<q>؟</q>", 115, 960, 132, CREAM)))]; g.q14 = q14
    M += [(X("s14", 0) - .5, 1.4, pl(tx("مِنۢ بَعۡدِ", 270, 960, 400, GOLD)))]
    # s15: well done; four stars, one for each thing learned; at the end they are again the moon of the beginning
    M += [(at("s15", 2) - .3, 1.3, pl(tx("أَحْسَنْتَ", 300, 960, 380, GOLD))), (at("s15", 5) - .5, 1.2, pl(g.stars([(1590, y, 30) for y in YS]))), (at("s15", 28) - .3, 1.9, pl(E.Sh(E.moon(960, 330, 135), GOLD)))]
    g.ends = at("s15", 28) - .3
YS = (110, 216, 322, 428)
def lips(g):
    """two flat lips; gap(t): how far they are open"""
    at = g.at; ez = g.E.ez; c0 = at("s10", 8) - .1; o1 = at("s11", 3) - .1; c1 = at("s11", 13) + .6; g.gap = lambda t: 92 * (1 - ez((t - c0) / .9)) + 58 * ez((t - o1) / .6) * (1 - ez((t - c1) / .8)); g.lipt = (c0, o1, c1)
    def f(t):
        q = g.gap(t); L = np.zeros((g.E.H, g.E.W), F); x = np.linspace(-1, 1, 90); cx, cy = 960, 350; w = 300 - .25 * q
        up = -(74 * (1 - np.abs(x) ** 2.2) * (1 - .24 * np.exp(-(x / .16) ** 2))); inner = q / 2 * (1 - x * x) ** .7; low = 92 * (1 - np.abs(x) ** 2.4)
        for a, b in ((up - inner, -inner - 2.5 * (1 - x ** 8) + 4 * np.sin(x * math.pi * 1.5) * .8), (inner + 2.5 * (1 - x ** 8) + 4 * np.sin(x * math.pi * 1.5) * .8, inner + low)): cv2.fillPoly(L, [(np.vstack([np.stack([cx + x * w, cy + a], 1), np.stack([cx + x * w, cy + b], 1)[::-1]]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
        return L, (0, 0)
    return f
LEN = (900, 740, 470, 250); LY = (125, 243, 361, 479)
def thread(g, i):
    def f(t):
        L = np.zeros((g.E.H, g.E.W), F); u = np.linspace(0, 1, 160); x = 1330 - LEN[i] * u
        for j in range(3): y = LY[i] + (j - 1) * 13 + 11 * np.sin(u * LEN[i] / 62 - t * 3.2 + j * .9); w = (6.4 - 1. * abs(j - 1)) * np.sin(np.pi * np.clip(u, .02, 1)) ** .6 + .3; cv2.fillPoly(L, [(np.vstack([np.stack([x, y - w], 1), np.stack([x, y + w], 1)[::-1]]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
        return L, (0, 0)
    return f
def draw(g):
    """what is not a letter in motion: bubbles, tablets, labels, light. returns (light, under) for the two layers"""
    E, at, S, r, X = g.E, g.at, g.S, g.r, g.X; ez, cl = E.ez, E.cl; import hinge, world as WD; GOLD, CREAM = E.GOLD, E.CREAM; tid = {}
    T = lambda h, s: g.job(h, s, 1.15 if "<br>" in h else 1.5); TXT = {}
    def lab(k, h, s): TXT[k] = T(h, s)
    for k, h, s in (("a9", "رَأْسُ خَاءٍ<br>بِلَا نُقْطَةٍ", 68), ("b9", "مِيمٌ<br>صَغِيرَةٌ", 68), ("c9", "تَشْدِيدُ<br>الْحَرْفِ التَّالِي", 68), ("ga", "نۡ", 190), ("gb", "نۢ", 190), ("gc", "بّ", 190), ("n1", "دُونَ مُجَافَاةٍ", 105), ("n2", "وَلَا كَزٍّ", 105), ("tn", "تَنْبِيهٌ", 135), ("fr", "لَا تَتْرُكْ فُرْجَةً بَيْنَ الشَّفَتَيْنِ", 105),
                    ("l0", "أَكْمَلُ", 86), ("l1", "كَامِلَةٌ", 86), ("l2", "نَاقِصَةٌ", 86), ("l3", "أَنْقَصُ", 86), ("lx", "النُّونُ وَالْمِيمُ الْمُخْفَاتَانِ", 74), ("a14", "مِن مَّالٖ", 130), ("b14", "مِّنۡ خَيۡرٖ", 130), ("c14", "مِنۢ بَعۡدِ", 130), ("fn", "<i>مِ</i>نۢ <i>بَعۡدِ</i>", 270), ("fb", "<i>مِنۢ</i> بَ<i>عۡدِ</i>", 270),
                    ("p0", "الإِقْلَابُ: تَحْوِيلُ النُّونِ وَالتَّنْوِينِ عِنْدَ الْبَاءِ مِيمًا مُخْفَاةً", 74), ("p1", "عَلَامَتُهُ مِيمٌ صَغِيرَةٌ", 74), ("p2", "تَنْطَبِقُ الشَّفَتَانِ بِلَا فُرْجَةٍ", 74), ("p3", "الْغُنَّةُ فِيهِ كَامِلَةٌ", 74), ("bk", "بَارَكَ اللَّهُ فِيكَ", 150)): lab(k, h, s)
    cc = {}
    def say(cv, k, x, y, a, col=CREAM, sc=1., wipe=1., right=False):
        """a line of text; wipe 0..1 uncovers it from right to left"""
        if a < .01 or wipe <= 0: return
        A, m = E.tp(TXT[k]); q = round(sc * 40) / 80
        if (k, q) not in cc: cc[k, q] = cv2.resize(A, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
        al = cc[k, q]; h, w = al.shape; al = al * a
        if wipe < 1: al = al * np.clip((np.arange(w, dtype=F) - (w + 60) * (1 - wipe) + 60) / 60, 0, 1)[None]
        if PROBE is not None and a > .4: PROBE.append(("text", k, (al, x - w / 2, y - h / 2)))
        E.put(cv, np.dstack([al[..., None] * col, al]), x - (w - m["w"] / 2 * 0 if right else w / 2), y - h / 2)
    q9, q14 = g.q9, g.q14; (a9, b9), (a14, b14) = g.Q["s09"], g.Q["s14"]; blow = at("s09", 2) - .1; SH2 = hinge.Shell(lambda t: g.SW["f"](t), 400, at("s11", 3) - .1, blow - .35, 1e6, 1e6 + 1, 1e6 + 3); CX = (1530, 960, 390); up9 = at("s10", 2) - .4; dv = X("s09", 7) - .1
    TB = [(1500, 465), (960, 465), (420, 465)]; g.rects = {"s09": [dict(id=i, x=x, y=490, rx=235, ry=215) for i, x in zip("abc", CX)], "s14": [dict(id=i, x=x, y=y, rx=225, ry=195) for i, (x, y) in zip("abc", TB)]}
    BX = lambda a, b, k, x, y: (a, b, x - E.tp(TXT[k])[1]['w'] / 2, y - 45, x + E.tp(TXT[k])[1]['w'] / 2, y + 45)
    g.BOX = lambda: [BX(at('s12', 3) - .5, g.c8 + 1, f'l{i}', 1500, LY[i]) for i in range(4)] + [BX(at('s12', 10), g.c8, 'lx', 300, LY[1])] + [BX(at('s15', (6, 15, 19, 24)[i]), g.ends + .8, f'p{i}', 1540 - E.tp(TXT[f'p{i}'])[1]['w'] / 2, YS[i]) for i in range(4)] + [BX(g.ends + .5, 1e6, 'bk', 960, 570)] + [(at('s12', 4), g.c8, 1330 - LEN[i], LY[i] - 30, 1330, LY[i] + 30) for i in range(4)]
    def think(out, a, b, y, t):   # the time to think: a thread of light that grows shorter
        k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a)))
        if PROBE is not None and k > .4 and w > 2: PROBE.append(('box', 'time thread', (960 - w - 9, y - 9, 960 + w + 9, y + 9)))
        if k > .01 and w > 2: p = lambda e: cv2.line(out, (int((960 - w) * 8), y * 8), (int((960 + w) * 8), y * 8), tuple(float(v) * k for v in GOLD * e) + ((k,) if out.shape[2] == 4 else ()), 6, cv2.LINE_AA, 3); p(1.); cv2.circle(out, (int(960 - w), y), 9, tuple(float(v) * k for v in GOLD) + (k,), -1, cv2.LINE_AA); cv2.circle(out, (int(960 + w), y), 9, tuple(float(v) * k for v in GOLD) + (k,), -1, cv2.LINE_AA)
    def tablet(out, x, y, w, h, k, hot, dim):
        """an answer in the city: a niche of light, the arch of the hall"""
        u = np.linspace(-1, 1, 60); top = y - h / 2; d = np.abs(u); arch = top + h * .30 * (1 - np.sqrt(np.clip(1 - d ** 1.7, 0, 1))) - 26 * np.clip(1 - d * 4, 0, 1) ** 1.5; P = lambda e: (np.vstack([np.stack([x + u * (w / 2 + e), arch - e], 1), [[x + w / 2 + e, y + h / 2 + e], [x - w / 2 - e, y + h / 2 + e]]]) * 8).astype(np.int32)
        L = np.zeros((E.H, E.W), F); cv2.fillPoly(L, [P(0)], 1., cv2.LINE_AA, 3); R = np.zeros((E.H, E.W), F); cv2.fillPoly(R, [P(6)], 1., cv2.LINE_AA, 3); rim = np.clip(R - L, 0, 1); a = k * (1 - .75 * dim)
        if PROBE is not None and k > .4: PROBE.append(("mask", "tablet", rim))
        if hot > 0: WD.lit_(out, cv2.resize(cv2.GaussianBlur(R[::4, ::4], (0, 0), 16), (E.W, E.H)) * .55 * hot * k)
        m = (L * .74 * a)[..., None]; out[:] = out * (1 - m) + (INK + F((.02, .10, .10)) * hot) * m; m = (rim * a)[..., None]; out[:] = out * (1 - m) + (GOLD * (1 - hot) + MINT * hot) * m
    def light(out, fg, t):
        if g.c6 < t < g.c7 + 2.4: SH2.draw(out, t)
        if g.c8 < t < g.c9 + 2.4:   # the shaykh waits in the garden
            ly = np.zeros((E.H, E.W, 4), F); dx, dy = g.SW["b"](t); g.REC2.x, g.REC2.y = 1480 + dx, 700 + dy; g.REC2.draw(ly, t); sh = cv2.resize(cv2.GaussianBlur(ly[::4, ::4, 3], (0, 0), 12), (E.W, E.H)); out *= 1 - np.clip(sh * .5, 0, .4)[..., None]; out *= 1 - ly[..., 3:]; out += ly[..., :3]
            k = ez((t - g.c8 - 1.6) / 1.) * (1 - ez((t - g.c9) / .8)); WD.lit_(out, (.30 + .05 * math.sin(t * 2)) * k * np.exp(-((WD.X[None] - 1372) / 190) ** 2 - ((WD.Y - 640) / 120) ** 2))
        q = ez((t - at("s13", 5) + .6) / 1.2) * (1 - ez((t - g.c9) / .8))
        if q > 0: out *= 1 - .5 * q * np.exp(-(((E._g[1] - 690) / 560) ** 4 + ((E._g[0] - 410) / 230) ** 4))[..., None]
        for V, a, b in ((g.V6, r["s06"], S["s07"]), (g.V7, r["s07"], S["s08"]), (g.V13, r["s13"], S["s14"])):
            if a - .3 < t < b: V.light(out, t)
        # the sign: the small meem shines where it is born
        for t0, x, y, t1 in ((at("s08", 9), 890, 268, g.c6), (at("s08", 15), 392, 330, g.c6), (X("s09", 2), 952, 320, dv), (dv + 1.2, 1284, 318, up9), (dv + 1.2, 614, 352, up9)):
            k = ez((t - t0) / .5) * (1 - ez((t - t1) / .4))
            if k > .01: WD.lit_(out, .5 * k * (.8 + .2 * math.sin(t * 4)) * np.exp(-((WD.X[None] - x) / 85) ** 2 - ((WD.Y - y) / 75) ** 2))
        if blow < t < up9 + 1.8:   # three answers in three bubbles; the right one stays and holds the sign, then divides
            for i, x in enumerate(CX):
                t0 = blow + .28 * i; k = ez((t - t0) / 1.2); rx_, ry_ = SH2.rim(t0); X_ = rx_ + (x - rx_) * k; Y_ = ry_ + (490 - ry_) * k + 7 * math.sin(t * 1.3 + i * 2); s = max(k, .03); go = ez((t - b9) / 1.1) if i != 1 else 0.; a = 235 * s; b = 215 * s; Y_ -= go * 760; al = 1.
                if i == 1:
                    h = ez((t - b9) / .5); z = ez((t - X("s09", 1) + .4) / 1.3); a += (60 * z + 14 * h * (1 - z)); b += (65 * z + 14 * h * (1 - z)); Y_ -= 70 * z; q = ez((t - dv) / 1.2); u = ez((t - up9) / 1.5) * 1150
                    if q > 0:
                        for sg, cx, aa, bb in ((1, 1290, 255, 240), (-1, 630, 300, 240)): g.bubble(out, 960 + (cx - 960) * q, Y_ - u * (1 + .12 * sg), a + (aa - a) * q, b + (bb - b) * q, 1.)
                        continue
                    if h > 0: WD.lit_(out, .34 * h * np.exp(-((WD.X[None] - X_) / 270) ** 2 - ((WD.Y - Y_) / 250) ** 2))
                m = (np.clip((1 - np.hypot((WD.X[None] - X_) / max(a, 5), (WD.Y - Y_) / max(b, 5))) * 14, 0, 1) * .42 * k)[..., None]; out[:] = out * (1 - m) + INK * m   # a quiet ground for the words
                g.bubble(out, X_, Y_, max(a, 5), max(b, 5), 1.)
                f = ez((t - t0 - .7) / .5) * (1 - (ez((t - X("s09", 1) + .4) / .5) if i == 1 else 0)); c = "abc"[i]
                if f > .01: say(out, "g" + c, X_, Y_ - 88, f, GOLD, 1.); say(out, c + "9", X_, Y_ + 78, f, CREAM)
        if q14 + .4 < t < X("s14", 0) + 1.2:
            for i, (x, y) in enumerate(TB):
                k = ez((t - q14 - .7 - .25 * i) / .8) * (1 - ez((t - X("s14", 0) + .4) / .8)); ok = i == 2; h = ez((t - b14) / .4) * ok; d = ez((t - b14) / .5) * (not ok)
                if k > .01: tablet(out, x, y + 40 * (1 - k), 430, 350, k, h, d); say(out, "abc"[i] + "14", x, y + 45 + 40 * (1 - k), k * (1 - .65 * d), CREAM * (1 - h) + GOLD * h, 1.)
        c0, o1, c1 = g.lipt; k = ez((t - o1 - .1) / .5) * (1 - ez((t - c1) / .6))   # the wrong gap: the sound leaks out
        if k > .01: gp = g.gap(t); m = (np.exp(-((WD.X[None] - 960) / 215) ** 4 - ((WD.Y - 350) / (6 + gp * .5)) ** 2) * k * .85)[..., None]; out[:] = out * (1 - m) + CORAL * m
        if k > .01:
            for j in range(9): u = ((t - o1) * .55 + j / 9) % 1; g.bubble(out, 960 + (j - 4) * 34 * (1 + u) + 14 * math.sin(t * 3 + j), 345 - 330 * u, 5 + 9 * u, 5 + 9 * u, k * (1 - u) * .9)
        t4 = at("s12", 4) - .1; k4 = 1 - ez((t - g.c8 - .3) / .7)   # the four degrees of ghunna: four threads
        if t > at("s12", 3) - .5 and k4 > .01:
            for i in range(4):
                k = (ez((t - (at("s12", 3) - .4 if i == 1 else t4 + .22 * i)) / .7)) * k4
                if i != 1 and k > .01: m = (thread(g, i)(t)[0] * k * .55 * np.clip((WD.X[None] - (1330 - LEN[i] * k)) / 40, 0, 1))[..., None]; out[:] = out * (1 - m) + CREAM * m
                say(out, f"l{i}", 1500, LY[i] - 4, k * (1 if i == 1 else .75), GOLD if i == 1 else CREAM)
            h = ez((t - at("s12", 6)) / .5) * k4; WD.lit_(out, .34 * h * (.85 + .15 * math.sin(t * 4)) * np.exp(-((WD.X[None] - 1000) / 480) ** 4 - ((WD.Y - LY[1]) / 60) ** 2)); say(out, "lx", 300, LY[1] - 4, ez((t - at("s12", 10)) / .5) * k4, CREAM, 1., cl((t - at("s12", 10)) / 1.6))
        k = ez((t - X("s14", 0)) / 1.) * (1 - ez((t - S["s15"] - .3) / .8))   # the example: the same threads of ghunna under it, from the noon to the ba
        g7 = ez((t - X("s14", 7) + .2) / .4) * k
        if g7 > .01:
            for j in range(3): u = np.linspace(0, 1, 90); x = 1050 - 190 * u; y = 610 + (j - 1) * 15 + 9 * np.sin(u * 7 - t * 3.4 + j); w = (3.8 - .5 * abs(j - 1)) * np.sin(np.pi * u) ** .7 + .2; L = np.zeros((E.H, E.W), F); cv2.fillPoly(L, [(np.vstack([np.stack([x, y - w], 1), np.stack([x, y + w], 1)[::-1]]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); m = (L * g7 * .9)[..., None]; out[:] = out * (1 - m) + GOLD * m
        k = ez((t - g.ends - .8) / 1.2)
        if k > 0: out *= 1 - .42 * k * np.exp(-((WD.X[None] - 960) / 420) ** 4 - ((WD.Y - 575) / 95) ** 2)[..., None]
        k = ez((t - at("s15", 5)) / 1.) * (1 - ez((t - g.ends) / .8))   # the sky grows quiet behind the summary
        if k > 0: out *= 1 - .45 * k * np.exp(-(((E._g[1] - 1000) / 760) ** 4 + ((E._g[0] - 350) / 330) ** 4))[..., None]
    def under(fg, t):
        for V, a, b in ((g.V6, r["s06"], S["s07"]), (g.V7, r["s07"], S["s08"]), (g.V13, r["s13"], S["s14"])):
            if a < t < b: V.under(fg, t)
        think(fg, a9, b9, 245, t); think(fg, a14, b14, 700, t)
        o = 1 - ez((t - S["s11"] + .1) / .5); say(fg, "n1", 1280, 580, o, GOLD, 1., cl((t - at("s10", 10)) / 1.)); say(fg, "n2", 640, 580, o, GOLD, 1., cl((t - at("s10", 12)) / .8))
        o = 1 - ez((t - g.c7) / .5); say(fg, "tn", 960, 140, o, CORAL, 1., cl((t - S["s11"] - .3) / .8)); say(fg, "fr", 960, 580, o, CREAM, 1., cl((t - at("s11", 3)) / 2.2))
        o = (1 - ez((t - S["s15"] - .2) / .5)); k = ez((t - X("s14", 0) - .5) / .4) * o; say(fg, "fn", 960, 400, k * (.85 + .15 * math.sin(t * 7)), MINT); say(fg, "fb", 960, 400, ez((t - X("s14", 3)) / .4) * o, MINT)
        o = 1 - ez((t - g.ends) / .6)
        for i, w in enumerate((7, 16, 20, 25 - 3)):
            t0 = at("s15", (6, 15, 19, 24)[i]) + .1
            if t > t0: A, m = E.tp(TXT[f"p{i}"]); say(fg, f"p{i}", 1540 - m["w"] / 2 + 74 * .45, YS[i] - 2, o, CREAM, 1., cl((t - t0) / (3.6 if i == 0 else 2.))); 
        say(fg, "bk", 960, 570, 1., CREAM, 1., cl((t - at("s15", 28) - .8) / 1.4))
    for t0 in (at("s15", 6), at("s15", 15), at("s15", 19), at("s15", 24)): g.AU.append((t0 - .05, "audio/chime.wav", "0.28", None))
    json.dump(dict(quiz={k: dict(ask=round(v[0], 2), resume=round(v[1] + .0, 2), answers=g.rects[k]) for k, v in g.Q.items()}, size=[E.W, E.H]), open("quiz.json", "w"), indent=1)
    return light, under
