"""U0.L1 «الْقُرْآنُ الْكَرِيمُ». Story in NOTES.md: one light, handed on by two roads (the pen and the voice), never broken, up to the one who watches."""
import cv2, math, json, numpy as np, world as WD
from kit import Stage, ez, cl, CORAL, MINT
from things import *
from history import History, hide_front
from opening import opening
from recap import closing, CX as MX, CY as MY
def setup(E):
    L = Stage(E, drift=0.); at, tx, pl, S, M, B, lab = L.at, L.tx, L.pl, L.S, L.M, L.B, L.label; win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1)); Lp = ("s05", "s10", "s14")
    # ---- 1. the clock
    L.nar("s01", (D := opening(L, E, 0)) + .5, .9); L.nar("s02", .9, 1.); L.nar("s03", .9, 1.2); L.nar("s04", 1.1, 1.6); L.quiz("s05"); L.nar("s06", 1.2, 1.8); L.nar("m01", 1.6, 1.8); L.nar("s07", 1.4, 1.6); L.nar("s08", 1.4, 1.6); L.nar("m02", 1.8, 1.2); L.nar("m03", 1.6, 1.6); L.nar("m04", 1.6, 1.4); L.nar("m05", 1.8, 2.4)
    L.quiz("s10"); L.nar("s11", 1.4, 1.6); L.nar("m06", 1.8, 1.8); L.nar("s12", 1.2, 1.6); L.nar("s13", 1.3, 1.3); VS = json.load(open("verse.json")); r = L.recite("s13", "035032", VS["from"], VS["to"], .5); L.quiz("s14"); L.nar("s15", 1.2, 4.2)
    # ---- 2. the way: the city, the road over the hills, the hall of the writers, the towns, the garden, and home
    low = dict(front=[("trees", 4, -10, 330, 1190), ("trees", 4, 2050, 330, 1190)], gap=[]); g6 = S["s04"] - .3
    road = dict(far=[("city0", 1, 300, 170), ("trees0", 0, 1210, 120), ("city0", 2, 1640, 200)], mid=[("trees0", 0, 90, 200), ("trees0", 5, 1800, 210)], near=[("trees0", 4, 150, 90), ("trees0", 4, 1500, 80)], **low)
    towns = dict(far=[("city0", 1, 420, 150), ("city0", 3, 1100, 110)], mid=[], near=[("trees0", 4, 1700, 90)], **low)
    L.route(("city", 0, dict(hour="night", dress=dict(front=low["front"]))), ("city2", g6, dict(dress=road, hour="deep")), ("hall", S["s07"] - .2, dict(dress=dict(lanterns=[]))), ("city3", S["m02"] - .2, dict(dress=towns, hour="night")), ("garden", S["s11"] - .2, dict(hour="deep", dress=dict(far=[("trees", 0, 1250, 170), ("trees0", 1, 520, 150)], mid=[("trees", 0, 60, 330), ("trees", 0, 1880, 300)], near=[("trees", 4, 700, 80), ("garden", 3, 1010, 80), ("trees", 4, 1480, 80)], **low))), ("hall", S["s13"] - .2), ("city", S["s15"] - .3, dict(hour="dusk")))
    # ---- 3. the letters
    q1, q2, q3 = at("s01", "الْقُرْآنُ") - .5, S["s02"], S["s03"]; T_ = "الْقُرْآنُ الْكَرِيمُ"
    M += [(0, 0, pl(L.moon())), (q1, 1.4, pl(tx(T_, 220, 960, 250, GOLD))), (q2 - .1, 1.2, pl(tx(T_, 132, 960, 120, GOLD))), (g6, 1.4, pl(tx("التَّوَاتُرُ", 140, 960, 105, GOLD)))]
    def head(st, html, size=96, y=112, dt=-.1): M.append((S[st] + dt, 1.3, pl(tx(html, size, 960, y, GOLD))))
    Q = {st: L.steps[st] for st in Lp}
    for st in Lp: M.append((L.n0[st] - .5, 1.4, pl(tx(Q[st]["question"].replace("؟", "<q>؟</q>"), {"s05": 92, "s10": 72, "s14": 84}[st], 960, 118))))
    head("s06", "طَرِيقَانِ"); head("s07", "مَرَاحِلُ تَدْوِينِ الْقُرْآنِ الْكَرِيمِ"); head("s08", "زَيْدُ بْنُ ثَابِتٍ", 120); [head(q, L.steps[q]["label"].replace("؟", "<q>؟</q>"), z) for q, z in (("m01", 104), ("m02", 92), ("m03", 104), ("m04", 96), ("m05", 96), ("m06", 104))]; head("s11", "النَّقْلُ الصَّوْتِيُّ", 120); head("s12", "الإِسْنَادُ الْمُتَّصِلُ", 120)
    for k, h, s in (("sub", "تَعْرِيفُهُ<q>،</q> وَكَيْفَ وَصَلَ إِلَيْنَا", 96), ("d1", "كَلَامُ اللَّهِ تَعَالَى الْمُعْجِزُ", 116), ("d2", "الْمُنَزَّلُ عَلَى قَلْبِ نَبِيِّنَا مُحَمَّدٍ<br>صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ", 78), ("i0", "الْمُتَعَبَّدُ<br>بِتِلَاوَتِهِ", 90), ("i1", "الْمَكْتُوبُ<br>بَيْنَ الدَّفَّتَيْنِ", 90), ("i2", "الْمَنْقُولُ<br>بِالتَّوَاتُرِ", 90), ("i3", "الْمُتَحَدَّى<br>بِأَقْصَرِ سُورَةٍ", 90),
        ("t1", "نَقْلٌ مُسْتَفِيضٌ<q>،</q> طَبَقَةً بَعْدَ طَبَقَةٍ", 88), ("w1", "مَكْتُوبًا", 120), ("w2", "مَنْطُوقًا", 120), ("w3", "وَصَلَنَا بِالطَّرِيقَيْنِ مُتَوَاتِرًا", 88), ("z1", "كُنْتُ أَكْتُبُ الْوَحْيَ وَهُوَ يُمْلِي عَلَيَّ", 84), ("z2", "فَإِنْ كَانَ فِيهِ سَقْطٌ أَقَامَهُ", 84), ("z3", "ثُمَّ أَخْرُجُ بِهِ إِلَى النَّاسِ", 84), ("z4", "رَوَاهُ الطَّبَرَانِيُّ", 60), 
        ("o0", "نَزَلَ بِهِ جِبْرِيلُ<br>عَلَيْهِ السَّلَامُ", 72), ("o1", "الصَّحَابَةُ", 92), ("o2", "مَنْ بَعْدَهُمْ", 92), ("o3", "إِلَيْنَا", 92), ("n1", "شَيْخًا عَنْ شَيْخٍ<br>إِلَى رَسُولِ اللَّهِ", 92), ("n2", "عَنْ جِبْرِيلَ<br>عَنْ رَبِّ الْعِزَّةِ", 92), ("ref", "سُورَةُ فَاطِرٍ", 72)): lab(k, h, s)
    for i, q in enumerate(L.steps["s07"]["levels"]): lab(f"l{i}", q["title"].replace("صُحُفُ أَبِي بَكْرٍ", "صُحُفُ<br>أَبِي بَكْرٍ").replace("مَصَاحِفُ عُثْمَانَ", "مَصَاحِفُ<br>عُثْمَانَ").replace("نُسَخٌ لَا", "نُسَخٌ<br>لَا").replace("عِلْمُ ال", "عِلْمُ<br>ال").replace("فَوْرَ ال", "فَوْرَ<br>ال"), 78)
    br = {"نَقْلٌ مُسْتَفِيضٌ طَبَقَةً بَعْدَ طَبَقَةٍ": "طَبَقَةً<br>بَعْدَ طَبَقَةٍ", "نَقَلَهُ رَاوٍ وَاحِدٌ": "نَقَلَهُ<br>رَاوٍ وَاحِدٌ", "وَصَلَ مَكْتُوبًا فَقَطْ": "وَصَلَ<br>مَكْتُوبًا فَقَطْ", "أَبُو بَكْرٍ الصِّدِّيقُ": "أَبُو بَكْرٍ<br>الصِّدِّيقُ", "عُثْمَانُ بْنُ عَفَّانَ": "عُثْمَانُ<br>بْنُ عَفَّانَ", "زَيْدُ بْنُ ثَابِتٍ": "زَيْدُ<br>بْنُ ثَابِتٍ", "مَكْتُوبًا فَقَطْ": "مَكْتُوبًا<br>فَقَطْ", "مَنْطُوقًا فَقَطْ": "مَنْطُوقًا<br>فَقَطْ", "بِطَرِيقَيْنِ: مَكْتُوبًا وَمَنْطُوقًا": "مَكْتُوبًا<br>وَمَنْطُوقًا"}
    PX = (1545, 960, 375)
    for st in Lp: L.answers(st, [(x, 590, 250, 330) for x in PX]); [lab(st + o["id"], br[o["text"]], 82) for o in Q[st]["options"]]
    # ---- the net of lamps: every lamp takes the light from many
    CX, CY = (1640, 1300, 960, 620, 280), (270, 395, 520, 645, 770); rg = np.random.default_rng(8); jx, jy = rg.uniform(-42, 42, (5, 5)), rg.uniform(-14, 14, (5, 5)); P = lambda i, j: (CX[i] + jx[i, j], CY[j] + jy[i, j]); LK = [(i, a, b) for i in range(4) for a in range(5) for b in range(5) if abs(a - b) <= 1 or (a * 3 + b + i) % 5 == 0]; BAD = (1, 2)
    def net(out, t, T, k, tb=1e9, f=lambda p: p, z=1.):
        """T[i] = when layer i lights up; tb = when one lamp goes wrong: its threads go out, the others are enough"""
        bad = ez((t - tb) / .5)
        for i, a, b in LK:
            q = cl((t - T[i] - .25) / max(.3, T[i + 1] - T[i] - .1)); e = (i, a) == BAD
            if q > 0: l = curve(f(P(i, a)), f(P(i + 1, b)), 0, 12, q); n = 1. if not e else 1 - ez((t - tb - .6) / .8); path(out, l, CORAL if e and bad > .3 else GOLD, max(2, 4 * z), .62 * k * n)
        if z > .9 and bad > .01: X_, Y_ = f(P(*BAD)); path(out, circ(X_, Y_ + 22, 74 + 30 * (1 - bad)), CORAL, 6, bad * k)
        for i in range(5):
            for j in range(5): e = (i, j) == BAD; lamp(out, *f(P(i, j)), 80 * z, ez((t - T[i]) / .5) * (1 if not e else 1 - .5 * bad), k, t, bad if e else 0.)
    def icon(out, st, i, x, y, k, t, hot):
        if st == "s05":
            if i == 0: net(out, t, [-9] * 5, k, f=lambda p: (x + (p[0] - 960) * .235, y - 6 + (p[1] - 520) * .33), z=.52)
            elif i == 1: path(out, [[x + 150, y], [x + 22, y]], GOLD, 4, k); path(out, [[x - 22, y], [x - 120, y]], CORAL, 4, .8 * k); lamp(out, x + 150, y, 84, 1, k, t); lamp(out, x - 150, y, 84, 0, k, t)
            else: sheet(out, x, y, 270, 180, k, 5)
        elif st == "s10":
            if i == 0: pile(out, x, y, 270, k)
            elif i == 1: [opened(out, x + dx, y + dy, 196, k, 0, 3) for dx, dy in ((-103, -62), (103, -62), (0, 66))]
            else: pq = sheet(out, x, y + 14, 270, 180, k, 5, .75); pq is not None and pen(out, *pq, 170, k, .03 * math.sin(t * 1.3))
        else:
            if i in (0, 2): yy = y if i == 0 else y - 62; w_ = 170 if i == 0 else 130; sheet(out, x + (30 if i == 2 else 0), yy, w_ * 1.5, w_, k, 4)
            if i in (1, 2): yy = y + 10 if i == 1 else y + 70; path(out, voice(curve((x + 170, yy), (x - 170, yy), 0), t, 34 if i == 1 else 24, 46), GOLD, 7, k)
    def panel(x, y, w, h): u = np.linspace(-1, 1, 60); d = np.abs(u); a = lambda e: y - h / 2 - e + h * .16 * (1 - np.sqrt(np.clip(1 - d ** 2.2, 0, 1))); return lambda e: np.vstack([np.stack([x + u * (w / 2 + e), a(e)], 1), np.stack([x - u * (w / 2 + e), 2 * y - a(e)], 1)])
    for a, b in (("s07", "s08"), ("s08", "m02"), ("s14", "s15")): L.quiet(S[a] - .2, S[b] - .1, 960, 92, 800, 140, .42)
        # ---- 4. the pictures
    a2, b2, c2 = at("s02", "كَلَامُ") - .3, at("s02", "الْمُنَزَّلُ") - .4, S["s03"] - .1; I3 = [at("s03", w) - .3 for w in ("الْمُتَعَبَّدُ", "الْمَكْتُوبُ", "الْمَنْقُولُ", "الْمُتَحَدَّى")]
    w4 = at("s04", "النَّقْلُ") - .4; T4 = [w4, at("s04", "الأَخْبَارِ") - .2, at("s04", "طَبَقَةً") - .2, at("s04", "طَبَقَةٍ", nth=2) - .1, at("s04", "طَبَقَةٍ", nth=2) + 1.]; B4 = at("s04", "يُحِيلُ") - .2; e4 = L.n0["s05"] - .7
    w6, v6, j6, e6 = at("s06", "مَكْتُوبًا") - .4, at("s06", "وَمَنْطُوقًا") - .3, at("s06", "وَصَلَنَا") - .3, S["m01"] - .1
    I7 = [at("s07", w, nth=n_) - .3 for w, n_ in (("كِتَابَةُ", 1), ("تَفْرِيغُهَا", 1), ("نَسْخُ", 1), ("نُسَخٌ", 2), ("عِلْمُ", 1))]; e7 = S["s08"] - .1; w8, s8, f8, e8 = at("s08", "أَكْتُبُ") - .3, at("s08", "سَقْطٌ") - .4, at("s08", "أَقَامَهُ") - .3, S["m02"] - .1; o8 = at("s08", "أَخْرُجُ") - .5
    HI = History(L, E); hide_front(L, HI); [L.quiet(ti - .3, g6, x, y, 330, 190, .32) for ti, (x, y) in zip(I3, ((1480, 395), (1480, 770), (440, 395), (440, 770)))]; [L.quiet(ti - .2, e6, 1130, y, 320, 120, .30) for ti, y in ((w6, 420), (v6, 640))]
    a11, b11, r11, c11, e11 = at("s11", "نَزَلَ") - .4, at("s11", "الصَّحَابَةُ") - .4, at("s11", "وَأَعَادُوهُ") - .2, at("s11", "نَقَلُوهُ") - .3, S["m06"] - .1; R11 = [at("s11", w) - .1 for w in ("بِأَلْفَاظِهِ", "وَمَعَانِيهِ")]; h12, i12, e12 = at("s12", "شَيْخًا") - .4, at("s12", "جِبْرِيلَ") - .4, S["s13"] - .1
    def behind(out, fg, t):
        k = win(t, q2 + .7, c2, 1.2, .5)
        if k > .01:   # s02 the light comes down on the open Mushaf
            g = ez((t - b2) / 1.8); m = np.exp(-((WD.X[None] - 960) / (60 + 150 * np.clip(WD.Y / 760, 0, 1))) ** 2) * np.clip((760 * g - WD.Y) / 60 + .5, 0, 1) * .34 * k; WD.lit_(out, m); opened(out, 960, 822 + 40 * (1 - k), 500, k, .35 + .65 * g, 5, wide=ez((t - q2 - 1.) / 1.5), t=t)
        k = win(t, c2 + .1, g6, .8, .5)
        if k > .01:   # s03 the closed Mushaf and its four threads
            for (x, y, up), ti in zip(((1240, 395, 40), (1240, 770, -40), (680, 395, 40), (680, 770, -40)), I3): u = cl((t - ti) / .7); u > 0 and light(out, curve((960, 590), (x, y), up, 60, u), k, 5)
            closed(out, 960, 585 + 4 * math.sin(t * .9), 334, 440, k, .3 + .7 * win(t, I3[1], I3[2], .9, .9), t)
        k = win(t, w4 - .3, e4)
        if k > .01: net(out, t, T4, k, B4)
        for st in Lp:
            a, b = L.quizzes[st]; q = L.n0[st] - .4; en = {"s05": S["s06"], "s10": S["s11"], "s14": S["s15"]}[st] - .2; ri = "abc".index(Q[st]["correctId"])
            for i, x in enumerate(PX):
                k = win(t, q + .5 + .25 * i, en); hot = ez((t - b) / .5) * (i == ri); dim = ez((t - b) / .5) * (i != ri)
                if k > .01: f = panel(x, 590 + 40 * (1 - k), 480, 620); L.frame(out, f(0), f(6), k, hot, dim); icon(out, st, i, x, 500 + 40 * (1 - k), k * (1 - .65 * dim), t, hot); L.say(out, st + "abc"[i], x, 760 + 40 * (1 - k), k * (1 - .65 * dim), GOLD if hot > .5 else CREAM)
        k = win(t, S["s06"] + .5, e6)
        if k > .01:   # s06 one light, two roads, one Mushaf
            glow(out, 1745, 520, 150, .95 * k); poly(out, circ(1745, 520, 34), CREAM, k); BK = L.B6(t); u = ez((t - w6) / 2.4); v = ez((t - v6) / 2.4); up = curve((1745, 520), BK, 330, 160, u); dn = curve((1745, 520), BK, -250, 160, v); u > 0 and light(out, up, k, 7); v > 0 and light(out, voice(dn, t, 22), k, 7)
            for q in (.24, .5, .76):
                j = ez((u - q) / .06)
                if j > .01: p = curve((1745, 520), BK, 330)[int(119 * q)]; sheet(out, p[0], p[1] + 16 * (1 - j), 136, 88, k * j, 4)
        k = win(t, S["s07"] + 1.2, e7)
        if k > .01:   # s07 five stops of the written road
            x5 = (1640, 1300, 960, 620, 280); u = max([cl((t - ti) / .9 + i) for i, ti in enumerate(I7) if t > ti] or [0]); n_ = sum(t > ti for ti in I7); hd = x5[0] if n_ < 2 else x5[n_ - 2] + (x5[n_ - 1] - x5[n_ - 2]) * ez((t - I7[n_ - 1]) / .8)
            if n_: light(out, [[1800, 700], [hd, 700]], k, 6, head=True)
            for i, x in enumerate(x5):
                j = ez((t - I7[i] - (.35 if i else 0)) / .6) * k; y = 510 + 40 * (1 - j)
                if j < .01: continue
                glow(out, x, y, 130, .28 * j)
                if i == 0: bone(out, x - 62, y - 62, 126, j, -.10); palm(out, x + 40, y + 6, 180, j, .06); sheet(out, x - 24, y + 88, 150, 92, j, 3, ang=-.06)   # on bones, on palm, on skin
                elif i == 1: pile(out, x, y, 268, j)
                elif i == 2: opened(out, x, y, 290, j, .4, 5, wide=ez((t - I7[2] - .3) / 1.1), t=t)
                elif i == 3: [closed(out, x + dx, y + dy + 10 * (1 - ez((t - I7[3] - .3 - .12 * n) / .6)), 84, 111, j * ez((t - I7[3] - .3 - .12 * n) / .5), .0) for n, (dx, dy) in enumerate(((-100, -62), (0, -70), (100, -62), (-100, 64), (0, 58), (100, 64)))]
                else: opened(out, x, y, 290, j, .2, 5, grid=ez((t - I7[4] - 1.2) / 1.2), wide=ez((t - I7[4] - .3) / 1.1), t=t)
                L.say(out, f"l{i}", x, 840, j, CREAM)
        k = win(t, S["s08"] + .7, e8)
        if k > .01:   # s08 what was missing is put right
            glow(out, 960, 540, 420, .35 * k * (1 + .07 * math.sin(t * 1.3))); ew = max(w8 + 2., s8 - .9); u = cl((t - w8) / (ew - w8)); fx = ez((t - f8) / 1.3); yy = 545 + 40 * (1 - k); SH_ = (900, 470, 5); p = sheet(out, 960, yy, 900, 470, k, 5, u, gap=(2, .38, .60), fix=fx)
            z = win(t, s8, f8 + .6, .4, .5); path(out, circ(*(row(*SH_, 2, .49) + (960, yy)), 104, 46), CORAL, 6, z * k)
            # the nib is always on the end of the line: it comes down before writing, is carried lifted from line to line, goes to the gap, fills it, and rests beside the sheet
            at_ = lambda i, v: row(*SH_, i, v) + (960, yy); lift = lambda a, b, e, h_: a * (1 - e) + b * e - (0, h_ * math.sin(math.pi * e)); a = p
            if t < w8: e = ez((t - w8 + .7) / .7); a = at_(0, 0.) + F((46, -70)) * (1 - e)
            if t > ew: a = lift(at_(4, 1.), at_(2, .38) + (0, -16), ez((t - ew - .1) / max(.5, f8 - ew - .5)), 60)
            if t > f8 - .4: a = at_(2, .38 + .22 * fx) + (0, -16 * (1 - ez((t - f8 + .4) / .4)))
            if t > f8 + 1.4: a = lift(at_(2, .60), F((1500, 560 + 5 * math.sin(t * 1.1))), ez((t - f8 - 1.4) / 1.2), 70)
            wr = (w8 < t < ew) or (f8 < t < f8 + 1.3); pen(out, *a, 250, k, .035 * math.sin(t * 7.3) * wr + .02 * math.sin(t * 1.4))
        k = win(t, S["s11"] + .9, e11)
        if k > .01:   # s11 from mouth to ear: the light goes, comes back, and only then goes on
            g = ez((t - a11) / 1.6); m = np.exp(-((WD.X[None] - 1610) / 70) ** 2) * np.clip((330 * g - WD.Y) / 50 + .5, 0, 1) * .5 * k; WD.lit_(out, m); glow(out, 1610, 330, 130, .95 * g * k); poly(out, circ(1610, 330, 30 * g + .1), CREAM, k * g); [path(out, circ(1610, 330, 40 + 150 * u_), GOLD, 5, .8 * k * (1 - u_)) for q_ in R11 for u_ in ((t - q_) / 1.5,) if 0 < u_ < 1]; cols = ((1130, b11), (720, c11), (330, c11 + 1.7))
            for ci, (x, ti) in enumerate(cols):
                x0 = 1610 if ci == 0 else cols[ci - 1][0] - 40
                for j, y in enumerate((320, 480, 640)):
                    u = ez((t - ti) / 1.2); a = (x0, 330 if ci == 0 else y); b = (x + 50, y); u > 0 and path(out, voice(curve(a, b, 0, 80, u), t, 13, 44), GOLD, 5, .9 * k)
                    if ci == 0: v = ez((t - r11) / 1.1) * (1 - ez((t - r11 - 2.2) / .6)); v > 0 and path(out, voice(curve((b[0], y + 40), (a[0], 372), 0, 80, v), -t, 11, 44), MINT, 5, .85 * k * (1 - ez((t - r11 - 1.8) / .6)))
                    lamp(out, x, y, 108, ez((t - ti - 1.) / .5), k * ez((t - ti + .8) / .6), t)
        k = win(t, S["s12"] + .8, e12)
        if k > .01:   # s12 an unbroken chain, up to the light
            n = 9; u = np.linspace(0, 1, n); xs = 620 + 1150 * u; ys = 800 - 560 * u ** 1.15; pts = np.stack([xs, ys], 1); q = cl((t - h12 + 1.2) / 4.6); glow(out, 1830, 130, 300, .8 * k * ez((q - .75) / .25)); fine = np.stack([np.interp(np.linspace(0, 1, 200), u, c) for c in (xs, ys)], 1)[:max(2, int(200 * q))]; light(out, fine, k, 5)
            for i in range(n - 1): lamp(out, xs[i], ys[i] - 26, 104, ez((q - u[i]) / .05), k, t)
        HI.draw(out, t)   # the history, on the real map
    L.behind.append(behind)
    def over(fg, t):
        L.say(fg, "sub", 960, 470, win(t, at("s01", "تَعْرِيفُهُ") - .3, q2 - .2), CREAM, wipe=cl((t - at("s01", "تَعْرِيفُهُ") + .3) / 1.4))
        k = win(t, a2, c2 - .1, .5, .4); L.say(fg, "d1", 960, 305, k, CREAM, wipe=cl((t - a2) / 1.1)); L.say(fg, "d2", 960, 492, win(t, b2, c2 - .1, .6, .4), CREAM)
        for i, (x, y) in enumerate(((1480, 395), (1480, 770), (440, 395), (440, 770))): L.say(fg, f"i{i}", x, y, win(t, I3[i] + .4, g6 - .2, .5, .4), CREAM)
        L.say(fg, "t1", 960, 940, win(t, at("s04", "الْمُسْتَفِيضُ") - .3, e4 - .1), CREAM); k = win(t, w6 + .3, e6 - .1); L.say(fg, "w1", 1130, 420, k, GOLD); L.say(fg, "w2", 1130, 640, win(t, v6 + .3, e6 - .1), GOLD); L.say(fg, "w3", 960, 985, win(t, j6, e6 - .1), CREAM)
        L.say(fg, "z1", 960, 850, win(t, w8, s8 - .4), CREAM); L.say(fg, "z2", 960, 850, win(t, s8, o8 - .4), CREAM); L.say(fg, "z3", 960, 850, win(t, o8, e8 - .1), CREAM); L.say(fg, "z4", 960, 965, win(t, o8 + .3, e8 - .1), GOLD, .9)
        L.say(fg, "o0", 1625, 590, win(t, a11 + .3, e11 - .1), CREAM); [L.say(fg, f"o{i}", x, 810, win(t, ti, e11 - .1), CREAM) for i, x, ti in ((1, 1130, b11 + .3), (2, 720, c11 + .5), (3, 330, c11 + 2.2))]
        L.say(fg, "n1", 760, 370, win(t, h12, e12 - .1), CREAM); L.say(fg, "n2", 1500, 760, win(t, i12, e12 - .1), CREAM); L.say(fg, "ref", 1270, 800, win(t, at("s13", "فَاطِرْ") - .3, r + VS["to"] - VS["from"] + .5), CREAM)
        for st in Lp: L.think(fg, st, 965, t)
    L.over.append(over)
    # ---- 5. the shaykh: where the two roads arrive, at the foot of the chain, and at the verse
    bx, by = L.shaykh("city2", 330, 700, 560, flip=True, t0=S["s06"] - .1, t1=e6 + 2.6, page=(j6, e6)); s6 = L.spot("city2", bx, by); L.B6 = s6; L.shaykhs[-1]["pos"] = lambda t, f=L.spot("city2", 330, 700): (f(t)[0] - 700 * (1 - ez((t - S["s06"] + .1) / 1.4)), f(t)[1])
    L.shaykh("garden", 330, 760, 500, flip=True, t0=S["s12"] - .1, t1=e12 + 2.6, page=(S["s12"] + 1, e12)); L.shaykhs[-1]["pos"] = lambda t, f=L.spot("garden", 330, 760): (f(t)[0] - 700 * (1 - ez((t - S["s12"] + .1) / 1.4)), f(t)[1])
    x, y = L.shaykh("hall", 380, 700, 620, flip=True, t0=S["s13"] - .4, t1=S["s14"] + .6, page=(r - .5, S["s14"])); L.shaykhs[-1]["pos"] = lambda t, f=L.spot("hall", 380, 700): (380 - 900 * ez((t - S["s14"] + .2) / 1.), f(t)[1])
    w, g_ = VS["words"], VS["seg"]; V = [L.verse(w[i:j], 134, 1270, y, r, VS["from"], g_[i:j], [], until=S["s14"]) for i, j, y in ((0, 4, 285), (4, 7, 575))]; L.quiet(r - 1.6, S["s14"], 1290, 450, 800, 360, .32); M += [(S["s13"] - .1, 1.5, pl(L.stars([(x, y, 28)]))), (at("s13", "فَاطِرْ") - .5, 1.4, pl(*V))]
    # ---- 6. sounds and closing
    L.boxes += [(a2, c2, 480, 60, 1440, 940), (c2, g6, 240, 60, 1680, 900), (w4 - .6, e4, 120, 60, 1800, 900), (S["s06"], e6, 100, 60, 1800, 920), (S["s11"] + .6, e11, 200, 60, 1800, 860), (S["s12"], e12, 100, 60, 1900, 860)] + [(L.n0[st] - .5, {"s05": S["s06"], "s10": S["s11"], "s14": S["s15"]}[st], 80, 60, 1840, 930) for st in Lp]
    [L.sound(q, "bird", v) for q, v in ((S["s03"] + .3, "0.6"), (S["s06"] + .3, "0.6"), (S["m02"] + .6, "0.6"), (S["s11"] + 1., "0.8"), (S["s12"] + .5, "0.6"), (S["s15"] + .8, "0.8"))]; L.AU += [(a_ + .3, "audio/wind.wav", "0.45", (0, min(44, b_ - a_))) for a_, b_ in HI.win]
    # the things that happen, softly, under the voice (engine/audio/sfx)
    sf = lambda q, n, v, tr=None: L.AU.append((q, f"audio/sfx/{n}.wav", str(v), tr))
    [sf(q, "page", v) for q, v in ((S["s03"] + .2, .3), (I3[1], .22), (j6, .28), (I7[1], .28), (I7[2], .28), (I7[3], .24), (S["s12"] + 1.2, .22), (r - .6, .3), (HI.w4[2], .26), (HI.w5[0], .24))]
    q = w8 + .2
    while q < s8 - 1.: sf(q, "quill", .34, (0, min(3.1, s8 - .6 - q))); q += 3.3
    [sf(q, "quill", v, (0, d_)) for q, v, d_ in ((w6 + .3, .28, 2.2), (I7[0] + .2, .3, 2.6), (I7[4] + .3, .26, 2.2), (f8, .36, 1.6), (HI.w4[1], .32, 3.1))]
    [sf(q, "flame", v) for q, v in [(q_, .26) for q_ in T4] + [(b11 + 1., .28), (c11 + 1., .28), (c11 + 2.7, .28), (h12 - .8, .26)] + [(q_, .26) for q_ in HI.w6[1:]] + [(HI.w5[1], .24)]]
    [sf(HI.w3[5] + .3 + .42 * i, f"step{i % 4 + 1}", .14) for i in range(5)]; [sf(HI.go5["sham"] + .3 + .45 * i, f"step{i % 4 + 1}", .11) for i in range(6)]; [sf(S[q] + .9, "leaves", .18) for q in ("s11", "s15")]
    [L.sound(q, "chime", "0.22") for q in I3 + T4 + I7 + [w6, v6, f8, b11 + 1, c11 + 1, c11 + 2.6, h12]]; [L.sound(q, "swish", "0.5") for q in (b2, B4, w8, a11, r11)]
    for a_, b_ in ((D, S["s07"]), (S["m02"], S["s13"]), (S["s15"], L.t - 1.)):   # in the open air the birds are as loud as in the introduction, which the owner heard and liked
        while a_ < b_ - 1: L.AU.append((a_, "audio/birds.wav", "0.32", (10, min(44, 10 + b_ - a_)))); a_ += 34
    # the closing: what was learned comes as a painted thing and becomes its sentence (recap.py)
    st = L.steps["s15"]; O = [at("s15", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]; m5, v5, c5 = at("s15", "مَكْتُوبًا") - .3, at("s15", "وَمَنْطُوقًا") - .2, at("s15", "كُلُّ") - .2
    def told(out, t, k, u): opened(out, MX, MY + 24 * (1 - k), 600, k, .3 + .7 * ez((u - .5) / 1.5), 5, wide=ez((u - .1) / 1.2), t=t)
    def ways(out, t, k, u):
        p = sheet(out, MX, MY - 60 + 24 * (1 - k), 390, 240, k, 4, cl((t - m5 + .9) / 1.9)); a = k * (1 - ez((t - m5 - 1.1) / .4)); a > .01 and pen(out, *p, 220, a, .03 * math.sin(t * 2.3)); q = cl((t - v5) / .8)
        q > 0 and path(out, voice(curve((MX + 330, MY + 125), (MX - 330, MY + 125), 0, 120, q), t, 30, 50), GOLD, 9, k)
    def five(out, t, k, u):
        X5 = [MX + 480 - 240 * i for i in range(5)]; q = cl((u - .1) / 1.7); light(out, np.array([[MX + 580, MY + 125], [MX + 580 - 1160 * max(q, .01), MY + 125]]), k, 6)
        for i, x in enumerate(X5):
            a = k * ez((u - .15 - .30 * i) / .5); y = MY - 10 + 20 * (1 - a)
            if a < .01: continue
            if i == 0: bone(out, x + 14, y - 70, 118, a, -.2); sheet(out, x, y + 32, 176, 114, a, 3)
            elif i == 1: pile(out, x, y + 12, 212, a)
            elif i == 2: opened(out, x, y, 224, a, .4, 3, t=t)
            elif i == 3: [closed(out, x + dx, y + dy, 60, 80, a) for dx in (-70, 0, 70) for dy in (-46, 46)]
            else: opened(out, x, y, 224, a, .2, 3, grid=1., t=t)
    def heard(out, t, k, u):
        XL = [MX + 390 - 260 * i for i in range(4)]; TL = [c5 - .9 + .75 * i for i in range(4)]
        for i in range(3):
            q = cl((t - TL[i] - .15) / .6)
            if q > 0: path(out, voice(curve((XL[i] - 62, MY - 40), (XL[i + 1] + 62, MY - 40), 0, 80, q), t, 16, 40), GOLD, 7, k)
        for i, x in enumerate(XL): lamp(out, x, MY - 40 + 20 * (1 - k), 150, ez((t - TL[i]) / .5), k, t)
    closing(L, "s15", [(p.replace("،", "<q>،</q>"), q) for p, q in zip(st["points"], O)], [told, ways, five, heard], at("s15", "بَارَكَ") - .3, at("s15", "أَحْسَنْتَ")); E.DUCK = 8.; return _quieter(L)

# ---- 7. the surroundings under the voice (owner, 2026-12-24: they covered the narrator at times): water, night, birds,
# wind and the small sounds at half (-6 dB); the voice, the recitation and the bell of the right answer stay as they are
AMBIENT = .5
def _quieter(L):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]
        AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * AMBIENT:.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
