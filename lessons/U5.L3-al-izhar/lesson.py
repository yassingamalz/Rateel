"""U5.L3 al-izhar al-halqi. Story in NOTES.md. One place seen in depth: the house of the six lamps (house.py) = the throat."""
import cv2, json, math, sys, numpy as np, world as WD, house as HS
from kit import Stage, ez, cl, bare, CORAL, MINT
from house import poly, pool, puff, line, circle, glow, House, GOLD, CREAM, AMB, INK, BRONZE
Q = json.load(open("quran.json")); F = np.float32; W, H = WD.W, WD.H; hx = WD.hx
SUK, KH = "\u06e1", "هـ"                                               # head of khaa: the sukoon of the Mushaf

def setup(E):
    L = Stage(E, drift=0.); at, tx, pl, S, M, B = L.at, L.tx, L.pl, L.S, L.M, L.B; L.sizes = {}
    def lab(key, html, size): L.label(key, html, size); L.sizes[key] = size
    X = House(L); go = X.go; win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
    # ---------------------------------------------------------------- 1. the clock (recitations: al-Husary, cut from the recording; the voice goes on to the end of his phrase)
    D = 3.7; L.nar("s01", D + .5, .9); L.nar("s02", .9, 1.6); L.nar("s03", .6, 1.4); L.nar("s04", 1., 1.4)
    L.nar("s05", 1.4, 1.2); r5 = L.recite("s05", "092005", .55, 6.88, .8); L.nar("s06", .9, 1.2); r6 = L.recite("s06", "013007", 25.60, 31.20, .7)
    q7 = L.quiz("s07"); L.nar("s08", 1.2, 1.2); L.nar("s09", 1.3, 1.2); r9 = L.recite("s09", "017051", 27.30, 38.35, .7)
    L.nar("s10", 1.2, 1.6); L.nar("s11", 1.2, 1.2); r11 = L.recite("s11", "079012", 2.75, 8.30, .8); q12 = L.quiz("s12"); L.nar("s13", 1.3, 1.4); L.nar("s14", 1.4, 1.4); L.nar("s15", 1.2, 4.2)
    # ---------------------------------------------------------------- 2. one place; the camera walks into it (d, gx, gy)
    side = dict(far=[("city0", 1, 1590, 210), ("city0", 2, 300, 250), ("trees0", 0, 90, 150), ("trees0", 5, 1790, 150), ("trees0", 0, 1420, 130)], mid=[("trees", 0, 130, 340), ("city0", 3, 1765, 330), ("trees", 1, 330, 200)], near=[("trees", 3, 200, 330), ("trees0", 4, 420, 90), ("trees0", 4, 1480, 90)], front=[("trees", 4, -10, 420, 1200), ("trees", 1, 2010, 760, 1300)], gap=[])
    L.route(("city", 0, dict(hour="deep", dress=side))); L.world.cam.slow = 0.; L.world.hours.append((at("s01", "مَوْضُوعُنَا") - .3, 2.4, {**HS_hours("night"), "clouds": .7})); L.world.hours.append((S["s14"], 2., {**HS_hours("dusk"), "clouds": .0}))
    OUT = (5., 960, 846); go(0, 0, *OUT); deep, mid, near = -1.41, .36, .95
    go(at("s02", 0) - 1.4, 2.6, 1.3, 580, 520); go(S["s03"] - .1, 1.9, 1.12, 960, 470); go(S["s04"] - .3, 2.4, -.93, 960, 520)
    go(S["s05"] - .3, 2.0, -.46, 600, 225); go(S["s07"] - .1, 1.8, mid, 960, 520); go(S["s08"] - .1, 1.8, .70, 960, 625)
    go(S["s09"] - .1, 2., 1.44, 64, 212); go(S["s10"] - .1, 1.9, 1.44, 600, 540); go(S["s11"] - .1, 1.7, 1.44, 640, 212); go(S["s12"] - .1, 1.8, .5, 960, 540); go(S["s13"] - .1, 2., .9, -760, 560)
    go(S["s14"] - .1, 2.4, 2.2, 470, 640); go(S["s15"] - .2, 2.6, 4.6, 960, 893)
    on = lambda c, t0, k=1., d=.7: X.lit[c].append((t0, d, k)); rest = lambda t0, k, d=.8: X.rest.append((t0, d, k)); swell = lambda c, a, b: X.swell[c].extend([(a, .7, 1.), (b, .6, 0.)])
    for c, *_ in HS.LAMPS: lab("l" + c, c, 200)
    # pools of light, verses with their two letters, and threads: lists of what is alive, drawn below
    POOLS, TWO, THREADS = [], [], []                                    # (x, y, r, a, b) | (x, y, h, a, b) | (from, to, a, b)
    # ---------------------------------------------------------------- s01 the moon comes out from behind the cloud and becomes the noon
    u = at("s01", "مَوْضُوعُنَا") - .3; n1 = at("s01", "لِلنُّونِ") - .5; tt = at("s01", "الإِظْهَارُ") - .5; c2 = at("s02", 0) - 1.4
    M += [(0, 0, pl(L.moon())), (n1, 1.3, pl(tx("ن" + SUK, 420, 960, 330, GOLD))), (tt, 1.4, pl(tx("الإِظْهَارُ<br>الْحَلْقِيُّ", 195, 960, 318, GOLD, lh=1.18)))]
    def clouds(fg, t):
        k = ez((t - u) / 2.6)
        if t < u + 3:
            c, e, q = hx("#2C7A5B"), hx("#3E9470"), 1 - ez((t - D + .3) / 2.4) + k   # after the map the clouds come over the moon, one from each side; they go back the same way
            puff(fg, 1010 + 1150 * q + 10 * math.sin(t * .5), 360, 520, c, e); puff(fg, 850 - 1050 * q - 8 * math.sin(t * .6), 285, 400, hx("#236A4E"), hx("#358563"))
        if tb - .2 < t < te + 1.6:   # s10: the same cloud, now over the noon
            q = ez((t - tb) / 1.) * (1 - ez((t - te) / 1.3)); x = NC[0] + 900 * (1 - ez((t - tb) / 1.)) + 1050 * ez((t - te) / 1.3)
            puff(fg, x, 520, 480, hx("#1B4635"), CORAL, 1., 7)
    # ---------------------------------------------------------------- s02 two lights, one after the other, a strip of night between
    NX, NY = 1640, 455; a2 = at("s02", "إِخْرَاجُ") - .3; b2 = at("s02", "مَخْرَجِهِ") - .4; g2 = at("s02", "زِيَادَةٍ") - .4; e2 = S["s03"]
    M += [(c2 - .15, 1.7, pl(tx("ن" + SUK, 330, NX, NY + 8, GOLD)))]; POOLS += [(NX, NY, 215, a2, e2)]; LG = (580 + .82 * 800 / 1.3, 520 - 60 / 1.3); POOLS += [(*LG, 168, b2, e2)]; on("غ", b2, 1.); on("غ", e2, 0., .5); swell("غ", b2, e2 - .3)
    THREADS += [((NX - 222, NY), (NX - 330, NY), g2, e2)]
    # ---------------------------------------------------------------- s03 the six lamps, from the deepest to the nearest
    M += [(e2 + .1, 1.2, pl(tx("أَحْرُفُ الْحَلْقِ السِّتَّةُ", 88, 960, 985, GOLD)))]
    for c, w in zip([q[0] for q in HS.LAMPS], ("الْهَمْزَةُ", "وَالْهَاءُ", "وَالْعَيْنُ", "وَالْحَاءُ", "وَالْغَيْنُ", "وَالْخَاءُ")): on(c, at("s03", w) - .3)
    # ---------------------------------------------------------------- s04 noon and tanween: the same sign
    s4 = S["s04"]; e4 = S["s05"] - .2; rest(s4 - .2, 0.); lab("n1", Q["1:7"]["3"], 230); lab("n1n", "<i>أَ</i>ن" + SUK + "<i>عَمۡتَ</i>", 230); lab("n1a", "<i>أَنۡ</i>عَ<i>مۡتَ</i>", 230)
    w1, w2 = Q["9:28"]["26"], Q["9:28"]["27"]; lab("n2", f"{w1} {w2}", 230); lab("n2n", "<i>عَلِي</i>مٌ<i> حَكِيمٞ</i>", 230); lab("n2a", "<i>عَلِيمٌ </i>حَ<i>كِيمٞ</i>", 230); f4 = at("s04", "فَتَخْرُجُ") - .2; h4 = at("s04", "حَرْفُ") - .3
    M += [(s4 - .1, 1.3, pl(tx(Q["1:7"]["3"], 230, 1120, 302)))]; B += [(at("s04", "وَالتَّنْوِينُ") - .5, 1.2, pl(tx(f"{w1} {w2}", 230, 760, 660)), L.MM)]
    ROWS = [("n1n", "n1a", 1120, 302, at("s04", 0) + .9), ("n2n", "n2a", 760, 660, at("s04", "وَالتَّنْوِينُ") + .7)]
    # ---------------------------------------------------------------- the verses
    star = lambda t0, x, y=700: M.append((t0, 1.5, pl(L.stars([(x, y, 26)]))))   # what was there becomes a light on the open Mushaf: the verse comes out of it
    def listen(st, words, size, x, y, r, off, seg, cols, noon, lamp, glyph, ws, wn, wl, until):
        """the words of quran.com; the noon in its pool and the lamp of the next letter above; the two letters light up while they sound, a short stroke under each"""
        end = until; V = L.verse(words, size, x, y, r, off, seg, [], until=until + 1.2); t0 = at(st, ws) - .5
        for h, a, b in cols: V.fc.append((L.job(h, size, 1.6), r + a - off, r + b - off))
        M.append((at(st, wn) - .6, 1.2, pl(tx(glyph, 190, noon[0], noon[1] + {"ـٍ": -34, "ـٌ": 16}.get(glyph, 4), GOLD)))); POOLS.append((*noon, 128, at(st, wn) - .3, end)); on(lamp, at(st, wl) - .3); swell(lamp, at(st, wl) - .3, end - .2)
        THREADS.append(((noon[0] - 134, noon[1]), (noon[0] - 212, noon[1]), at(st, wl) + .3, end)); B.append((t0, 1.3, pl(V), L.MM)); L.quiet(t0 - .4, end, x, y, 720, 230, .7); TWO.append((V, r, cols, end)); return V
    I = lambda s: f"<i>{s}</i>"; wd = lambda *a: " ".join(f"<w>{v}</w>" for v in a); p5, m5, a5, b5 = [Q["92:5"][k] for k in "1234"]; q6, h6, k6 = Q["13:7"]["14"], Q["13:7"]["15"], Q["13:7"]["13"]
    e5, e6 = S["s06"], S["s07"]; rest(S["s05"], .75); [on(c, S["s05"], .0) for c in ("ء", KH)]
    listen("s05", [p5, m5, a5, b5], 165, 1275, 700, r5, .55, [(.55, 2.50), (2.50, 3.20), (3.20, 4.82), (4.82, 6.75)], [(wd(I(p5), I(m5[:2]) + m5[2:], I(a5), I(b5)), 2.85, 3.20), (wd(I(p5), I(m5), a5[:2] + I(a5[2:]), I(b5)), 3.20, 3.80)], (1400, 222), "ء", "ن" + SUK, "اللَّيْلِ", "نُونٌ", "هَمْزَةٌ", until=e5)
    on("ء", e5 - .2, .0); on("ء", S["s07"] + .5, 1.); listen("s06", [k6, q6, h6], 185, 1275, 700, r6, 25.60, [(25.7, 27.25), (27.25, 28.6), (28.6, 30.9)], [(wd(I(k6), I("قَوۡ") + "مٍ", I(h6)), 28.08, 28.6), (wd(I(k6), I(q6), "هَ" + I("ادٍ")), 28.6, 29.5)], (1400, 222), KH, "ـٍ", "الرَّعْدِ", "تَنْوِينٌ", "هَاءٌ", until=e6)
    f9, i9, j9 = [Q["17:51"][k] for k in ("15", "16", "17")]; z3, z4, z5 = [Q["79:12"][k] for k in "345"]; e9, e11 = S["s10"], S["s12"]; rest(S["s09"], .9); [on(c, S["s09"], .0) for c in ("غ", "خ")]
    listen("s09", [f9, i9, j9], 130, 635, 700, r9, 27.30, [(27.36, 29.96), (29.96, 31.33), (31.33, 33.5)], [(wd(I("فَسَيُ") + "ن" + SUK + I("غِضُونَ"), I(i9), I(j9)), 28.28, 28.6), (wd(I("فَسَيُنۡ") + "غِ" + I("ضُونَ"), I(i9), I(j9)), 28.6, 28.95)], (900, 212), "غ", "ن" + SUK, "الإِسْرَاءِ", "نُونٌ", "غَيْنٌ", until=e9)
    [on(c, S["s11"], .0) for c in ("غ", "خ")]; rest(S["s11"] - .1, 0.)
    listen("s11", [z3, z4, z5], 185, 640, 700, r11, 2.75, [(2.75, 4.42), (4.42, 6.34), (6.34, 8.05)], [(wd(I(z3), I("كَرَّ") + "ةٌ", I(z5)), 5.72, 6.34), (wd(I(z3), I(z4), "خَ" + I("اسِرَةٞ")), 6.34, 7.1)], (1480, 212), "خ", "ـٌ", "النَّازِعَاتِ", "تَنْوِينٌ", "خَاءٌ", until=e11)
    # the shaykh sits inside the house: he comes into view and goes out sideways as the camera walks
    def sit(x, y, w, flip, a, b, side):
        L.shaykh("city", x, y, w, flip=flip, t0=a, t1=b + 1.6, page=(a + 1.5, b)); L.shaykhs[-1]["pos"] = lambda t: (x + side * 900 * (1 - ez((t - a) / 1.8)) + side * 900 * ez((t - b) / 1.4), y + 60 * (1 - ez((t - a) / 1.8)))
    star(S["s05"] + .1, 446); star(S["s06"] - .1, 446); star(S["s09"] - .1, 1444); star(S["s11"] - .1, 1444)
    sit(345, 742, 560, True, S["s05"], S["s07"] - .1, -1); sit(1545, 742, 560, False, S["s09"], S["s10"] - .1, 1); sit(1545, 742, 560, False, S["s11"], S["s12"] - .1, 1)
    # ---------------------------------------------------------------- the two quizzes: three hanging lamps
    QZ = {}
    def quiz(st, question, opts, right, ys, size, cl0, wx, done, extra):
        a, b = L.quizzes[st]; q = L.n0[st] - .5; P = [(1545, ys[0]), (960, ys[1]), (375, ys[2])]; M.append((q, 1.4, pl(tx(question.replace("؟", "<q>؟</q>"), 104, 960, 112)))); rest(q - .4, 0.); L.answers(st, [(x, y, 240, 235) for x, y in P])
        for i, o in enumerate(opts): lab(st + "abc"[i], o, 150)
        L.over.append(lambda fg, t: L.think(fg, st, 965, t)); QZ[st] = (q, b, done, P, right, size)
    quiz("s07", "فِي أَيِّ كَلِمَةٍ إِظْهَارٌ حَلْقِيٌّ؟", [Q["1:7"]["3"], Q["17:33"]["22"], Q["2:33"]["3"]], 0, (560, 640, 560), 142, None, None, S["s08"], None)
    quiz("s12", "مَا حُكْمُ التَّنْوِينِ إِذَا جَاءَ بَعْدَهُ حَرْفُ الْخَاءِ؟", ["الإِخْفَاءُ", "الإِظْهَارُ", "الإِقْلَابُ"], 1, (640, 560, 640), 150, None, None, S["s13"], None)
    # ---------------------------------------------------------------- s08 the page of the Mushaf
    p0, p1 = S["s08"] + .2, S["s09"]; k0 = at("s08", "رَأْسُ") - .3; k1 = at("s08", "فَوْقَهَا") - .3; w0 = at("s08", "تَرَاكُبُ") - .3; M.append((p0, 1.1, pl(tx("عَلَامَةُ الإِظْهَارِ فِي الْمُصْحَفِ", 86, 960, 88, GOLD))))
    for k, h, s in (("nk", "ن" + SUK, 400), ("nn", "ن", 400), ("kh", "خ", 260), ("hh", "ح", 260), ("k1", "رَأْسُ خَاءٍ بِلَا نُقْطَةٍ", 78), ("k2", "تَرَاكُبُ الْحَرَكَتَيْنِ", 78), ("t1", "ـٌ", 280), ("t2", "ـً", 280), ("t3", "ـٍ", 280), ("tk", "ـ", 280)): lab(k, h, s)
    def baseline(fg, key, x, y, size, col, a):
        """labels drawn with the same origin (box centre), so that a letter without its mark covers exactly the one with it"""
        L.say(fg, key, x, y, a, F(col), size / L.sizes[key])
    PAPER, MARK, SH = hx("#F1E4BF"), hx("#B8631A"), hx("#D9C793")
    def mushaf(out, t):
        k = win(t, p0, p1 - .1, 1.2, .6)
        if k <= .01: return
        dy = 940 * (1 - k); v = np.linspace(0, 1, 40); cx = 960
        for sg in (1, -1):   # cover, thickness of the leaves, page
            top = lambda e, w: np.stack([cx + sg * v * w, 196 + dy - 34 * np.sin(np.pi * np.minimum(1, v * 1.25)) * (1 - v * .4) + e], 1); bot = lambda e, w: np.stack([cx + sg * v * w, 958 + dy - 34 * np.sin(np.pi * np.minimum(1, v * 1.25)) * (1 - v * .4) + e], 1)[::-1]
            poly(out, np.vstack([top(-14, 812), bot(26, 812)]), hx("#14563F")); poly(out, np.vstack([top(0, 790), bot(14, 790)]), SH); poly(out, np.vstack([top(0, 772), bot(0, 772)]), PAPER)
            f = lambda e: np.array([[cx + sg * (66 + e), 226 + dy + e], [cx + sg * (736 - e), 226 + dy + e], [cx + sg * (736 - e), 916 + dy - e], [cx + sg * (66 + e), 916 + dy - e]]); poly(out, f(0), hx("#C99A3F")); poly(out, f(5), PAPER); poly(out, f(13), hx("#2C6B50")); poly(out, f(16), PAPER)
        poly(out, [[cx - 26, 196 + dy], [cx + 26, 196 + dy], [cx + 26, 972 + dy], [cx - 26, 972 + dy]], SH, .55); line(out, (cx, 196 + dy), (cx, 972 + dy), 4, hx("#A98F55"))
    def mushaf_text(fg, t):
        k = win(t, p0 + .9, p1 - .1, .5, .3)
        if k <= .01: return
        j = ez((t - k1) / 1.); h = ez((t - k0) / .6)
        X.word(fg, "k1", 1361, 838, 78, INK, k * ez((t - k0) / .5)); X.word(fg, "k2", 559, 838, 78, INK, k * ez((t - w0) / .5))
        baseline(fg, "nk", 1500, 500, 400, MARK, k * j); baseline(fg, "nn", 1500, 500, 400, INK, k)
        if h > 0:   # the khaa fades, its head stays
            X.word(fg, "kh", 1185, 560, 260, INK, k * h * (1 - .82 * ez((t - k0 - .9) / .8))); X.word(fg, "hh", 1185, 586, 260, MARK, k * ez((t - k0 - .5) / .5), rows=(0, .235))
        q = ez((t - w0) / .8)
        for i, x in ((1, 780), (2, 560), (3, 340)): baseline(fg, f"t{i}", x, 520, 280, MARK, k * q); baseline(fg, "tk", x, 520, 280, INK, k)
    # ---------------------------------------------------------------- s10 the mistake: the noon covered
    tb = at("s10", "إِخْفَاءُ") - .6; te = at("s10", "فَأَظْهِرْهُمَا") - .5; e10 = S["s11"]; NC = (1580, 500)
    M.append((S["s10"] + .1, 1.4, pl(tx("ن" + SUK, 340, NC[0], NC[1] + 8, GOLD)))); POOLS.append((*NC, 222, S["s10"] + .9, e10)); lab("tnb", "تَنْبِيهٌ", 120); lab("c10", "تُظْهَرُ النُّونُ عِنْدَهُمَا<q>،</q> وَلَا تُخْفَى", 100); lab("ikh", "إِخْفَاءٌ", 110)
    for c in ("غ", "خ"): on(c, S["s10"] + .8, 1.); swell(c, at("s10", "الْغَيْنِ" if c == "غ" else "الْخَاءِ") - .3, e10 - .3)
    # ---------------------------------------------------------------- s13 four degrees: threads that hang from four lamps
    LX, LL = (1620, 1210, 800, 390), (400, 300, 160, 70); ws = [at("s13", w) - .3 for w in ("أَكْمَلُ", "كَامِلَةٌ", "نَاقِصَةٌ", "أَنْقَصُ")]; g13 = at("s13", "الثَّالِثَةِ") - 1.2; e13 = S["s14"]; rest(S["s13"], 0.)
    for i, h in enumerate(("أَكْمَلُ", "كَامِلَةٌ", "نَاقِصَةٌ", "أَنْقَصُ")): lab(f"d{i}", h, 118); lab(f"m{i}", "<q>" + "١٢٣٤"[i] + "</q>", 200)
    M.append((S["s13"] - .1, 1., pl(tx("مَرَاتِبُ الْغُنَّةِ", 92, 1005, 88, GOLD)))); lab("d5", "نۡ", 240)
    # ---------------------------------------------------------------- s14 too long: the threads cross the strip of night
    a14, z14 = at("s14", "تَطْوِيلُ") - .3, at("s14", "وَاضِحَةً") - .4; e14 = S["s15"]; NN = (1560, 330); M.append((S["s14"] + .1, 1.8, pl(tx("ن" + SUK, 330, NN[0], NN[1] + 8, GOLD)))); POOLS.append((*NN, 200, S["s14"] + 1.3, e14)); rest(S["s14"] + .2, 1.)
    for c, *_ in HS.LAMPS: on(c, S["s14"] + .4, 1.)
    lab("c14", "لَا تُطِلِ الْغُنَّةَ عِنْدَ الإِظْهَارِ", 100); LQ = lambda t: X.lamp_at("غ", t)
    # ---------------------------------------------------------------- the pictures behind and above the letters
    def short(out, t, a, b, k, g, wide=24, thick=4.4):
        """a short ghunna: the first part of three longer threads, so that they stay open and do not meet in a point"""
        L.ghunna(out, t, a, (a[0] + 2 * (b[0] - a[0]), a[1] + 2 * (b[1] - a[1])), k, .5 * g, wide=wide, thick=thick, wave=5)
    def threads(out, t, a, b, k, grow, col=None, wide=13, thick=4.4): L.ghunna(out, t, a, b, k, grow, wide=wide, thick=thick, wave=5, col=col)
    def pair(out, x, y, two, ink=None):
        """the sign of the izhar (owner, 2026-12-24): each of the two letters lights up and has its own short stroke; the two strokes never touch"""
        B = []
        for id, col, k in two:
            A, m = E.tp(L.LAB.get(id, id)); a = A > .4; xs, ys = np.where(a.any(0))[0], np.where(a.any(1))[0]; X0, Y0 = x - A.shape[1] / 4, y - A.shape[0] / 4; B.append([A, X0, Y0, X0 + xs[0] / 2, X0 + xs[-1] / 2, Y0 + ys[-1] / 2, col, k])
        yb = (max(b[5] for b in B) if ink is None else ink) + ((88 if y < 500 else 64) if ink is None else 84); lo, hi = (B[0], B[1]) if B[0][3] < B[1][3] else (B[1], B[0]); mid = (lo[4] + hi[3]) / 2; lo[4], hi[3] = min(lo[4], mid - 16), max(hi[3], mid + 16); lo[3], hi[4] = min(lo[3], lo[4] - 62), max(hi[4], hi[3] + 62)   # always 32 px of night between them; long and far from the word, so that it is never read as a kasra
        for A, X0, Y0, xa, xb, _, col, k in B:
            if k <= .01: continue
            al = cv2.resize(A, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); sp = np.zeros((H, W, 3), F); WD.put(sp, np.dstack([al] * 4), X0, Y0); q = sp[::4, ::4, 0].copy(); q = cv2.GaussianBlur(q, (0, 0), 8) * 1.5 + cv2.GaussianBlur(q, (0, 0), 3) * .5; WD.lit_(out, cv2.resize(q, (W, H)) * k * 1.15)
            c, h, e = (xa + xb) / 2, (xb - xa) / 2 * (.25 + .75 * k), 6.; n = np.linspace(-np.pi / 2, np.pi / 2, 14); poly(out, np.vstack([np.stack([c + h - e + e * np.cos(n), yb + e * np.sin(n)], 1), np.stack([c - h + e - e * np.cos(n), yb - e * np.sin(n)], 1)]), col, k)
            if k > .5: L.probe("stroke", box=(c - h, yb - e, c + h, yb + e))
    def behind(out, fg, t):
        for x, y, r, a, b in POOLS:
            bad = win(t, tb + .5, te, .6, .8) if (x, y) == NC else 0.; k = win(t, a, b - .2, .7, .5)
            if (x, y) == LG: continue
            if k > .01: glow(out, x, y, r * 1.25, .30 * k * (1 - bad)); pool(out, x, y, r * (.86 + .14 * k), k, bad=bad)
            if k > .4: L.probe("pool", ring=(x, y, r, r))
        for a, b, t0, t1 in THREADS: short(out, t, a, b, win(t, t0, t1 - .2, .3, .4), ez((t - t0) / .9), wide=26 if a[1] > 400 else 20)
        for key_n, key_a, x, y, t0 in ROWS:
            k = win(t, t0, e4 - .2)
            if k > .01:
                pair(out, x, y, [(key_n, GOLD, win(t, f4, e4 - .2, .5, .4)), (key_a, MINT, win(t, h4, e4 - .2, .5, .4))])
        for V, r, cols, end in TWO:
            if not V.fc[0][1] - .2 < t < end: continue
            pair(out, V.x, V.y, [(id, MINT, win(t, f0 - .1, end - .3, .35, .4)) for id, f0, f1 in V.fc], V.ink())
        for st, (q, b, done, P, right, size) in QZ.items():
            k0_ = win(t, q + .3, done - .1, .8, .5)
            if k0_ > .01:
                poly(out, [[-9, -9], [W + 9, -9], [W + 9, 214], [-9, 214]], HS.WALLC[0] * .8, k0_); line(out, (-10, 214), (W + 10, 214), 8, BRONZE * .75, k0_)
                for i, (x, y) in enumerate(P):
                    k = win(t, q + .4 + .22 * i, done - .1, .8, .5); hot = ez((t - b) / .5) * (i == right); dim = ez((t - b) / .5) * (i != right); X.lamp(out, x, y - 300 * (1 - k), 520, hot, k, None, 214, .52, dim=dim, name="answer"); X.word(out, st + "abc"[i], x, y - 300 * (1 - k) - 4, size, INK * hot + CREAM * (1 - hot), k * (1 - .6 * dim))
        mushaf(out, t)
        k = win(t, S["s13"] + .6, e13 - .1, .8, .5)
        if k > .01:
            for i, x in enumerate(LX):
                o = ez((t - ws[i]) / .5) * k; g = ez((t - g13) / .7); me = i == 2; sh = 1 if me else 1 - .4 * g; X.lamp(out, x, 334, 150, o * (1. if me else 1 - .75 * g), k, f"m{i}", 182)
                if o > .01: short(out, t, (x, 452), (x, 452 + LL[i]), o * sh, ez((t - ws[i]) / 1.1), 24, 6. if me else 4.8)
        if a14 < t < e14:   # gold as far as it should go, coral beyond
            q = LQ(t); p, z = np.array([NN[0] - 206., NN[1] + 40]), np.array([q[0] + q[2] * .62, q[1] - q[2] * .30]); g = ez((t - a14) / 2.4) * (1 - ez((t - z14) / 1.2)); s = .24; k = win(t, a14, e14 - .2, .3, .3); m = p + (z - p) * s
            threads(out, t, p, m, k, 1., thick=5.)
            if g > .05: threads(out, t, m, z, k, g, CORAL, wide=17, thick=6.)
    def over(fg, t):
        clouds(fg, t); mushaf_text(fg, t)
        for key_n, key_a, x, y, t0 in ROWS:
            k = win(t, t0, e4 - .15, .6, .15)
            if k > .01: L.say(fg, key_n, x, y, k, GOLD); L.say(fg, key_a, x, y, k * ez((t - h4 + .1) / .5), MINT)
        k = win(t, at("s10", 0) - .2, e10 - .2); X.word(fg, "tnb", 1580, 175, 104, CORAL, k)
        X.word(fg, "c10", 960, 968, 100, CREAM, win(t, te, e10 - .2)); X.word(fg, "ikh", 1580, 795, 104, CORAL, win(t, tb + .5, te, .5, .3))
        for i, x in enumerate(LX):
            k = win(t, ws[i], e13 - .2); g = ez((t - g13) / .7); X.word(fg, f"d{i}", x, 955, 112, GOLD if i == 2 else CREAM, k * (1 if i == 2 else 1 - .5 * g))
        X.word(fg, "d5", 800, 752, 180, GOLD, win(t, g13, e13 - .2));
        X.word(fg, "c14", 960, 985, 92, CREAM, win(t, at("s14", "زِيَادَةً"), e14 - .3))
    L.behind.append(behind); L.over.append(over)
    # ---------------------------------------------------------------- the sounds: night and birds (engine); a small flame for every lamp that is lit, air for the clouds, the page of the Mushaf; no bells (owner, 2026-12-24). Never over the recitation
    sfx = lambda t, f, v: L.AU.append((t, f"audio/sfx/{f}.wav", v, None)); [sfx(t, "flame", "0.40") for t in [b2] + [at("s03", w) - .3 for w in ("الْهَمْزَةُ", "وَالْهَاءُ", "وَالْعَيْنُ", "وَالْحَاءُ", "وَالْغَيْنُ", "وَالْخَاءُ")] + [at(q, w) - .3 for q, w in (("s05", "هَمْزَةٌ"), ("s06", "هَاءٌ"), ("s09", "غَيْنٌ"), ("s11", "خَاءٌ"))] + ws]
    [sfx(t, f, v) for t, f, v in ((D, "air", "0.30"), (u, "air", "0.45"), (tb, "air", "0.45"), (te, "air", "0.40"), (p0, "page", "0.45"), (p1 - .1, "page", "0.35"))]; [L.sound(q, "swish", v) for q, v in ((k1, "0.25"), (a14, "0.35"), (z14, "0.3"))]
    # ---------------------------------------------------------------- the closing: the house lit under the moon
    L.YS = (98, 216, 334, 452); L.closing("s15", [("الإِظْهَارُ: إِخْرَاجُ كُلِّ حَرْفٍ مِنْ مَخْرَجِهِ", at("s15", "أَوَّلًا")), ("أَحْرُفُهُ أَحْرُفُ الْحَلْقِ السِّتَّةُ", at("s15", "ثَانِيًا")), ("عَلَامَتُهُ: رَأْسُ الْخَاءِ<q>،</q> وَتَرَاكُبُ الْحَرَكَتَيْنِ", at("s15", "ثَالِثًا")), ("الْغُنَّةُ فِيهِ نَاقِصَةٌ", at("s15", "رَابِعًا"))], at("s15", "بَارَكَ") - .3, praise=at("s15", "أَحْسَنْتَ"))
    for t0, st in ((S["s05"] - .2, "s05"), (S["s06"] - .1, "s06"), (S["s07"] - .2, "s07"), (S["s10"] - .2, "s10"), (S["s12"] - .2, "s12")): B.append((t0, 1.2, None, L.MM))
    # ---------------------------------------------------------------- the picture: city and house under one camera
    W_ = L.world; city, front = W_.background, W_.front
    def background(t):
        d, gx, gy = X.view(t); out = np.empty((H, W, 3), F); s = (5 / max(d, .7)) ** .30
        if not X.covers(t): out = city(t); out = cv2.warpAffine(out, F([[s, 0, max(-960 * (s - 1), min(960 * (s - 1), (gx - 960) * .4)) + 960 * (1 - s)], [0, s, 846 - 846 * s]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) if s > 1.001 or abs(gx - 960) > 1 else out
        else: out[:] = HS.WALLC[0]
        X.draw(out, t); return out
    def leaves(out, t):
        d = X.view(t)[0]
        if d > 4.2: front(out, t)
        elif d > 3.2: a = out.copy(); front(out, t); q = ez(d - 3.2); out[:] = a * (1 - q) + out * q
    W_.background, W_.front = background, leaves
    from opening import opening; assert abs(opening(L, E, 5) - D) < .01; return L   # the map of the islands: the light goes to the island of the noon and becomes the moon

def HS_hours(n):
    import places; return dict(places.HOURS[n])
