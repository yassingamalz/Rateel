"""U5.L2 the four rules of the still noon and the tanween: the line of the water (written / heard) and the crossroads (the letter decides).
Story, table heard / seen and reasons: NOTES.md. Things drawn only here: draw.py."""
import math, cv2, numpy as np, world as WD, draw as D
from kit import Stage, MINT, CORAL, W, H, F, ez, cl
from draw import CY, XI
from opening import opening
NUN = "نۡ"
def setup(E):
    L = Stage(E, drift=0.); type(L.world.cam).slow = 0.   # the camera stands still: what is written and its reflection stay in their place
    job_ = L.job; L.job = lambda h, *a, **k: job_(h.replace("\u0652", "\u06e1"), *a, **k)   # one sukoon on the whole screen, the head of a kha as in the mushaf (the font draws U+0652 as a small circle)
    at, tx, pl, S, r, M, B, C, X = L.at, L.tx, L.pl, L.S, L.r, L.M, L.B, L.C, L.X; GOLD, CREAM = L.GOLD, L.CREAM; WET = F((.66, .86, .80))   # letters lying in the water, not the subject
    XE = lambda s, w, n=1: at(s, w, "x", n)
    class Part(E.Tx):
        """some strokes of a text: pick(x, y, w, h) of every stroke, in units of the letter size, says which ones"""
        def __init__(s, id, size, pick, x, y, col): s.src, s.size, s.pick = id, size, pick; super().__init__(id, x, y, col)
        @property
        def id(s):
            k = f"{s.src}#{s.pick.__name__}"
            if k not in E._tp: A, m = E.tp(s.src); n, l, st, _ = cv2.connectedComponentsWithStats((A > .12).astype(np.uint8)); on = np.zeros(n, bool); q = 2 * s.size; on[1:] = [bool(s.pick(*(v[:4] / q))) for v in st[1:]]; E._tp[k] = A * on[l]; E.META[k] = m
            return k
        id = id.setter(lambda s, v: None)
    # strokes of the signs, measured on the font (units = size of the letter)
    def damm(x, y, w, h): return x < 1.0 and y + h < 1.13
    def fath(x, y, w, h): return .6 < x < .95 and y + h < 1.10 and w < .3
    def kasr(x, y, w, h): return x < .95 and y > 1.55
    def kasr2(x, y, w, h): return y > 1.66
    def rest(x, y, w, h): return y <= 1.66
    def word(html, size, x, y, pick): i = L.job(html, size); return [E.Tx(i, x, y, CREAM), Part(i, size, pick, x, y, GOLD)]
    # ------------------------------------------------------------ the clock
    O7, O14 = 25.86, 6.95   # where the recitation starts inside the two files; the times of the words below were read on their spectrum (the hamza of 27:8 closes at 6.91). Before each one more than a second of quiet
    D0 = opening(L, E, 5, moon=(960, 330))   # the map of the islands: the light becomes the moon of the first scene
    L.nar("s01", D0 + .5, 3.4); L.nar("s02", .5, 1.6); L.nar("s03", .7, 1.3); L.nar("s04", .8, 1.8); L.nar("s05", .8, 1.5); a6, b6 = L.quiz("s06", 1.8); L.nar("s07", 1.6, 1.2); L.recite("s07", "002256", O7, 30.2, 1.2)
    L.nar("s08", 1.9, .9); L.nar("s09", .5, 1.3); 
    # after each rule its example, in the reciter's voice, from the beginning of the aya or from a real pause to a real pause; all that is recited is written.
    # file, from - to, words with their start (each ends where the next begins), end of the last, which two words hold the rule, their letters that shine, when
    EX = [("s10", "065003", .11, 5.75, [("وَيَرۡزُقۡهُ", .12), ("مِنۡ", 1.90), ("حَيۡثُ", 2.43), ("لَا", 3.43), ("يَحۡتَسِبُ", 4.09)], 5.55, 1, ("<i>مِ</i>نۡ", "حَ<i>يۡثُ</i>"), (2.18, 2.75)),
          ("s11", "020099", 11.58, 18.90, [("وَقَدۡ", 11.62), ("ءَاتَيۡنَٰكَ", 12.56), ("مِن", 14.93), ("لَّدُنَّا", 15.20), ("ذِكۡرٗا", 17.39)], 18.62, 2, ("<i>مِ</i>ن", "لَّ<i>دُنَّا</i>"), (15.15, 15.90)),
          ("s12", "005041", 39.43, 45.25, [("يُحَرِّفُونَ", 39.45), ("ٱلۡكَلِمَ", 40.81), ("مِنۢ", 41.78), ("بَعۡدِ", 42.81), ("مَوَاضِعِهِۦ", 43.55)], 44.95, 2, ("<i>مِ</i>نۢ", "بَ<i>عۡدِ</i>"), (42.05, 43.10)),
          ("s13", "004032", 23.05, 26.85, [("وَسۡـَٔلُواْ", 23.10), ("ٱللَّهَ", 23.99), ("مِن", 24.84), ("فَضۡلِهِۦٓ", 25.83)], 26.55, 2, ("<i>مِ</i>ن", "فَ<i>ضۡلِهِۦٓ</i>"), (25.10, 26.05))]
    for (s_, f, a, b, *_), lead in zip(EX, (.5, .6, .6, .6)): L.nar(s_, lead, 1.1); L.recite(s_, f, a, b, 1.5)
    L.nar("s14", 1.7, 1.3); L.recite("s14", "027008", O14, 23.6, .9)
    a15, b15 = L.quiz("s15", 2.6); L.nar("s16", 1.1, 2.2); L.nar("s17", .6, 5.)
    c7, c8, c14, c15 = S["s07"] - .1, S["s08"] - .1, S["s14"] - .1, S["s15"] - .1; mo = at("s17", "بَارَكَ") - .3
    # ------------------------------------------------------------ the way: lake, crossroads, lane, crossroads, lake
    lake = dict(far=[], mid=[], front=[("lake", 1, 30, 560, 1360), ("lake", 1, 1990, 470, 1350, "f")])
    L.route(("lake", 0, dict(hour="dusk", dress=lake)), ("garden", c8, dict(dx=-2500., hour="deep", dress=dict(far=[], near=[], mid=[], front=[("trees", 4, -330, 420, 1330)], gap=[]))),
            ("garden2", c14, dict(dx=-2500., dress=dict(far=[], near=[("trees", 0, 1204, 290), ("trees", 3, 868, 250), ("trees", 0, 40, 380)], mid=[("city", 5, 1545, 230)], front=[], gap=[]))),
            ("garden", c15), ("lake", mo - .2, dict(hour="night")))
    PAN = 1010.; L.world.way += [(-9., 1., 0., CY, 0.), (c7, 2.2, PAN, 0., 0.), (c8, 2.4, -PAN, 0., 0.), (mo - .2, 2.4, 0., -78., 0.)]; L.world.moves.insert(1, (c7, 2.2, "lake", (1, 0)))
    for w in (0, 1): WD._t["sea", 5 + w, (58, 66)[w], .1, 0, w == 1, tuple(WD.SEAF)] = np.zeros((4, 4, 4), F)
    for h_ in (46, 44): WD._t["sea", 5, h_, .1, 0, False, tuple(WD.SEAF)] = np.zeros((4, 4, 4), F)   # no fish behind the words in the water
    P0 = {n: L.spot(n, 0, CY * .85) for n in ("lake", "garden", "garden2")}; off = lambda n, t: P0[n](t); yw = lambda t: 742 - L.cam.at(t)[1] + L.cam.at(t)[2]
    CR = D.Crossroads(E); YA, YB = 282, 838
    # ------------------------------------------------------------ s01: two moons, two noons, one noon
    mf = E.moon(960, 0, 135)
    def moon2(t):   # the moon in the water: upside down, a little flatter
        m, (x, y) = mf(t); m = cv2.resize(m[::-1], None, fx=1, fy=.80, interpolation=cv2.INTER_AREA); return m, (x, yw(t) + ((yw(99.) - 330) if t < 99 else (yw(t) - 330) * .87) * .80 - m.shape[0] / 2)
    n1, n2 = at("s01", "النُّونِ", nth=2) - .5, at("s01", "وَالتَّنْوِينِ") - .3; ti = n2 + 2.6
    noon = lambda: tx(NUN, 300, 960, YB, GOLD)
    three = lambda size, x, y, gap: [tx(q, size, x + gap * i, y, GOLD) for q, i in zip(("ـً", "ـٍ", "ـٌ"), (1, 0, -1))]   # the tanween is always shown with its three signs
    M += [(0, 0, pl(L.moon())), (n1, 1.2, pl(tx(NUN, 380, 960, 285, GOLD))), (n2, 1.1, pl(*three(350, 960, 262, 300))), (ti, 1.4, pl(tx("أَحْكَامُ النُّونِ السَّاكِنَةِ وَالتَّنْوِينِ", 142, 960, 300, GOLD)))]
    C += [(0, 0, pl(L.sh(moon2, GOLD * .94))), (n1, 1.2, pl(noon()))]
    # ------------------------------------------------------------ s02: a noun; the noon goes on with the voice, and stops with it
    e2 = at("s02", "آخِرَ") - .3; w1, w2 = at("s02", "وَوَصْلًا") - .1, at("s02", "وَقْفًا") - .25; I2 = lambda a, b, s: [tx(a, s, 960, YB, WET), tx(b, s, 960, YB, GOLD)]
    M += [(at("s02", "نُونٌ") - .4, 1.0, pl(*three(350, 960, 262, 300))), (e2, 1.2, pl(*word("بَيْتٌ", 300, 960, YA, damm)))]
    class Right(E.Tx):
        """a word that keeps the right edge of the longer one before it: only its end changes"""
        def __init__(s, old, id, y, col): s.old = old; super().__init__(id, 0, y, col)
        x = property(lambda s: 960 + (E.tp(s.old)[1]["w"] - E.tp(s.id)[1]["w"]) / 2, lambda s, v: None)
    def out_(t): a = np.arange(12) * math.pi / 6; k = 26 * (1 - ez((t - w2 - .7) / .35)); return [np.stack([800 + k * np.sin(a), YB + 20 - k * np.cos(a)], 1)]   # the noon closes in a point of light and goes out
    body = lambda w, s=300: pl(tx(w, s, 960, YB, WET)); X += [(e2 + .5, 1.1, body("بَيْتُ<i>نۡ</i>"), L.MM)]
    C += [(e2 + .5, 1.1, pl(tx("<i>بَيْتُ</i>نۡ", 300, 960, YB, GOLD))), (w2, .7, pl(L.poly(out_)))]; X += [(w2, .9, pl(Right(L.job("بَيْتُ<i>نۡ</i>", 300), L.job("بَيْتۡ", 300), YB, WET)))]
    L.label("khatt", "خَطًّا", 120); L.label("lafz", "لَفْظًا", 120); L.label("wasl", "وَصْلًا", 104); L.label("waqf", "وَقْفًا", 104)
    # ------------------------------------------------------------ s03: three words, one noon
    d3 = [at("s03", "بَيْت", nth=1) - .45, at("s03", "بَيْت", nth=2) - .35, at("s03", "بَيْتًا") - .35]; s3 = at("s03", "مُضَاعَفَةُ") - .4
    M += [(d3[0], 1., pl(*word("بَيْتٌ", 270, 1500, YA, damm)))]; B += [(d3[1], 1., pl(*word("بَيْتٍ", 270, 960, YA, kasr)), L.MM)]; X += [(s3, 1., pl(noon()))]; C += [(d3[2], 1., pl(*word("بَيْتًا", 270, 420, YA, fath)), L.BB)]
    # ------------------------------------------------------------ s04: two kasras, the second one is the noon
    s4 = S["s04"] + .1; k1, k2, k3 = at("s04", "الأُولَى") - .4, at("s04", "وَالثَّانِيَةُ") - .1, at("s04", "دَلَالَةٌ") - .2; Y4 = 215; T4 = L.job("تٍ", 430); big = [E.Tx(T4, 960, Y4, CREAM)]
    M += [(s4, 1.2, pl(*big))]; B += [(s4, 1.2, None, L.MM)]; C += [(s4, 1.2, None, L.MM)]; X += [(s4, 1.2, None, L.MM), (k1, 1.1, body("تِ<i>نۡ</i>", 320), L.MM)]
    B += [(k2, 0, pl(Part(T4, 430, kasr2, 960, Y4, GOLD)), L.MM), (k3, 1.2, pl(tx("<i>تِ</i>نۡ", 320, 960, YB, GOLD)))]
    L.label("h1", "حَرَكَةُ الْحَرْفِ", 92); L.label("h2", "التَّنْوِينُ", 92)
    # ------------------------------------------------------------ s05: the words change, the noon in the water does not move (its left edge is fixed)
    class Left(E.Tx):
        x = property(lambda s: 800 + E.tp(s.id)[1]["w"] / 2 - 135, lambda s, v: None)
    left = lambda h, col: Left(L.job(h, 300), 0, YB, col)
    # by number: written and heard form sound the same (1, 5, 9 the word as written, 3, 7, 11 as it is said)
    w5 = [("عَلِيمًا", fath, "عَلِيمَ", at("s05", 1), at("s05", 3)), ("رَحِيمٌ", damm, "رَحِيمُ", at("s05", 5), at("s05", 7)), ("بَيْتٍ", kasr, "بَيْتِ", at("s05", 9), at("s05", 11))]
    for i, (w, p, b, ta, tb) in enumerate(w5):
        M.append((ta - .5, .95, pl(*word(w, 300, 960, YA, p)))); X.append((tb - .45, .95, pl(left(b + "<i>نۡ</i>", WET))))
        if i == 0: B.append((tb - .45, .95, pl(left(f"<i>{b}</i>نۡ", GOLD))))
    # ------------------------------------------------------------ s06: three lanterns in the water
    q6 = L.n0["s06"] - .3; QX, QY = (1500, 960, 420), 438; M += [(q6, 1.5, pl(tx("أَيْنَ تُوجَدُ نُونُ التَّنْوِينِ<q>؟</q>", 102, 960, 110))), (XE("s06", "نُونٌ") - .5, 1.3, pl(tx(NUN, 270, 1500, 850, GOLD)))]; B += [(q6, 1.4, None, L.MM)]; X += [(q6, 1.4, None, L.MM)]
    for k, h in zip("abc", ("فِي اللَّفْظِ<br>لَا فِي الْخَطِّ", "فِي الْخَطِّ<br>لَا فِي اللَّفْظِ", "فِي الْوَقْفِ<br>لَا فِي الْوَصْلِ")): L.label("q6" + k, h, 78)
    L.answers("s06", [(x, QY, 225, 245) for x in QX])
    # ------------------------------------------------------------ s07: the shaykh on the jetty; the noon shines in the water only while it is heard
    pan = PAN * .85; bx, by = L.shaykh("lake", 1500 + pan, 640 + CY * .85, 570, page=(c7 + 1.7, c8)); w = ["وَٱللَّهُ", "سَمِيعٌ", "عَلِيمٌ"]; g7 = [(25.98, 26.96), (26.97, 28.03), (28.04, 29.90)]; N7 = (27.62, 29.0); f7 = "<w><i>وَٱللَّهُ</i></w> <w><i>سَمِي</i>عٌ</w> <w><i>عَلِيمٌ</i></w>"
    V7 = L.verse(w, 190, 610, 262, r["s07"], O7, g7, [(f7, *N7)]); v7 = at("s07", "الشَّيْخِ") - .2; M += [(c7 + .4, 1.7, pl(L.stars([(1500 - 103, 592, 28)]))), (v7, 1.6, pl(V7))]; L.quiet(v7, c8, 610, 262, 640, 210, .40); L.label("n7", NUN, 270); L.label("k7", "لَفْظًا", 84)
    n7 = (r["s07"] + N7[0] - O7, r["s07"] + 29.9 - O7)   # in the water it stays to the end of the phrase, to be seen
    # ------------------------------------------------------------ s08, s09: the crossroads
    ST, LT, YS = 1078, 838, 930; ns = lambda x=ST, col=GOLD: tx(NUN, 220, x, YS, col); star = lambda: pl(L.stars([(960, 926, 24)]))
    M += [(at("s08", "وَلِلنُّونِ") - 1.0, 1.4, pl(ns()))]; B += [(at("s08", "وَالتَّنْوِينِ") - .4, 1., pl(*three(190, 796, YS - 10, 106)), L.MM), (at("s09", "بِحَسَبِ") - .5, 1., None, L.MM)]
    names = ("الإِظْهَارُ", "الإِدْغَامُ", "الإِقْلَابُ", "الإِخْفَاءُ"); o8 = [at("s08", w) - .1 for w in ("الإِظْهَارُ", "وَالإِدْغَامُ", "وَالإِقْلَابُ", "وَالإِخْفَاءُ")]
    for i, n in enumerate(names): L.label(f"n{i}", n, 88)
    YN, YP, SP = 222, 440, 256; BU = 374   # names, letters at the end of the paths, their size, centre of the bush
    PN, PL = (XI[0] + 92, XI[1] + 84, XI[2] + 98, BU), (XI[0] - 88, XI[1] - 74, XI[2] - 62, 150); LY = (YP - 58, YP + 34, YP - 12, YP + 34)   # where the noon and the letter stay
    # ------------------------------------------------------------ s10 - s13: a letter comes, lights its lantern, opens its path
    rows = (list("ءهعحغخ"), ["يـ", *"رملون"], ["ب"], list("صذثكجشقسدطزفتضظ")); pick = "حلبف"; YR = 96
    rx = [[960 + ((len(q) - 1) / 2 - j) * (150 if len(q) < 10 else 114) for j in range(len(q))] for q in rows]; ry = lambda c: YR - (18 if c in "حعغخجي" else 6 if c in "رمولنقصضزسش" else 0)
    row = lambda i: pl(*[tx(c, 104, x, ry(c), GOLD if c == pick[i] else CREAM) for c, x in zip(rows[i], rx[i])]); one = lambda i: tx(pick[i], 104, rx[i][rows[i].index(pick[i])], ry(pick[i]), GOLD)
    R0 = [at("s10", "أَحْرُفِ") - .5, at("s11", "أَحْرُفِ") - .4, at("s12", "الْبَاءِ") - .8, at("s13", "بَاقِي") - .4]   # the letters are seen in the sky
    A0 = [at("s10", "السِّتَّةِ،") + .1, at("s11", "يَرْمُلُونَ،") + .1, at("s12", "الْبَاءِ") + .1, at("s13", "الْحُرُوفِ") + .1]; A0[3] = max(A0[3], R0[3] + 1.05)         # one of them comes down beside the noon
    G0 = [max(at(s, w) - .1, a + 1.15) for s, w, a in zip(("s10", "s11", "s12", "s13"), names, A0)]                                  # its lantern lights, they walk
    F0 = [at("s10", "وَاضِحَةً."), at("s11", "تَدْخُلُ"), at("s12", "تُقْلَبُ"), at("s13", "تُخْفَى")]; F0 = [max(f, g + 1.45) for f, g in zip(F0, G0)]   # what becomes of the noon
    ends = [S["s11"], S["s12"], S["s13"], c14]; Z = (76, 70, 112, 92)
    for i, c in enumerate(pick):
        X += [(R0[i], 1., row(i), L.MM), (G0[i], 1.3, None, L.BB)]   # the letters come in the sky; when the path opens all of them flow into the one that was chosen
        B += [(A0[i], 0, pl(one(i)), L.XX), (A0[i], 1.0, pl(tx(c, 220, LT, YS - (40 if c == "ح" else 0)))), (G0[i], 1.3, pl(tx(c, SP, PL[i], LY[i])))]
        if i: M += [(ends[i - 1] - .5, 0, star()), (ends[i - 1] - .5, 1., pl(ns()))]
        if i < 3: M += [(G0[i], 1.3, pl(tx(NUN, SP, PN[i], YP, GOLD)))]
    M += [(F0[1], .9, None, L.BB), (F0[2], 1.0, pl(tx("م", SP, PN[2], LY[2], GOLD))), (F0[3], 1.5, pl(tx(NUN, 72, BU, D.CREST - 58, GOLD)))]; L.spin(F0[2]); B += [(F0[1], .9, pl(tx("لّ", SP, XI[1], LY[1], GOLD)))]
    # the example: it comes down from the letters of the rule to the square, where the noon had met the letter; at the end it goes back to being the noon that waits
    V = []; T0 = [max(at(q[0], "نَحْوُ") - .2, f + d) for q, f, d in zip(EX, F0, (.2, 1.1, 1.2, 1.7))]
    for i, (s_, _, a, b, wt, e, k, f, n) in enumerate(EX):
        w, seg = [q[0] for q in wt], [(p[1], q[1] - .01) for p, q in zip(wt, wt[1:] + [("", e + .01)])]; h = " ".join(f"<w>{f[j - k] if k <= j < k + 2 else '<i>' + v + '</i>'}</w>" for j, v in enumerate(w))
        V.append(L.verse(w, 118 if i == 2 else 130, 960, 936, r[s_], a, seg, [(h, *n)], until=ends[i])); L.quiet(T0[i], ends[i], 960, 940, 620, 100, .35); X += [(T0[i], 1.2, pl(V[i]), L.BB if i == 1 else L.MM), (ends[i] - .5, 1., None, L.MM)]
    # M flows into B for the merging: it is born again from the star of the crossroads
    # what stays over the paths while the noon goes on: the same texts at the same points
    L.label("c0n", NUN, SP); L.label("c0l", "ح", SP); L.label("c1", "لّ", SP); L.label("c2n", "م", SP); L.label("c2l", "ب", SP); L.label("c3l", "ف", SP); L.label("c1l", "ل", SP)
    # ------------------------------------------------------------ s14: the lane of the lanterns, the verse with three noons
    LX = (1770, 1430, 1090, 750); L.shaykh("garden2", 318, 704 + CY * .85, 500, flip=True, page=(c14 + 1.7, c15)); w = ["أَنۢ", "بُورِكَ", "مَن", "فِي", "ٱلنَّارِ", "وَمَنۡ", "حَوۡلَهَا"]; g14 = [(6.93, 8.09), (8.10, 9.41), (9.42, 10.41), (10.42, 10.74), (10.75, 12.41), (12.42, 13.35), (13.36, 15.08)]; i_ = lambda *q: " ".join(f"<w>{v}</w>" for v in q); h_ = lambda v: f"<i>{v}</i>"
    f14 = [(i_("<i>أَ</i>نۢ", "بُ<i>ورِكَ</i>", *map(h_, w[2:])), 7.20, 8.45), (i_(h_(w[0]), h_(w[1]), "<i>مَ</i>ن", "فِ<i>ي</i>", *map(h_, w[4:])), 9.75, 10.75), (i_(*map(h_, w[:5]), "<i>وَمَ</i>نۡ", "حَ<i>وۡلَهَا</i>"), 13.08, 13.90)]
    V14 = L.verse(w, 150, 990, 172, r["s14"], O14, g14, f14); v14 = at("s14", "سُورَةِ") - .3; M += [(c14 + .4, 1.8, pl(L.stars([(318 + 90, 662, 28)]))), (v14, 1.6, pl(V14))]; B += [(c14 - .3, 1.2, None, L.MM)]; L.quiet(v14, c15, 990, 172, 900, 150, .35)
    h14 = [(2, r["s14"] + f14[0][1] - O14 + .3), (3, r["s14"] + f14[1][1] - O14 + .3), (0, r["s14"] + f14[2][1] - O14 + .3)]   # which lantern, when
    # ------------------------------------------------------------ s15: the lanterns of the crossroads come near
    q15 = L.n0["s15"] - .4; X15 = XE("s15", "تُقْلَبُ") - .7; go = X15 + 1.7; tu = XE("s15", "مِيمًا") - .2; tu = max(tu, go + 1.5); QX15 = (1500, 960, 420)
    M += [(q15, 1.6, pl(tx("مَا حُكْمُ النُّونِ السَّاكِنَةِ إِذَا جَاءَ بَعْدَهَا حَرْفُ الْبَاءِ<q>؟</q>", 92, 960, 96))), (X15, 1.2, pl(ns())), (go, 1.3, pl(tx(NUN, SP, PN[2], YP, GOLD))), (tu, 1., pl(tx("م", SP, PN[2], LY[2], GOLD)))]; L.spin(tu)
    B += [(X15 + .1, 1.2, pl(tx("ب", 220, LT, YS)), L.MM), (go, 1.3, pl(tx("ب", SP, PL[2], LY[2])))]
    for k, n in zip("abc", names): L.label("q15" + k, n, 96)
    L.answers("s15", [(x, 440, 225, 245) for x in QX15])
    # ------------------------------------------------------------ s16: the mistake
    s16 = S["s16"] + .2; e1, e2_, e3 = [at("s16", w) - .4 for w in ("الإِدْغَامِ", "وَالإِقْلَابِ", "وَالإِخْفَاءِ.")]; wr = at("s16", "إِظْهَارُ") - .3; ok = at("s16", "فَاعْرِفْ") - .2
    M += [(s16, 1.1, pl(ns())), (wr, 1.4, pl(tx(NUN, SP, XI[0], YP, CORAL))), (ok, .75, pl(tx(NUN, 130, 1430, 800, GOLD))), (ok + .75, .8, pl(ns()))]; dot = lambda x, y: pl(L.stars([(x, y, 13)]))   # it goes back along its path; the letters light up where they wait, they do not cross each other
    C += [(e1 - .05, 0, dot(XI[1], LY[1])), (e1, .9, pl(tx("ل", SP, XI[1], LY[1])))]; B += [(e2_, .9, pl(tx("ب", SP, PL[2], LY[2])))]; X += [(e3 - .05, 0, dot(PL[3], LY[3])), (e3, .9, pl(tx("ف", SP, PL[3], LY[3])))]
    # ------------------------------------------------------------ s17
    pr = at("s17", "أَحْسَنْتَ") - .3
    for T in (B, C, X): T.append((pr, 1.4, None, L.MM))
    L.closing("s17", [("التَّنْوِينُ نُونٌ سَاكِنَةٌ لَفْظًا لَا خَطًّا", at("s17", "التَّنْوِينُ")), ("عَلَامَتُهُ مُضَاعَفَةُ الْحَرَكَةِ", at("s17", "عَلَامَتُهُ")), ("لَهُمَا أَرْبَعَةُ أَحْكَامٍ", at("s17", "لَهُمَا")), ("الْحُكْمُ بِحَسَبِ الْحَرْفِ الَّذِي بَعْدَهُمَا", at("s17", "الْحُكْمُ"))], mo, praise=pr + .3)
    C.append((mo, 1.9, pl(L.sh(moon2, GOLD * .94)), L.MM))
    # ------------------------------------------------------------ states
    on = lambda t, a, b=1e6, u=.6, v=.6: ez((t - a) / u) * (1 - ez((t - b) / v)); walk = lambda t, a: cl((t - a) / 1.25)
    def state(t):
        """paths and lanterns of the crossroads at second t"""
        if t < c15: return [(max(.0, walk(t, G0[i])) if t > G0[i] else walk(t, o8[i]), 1. if t > G0[i] else .24 * on(t, o8[i], S["s09"] + 9e5 if i > 9 else G0[i], .3, .2) + .0, None) for i in range(4)], [(on(t, G0[i] - .35, 1e6, .3), None) for i in range(4)]
        P, Q = [(0, 0, None)] * 4, [(0., None)] * 4
        if t < s16: P[2] = (walk(t, go), 1., None); Q[2] = (on(t, b15, 1e6, .4), None)
        else:
            d = 1 - on(t, s16, u=.8); P[2], Q[2] = (1., d, None), (d, None); bad = on(t, wr, ok, .5, .5); P[0], Q[0] = (walk(t, wr), bad, CORAL), (bad, CORAL)
            for j, i in enumerate((1, 2, 3)):
                if t > ok + .7: P[i], Q[i] = (walk(t, ok + 1. + .3 * j), 1., None), (on(t, ok + .7 + .3 * j, u=.4), None)
            if t > pr + .6: P[0], Q[0] = (walk(t, pr + .6), 1., None), (on(t, pr + .6), None)
        return P, Q
    lamp6 = lambda i, t: (L.world.visible("lake", t) and q6 - 1 < t < c8 + 3)
    grow = lambda t: ez((t - q15 - .5) / 1.2) * (1 - ez((t - X15 - .2) / 1.1))
    # ------------------------------------------------------------ the places, behind the shaykh
    ground = L.world.background
    def background(t):
        out = ground(t)
        if L.world.visible("lake", t):
            ox, oy = off("lake", t); y = yw(t); D.shore(E, out, y, ox, t > mo - 1); D.mirror(out, y, t)
            cv2.polylines(out, [(np.stack([WD.X, y + 5 + 4 * np.sin((WD.X + L.cam.at(t)[0] * .85) / 95 + t * 1.6)], 1) * 8).astype(np.int32)], False, tuple(float(v) for v in WD.FOAM), 6, cv2.LINE_AA, 3)
            if t < c8 + 3: D.jetty(out, 1085 + ox + pan, 900 + oy, 2600 + ox + pan)
        if L.world.visible("garden", t):
            ox, oy = off("garden", t); P, Q = state(t); D_ = 1 - .85 * grow(t); CR.draw(out, t, ox, oy, P, [(a * D_, c) for a, c in Q], 1 - max(on(t, a, b - .1, .5, .5) for a, b in [*zip(T0, ends), (at("s08", "وَالتَّنْوِينِ") - .6, at("s09", "بِحَسَبِ") + .3)]))   # no star under an example
        if L.world.visible("garden2", t):
            ox, oy = off("garden2", t); Q = [(0., None)] * 4
            for i, t0 in h14: Q[i] = (on(t, t0 + .75, u=.35), None)
            D.lane(E, out, t, ox, oy, LX, Q)
        return out
    L.world.background = background
    bush = lambda: WD.tint(E, "trees", 4, 136, WD.NEAR, .05)
    # ------------------------------------------------------------ behind the letters
    threads = lambda out, t, a, b, g: L.ghunna(out, t, a, (a[0] + (b[0] - a[0]) / .62, a[1] + (b[1] - a[1]) / .62), g, .62 * ez(g), wide=25, thick=5.4, wave=7)   # the shared sign, as long as a letter: born together, still well apart where it ends
    def behind(out, fg, t):
        if L.world.visible("lake", t):
            ox, oy = off("lake", t); y = yw(t)
            if not (t < n1 + .6 or t > mo): q = ez((t - n1) / 1.2); b = np.exp(-((WD.X[None] - 960) / 330) ** 4) * np.clip((WD.Y - y - 24) / 30, 0, 1); D.lay(out, b, WD.SEA[1], .85 * q)   # the glitter of the moon goes, the water is calm behind the letters
            g = on(t, n1 + 1., q6)
            if g > .01: L.glow(out, 960 - (150 * on(t, e2, s3)), YB, 330, 190, .17 * g * (1 - on(t, w2, s3, .5)))
            if q6 < t < c8 + 3 and ox > -1500:
                for i, x in enumerate(QX):
                    k = on(t, q6 + .7 + .25 * i, u=.9); k *= 1 - ez((t - c7 + .3) / .9); hot = on(t, b6) * (i == 0); dim = on(t, b6) * (i != 0)
                    if k > .01:
                        yy = QY + oy + 40 * (1 - k); D.big_lantern(L, out, x + ox, yy, k, hot, dim, y + 66); th = np.linspace(0, 2 * math.pi, 50)
                        for r_, a_ in ((34, .7), (62, .35)): cv2.polylines(out, [(np.stack([x + ox + (r_ + 5 * math.sin(t * 2)) * np.cos(th), y + 66 + r_ * .2 * np.sin(th)], 1) * 8).astype(np.int32)], True, tuple(float(v) * (.4 + a_ * k) for v in WD.HALO[2] * 1.5), 3, cv2.LINE_AA, 3)
                        L.say(out, "q6abc"[:2] + "abc"[i], x + ox, yy + 2, k * (1 - .6 * dim), GOLD if hot > .5 else CREAM)
                if t > b6: g = on(t, b6 + .2, c7 + .6); L.glow(out, 1500 + ox, 850, 190, 150, .36 * g)
            # the thread of the voice that goes on, and stops
            k = on(t, w1, s3)
            if k > .01:
                u = ez((t - w1 - .1) / 1.) * (1 - .62 * ez((t - w2) / .6)); x0, yy = 700, 868; x1 = x0 - 210 * u; xx = np.linspace(x0, x1, 60); m = D.mask([np.vstack([np.stack([xx, yy - 5 + 5 * np.sin(xx / 40 + t * 3)], 1), np.stack([xx, yy + 5 + 5 * np.sin(xx / 40 + t * 3)], 1)[::-1]])]); D.lay(out, m, GOLD, k * (1 - ez((t - w2 - .5) / .6))); L.probe("voice thread", mask=m)
            g = on(t, *n7)
            if g > .01: x = 610 - 20; L.glow(out, x, 850, 230, 160, .40 * g)
        if L.world.visible("garden", t):
            ox, oy = off("garden", t)
            if t > c14 + 3: q = bush(); WD.put(out, q, BU + ox - q.shape[1] / 2, D.CREST + 24 + oy - q.shape[0])
            if t < c14 + 3:
                q = on(t, F0[3] + .9)   # the light of the hidden noon
                if q > .01: L.glow(out, BU + ox, D.CREST - 76 + oy, 185, 150, .62 * q * (.86 + .14 * math.sin(t * 2.4)))
                g = on(t, at("s13", "غُنَّتُهَا.") - .3); threads(out, t, (BU + 40 + ox, 566 + oy), (BU - 84 + ox, 332 + oy), g)
                g = on(t, F0[2] + 1.); threads(out, t, (PN[2] - 24 + ox, 352 + oy), (PN[2] - 250 + ox, 348 + oy), g)
                g = on(t, F0[0] - .1, S["s11"]); g > .01 and L.glow(out, PN[0] + ox, YP, 150, 160, .34 * g)
                for i, q in enumerate(EX): g = on(t, r[q[0]] + q[8][0] - q[2], r[q[0]] + q[8][1] - q[2] + .5, .25, .7); g > .01 and L.glow(out, (PN[i] + PL[i]) / 2 + ox if i not in (1, 3) else (XI[1], BU)[i // 3] + ox, 440 if i < 3 else D.CREST - 76, 230, 170, .42 * g)   # the letters of the rule answer when the reciter says them
                g = on(t, at("s09", "الْحَرْفِ") - .2, A0[0] + .6)   # an empty place beside the noon: who will come
                if g > .01: th = np.linspace(0, 2 * math.pi, 70); L.glow(out, LT + ox, YS, 120, 90, .30 * g * (.75 + .25 * math.sin(t * 3.4))); cv2.ellipse(out, (int(LT + ox), YS + 58), (84, 22), 0, 0, 360, tuple(float(v) for v in GOLD * (.35 + .65 * g)), 4, cv2.LINE_AA)
            if c15 < t < c15 + 90:
                g = on(t, tu + .9, s16); threads(out, t, (PN[2] - 24 + ox, 352 + oy), (PN[2] - 250 + ox, 348 + oy), g); k = grow(t)
                if k > .01:
                    for i in range(3): x = D.POST[i] - 29 + (QX15[i] - D.POST[i] + 29) * k; y = 654 + (440 - 654) * k; hot = on(t, b15) * (i == 2); dim = on(t, b15) * (i != 2); D.big_lantern(L, out, x + ox, y, min(1, k * 1.6), hot, dim, 672 + 90 * k, .22 + .78 * k); L.say(out, "q15" + "abc"[i], x + ox, y + 2, ez((k - .75) / .25) * (1 - .6 * dim), GOLD if hot > .5 else CREAM)
            if t > ok: L.glow(out, ST, YS, 130, 120, .25 * on(t, ok + .9, pr))
    def breath(out, fg, t):   # while the recitation goes on, the lanterns already lit breathe, one after the other
        if L.world.visible("garden2", t):
            for i, t0 in h14: L.glow(out, LX[i] - 61 + off("garden2", t)[0], 665, 170, 165, .34 * on(t, t0 + 1.6, u=1.2) * (.5 + .5 * math.sin(t * 1.5 + LX[i] / 260)))
    L.behind += [behind, breath]
    # ------------------------------------------------------------ over the letters
    def over(fg, t):
        if L.world.visible("lake", t):
            ox, oy = off("lake", t); k = on(t, at("s02", "خَطًّا") - .1, s3); L.say(fg, "khatt", 1610, 330, k, CREAM, wipe=cl((t - at("s02", "خَطًّا") + .1) / .5)); k = on(t, at("s02", "لَفْظًا") - .1, s3); L.say(fg, "lafz", 1610, 838, k, GOLD, wipe=cl((t - at("s02", "لَفْظًا") + .1) / .5))
            L.say(fg, "wasl", 380, 838, on(t, w1, w2, .5, .4), GOLD); L.say(fg, "waqf", 380, 838, on(t, w2 + .3, s3), CREAM)
            for k_, a, b, x, c in (("h1", k1, S["s05"], 1500, CREAM), ("h2", k3 + .3, S["s05"], 440, GOLD)): L.say(fg, k_, x, 380, on(t, a, b, .3), c, wipe=cl((t - a) / .7))
            L.think(fg, "s06", 1016, t)
            g = on(t, *n7); L.say(fg, "n7", 610, 850, g, MINT * (.9 + .1 * math.sin(t * 6)))
            if t < c8 + 3 or t > mo: D.ripple(fg, yw(t), t, 1. if t < c8 else 1 - ez((t - c8) / .5) if t < c8 + 3 else 1.)
        if L.world.visible("garden", t):
            ox, oy = off("garden", t)
            if t < c14 + 3:
                for i in range(4): L.say(fg, f"n{i}", XI[i] + ox, YN + oy, 1. if t > G0[i] else on(t, o8[i], R0[0] - .9, .01), GOLD if t > G0[i] else CREAM, wipe=cl((t - (G0[i] if t > G0[i] else o8[i])) / .6))   # named once, then each name waits for its turn
                a1, a2, a3 = [t > v for v in (S["s11"] - .5, S["s12"] - .5, S["s13"] - .5)]
                if a1: L.say(fg, "c0n", PN[0] + ox, YP + oy, 1, GOLD)
                if t > A0[1]: L.say(fg, "c0l", PL[0] + ox, LY[0] + oy)
                if t > A0[2]: L.say(fg, "c1", XI[1] + ox, LY[1] + oy, 1, GOLD)
                if a3: L.say(fg, "c2n", PN[2] + ox, LY[2] + oy, 1, GOLD)
                if t > A0[3]: L.say(fg, "c2l", PL[2] + ox, LY[2] + oy)
                if t > c14 - .3: L.say(fg, "c3l", PL[3] + ox, LY[3] + oy)
            else:
                for i in range(4): a = s16 + .3 + .15 * i; L.say(fg, f"n{i}", XI[i] + ox, YN + oy, on(t, a, pr, .3, .5), CORAL if i == 0 and wr + .3 < t < ok + .4 else GOLD if i and t > ok + .8 + .3 * i else CREAM, wipe=cl((t - a) / .6))
            # the bush of the fourth path is there from the beginning: the noon goes behind it
            q = bush(); x, y = BU + ox - q.shape[1] / 2, D.CREST + 24 + oy - q.shape[0]
            g = on(t, F0[3] + .9, c14 + 3)
            if -400 < x < W and t < c14 + 3: E.put(fg, q, x, y)
            if -400 < x < W and g > .01 and t < c14 + 3:
                for dx, dy, a, z in ((-58, -36, .5, 11), (-24, -70, 2.2, 13), (16, -42, .9, 14), (46, -64, 2.6, 11), (66, -26, .4, 10), (-10, -20, 2.8, 10), (-88, -22, 2.4, 9), (12, -88, .3, 10)): cx, cy = BU + ox + dx, D.CREST + 14 + oy + dy; th = np.linspace(0, 2 * math.pi, 24); e, f = z * np.cos(th), z * .34 * np.sin(th); v = g * (.8 + .2 * math.sin(t * 2.4 + dx)); cv2.fillPoly(fg, [(np.stack([cx + e * math.cos(a) - f * math.sin(a), cy + e * math.sin(a) + f * math.cos(a)], 1) * 8).astype(np.int32)], tuple(float(c) * v for c in F((.62, .90, 1.))) + (v,), cv2.LINE_AA, 3)
            L.think(fg, "s15", 1016, t)
        if L.world.visible("garden2", t):
            ox, oy = off("garden2", t)
            for i in range(4): hot = any(j == i and t > t0 + .8 for j, t0 in h14); L.say(fg, f"n{i}", LX[i] - 20 + ox, 472 + oy, 1., GOLD if hot else CREAM)
            for n, (i, t0) in enumerate(h14):   # a spark goes from the noon in the verse to its lantern
                u = cl((t - t0) / .8)
                if 0 < u < 1:   # along the free strip under the verse, then down on its own name: it never crosses another one
                    al = E.tp(V14.fc[n][0])[0]; xs = np.where(al.max(0) > .4)[0]; x0 = V14.x - E.tp(V14.id)[1]["w"] / 2 + (xs.min() + xs.max()) / 4; x1 = LX[i] - 20; P_ = [(x0, 300), (x0, 352), (x1, 352), (x1, 460)]; D_ = [0] + list(np.cumsum([math.dist(a, b) for a, b in zip(P_, P_[1:])]))
                    for j in range(9): d = D_[-1] * ez(max(0, u - .02 * j)); cv2.circle(fg, (int(np.interp(d, D_, [p[0] for p in P_])), int(np.interp(d, D_, [p[1] for p in P_]))), 12 - j, tuple(float(c) * (1 - .1 * j) for c in MINT) + (1 - .1 * j,), -1, cv2.LINE_AA)
    for i in range(4):   # the clouds give way to the names over the paths
        bx_ = lambda i=i: tuple(v for v in (XI[i] - L.label_size(f"n{i}")[0] / 2 + 40, YN - 55, XI[i] + L.label_size(f"n{i}")[0] / 2 - 40, YN + 50))
        L.boxes += [lambda i=i, f=bx_: (o8[i], c14, *f()), lambda i=i, f=bx_: (s16, pr, *f())]
    L.boxes += [(G0[0], c14, 60, 300, 1860, 570), (s16, pr, 60, 300, 1860, 570)]
    L.boxes += [(q6 + .6, c7 + .5, 200, 170, 1720, 660), (q15 + .6, X15 + 1., 200, 190, 1720, 660)]
    L.over.insert(0, over)
    # ------------------------------------------------------------ sounds (besides those of the engine: every change of L.M, every camera move, the quizzes). Never one over the recitation
    fx = lambda t0, name, v: L.AU.append((t0, f"audio/sfx/{name}.wav", str(v), None))
    for t0 in (e2 + .9, k1 + .4, k3 + .5, *[q[4] - .2 for q in w5], w2 + .7): fx(t0, "drop", .35)              # something falls in the water; the noon goes out
    for t0 in A0: L.sound(t0, "swish", "0.4")                                                                # a letter comes down
    for g in (*G0, go, ok + .75): [fx(g + .15 + .27 * j, f"step{j + 1}", .35) for j in range(4)]             # the noon walks on the stones
    for t0 in (*[g - .3 for g in G0], *[ok + .7 + .3 * j for j in range(3)], pr + .6, b6 + .3, b15 + .3): fx(t0, "flame", .30)   # a lantern lights up
    fx(F0[3] + .7, "leaves", .45)                                                                            # the noon hides in the bush
    for t0 in (c7 + 1.9, c14 + 1.9): fx(t0, "page", .40)                                                     # the shaykh opens the Mushaf
    L.sound(wr + .5, "shut", "0.30")   # the wrong path
    return L
