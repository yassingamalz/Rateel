"""U5.L1, noon and meem with shadda. Two equal drops fall together and are one; the splash is the shadda; the jet (ghunna) lifts the letter
and holds it up, the highest of all. Story and table heard / seen: NOTES.md. Shapes: fountain.py"""
import math, cv2, numpy as np
from kit import Stage, ez, cl, W, H
import world as WD, fountain as FT, profile as PF
from opening import opening
FY = 815   # rim of the bowl of the fountain
def setup(E):
    L = Stage(E, drift=0., rest=1e6); at, tx, pl, S, M, B, C, X = L.at, L.tx, L.pl, L.S, L.M, L.B, L.C, L.X; F = np.float32
    class Mov(E.Tx):
        """a letter that is carried: pos(t) -> x, y"""
        pos = None
        def draw(s, cv, t):
            if s.pos: s.x, s.y = s.pos(t)
            super().draw(cv, t)
    class Part(Mov):
        """some pieces of a letter, from the top down (0 fatha, 1 shadda...)"""
        def draw(s, cv, t):
            key = s.id + "p" + "".join(map(str, s.want))
            if key not in E._tp:
                A, m = E.tp(s.id); n, l, st, ce = cv2.connectedComponentsWithStats((A > .25).astype(np.uint8)); o = sorted([i for i in range(1, n) if st[i, 4] > 60], key=lambda i: ce[i][1]); K = np.isin(l, [o[i] for i in s.want if i < len(o)]).astype(np.uint8); E._tp[key] = A * cv2.dilate(K, np.ones((5, 5), np.uint8)); E.META[key] = m
            old, s.id = s.id, key; s.c = getattr(s, "c", {})
            try: super().draw(cv, t)
            finally: s.id = old
    def mov(html, size, x, y, col=None, pos=None, cls=Mov, want=None): i = cls(L.job(html, size), x, y, L.CREAM if col is None else col); i.pos = pos; i.want = want; return i
    
    def foot(i, t):
        """lowest stroke of a letter that is carried"""
        if i.pos: i.x, i.y = i.pos(t)
        return L._inkbox(i)[3]
    G, CR, MI, CO = L.GOLD, L.CREAM, L.MINT, L.CORAL

    # ------------------------------------------------ 1. the clock
    D = opening(L, E, 5)   # the sea of the islands: the light becomes the moon of the lesson
    L.nar("s01", D + .5); L.nar("s02", .8); L.nar("s03", .9, 1.6); L.nar("s04", .4, 1.)
    L.nar("s05", .9, .4); r1 = L.recite("s05", "114006", .53, 7.5, .9); L.nar("s06", .3, .4); r2 = L.recite("s06", "108001", .18, 8.2, .9)
    qa, qb = L.quiz("s07"); L.nar("s08", .9, .4); r3 = L.recite("s08", "111004", 2.88, 7.1, .9); L.nar("s09", .3, .4); r4 = L.recite("s09", "101009", .33, 5.2, .9)
    L.nar("s10", .9, 1.); ra, rb = L.quiz("s11"); L.nar("s12", .9, .8); L.nar("s13", .5, 1.); L.nar("s14", .9, 2.4); L.nar("s15", .5, 4.6)
    t7x, t11x = L.n0["s07x"], L.n0["s11x"]
    # ------------------------------------------------ 2. one garden, all round it
    m3, m5, m7, m8, m10, m12, m14, m15 = [S[k] - .1 for k in ("s03", "s05", "s07", "s08", "s10", "s12", "s14", "s15")]; T_ = lambda i, *q: [("trees", i, x, h) for x, h in q]
    avenue = dict(far=T_(0, (690, 90), (780, 76), (1140, 76), (1230, 90)), mid=T_(0, (190, 330), (330, 165), (1590, 165), (1730, 330)), near=T_(0, (50, 640), (1870, 640)) + [("garden", 3, 560, 95), ("garden", 3, 1390, 95)], front=[], gap=[("trees", 4, 1100, 520, 1200)])
    court = dict(far=[], mid=T_(0, (215, 165), (345, 150), (1705, 165), (1575, 150)), near=T_(3, (-60, 430), (2240, 430)), front=[], gap=[("trees", 4, 900, 520, 1180, "f")])
    poolside = dict(far=T_(0, (780, 150), (930, 150), (1080, 150)), mid=T_(0, (700, 300), (1010, 300), (1320, 300), (1630, 300)) + [("city", 5, 1840, 330)], near=T_(4, (860, 130), (1165, 120), (1475, 130)) + [("garden", 2, 1790, 170)], front=[], gap=[])
    farside = dict(far=T_(0, (520, 130), (580, 110), (930, 120), (990, 130), (1340, 110), (1400, 130)), mid=T_(4, (640, 90), (1290, 90)), near=[], front=[], gap=[])
    O14, O15 = 420., 740.; F14, F15 = 960 - .85 * O14, 960 - .85 * O15; g_ = lambda **k: dict(kind="garden", d=2.8, **k)
    L.route(("eve", 0, g_(hour=dict(sky=1.06, glow=.9, stars=.8), dress=avenue)), ("court", m3, g_(dx=3600., dress=court, hour="night")), ("pool", m5, g_(dx=3600., dress=poolside)), ("far", m7, g_(dx=4200., dress=farside)), ("hall", m8, dict(dress=dict(lanterns=[(70, 190, .5), (560, 130, .42), (1130, 170, .5), (1790, 230, .6)]))),
            ("court", m10, g_(hour="deep")), ("far", m12, g_()), ("court", m14, g_(hour=dict(sky=1.10, glow=.9, stars=.6), off=O14)), ("court", m15, g_(hour=dict(sky=1.18, glow=1.2, stars=.4), off=O15)))
    vis = L.world.visible; pe, pf, pp, ph = L.spot("eve", 960, 862), L.spot("court", 960, FY), L.spot("pool", 0, 0), L.spot("hall", 760, 850)

    # ------------------------------------------------ 3. s01-s02: the moon that is two and one; the sound from the nose
    a1 = at("s01", "الأَوَّلِ"); mw = at("s01", "مَوْضُوعُنَا"); a2 = at("s01", "الْمُشَدَّدَتَانِ")
    M += [(0, 0, pl(L.moon())), (a1 - .6, 1.5, pl(L.moon(1290, 330, 135), L.moon(630, 330, 135))), (mw - 1., 1.3, pl(L.moon(960, 330, 160))), (at("s01", "النُّونُ", nth=2) - .5, .85, pl(tx("نَّ", 430, 1240, 380, G))), (a2 + .4, 1.3, pl(tx("النُّونُ وَالْمِيمُ", 215, 960, 235, G), tx("الْمُشَدَّدَتَانِ", 215, 960, 500, G)))]
    B += [(at("s01", "وَالْمِيمُ", nth=2) - .5, .9, pl(tx("مَّ", 430, 680, 380, G)), L.MM), (a2 + .4, 1.3, None, L.MM)]
    g1 = at("s02", "الْغُنَّةُ") - .5; g2 = at("s02", "لِلنُّونِ") - .6; g3 = at("s02", "صَوْتٌ") - .7; g4 = at("s02", "طُولَهَا")
    M += [(g1, 1.2, pl(tx("الْغُنَّةُ", 330, 960, 380, G))), (g2, .85, pl(tx("ن", 420, 1240, 360))), (g3, 1.3, pl(tx("ن", 370, 800, 275, G)))]
    B += [(at("s02", "وَالْمِيمِ") - .28, 1., pl(tx("م", 420, 680, 360)), L.MM), (g3, 1.3, pl(tx("م", 370, 400, 275, G)))]
    L.label("khay", "صَوْتٌ يَخْرُجُ مِنَ الْخَيْشُومِ", 92)
    # ------------------------------------------------ 4. s03: two drops, one letter
    d0 = at("s03", "حَرْفَانِ") - .6; ds, dm = at("s03", "سَاكِنٌ"), at("s03", "مُتَحَرِّكٌ"); f1 = at("s03", "فَالنُّونُ") + .3; e0 = at("s03", "وَالْمِيمُ") + .65; f2 = at("s03", "مِيمَانِ") + .2
    BRY, DR = 70, 205; DXR, DXL = 1330, 590; DY = BRY + 34 + DR * 1.2
    def hang(right):
        """middle of the drop: right one still, left one swinging; both fall together at f1"""
        def f(t): x = DXR if right else DXL; sw = 0. if right else .10 * math.sin((t - dm + .2) * 2.6) * ez((t - dm + .2) / .6); q = cl((t - f1) / .55); q = q * q; return x + (960 - x) * ez(q * 1.02), DY + (FY - 160 - DY) * q, sw * (1 - q)
        return f
    hR, hL = hang(True), hang(False)
    def inside(h):
        def f(t): x, y, r = h(t); d = DR * 1.42; return x - math.sin(r) * d, y - DR * 1.2 + math.cos(r) * d - 6
        return f
    nR, nL = mov("نۡ", 330, *inside(hR)(0), CR, inside(hR)), mov("نَ", 330, *inside(hL)(0), G, inside(hL)); L.label("sak", "سَاكِنٌ", 108); L.label("mut", "مُتَحَرِّكٌ", 108)
    fm = f2 + .32   # the two meems do as the drops did: together into the water, out of it as one
    def two(x0): return lambda t: (lambda q: (x0 + (960 - x0) * q, 375 + 150 * q * q))(ez((t - f2 + .45) / .75))
    M += [(m3 - .55, .9, pl(L.stars([(DXR, 130, 30)])))]; B += [(m3 - .55, .9, pl(L.stars([(DXL, 130, 30)])))]; L.boxes += [(m3 - .5, d0 + .6, x - 60, 70, x + 60, 190) for x in (DXR, DXL)]   # the letters go up before the camera leaves: no tree behind them
    M += [(d0, 1.2, pl(nR)), (f1 + .56, .85, pl(mov("نَّ", 400, 960, 440, CR, None, Part, (0, 2, 3)))), (e0, .9, pl(mov("مۡ", 400, 1190, 375, CR, two(1190)))), (fm, 1., pl(tx("مَّ", 400, 960, 375, G)))]
    B += [(d0, 1.2, pl(nL)), (f1 + .56, .5, None, L.MM), (e0, .9, pl(mov("مَ", 400, 730, 375, G, two(730))), L.MM), (fm, .5, None, L.MM)]
    sh = mov("نَّ", 400, 960, 440, G, None, Part, (1,)); lf, ld = f1 + .9, f1 + 1.9     # the golden crown leaves the water, goes round the letter, lands on it: there it is the shadda
    def shadda():
        """middle of the foot of the shadda, half its width"""
        cv = np.zeros((H, W, 4), F); sh.draw(cv, 0); ys, xs = np.where(cv[..., 3] > .4); return (xs.min() + xs.max()) / 2, ys.max(), (xs.max() - xs.min()) / 2
    SH = []
    def fly(t):
        """x, y, size of the golden crown"""
        if not SH: SH.append(shadda())
        x, y, w = SH[0]; p = ez((t - lf) / (ld - lf)); return 960 + (x - 960) * p + 300 * math.sin(math.pi * p), FY - 40 + (y - FY + 40) * p, .80 + (w / 160 - .80) * p ** 1.3
    X += [(ld, 0, pl(L.poly(lambda t: [FT.crown_poly(*fly(ld), 1., .9)], G))), (ld + .02, .75, pl(sh)), (e0 - .05, .8, None, L.MM)]
    # ------------------------------------------------ 5. s04: the jet lifts it and holds it
    j0, j1 = at("s04", "تَطْوِيلُ") - .3, at("s04", "أَكْمَلَ"); wa, wq = at("s04", "وَصْلًا"), at("s04", "وَوَقْفًا"); n4 = at("s04", "بِنُونٍ") - .4
    up4 = lambda t: ez((t - j0) / max(1., j1 - j0 + .3))
    big = mov("نَّ", 400, 960, 440, G, lambda t: (960, 440 - 170 * up4(t))); M += [(n4, 1.1, pl(big))]
    L.label("akm", "غُنَّةٌ<br>أَكْمَلَ مَا تَكُونُ", 112); L.label("was", "وَصْلًا", 112); L.label("waq", "وَوَقْفًا", 112)
    L.quiet(j0, m5, 1500, 480, 520, 380, .2)
    # ------------------------------------------------ 6. s05-s06: the verses of the noon, at the long pool
    bx, by = L.shaykh("pool", 420, 690, flip=True, page=(m5 + 1.6, m7)); VX = 1300
    w1 = ["مِنَ", "ٱلۡجِنَّةِ", "وَٱلنَّاسِ"]; w2 = ["إِنَّآ", "أَعۡطَيۡنَٰكَ", "ٱلۡكَوۡثَرَ"]; sg1, sg2 = [(.56, 1.21), (1.22, 3.73), (3.75, 7.2)], [(.2, 2.99), (3., 5.7), (5.72, 7.6)]   # seconds of the files, read on the spectrogram
    fc1 = [("<w><i>مِنَ</i></w> <w><i>ٱلۡجِ</i>نَّ<i>ةِ</i></w> <w><i>وَٱلنَّاسِ</i></w>", 1.92, 3.07), ("<w><i>مِنَ</i></w> <w><i>ٱلۡجِنَّةِ</i></w> <w><i>وَٱل</i>نَّ<i>اسِ</i></w>", 4.23, 5.28)]
    fc2 = [("<w><i>إِ</i>نَّ<i>آ</i></w> <w><i>أَعۡطَيۡنَٰكَ</i></w> <w><i>ٱلۡكَوۡثَرَ</i></w>", .41, 1.42)]
    V1 = L.verse(w1, 205, VX, 330, r1, 0.5, sg1, fc1, until=S["s06"] + .6); V2 = L.verse(w2, 160, VX - 10, 330, r2, .15, sg2, fc2, until=m7 + .2)
    star = lambda x, y: pl(L.stars([(x, y, 30)])); M += [(m5 + .5, 1.8, star(bx, by)), (at("s05", "سُورَةِ") - .5, 1.5, pl(V1)), (S["s06"] + .1, 1.2, star(bx, by)), (at("s06", "سُورَةِ") - .5, 1.5, pl(V2))]
    L.quiet(at("s05", "سُورَةِ"), m7, VX, 330, 700, 330, .32)
    # ------------------------------------------------ 7. s08-s09: the verses of the meem, in the hall
    hx_, hy = L.shaykh("hall", 1500, 690, page=(m8 + 1.6, m10)); w3 = ["حَمَّالَةَ", "ٱلۡحَطَبِ"]; w4 = ["فَأُمُّهُۥ", "هَاوِيَةٞ"]; sg3, sg4 = [(2.86, 5.49), (5.5, 6.8)], [(.31, 2.78), (2.8, 4.7)]   # 111:4 from the first letter of its second word
    fc3 = [("<w><i>حَ</i>مَّ<i>الَةَ</i></w> <w><i>ٱلۡحَطَبِ</i></w>", 3.23, 4.05)]; fc4 = [("<w><i>فَأُ</i>مُّ<i>هُۥ</i></w> <w><i>هَاوِيَةٞ</i></w>", .9, 1.69)]
    V3 = L.verse(w3, 175, 509, 330, r3, 2.85, sg3, fc3, until=S["s09"] + .6); V4 = L.verse(w4, 185, 620, 330, r4, .3, sg4, fc4, until=m10 - .75)
    M += [(m8 - .75, .9, star(960, 110)), (m10 - .75, .9, star(280, 330))]   # question and verse leave before the camera: nothing passes behind them
    M += [(m8 + .5, 1.8, star(hx_, hy)), (at("s08", "سُورَةِ") - .5, 1.5, pl(V3)), (S["s09"] + .1, 1.2, star(hx_, hy)), (at("s09", "سُورَةِ") - .5, 1.5, pl(V4))]; L.quiet(at("s08", "سُورَةِ"), m10, 620, 330, 700, 330, .32)
    def under(V, i):
        """x of the shining letter and lowest place where water may come"""
        A = E.tp(V.fc[i][0])[0]; xs = np.where(A.max(0) > .4)[0]; return V.x - E.tp(V.id)[1]["w"] / 2 + (xs.min() + xs.max()) / 4, V.ink() + 74
    # ------------------------------------------------ 8. the quizzes: drops on the branch
    QY, QR, QX = 236, 188, (1500, 960, 420); QC = QY + 30 + QR * 1.2; q7, q11 = L.n0["s07"] - .2, L.n0["s11"] - .2; x7, x11 = at("s07", 1, "x") - .4, at("s11", 1, "x") - .4
    M += [(q7, 1.6, pl(tx("مَاذَا نَفْعَلُ بِالْغُنَّةِ فِي النُّونِ وَالْمِيمِ الْمُشَدَّدَتَيْنِ<q>؟</q>", 92, 960, 92)))]
    for k, h, z in (("a7", "نَحْذِفُهَا", 104), ("b7", "نُطِيلُهَا<br>أَكْمَلَ<br>مَا تَكُونُ", 76), ("c7", "نُقَصِّرُهَا", 104), ("a11", "ٱلۡجِنَّةِ", 122), ("b11", "سَلَّمَ", 122), ("c11", "حَمَّالَةَ", 122)): L.label(k, h, z)
    for k, h in (("a11+", "<i>ٱلۡجِ</i>نَّ<i>ةِ</i>"), ("b11+", "<i>سَ</i>لَّ<i>مَ</i>"), ("c11+", "<i>حَ</i>مَّ<i>الَةَ</i>")): L.label(k, h, 122)   # the doubled letter alone: it lights up when the explanation names it
    s11 = (at("s11", "الْجِنَّةِ", "x"), at("s11", "سَلَّمَ", "x"), at("s11", "حَمَّالَةَ", "x"))
    for st in ("s07", "s11"): L.answers(st, [(x, round(QC), QR, round(QR * 1.2)) for x in QX])
    # ------------------------------------------------ 9. s10: one jet for both
    c0 = at("s10", "النُّونُ") - .3; c1 = at("s10", "وَالْمِيمُ") - .3; ck = at("s10", "حُكْمُهُمَا"); cu = lambda t: ez((t - ck + .4) / 1.6); CX, CU = 420, 170
    nn, mm = mov("نَّ", 380, 960 + CX, 478, G, lambda t: (960 + CX, 478 - CU * cu(t))), mov("مَّ", 380, 960 - CX, 450, G, lambda t: (960 - CX, 420 - (CU + 5) * cu(t)))
    M += [(max(c0, m10 + 1.), .85, pl(nn))]; B += [(max(c1, m10 + 2.), 1.1, pl(mm), L.MM), (q11 - .05, 1.7, None, L.MM)]; L.label("wah", "حُكْمُهُمَا وَاحِدٌ", 118)
    M += [(q11, 1.5, pl(tx("فِي أَيِّ كَلِمَةٍ مِيمٌ مُشَدَّدَةٌ<q>؟</q>", 100, 960, 108)))]
    # ------------------------------------------------ 10. s12-s13: four jets, then three rows of four
    LV = ("أَكْمَلُ", "كَامِلَةٌ", "نَاقِصَةٌ", "أَنْقَصُ"); LH = [q * .5 for q in (900, 740, 470, 250)]; LX = (1590, 1170, 750, 330); lt = [at("s12", w) for w in LV]; hi = at("s12", "الأُولَى") - .6; h13 = at("s13", "يَبْقَى") - .3
    for i, w in enumerate(LV): L.label(f"lv{i}", w, 122)
    M += [(m12 + 1., 1.3, star(LX[0], FT.POOL_Y - 40)), (hi, 1.2, pl(tx("نّ مّ", 190, LX[0], 118, G))), (h13, 1.2, pl(tx("يَبْقَى التَّنَاسُبُ", 118, 960, 105, G)))]
    TS = ((1560, 1., "تَحْقِيقٌ"), (1000, .72, "تَدْوِيرٌ"), (490, .48, "حَدْرٌ")); sp = [at("s13", w) for w in ("تَحْقِيقٍ", "تَدْوِيرٍ", "حَدْرٍ")]
    tn, th = at("s13", "التَّنَاسُبُ"), at("s13", "مَهْمَا") - .1
    for i, (_, _, w) in enumerate(TS): L.label(f"sp{i}", w, 112)
    # ------------------------------------------------ 11. s14: the mistake
    e14, w14, z14 = at("s14", "تَطْنِينُ"), at("s14", "بِتَمْوِيجِ"), S["s15"] - 2.2
    bad = lambda t: ez((t - e14 + .2) / .8) * (1 - ez((t - z14) / .7)); shake = lambda t: bad(t) * (.45 + .55 * ez((t - w14) / .5))
    n14 = mov("نَّ", 400, F14, 270, G, lambda t: (F14 + 26 * shake(t) * math.sin(t * 9.), 270 + 9 * shake(t) * math.sin(t * 13.))); M += [(m14 + 1., 1.4, pl(n14))]
    L.label("tat", "تَطْنِينُ الْغُنَّةِ", 124); L.LAB["tam"] = L.job("تَمْوِيجُ الْغُنَّةِ<br>وَهَزْهَزَةُ صَوْتِهَا", 96, 1.42); L.quiet(e14 - .3, S["s15"], 1230, 430, 540, 400, .2)
    # ------------------------------------------------ 12. s15: stars, and the picture of the lesson under them
    lines = [("الْغُنَّةُ صَوْتٌ يَخْرُجُ مِنَ الْخَيْشُومِ", at("s15", "أَوَّلًا")), ("النُّونُ الْمُشَدَّدَةُ نُونَانِ وَالْمِيمُ الْمُشَدَّدَةُ مِيمَانِ", at("s15", "ثَانِيًا")), ("حُكْمُهُمَا: غُنَّةٌ أَكْمَلَ مَا تَكُونُ وَصْلًا وَوَقْفًا", at("s15", "ثَالِثًا")), ("لِلْغُنَنِ أَرْبَعُ مَرَاتِبَ", at("s15", "رَابِعًا"))]
    mb = at("s15", "بَارَكَ") - .4; pr = at("s15", "أَحْسَنْتَ"); L.closing("s15", lines, mb, praise=pr, size=78); last = mov("نَّ", 380, F15, 275, G); B += [(lines[0][1] - .3, 1.2, pl(last), L.MM), (mb, 2., None, L.MM)]

    # ================================================ drawn things
    def furniture(out, fg, t):
        x, y = pe(t); FT.far_fountain(out, L, x, y, t)
        x, y = pf(t)
        if y < H + 60 and -1800 < x < W + 1800:
            FT.court_wall(out, x, y - FY)
            for dx in (-790, 790): q = WD.tint(E, "garden", 1, 230, WD.NEAR, .10, 0, dx < 0); WD.put(out, q, x + dx - q.shape[1] / 2, y + 180 - q.shape[0])
            wake = ez((t - f1 - .4) / .4); ring = t - f1 - .5 if t < e0 else t - f2 - .3 if t < m5 else None; over = ez((t - wa + .2) / .8) * (1 - ez((t - wq + .1) / .5)); FT.fountain(out, L, x, y, t, wake, ring, over)
        x, y = pp(t); FT.pool(out, L, x, y, t)
        if vis("hall", t):
            x, y = ph(t)
            if y < H + 100: FT.low_fountain(out, L, x, y, t)
    def nozzle(out, x, y=FT.POOL_Y): FT.P(out, FT.ell(x, y + 3, 28, 7), FT.FOAM, .4); FT.P(out, FT.ell(x, y, 14, 5), FT.RIM); FT.P(out, FT.ell(x, y - 2, 8, 3), WD.hx("#7A5A2A"))
    def on(t, a, b, d0=.6, d1=.5): return ez((t - a) / d0) * (1 - ez((t - b) / d1))
    def behind(out, fg, t):
        if t < d0 + 1.2:   # s02: the nose
            k = on(t, g3 - .2, m3 - .35, 1., .6); ln = 1 - .42 * (.5 - .5 * math.cos((t - g4) * 2.2)) if t > g4 else 1.
            PF.head(out, L, 1335, 372, t, k, ez((t - g3 - .5) / .8), ez((t - g3 - .5) / 1.6), (1315 - 340 * ln, 385))
        if d0 - .6 < t < e0 + .6:   # s03: the drops
            FT.branch(out, L, BRY, t, on(t, d0 - .5, f1 + .5, 1., 1.2), (DXR, DXL))
            for h in (hR, hL):
                x, y, r = h(t); k = ez((t - d0 - .5) / .7) * (1 - ez((t - f1 - .45) / .12)); FT.drop(out, L, x, y, DR * (.7 + .3 * ez((t - d0 - .5) / .7)), t, k, rot=-r)
            FT.splash(out, L, 960, FY - 4, (t - f1 - .45) / 2.6, t)
            if lf < t < ld:
                for i in range(1, 9): q = t - .045 * i; x, y, z = fly(max(lf, q)); FT.dot(out, x, y - 60 * z, (9 - i * .8) * z + 1, G, .75 * (1 - i / 10) * (q > lf))   # its way
                FT.P(out, FT.crown_poly(*fly(t), 1., .9 * ez((t - lf) / .4)), G, ez((t - lf) / .2), L, "golden crown")
        if f2 < t < f2 + 4: FT.splash(out, L, 960, FY - 4, (t - f2 - .22) / 1.8, t)
        if j0 - .1 < t < m5 + 1.: k = 1 - ez((t - m5 - .1) / .6); FT.jet(out, L, 960, FY - 4, max(0, FY - 4 - foot(big, t) - 24) * min(1, up4(t) * 1.4), t, k)
        for V, i, t1 in ((V1, 0, S["s06"]), (V1, 1, S["s06"]), (V2, 0, m7 - .2), (V3, 0, S["s09"]), (V4, 0, m10 - .2)):   # verses: a jet under each doubled letter while it sounds
            _, a, b = V.fc[i]; k = on(t, V.seg[0][0] - .3, t1, .4)
            if k > .01:
                x, top = under(V, i); hall_ = V in (V3, V4); y0 = 846 if hall_ else FT.POOL_Y; hh = (y0 - top) * (.10 + .90 * on(t, a, b + .1, .55, 1.3) + .30 * ez((t - b - .1) / 1.3)); x = 760 if hall_ else x
                if not hall_: nozzle(out, x)
                FT.jet(out, L, x, y0, min(hh, y0 - top), t, k, .8)
        for st, q, ta, tb, xx, ok, t0, lab in (("s07", q7, qa, qb, x7, 1, m8, "7"), ("s11", q11, ra, rb, x11, 2, m12, "11")):   # quizzes
            if not q - .2 < t < t0 + .8: continue
            FT.branch(out, L, QY, t, on(t, q + .2, t0 - .5, 1.2, .8), QX, x0=150)
            for i, x in enumerate(QX):
                k = on(t, q + 1. + .25 * i, t0 - .4, .8, .6); hot = ez((t - tb) / .4) * (i == ok); dim = ez((t - tb) / .5) * (i != ok); y0 = FT.POOL_Y if lab == "7" else FY + 160
                if lab == "7": nozzle(out, x)
                if i == ok: FT.jet(out, L, x, y0, (y0 - QC - QR * 1.2 - 22) * ez((t - tb - .2) / 1.1), t, k, .75)
                FT.drop(out, L, x, QC, QR, t, k, hot, dim); L.say(out, "abc"[i] + lab, x, QC + 44, k * (1 - .42 * dim), CR * (1 - hot) + G * hot)
                if lab == "11": L.say(out, "abc"[i] + "11+", x, QC + 44, k * on(t, s11[i] - .1, t0, .35), CR if i == ok else G)
        if ck - .6 < t < q11 + .8: k = 1 - ez((t - q11) / .5); FT.palm(out, L, 960, FY - 4, max(0, FY - 4 - max(foot(nn, t), foot(mm, t)) - 26) * cu(t), CX, t, k)
        if m12 + 1.5 < t < h13 + 1.2:   # s12
            k = 1 - ez((t - h13) / .7)
            for i, x in enumerate(LX):
                u = ez((t - lt[i] + .5) / 1.); dim = ez((t - hi) / .6) * (i > 0); nozzle(out, x); FT.jet(out, L, x, FT.POOL_Y, LH[i] * u, t, k * (1 - .55 * dim), .9); L.say(out, f"lv{i}", x, FT.POOL_Y - LH[i] - 88, k * u * (1 - .28 * dim), CR + (G - CR) * ez((t - hi) / .6) * (i == 0))
        if h13 < t < m14 + .6:   # s13: the row of the four shrinks and grows again all together (the proportion stays), draws aside, and the other speeds rise when they are named
            q = cl((t - tn) / (th - tn)); br = 1 - .42 * math.sin(math.pi * q) ** 2; p = ez((t - th) / 1.5)
            for g, (gx, z, _) in enumerate(TS):
                lit = ez((t - sp[g] + .3) / .6); k = on(t, h13 + .1, m14, .7) if g == 0 else lit * (1 - ez((t - m14) / .5))
                if k < .02: continue
                for i in range(4): x = gx + 150 - 100 * i; x = LX[i] + (x - LX[i]) * p if g == 0 else x; nozzle(out, x); FT.jet(out, L, x, FT.POOL_Y, LH[i] * z * .98 * (br if g == 0 else lit), t, k, .9 - .4 * p if g == 0 else .5, water=1 - .4 * p)
                L.say(out, f"sp{g}", gx - 10, FT.POOL_Y - LH[0] * z - 78, lit * (1 - ez((t - m14) / .5)))
        if m14 + 1.2 < t < m15 + .6:   # s14: the sound shakes
            b_ = bad(t); u = ez((t - m14 - 1.5) / 1.2) * (1 - ez((t - m15 + .1) / .5)); hh = max(0, FY - 4 - foot(n14, t) - 34); FT.spray(out, L, F14, FY - 4, hh * u, t, .9)
            if b_ > .02: FT.jet(out, L, F14, FY - 4, hh * u, t, 1., sway=shake(t), col=G * (1 - b_) + CO * b_, water=0)
            else: FT.jet(out, L, F14, FY - 4, hh * u, t, 1., water=0)
            for i in range(9):   # drops thrown off by the shaking
                q = (t * .9 + i * .37) % 1; s = -1 if i % 2 else 1; FT.dot(out, F14 + s * (60 + 210 * q), FY - 250 - 40 * (i % 4) - 120 * q + 300 * q * q, 7 - 4 * q, FT.FOAM, b_ * (1 - q) * .9)
        k = on(t, lines[0][1] + .2, mb + .2, 1.2, .9)   # s15: the picture comes back
        if k > .01: FT.jet(out, L, F15, FY - 4, max(0, FY - 4 - foot(last, t) - 24) * k, t, 1., .95)
    def over(fg, t):
        L.say(fg, "khay", 620, 625, on(t, g3 + .8, m3 - .35), wipe=cl((t - at("s02", "صَوْتٌ") + .1) / 1.8)); L.say(fg, "sak", DXR, 660, on(t, ds - .2, f1 - .1, .5, .3)); L.say(fg, "mut", DXL, 660, on(t, dm - .2, f1 - .1, .5, .3), G)
        L.say(fg, "akm", 1490, 440, on(t, j1 - .2, m5), G, wipe=cl((t - j1 + .2) / 1.6)); L.say(fg, "was", 420, 370, on(t, wa - .2, m5)); L.say(fg, "waq", 420, 530, on(t, wq - .2, m5))
        L.say(fg, "wah", 960, 330, on(t, ck - .2, q11)); L.say(fg, "tat", 1230, 290, on(t, e14 - .2, z14 + .6), CO); L.say(fg, "tam", 1230, 520, on(t, w14 - .2, z14 + .6), CR)
        L.think(fg, "s07", 770, t); L.think(fg, "s11", 770, t)
    L.behind.append(behind); L.over.append(over); inner = L._behind; L._behind = lambda out, fg, t: (furniture(out, fg, t), inner(out, fg, t))
    for k_, x, y, a, b in (("khay", 620, 625, g3, d0), ("akm", 1490, 440, j1, m5), ("was", 420, 370, wa, m5), ("waq", 420, 530, wq, m5), ("tat", 1230, 290, e14, z14 + 1.), ("tam", 1230, 520, w14, z14 + 1.), ("wah", 960, 330, ck, q11)): L.boxes.append(lambda k_=k_, x=x, y=y, a=a, b=b: (a, b, x - L.label_size(k_)[0] / 2, y - L.label_size(k_)[1] * .4, x + L.label_size(k_)[0] / 2, y + L.label_size(k_)[1] * .4))
    for i, a, b in ((big, n4, m5), (nn, c0, q11), (mm, c1, q11), (n14, m14, m15), (last, lines[0][1], mb)):   # clouds give way to the letters where they are carried
        def carried(i=i, a=a, b=b): i.x, i.y = i.pos(b) if i.pos else (i.x, i.y); return (a, b, *L._inkbox(i))
        L.boxes.append(carried)
    L.boxes += [(mb + .6, 1e6, 780, 180, 1150, 480), (-1, a1, 780, 180, 1150, 480), (mw - 1., mw + 3., 760, 160, 1170, 500), (a1 - .6, mw - .5, 440, 190, 830, 470), (a1 - .6, mw - .5, 1100, 190, 1490, 470)]
    sfx = lambda t_, n, v: L.AU.append((t_, f"audio/sfx/{n}.wav", v, None))   # the things are heard, softly, when they move
    water = lambda a, b, v, o: L.AU.append((a, "audio/water.wav", v, (o, o + b - a)))
    for t_, n, v in ((d0 - .3, "leaves", "0.22"), (f1 + .42, "drop", "0.6"), (f2 + .2, "drop", "0.5"), (j0, "bubbles", "0.35"), (wa - .1, "fall", "0.30"), (m5 + 1.7, "page", "0.35"), (m8 + 1.6, "page", "0.35"), (q7 + .3, "leaves", "0.2"), (q11 + .3, "leaves", "0.2"), (ck - .4, "bubbles", "0.35"), (lt[0] - .5, "bubbles", "0.3")): sfx(t_, n, v)
    L.sound(ld - .02, "chime", "0.35"); water(j0 + .2, m5 + .2, "1.6", 3); water(ck, q11, "1.2", 6); water(lt[0] - .4, m14, "1.1", 9); water(m14 + 1.8, m15, "1.1", 2)
    for q in B + X:   # a letter born from another track while that one is still changing brings the OLD picture back for a moment
        for k in M if len(q) > 3 and q[2] is not None else (): assert not k[0] + .06 < q[0] < k[0] + k[1], ("source still changing", q[0], k[0], k[1])
    # the stills of story/: moment of each one
    L.story = [a1 + 1.8, g4 - .3, dm + .9, f1 + 1.52, wq + .7, r1 + 4.6, t7x + 1.4, r3 + 1.1, ck + 2.2, hi + 2., w14 + 1.6, lines[3][1] + 2.2]
    return L
