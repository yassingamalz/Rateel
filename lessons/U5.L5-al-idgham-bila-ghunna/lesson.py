"""U5.L5 idgham without ghunna: the gate of the old city. Story: NOTES.md. The object (wall, gates, street): gate.py.
Gold = the noon and its ghunna; cream = the letter; when a gate shuts all the gold is gone."""
import math, numpy as np, cv2
import gate as G, world as WD
from kit import Stage, ez, cl
from opening import opening
F = np.float32; B0 = G.BASE; W, H = WD.W, WD.H
def keys(v0, *k):
    """a value that changes: (second, how long, new value)"""
    def f(t):
        v = v0
        for a, d, q in k: v = v + (q - v) * ez((t - a) / d)
        return v
    return f
def setup(E):
    L = Stage(E, drift=.6, rest=0.); at, tx, pl, S, M, B, C, X = L.at, L.tx, L.pl, L.S, L.M, L.B, L.C, L.X; GOLD, CREAM, MINT, CORAL = L.GOLD, L.CREAM, L.MINT, L.CORAL
    # ------------------------------------------------------------ the clock
    D = opening(L, E, 5, moon=(960, 170)); L.nar("s01", D + .5, 1.6)   # the map of the islands first
    L.nar("s02", .8, 1.2); L.nar("s03", .9, 1.3); L.nar("s04", 2.6, 4.6); L.nar("s05", 2.4, 2.6)
    L.nar("s06", .9, 1.2); r6 = L.recite("s06", "018002-fade", 3.15, 8.45, 1.82); L.nar("s07", .5, 1.2); r7 = L.recite("s07", "054027", .38, 12.5, .9)
    L.nar("s08", .9, 1.2); r8 = L.recite("s08", "002147", 1.97, 10.6, .9); L.nar("s09", .5, 1.2); r9 = L.recite("s09", "002173", 37.85, 44.5, .9)
    a10, b10 = L.quiz("s10"); L.nar("s11", .9, 1.4); L.nar("s12", .9, 1.2); L.nar("s13", .9, 1.6); a14, b14 = L.quiz("s14"); L.nar("s15", .9, 4.4)
    c = {k: S[k] - .1 for k in S}
    # ------------------------------------------------------------ the way: along the wall, from gate to gate
    low = dict(front=[], gap=[], near=[]); sky = dict(low, mid=[("city0", 0, 330, 400), ("city0", 4, 1640, 330), ("city", 2, 1200, 420), ("trees", 2, 700, 330)])
    L.route(("city", 0, dict(hour="dusk", dress=dict(sky, front=[("trees", 2, -40, 1150, 1230)]))), ("city2", c["s02"], dict(dress=sky)), ("city3", c["s03"], dict(hour="night", dress=low)), ("city4", c["s04"], dict(dress=low, hour="deep")), ("city5", c["s05"], dict(dress=low)),
            ("city6", c["s06"], dict(dress=low, hour="night")), ("city7", c["s08"], dict(dress=low)), ("city8", c["s10"], dict(dress=sky, hour="dusk")), ("city9", c["s11"], dict(dress=low, hour="night")), ("city10", c["s12"], dict(dress=low)), ("city11", c["s13"], dict(dress=low, hour="deep")), ("city12", c["s14"], dict(dress=sky, hour="night")), ("city13", c["s15"], dict(dress=dict(sky, far=[], mid=[("city0", 4, 1720, 330), ("trees", 2, 1490, 330)], front=[("trees", 2, 3700, 1150, 1230)]), hour="dusk")))
    TOP = dict(city=660, city2=650, city3=275, city4=250, city5=215, city6=118, city7=118, city8=690, city9=470, city10=330, city11=200, city12=690, city13=720)
    walls = {n: (*G.wall(y, i + 1), L.spot(n, 960, 0)) for i, (n, y) in enumerate(TOP.items())}; gates = []; notes = []
    def gate(place, x, w, h, kind, op=None, li=None, lamps=None, **k):
        g = G.Gate(E, L.spot(place, x, B0), w, h, kind, **k); g.x, g.place = x, place; g.op = op or (lambda t: 0.); g.li = li or g.op; g.lamps = lamps or g.li; g.y = B0 - g.panel; gates.append(g); return g
    world, dark = L.world, []
    old = world.background
    def background(t):
        st = world.cam.st; cx, cy, h = world.cam.at(t)   # a star behind a word would look like a dot or a vowel: none shines behind a word
        world.cam.st = [q for q in st if L.calm(t, *[(q[0] * 2100 - cx * .04) % 2000 - 40, q[1] * 700 - (cy - h) * .1] * 2) > .5]
        out = old(t); world.cam.st = st
        for im, y, sp in walls.values():
            x = sp(t)[0]
            if -1080 < x < 3000: WD.put(out, im, x - im.shape[1] / 2, y + gates[0].spot(t)[1] - B0)
        G.street(out, world.cam.at(t)[0], int(round(gates[0].spot(t)[1])))
        for g in gates: g.draw(out, t)
        k = 1.
        for a, b, v in dark: k *= 1 - v * ez((t - a) / 1.2) * (1 - ez((t - b) / 1.2))
        if k < 1: out *= k
        return out
    world.background = background
    class On(E.Tx):
        """a letter that belongs to a gate or to the wall: it goes with it when the camera moves"""
        def __init__(s, id, place, x, y, col=CREAM, mid=0, **k): super().__init__(id, x, y, col, **k); s.sp, s.mid, s.y0 = L.spot(place, x, y), mid, y
        def draw(s, cv, t):
            s.x, s.y = s.sp(t)
            if s.mid:   # the ink, not the line of writing, is in the middle of the door
                if s.mid == 1: s.x, s.y = 0, 0; a, b, c_, d = L._inkbox(s); s.mid = ((a + c_) / 2, (b + d) / 2); s.x, s.y = s.sp(t)
                s.x -= s.mid[0]; s.y -= s.mid[1]
            super().draw(cv, t)
    on = lambda html, size, place, x, y, col=CREAM, **k: On(L.job(html, size, k.pop("lh", 1.5)), place, x, y, col, **k)
    def note(key, html, size, place, x, y, t0, t1, col=CREAM, wipe=1.2, dim=None, mid=False):
        """words written on the wall, uncovered from right to left; they stay on it"""
        L.label(key, html, size); notes.append((key, L.spot(place, x, y), t0, t1, col, wipe, dim, mid))
        L.boxes.append(lambda: (t0, t1, x - L.label_size(key)[0] / 2, y - L.label_size(key)[1] * .4, x + L.label_size(key)[0] / 2, y + L.label_size(key)[1] * .4))
    def behind(out, fg, t):
        for key, sp, t0, t1, col, wipe, dim, mid in notes:
            x, y = sp(t)
            if t0 < t < t1 + .5 and -900 < x < 2800:
                k = 1 - ez((t - t1) / .5); c_ = col(t) if callable(col) else col
                if dim: k *= 1 - .6 * ez((t - dim) / .6)
                if mid: al, m_ = E.tp(L.LAB[key]); q = al > .3; ys, xs = np.where(q.any(1))[0], np.where(q.any(0))[0]; x -= (xs[0] + xs[-1] - al.shape[1]) / 4; y -= (ys[0] + ys[-1] - al.shape[0]) / 4
                L.say(fg, key, x, y, k, c_, wipe=cl((t - t0) / wipe) if wipe else 1.)
    L.behind.append(behind); thread = lambda f: L.behind.append(f)
    # ------------------------------------------------------------ s01: the moon becomes the light in a gateway
    w1, h1 = 380, 455; t1 = at("s01", "وَسَهْلًا"); tz = at("s01", "غُنَّةٍ") + 1.2
    g1 = gate("city", 960, w1, h1, "lam", keys(0., (t1 - .9, 1.7, 1.), (tz - .4, 1.9, 0.)), keys(0., (t1 + .5, 1., 1.), (tz + .2, 1.1, 0.)))
    ax, ay = G.arch("lam", w1 * .52, h1 * .60); lane = L.poly(lambda t: [np.stack([960 + ax, B0 - h1 * .10 - ay], 1)])
    M += [(0, 0, pl(L.moon(960, 165, 105))), (t1 - .3, 1.8, pl(lane)), (at("s01", "الإِدْغَامِ") - .6, 1.3, pl(tx("الإِدْغَامُ", 200, 960, 138))), (at("s01", "بِغَيْرِ") - .5, 1.1, pl(tx("الإِدْغَامُ بِغَيْرِ غُنَّةٍ", 170, 960, 135)))]
    # ------------------------------------------------------------ s02: six letters; two of them have a gate of their own
    ts = at("s02", "بِغُنَّةٍ") - .5; tl = at("s02", "وَحَرْفَانِ") - .3; P2 = "city2"
    gl, gr = [gate(P2, x, 300, 500, k, side=.28, up=.24, lit=False) for x, k in ((790, "lam"), (265, "ra"))]
    M += [(at("s02", "يَرْمُلُونَ") - .5, 1.3, pl(on("يَرْمُلُونَ", 250, P2, 1450, 280))), (ts, 1.3, pl(on("يَنْمُو", 280, P2, 1450, 270, GOLD)))]
    B += [(tl, 1.3, pl(on("ل", 270, P2, 790, gl.y, mid=1)), L.MM)]; C += [(tl + .15, 1.4, pl(on("ر", 270, P2, 265, gr.y, mid=1)), L.MM)]
    thread(lambda out, fg, t: L.ghunna(out, t, (1730, 470), (1170, 470), ez((t - ts - 1.) / .5) * (1 - ez((t - c["s03"]) / .3)), cl((t - ts - 1.) / 1.2), 24, 4.6, 12))
    # ------------------------------------------------------------ s03: the two gates open
    P3 = "city3"; tL, tR = at("s03", "اللَّامُ"), at("s03", "وَالرَّاءُ")
    g3l = gate(P3, 1470, 400, 600, "lam", keys(0., (tL - .5, 1.4, 1.)), side=.34, up=.40); g3r = gate(P3, 450, 400, 600, "ra", keys(0., (tR - .4, 1.4, 1.)), side=.34, up=.40)
    B += [(c["s03"] + .5, 1.9, pl(on("ل", 340, P3, 1470, g3l.y, mid=1)))]; C += [(c["s03"] + .5, 1.9, pl(on("ر", 340, P3, 450, g3r.y, mid=1)))]
    M += [(at("s03", "النُّونُ") - .6, 1.3, pl(tx("نۡ", 310, 960, 490, GOLD)))]; X += [(at("s03", "التَّنْوِينُ") - .4, 1.2, pl(tx("ـً ـٍ ـٌ", 165, 960, 770, GOLD)), L.MM)]
    # ------------------------------------------------------------ s04: the noon goes in, the gate shuts (the picture to remember)
    P4 = "city4"; n4, l4, m4, e4 = at("s04", "النُّونُ"), at("s04", "لَامًا"), at("s04", "مُشَدَّدٌ"), at("s04", "غُنَّةٍ"); x4 = 600
    g4 = gate(P4, x4, 480, 660, "lam", keys(1., (l4 + .9, 2.2, 0.)), keys(1., (l4 + 1.2, 1.9, 0.)), keys(1., (e4 - .5, .8, 0.)), side=.36, up=.22)
    B += [(c["s04"] + .4, 2.0, pl(on("ل", 300, P4, x4, g4.y, mid=1))), (m4 - .45, .8, pl(on("لّ", 310, P4, x4, g4.y, mid=1)))]
    X += [(c["s04"] - 1.1, 1., None, L.MM)]; M += [(c["s04"] + .4, 2.1, pl(tx("نۡ", 440, 1480, 560, GOLD))), (l4 - .1, 1.4, None, L.BB)]
    def go(out, fg, t):   # the threads arrive with the noon and go in after it
        q = ez((t - l4 - .2) / 1.5); L.ghunna(out, t, (1340 - 640 * q, 640), (750 - 60 * q, 650 + 10 * q), ez((t - c["s04"] - 2.6) / .5) * (1 - ez((t - l4 - .85) / .5)), cl((t - c["s04"] - 2.6) / .9), 34 * (1 - .8 * q), 5.2, 16 * (1 - .9 * q))
    thread(go); dark.append((e4 - .3, c["s05"] - .2, .30)); z4 = L.n0["s04"] + L.dur("s04") + .5
    note("w4a", "مِّن لَّدُنۡهُ", 165, P4, 1420, 440, z4, c["s05"] + 3); note("w4b", "مِلَّدُنۡهُ", 165, P4, 1420, 785, z4 + 1.5, c["s05"] + 3); note("w4c", "تُقْرَأُ", 84, P4, 1420, 610, z4 + 1.1, c["s05"] + 3, L.SOFT, .5)
    # ------------------------------------------------------------ s05: the tanween, and a gate in the middle of the word
    P5 = "city5"; u5 = at("s05", "التَّنْوِينُ"); r5, m5, w5 = at("s05", "رَاءً"), at("s05", "مُشَدَّدَةً"), at("s05", "مُدْغَمَتَانِ"); y5 = 640
    g5 = gate(P5, 960, 430, 610, "ra", keys(1., (r5 + .5, 2., 0.)), keys(1., (r5 + .8, 1.7, 0.)), keys(1., (w5 - .5, .8, 0.)), side=.32, up=.40)
    j5 = c["s05"] + .05; M += [(j5, 0, pl(on("غَفُورٞ", 290, P5, 1610, y5))), (u5, 1.1, pl(on("غَفُورُ", 290, P5, 1610, y5)))]; C += [(j5, 0, pl(on("رَ", 310, P5, 960, y5))), (m5 + .95, .8, pl(on("رَّ", 310, P5, 960, y5)))]
    note("w5", "حِيمٌ", 290, P5, 310, y5, j5, c["s06"] + 3, wipe=0); X += [(u5, 1.2, pl(tx("نۡ", 200, 1610, 362, GOLD)), L.MM), (r5 - .3, 1.3, None, L.CC)]; dark.append((w5 - .3, c["s06"] - .2, .30))
    def go5(out, fg, t): q = ez((t - r5) / 1.3); L.ghunna(out, t, (1530 - 470 * q, 370 + 200 * q), (1110 - 100 * q, 520 + 80 * q), ez((t - u5 - 1.2) / .4) * (1 - ez((t - r5 - .55) / .5)), cl((t - u5 - 1.2) / .7), 26 * (1 - .8 * q), 4.6, 12 * (1 - .9 * q))
    thread(go5)
    note("w5r", "تُقْرَأُ", 90, P5, 1610, 365, m5 + 1.7, c["s06"] + 3, L.SOFT, .5)   # how it is read (book p. 282), not the writing of the Mushaf
    # ------------------------------------------------------------ s06-s09: the shaykh against the wall, by the two small gates
    def motes(t0, t1, x):
        """while the recitation goes on after the words of the lesson: small warm lights rise slowly from the Mushaf, between the shaykh and the words"""
        P = [(t0 + i * .62, x + 52 * math.sin(i * 2.4), 6.5 + 1.5 * math.sin(i * 1.7), 7 + 3 * ((i * 5) % 3)) for i in range(max(0, int((t1 - t0) / .62)))]
        def f(out, fg, t):
            if not t0 < t < t1 + 1.6: return
            m = np.zeros((H, W), F)
            for a, xx, d, R in P:
                u = (t - a) / d
                if not 0 < u < 1: continue
                px, py = xx + 16 * math.sin(t * .9 + a * 3), 610 - 300 * u; k = ez(u / .2) * (1 - ez((u - .6) / .4)) * (.75 + .25 * math.sin(t * 2.1 + a)); X0, Y0 = int(px) - 60, int(py) - 60; yy, xq = np.mgrid[Y0:Y0 + 120, X0:X0 + 120]; r2 = (xq - px) ** 2 + (yy - py) ** 2; m[Y0:Y0 + 120, X0:X0 + 120] += (np.exp(-r2 / (R * .55) ** 2) * .9 + np.exp(-r2 / (R * 2.4) ** 2) * .28).astype(F) * k
            WD.lit_(out, m * (1 - ez((t - t1) / 1.4)))
        L.behind.append(f)
    def recital(st, place, words, r, cuts, focus, size, x, gx, shut):
        seg = [(a, b - .01) for a, b in zip(cuts, cuts[1:])]; off = cuts[0]   # seconds in the file of al-Husary, one cut for every beginning of a word
        f = [(h, seg[j][0] + (seg[j][1] - seg[j][0]) * q, seg[j][1]) for h, j, q in focus]
        v = L.verse(words, size, x, 300, r, off, seg, f, (f[0][1], f[1][1] + .4)); L.quiet(at(st, "سُورَةِ"), S[nxt[st]] - .3, x, 310, 640, 210, .42); shut.append(r + f[1][1] - off); motes(r + f[1][2] - off + .4, S[nxt[st]] - 1.6, 1262 if x < 960 else 658); return v
    nxt = dict(s06="s07", s07="s08", s08="s09", s09="s10"); sh6, sh8 = [], []
    p6 = L.shaykh("city6", 1520, 690, page=(c["s06"] + 1.6, c["s08"])); p8 = L.shaykh("city7", 400, 690, flip=True, page=(c["s08"] + 1.6, c["s10"]))
    V6 = recital("s06", "city6", ["بَأۡسٗا", "شَدِيدٗا", "مِّن", "لَّدُنۡهُ"], r6, (3.12, 4.65, 5.88, 6.74, 8.02), [("<w><i>بَأۡسٗا</i></w> <w><i>شَدِيدٗا</i></w> <w><i>مِّ</i>ن</w> <w>لَّ<i>دُنۡهُ</i></w>", 2, .4), ("<w><i>بَأۡسٗا</i></w> <w><i>شَدِيدٗا</i></w> <w><i>مِّن</i></w> <w>لَّ<i>دُنۡهُ</i></w>", 3, 0.)], 150, 610, 610, sh6)
    V7 = recital("s07", "city6", ["إِنَّا", "مُرۡسِلُواْ", "ٱلنَّاقَةِ", "فِتۡنَةٗ", "لَّهُمۡ"], r7, (.38, 2.12, 3.5, 5.5, 6.88, 8.22), [("<w><i>إِنَّا</i></w> <w><i>مُرۡسِلُواْ</i></w> <w><i>ٱلنَّاقَةِ</i></w> <w><i>فِتۡنَ</i>ةٗ</w> <w><i>لَّهُمۡ</i></w>", 3, .5), ("<w><i>إِنَّا</i></w> <w><i>مُرۡسِلُواْ</i></w> <w><i>ٱلنَّاقَةِ</i></w> <w><i>فِتۡنَةٗ</i></w> <w>لَّ<i>هُمۡ</i></w>", 4, 0.)], 130, 610, 610, sh6)
    V8 = recital("s08", "city7", ["ٱلۡحَقُّ", "مِن", "رَّبِّكَ"], r8, (1.97, 3., 3.3, 4.5), [("<w><i>ٱلۡحَقُّ</i></w> <w><i>مِ</i>ن</w> <w><i>رَّبِّكَ</i></w>", 1, .4), ("<w><i>ٱلۡحَقُّ</i></w> <w><i>مِن</i></w> <w>رَّ<i>بِّكَ</i></w>", 2, 0.)], 160, 1290, 1290, sh8)
    V9 = recital("s09", "city7", ["إِنَّ", "ٱللَّهَ", "غَفُورٞ", "رَّحِيمٌ"], r9, (37.85, 39.2, 40.6, 42.0, 44.4), [("<w><i>إِنَّ</i></w> <w><i>ٱللَّهَ</i></w> <w><i>غَفُو</i>رٞ</w> <w><i>رَّحِيمٌ</i></w>", 2, .5), ("<w><i>إِنَّ</i></w> <w><i>ٱللَّهَ</i></w> <w><i>غَفُورٞ</i></w> <w>رَّ<i>حِيمٌ</i></w>", 3, 0.)], 160, 1290, 1290, sh8)
    for place, x, kind, sh, st in (("city6", 610, "lam", sh6, "s07"), ("city7", 1290, "ra", sh8, "s09")): f = keys(1., (sh[0] - .45, 1.7, 0.), (S[st] + .2, 1.5, 1.), (sh[1] - .45, 1.7, 0.)); gate(place, x, 220, 300, kind, f, side=.30, up=.20, lit=False)
    M += [(c["s06"] + .2, 2., pl(L.stars([(*p6, 30)]))), (c["s08"] + .2, 2., pl(L.stars([(*p8, 30)])))]
    M += [(at("s06", "سُورَةِ") - .5, 1.5, pl(V6)), (at("s07", "سُورَةِ") - .5, 1.3, pl(V7)), (at("s08", "سُورَةِ") - .5, 1.5, pl(V8)), (at("s09", "سُورَةِ") - .5, 1.3, pl(V9))]
    # ------------------------------------------------------------ s10: three gates; the right one shuts and goes dark
    P8 = "city8"; q8 = c["s10"] + .3; ask = [(1510, "خَيۡرٗا يَرَهُۥ", "plain"), (960, "فِتۡنَةٗ لَّهُمۡ", "lam"), (410, "سَمِيعٌ عَلِيمٌ", "plain")]; z8 = b10 + .1; d8 = c["s11"] + 3
    ty = at("s10", "بِغُنَّةٍ", "x") - .3
    M += [(q8, 2., pl(tx("فِي أَيِّ مِثَالٍ إِدْغَامٌ بِلَا غُنَّةٍ<q>؟</q>", 103, 960, 111)))]; L.answers("s10", [(x, 640, 250, 320) for x, *_ in ask])
    for i, (x, h, kind) in enumerate(ask):
        right = i == 1; g = gate(P8, x, 300, 395, kind, keys(.0, (q8 + 1.5 + .25 * i, 1.2, 1.), *([(z8 + .2, 1.8, 0.)] if right else [(ty - .8, 1.7, 0.)] if i == 0 else [])), keys(0., (q8 + 1.5 + .25 * i, 1.2, 1.), *([(z8 + .2, 1.8, 0.)] if right else [(ty - .8, 1.7, 0.)] if i == 0 else [(at("s10", "يُظْهَرُ", "x") - .9, .9, .35)])), side=.27, up=.20, lit=False)
        note(f"q8{i}", h, 130, P8, x, 322, q8 + 1.7 + .25 * i, d8, (lambda t: CREAM + (MINT - CREAM) * ez((t - z8) / .5)) if right else CREAM, .8, None if right else z8)
        if right: note("d8b", "لَّ", 158, P8, x, g.y, z8 + 1.25, d8, MINT, .7, mid=True)
        if i == 0: note("d8a", "يَـ", 190, P8, x, g.y - 34, ty + .3, d8, wipe=.7, mid=True)
        if i == 2: note("d8c", "نۡ", 235, P8, x, g.y, at("s10", "يُظْهَرُ", "x") - .3, d8, GOLD, .7, mid=True)
    thread(lambda out, fg, t: L.ghunna(out, t, (1720, 862), (1300, 862), ez((t - ty) / .4) * (1 - ez((t - c["s11"]) / .3)), cl((t - ty) / .9), 26, 4.8, 12))
    # ------------------------------------------------------------ s11: the difference
    P9 = "city9"; k9 = at("s11", "مُدْغَمٌ"); y9 = at("s11", "فَتَبْقَى"); n9 = at("s11", "وَتُدْغَمُ"); D9 = c["s12"] + 3
    gw = gate(P9, 1450, 340, 440, "plain", keys(1., (k9 - .1, 1.9, 0.)), None, keys(1., (k9 + .5, 1., 0.), (y9 - .2, .6, 1.)), side=.34, up=.24); gn = gate(P9, 470, 340, 440, "ra", keys(1., (k9 - .1, 1.9, 0.)), None, keys(1., (k9 + .5, 1., 0.)), side=.34, up=.24)
    B += [(c["s11"] + .05, 0, pl(on("وَ", 205, P9, 1450, gw.y - 28, mid=1)))]; C += [(c["s11"] + .05, 0, pl(on("رَ", 230, P9, 470, gn.y, mid=1))), (k9 + 1.25, .8, pl(on("رَّ", 238, P9, 470, gn.y, mid=1)))]
    z = c["s11"]; M += [(z + .3, 2., pl(tx("نۡ", 260, 960, 685, GOLD))), (k9 - .9, 1.3, None, L.BB)]; X += [(z + 2.6, .8, pl(tx("نۡ", 260, 960, 685, GOLD)), L.MM), (k9 - .9, 1.3, None, L.CC)]; D = c["s12"]
    note("n9a", "بِغُنَّةٍ", 106, P9, 1450, 98, y9 + .6, D9, GOLD); note("n9b", "بِلَا غُنَّةٍ", 106, P9, 470, 98, n9 + .3, D9); note("n9c", "مِن وَلِيّٖ", 126, P9, 1450, 250, y9 + 1.6, D9); note("n9d", "مِن رَّبِّكَ", 126, P9, 470, 250, n9 + 1.2, D9)
    thread(lambda out, fg, t: L.ghunna(out, t, (1850, 852), (1050, 852), ez((t - y9 + .2) / .5) * (1 - ez((t - D) / .3)), cl((t - y9 + .2) / 2.2), 30, 5.6, 14))
    # ------------------------------------------------------------ s12: how the Mushaf shows it
    P10 = "city10"; g10 = gate(P10, 960, 400, 560, "lam", side=.30, up=.24); tj, tt, td = at("s12", "تَجْرِيدُ"), at("s12", "تَتَابُعُ"), at("s12", "تَشْدِيدِ"); D10 = c["s13"] + 3; j = c["s12"] + .05
    X += [(j, 0, pl(on("لَ", 215, P10, 960, g10.y, mid=1))), (td - .3, .9, pl(on("لَّ", 222, P10, 960, g10.y, MINT, mid=1)))]
    M += [(j + 1.2, 1.3, pl(on("نۡ", 310, P10, 1590, 595)), L.XX), (tj + .1, 1., pl(on("ن", 310, P10, 1590, 595)))]; B += [(tt - .9, 1.1, pl(on("ـً ـٍ ـٌ", 280, P10, 322, 525)), L.MM), (tt + .5, 1., pl(on("ـٗ ـٖ ـٞ", 280, P10, 322, 525)))]
    note("n10a", "بِلَا سُكُونٍ", 100, P10, 1590, 808, tj + 1., D10); note("n10b", "حَرَكَتَانِ مُتَتَابِعَتَانِ", 84, P10, 318, 790, tt + 1.3, D10); note("n10c", "تَشْدِيدُ الْحَرْفِ التَّالِي", 100, P10, 960, 106, td + .4, D10, MINT)
    # ------------------------------------------------------------ s13: the mistake: the noon stays on the threshold
    P11 = "city11"; ti, tn, tg = at("s13", "إِظْهَارُ"), at("s13", "تُظْهِرِ"), at("s13", "تُبْقِ"); x11 = 560; fl, fr = keys(1., (ti - .4, 1., 0.)), keys(1., (ti - .2, .9, .62), (tg + .2, 1.3, 0.))
    g11 = gate(P11, x11, 540, 640, "lam", lambda t: (fl(t), fr(t)), keys(1., (tg + .3, 1.2, 0.)), keys(1., (tg + .3, 1.2, 0.)), side=.30, up=.30)
    j = c["s13"] + .05; C += [(j, 0, pl(on("لَ", 300, P11, x11 - 122, g11.y, mid=1))), (tg, .9, pl(on("لَّ", 290, P11, x11, g11.y, mid=1)))]; X += [(j + 2.0, 1., pl(tx("نۡ", 330, 1130, 640, GOLD)), L.MM), (ti - .5, 1.1, pl(on("نۡ", 270, P11, x11 + 146, g11.y, CORAL, mid=1))), (tg - .4, .9, None, L.CC)]
    M += [(j + .5, 1.4, pl(tx("تَنْبِيهٌ", 165, 1420, 370, CORAL)))]; D11 = c["s14"] + 3; note("n11a", "لَا تُظْهِرِ النُّونَ", 125, P11, 1420, 585, tn, D11); note("n11b", "وَلَا تُبْقِ لَهَا غُنَّةً", 110, P11, 1420, 760, tg, D11)
    thread(lambda out, fg, t: L.ghunna(out, t, (x11 + 200, 850), (x11 + 520, 900), ez((t - ti - .5) / .4) * (1 - ez((t - tg + .3) / .5)), cl((t - ti - .5) / .9), 30, 5., 14, CORAL))
    # ------------------------------------------------------------ s14: three round gates
    P12 = "city12"; q12 = c["s14"] + .3; z12 = b14 + .1; d12 = c["s15"] + 3; M += [(q12, 2., pl(tx("كَيْفَ تُقْرَأُ النُّونُ السَّاكِنَةُ قَبْلَ الرَّاءِ<q>؟</q>", 98, 960, 118)))]
    ans = [(1510, "تُظْهَرُ<br>النُّونُ"), (960, "رَاءً مُشَدَّدَةً<br>بِغُنَّةٍ"), (410, "رَاءً مُشَدَّدَةً<br>بِلَا غُنَّةٍ")]; L.answers("s14", [(x, 640, 250, 340) for x, _ in ans])
    for i, (x, h) in enumerate(ans):
        right = i == 2; g = gate(P12, x, 300, 400, "ra", keys(0., (z12 + .3, 1.1, 1.)) if i == 0 else None, keys(0., (z12 + .3, 1.1, .35)) if i == 0 else None, side=.27, up=.20, lit=False)
        note(f"q12{i}", h, 80, P12, x, 325, q12 + 1.7 + .25 * i, d12, (lambda t: CREAM + (MINT - CREAM) * ez((t - z12) / .5)) if right else CREAM, .9, None if right else z12)
        if right: note("d12c", "رَّ", 240, P12, x, g.y, z12 + .4, d12, MINT, .7, mid=True)
        if i == 1: note("d12b", "رَّ", 190, P12, x, g.y - 44, z12 + .8, d12, wipe=.7, mid=True)
        if i == 0: note("d12a", "نۡ", 220, P12, x, g.y, z12 + 1.1, d12, GOLD, .7, mid=True)
    thread(lambda out, fg, t: L.ghunna(out, t, (1200, 868), (720, 868), ez((t - z12 - 1.2) / .4) * (1 - ez((t - c["s15"]) / .3)), cl((t - z12 - 1.2) / 1.2), 24, 4.8, 12))
    L.over += [lambda fg, t: L.think(fg, "s10", 205, t), lambda fg, t: L.think(fg, "s14", 212, t)]
    # ------------------------------------------------------------ s15: the shut gate under the moon
    P13 = "city13"; g13 = gate(P13, 300, 320, 430, "lam", side=.26, up=.22, lit=False); C += [(c["s15"] + .05, 0, pl(on("لَّ", 180, P13, 300, g13.y, mid=1)))]
    L.closing("s15", [("الإِدْغَامُ بِلَا غُنَّةٍ فِي اللَّامِ وَالرَّاءِ", at("s15", "أَوَّلًا")), ("النُّونُ وَغُنَّتُهَا مُدْغَمَتَانِ<q>،</q> وَيُشَدَّدُ الْحَرْفُ التَّالِي", at("s15", "ثَانِيًا")), ("فِي الإِدْغَامِ بِغُنَّةٍ تَبْقَى الْغُنَّةُ<q>،</q> وَهُنَا تُدْغَمُ", at("s15", "ثَالِثًا"))], at("s15", "بَارَكَ") - .3, praise=at("s15", "أَحْسَنْتَ"))
    # ------------------------------------------------------------ the sound of the gates: taken from the gates themselves, so it follows the voice when the times change
    ts_, done = np.arange(.5, L.t, .08), []
    for g in gates:
        seen = [t for t in ts_ if L.world.visible(g.place, t)]; v = np.array([(lambda o: o if isinstance(o, tuple) else (o, o))(g.op(t)) for t in seen]).reshape(-1, 2); big = min(1., g.w / 460)
        for leaf in (0, 1):
            for t, a, b in zip(seen[1:], v[:-1, leaf], v[1:, leaf]):
                for hit, name, vol in ((a > .07 >= b, "shut", .30 + .45 * big), (a < .12 <= b, "swish", .22 + .2 * big)):
                    if hit and not any(n == name and abs(t - q) < .3 for q, n in done): 
                        done.append((t, name)); quiet = g.w < 260   # the small gates beside the shaykh: no creak over the recitation
                        if name == "shut": L.sound(t - .04, name, f"{vol * (1 if quiet else .55):.2f}"); quiet or L.AU.append((t - 1.08, "audio/sfx/door.wav", f"{.30 + .22 * big:.2f}", None))   # its knock is 1.05 s after its beginning: on the closing
                        elif quiet: L.sound(t - .04, name, f"{vol * .6:.2f}")
                        else: L.AU.append((t - .1, "audio/sfx/door.wav", f"{.28 + .18 * big:.2f}", (0, .9)))   # it opens: the creak without the knock
    return L
