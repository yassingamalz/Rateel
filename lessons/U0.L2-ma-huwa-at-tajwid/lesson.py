"""U0.L2 «مَا هُوَ عِلْمُ التَّجْوِيدِ؟». Story in NOTES.md: a stone is polished, the letter in it was perfect from the beginning. One way through painted places, no cut:
the jewellers' street -> the workshop -> inside the emerald -> the workshop -> out of the window, the hall -> up on the roof at dawn."""
import json, math, types, cv2, numpy as np, world as WD
from kit import Stage, ez, cl, CORAL
from scenes import *
from scenes import F, _c
from opening import opening
from recap import closing, CX as MX, CY as MY
GW, GY_ = 250, 662; IX, IY, IW = 960, 570, 330   # the stone in the workshop (at SX); the same stone from inside
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "street", (0, 0))]; s.stops = [dict(name="street", kind="city", t0=0.)]; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0))); s.stops.append(dict(name=name, kind="land", t0=t))
    def visible(s, *a): return True
    def background(s, t): o = np.zeros((H, W, 3), F); s.scene(o, t); return o
    def front(s, out, t): pass
def setup(E):
    L = Stage(E, drift=0.); at, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1)); V = L.world = Way(E, L); QM = "<q>؟</q>"
    # ---- 1. the clock
    D = opening(L, E, 0, moon=(960, 190)); L.nar("s01", D + .5, .9); L.nar("s02", 3.0, 1.3); L.nar("s03", 2.7, 1.3); L.nar("s04", 1.2, 1.2); L.nar("s05", 1.5, 2.6); L.quiz("s06", 4.0); L.nar("s07", 2.0, 2.0); L.nar("s08", .9, .9); L.nar("s09", .7, 1.4); L.nar("s10", 4.0, 1.6)
    VS = json.load(open("verse.json")); r = L.recite("s10", "001002", VS["from"], VS["to"], 1.2); L.nar("s11", 3.3, 2.0); L.nar("s12", 1.6, 1.8); L.quiz("s13", 1.8); L.quiz("s14", 1.8); L.nar("s15", 1.6, 4.2)
    T2, T3, T6, T10, T11 = S["s02"] - .3, S["s03"] - .2, S["s06"] - .1, S["s10"] - .2, S["s11"] - .2; D2, D3, D6, D10, D11 = 3.2, 3.0, 2.9, 4.2, 3.4
    for q in ((T2, D2, "shop"), (T3, D3, "stone"), (T6, D6, "shop2"), (T10, D10, "hall"), (T11, D11, "roof")): V.move(*q)
    # ---- 2. the words
    HD = lambda t, html, size, x, y, col=None, d=1.3: M.append((t, d, pl(tx(html, size, x, y, GOLD if col is None else col))))
    M.append((0, 0, pl(L.moon(960, 190, 100)))); HD(at("s01", "مَا") - .6, "مَا هُوَ عِلْمُ التَّجْوِيدِ" + QM, 150, 960, 180, GOLD); HD(T2 + .5, "التَّجْوِيدُ لُغَةً: التَّحْسِينُ", 124, 1200, 170, GOLD, 1.9)
    HD(T3 + .4, "التَّجْوِيدُ اصْطِلَاحًا", 124, 960, 165, GOLD, 1.9); p3, f3, n3 = at("s03", "مَخَارِجِهَا") - .5, at("s03", "وَصِفَاتِهَا") - .4, at("s03", "يَنْشَأُ") - .9
    for q, h in ((p3, "الْمَخَارِجُ"), (f3, "الصِّفَاتُ"), (n3, "الأَحْكَامُ")): HD(q, h, 130, 960, 165, GOLD, 1.1)
    HD(S["s04"] + .2, "أَهَمُّ الْمَبَاحِثِ", 124, 960, 165); p4, f4, n4 = at("s04", "مَخَارِجُ") - .4, at("s04", "الذَّاتِيَّةُ") - .9, at("s04", "الْعَرَضِيَّةُ") - 1.4
    for q, h in ((p4, "مَخَارِجُ الْحُرُوفِ"), (f4, "الصِّفَاتُ الذَّاتِيَّةُ"), (n4, "الصِّفَاتُ الْعَرَضِيَّةُ")): HD(q, h, 124, 960, 165, GOLD, 1.1)
    HD(S["s05"], "أَهَمُّ الصِّفَاتِ الْعَرَضِيَّةِ", 112, 960, 150)
    Q = {st: L.steps[st] for st in ("s06", "s13", "s14")}; EN = dict(s06=S["s07"] - .1, s13=S["s14"] - .1, s14=S["s15"] - .1)
    HD(T6 + 1.5, Q["s06"]["question"].replace("؟", QM), 96, 1200, 150, GOLD, 1.7)
    HD(S["s07"], "الإِمَامُ ابْنُ الْجَزَرِيِّ", 110, 1200, 130); HD(S["s08"], "لَيْسَ التَّجْوِيدُ", 110, 1200, 130); HD(S["s09"], "سَهْلَةٌ عَذْبَةٌ", 124, 1200, 140)
    HD(T10 + 2.4, "قِرَاءَةٌ سَهْلَةٌ", 124, 640, 400, GOLD, 1.8)
    VV = L.verse(VS["words"], 148, 615, 450, r, VS["from"], VS["seg"], [], until=T11 + .4); M.append((r - 1.7, 1.4, pl(VV)))
    HD(T11 + 1.1, "سُرُعَاتُ التِّلَاوَةِ", 124, 960, 130, GOLD, 1.9); case0 = S["s12"] + .1; HD(at("s12", "مُصْطَلَحُ") - .2, "التَّرْتِيلُ", 150, 960, 522, GOLD, 1.4)
    for st, z in (("s13", 90), ("s14", 90)): HD(S[st] + .1, Q[st]["question"].replace("؟", QM), z, 960, 130)
    for k, h, s in (("def", "عِلْمٌ يُعْرَفُ بِهِ النُّطْقُ الصَّحِيحُ لِلْحُرُوفِ", 88), ("j1", "جَوَّدَ يُجَوِّدُ", 104), ("j2", "حَسَّنَ يُحَسِّنُ", 104), ("r1", "رِيَاضَةُ الأَلْسُنِ", 100), ("r2", "التَّكْرَارُ عَلَى اللَّفْظِ الْمُتَلَقَّى", 92), ("e0", "تَمْضِيغُ اللِّسَانِ", 100), ("e1", "تَقْعِيرُ الْفَمِ", 100), ("e2", "تَرْعِيدُ الصَّوْتِ", 100), ("e3", "تَطْنِينُ الْغُنَّاتِ", 100), ("z1", "لَا تَعَسُّفَ فِيهَا وَلَا تَكَلُّفَ", 88), ("z2", "عَلَى طِبَاعِ الْعَرَبِ وَكَلَامِ الْفُصَحَاءِ", 78),
        ("c0", "إِدْغَامُ<br>الْمُتَمَاثِلَيْنِ<br>وَالْمُتَجَانِسَيْنِ", 66), ("c1", "اللَّامُ الشَّمْسِيَّةُ<br>وَالْقَمَرِيَّةُ", 66), ("c2", "الْمِيمُ<br>السَّاكِنَةُ", 72), ("c3", "النُّونُ السَّاكِنَةُ<br>وَالتَّنْوِينُ", 66), ("c4", "الْمَدُّ<br>وَالْقَصْرُ", 72), ("su", "سُورَةُ الْفَاتِحَةِ", 76), ("v0", "التَّحْقِيقُ", 88), ("v1", "التَّدْوِيرُ", 88), ("v2", "الْحَدْرُ", 88), ("w0", "بُطْءٌ مِنْ غَيْرِ تَمْطِيطٍ", 56), ("w1", "تَوَسُّطٌ فِي السُّرْعَةِ", 56), ("w2", "سُرْعَةٌ مِنْ غَيْرِ دَمْجٍ لِلْحُرُوفِ", 56), ("a1", "تَجْوِيدُ الْحُرُوفِ وَمَعْرِفَةُ الْوُقُوفِ", 100), ("a2", "يَعُمُّ السُّرُعَاتِ الثَّلَاثَ", 84)): lab(k, h, s)
    for st, z in (("s06", 84), ("s13", 84), ("s14", 70)): [lab(st + o["id"], o["text"].replace("،", "<q>،</q>"), z) for o in Q[st]["options"]]
    jim, nun, ba, baa, lam, mim, no = [L.job(h, 330) for h in ("ج", "نۡ", "ب", "بّ", "لۡ", "مۡ", "ن")]
    # ---- 3. the stone in the workshop
    a2, b2 = at("s02", "جَوَّدَ") - .2, at("s02", "يُحَسِّنُ") + .5; h2 = at("s02", "حَسَّنَ") - .3
    def cut2(t): u = cl((t - a2) / (b2 - a2)); return u * u * (3 - 2 * u)
    REST = (1648, 868); CW = 210
    def cloth(o, x, y, kind=0, w=CW, tilt=0.):
        a = ob("l2_cloth", ((73, 137, 327, 206), (553, 117, 264, 227), (966, 117, 354, 227))[kind], w, 1., .92)
        if abs(tilt) > .002: h, w_ = a.shape[:2]; p = 40; a = cv2.copyMakeBorder(a, p, p, p, p, cv2.BORDER_CONSTANT, value=0); a = cv2.warpAffine(a, cv2.getRotationMatrix2D((w_ / 2 + p, h / 2 + p), math.degrees(tilt), 1), (w_ + 2 * p, h + 2 * p))
        stamp(o, a, x, y)
    # the voice answered: model (right) and learner (left)
    XM, XL, YG, WG = 1410, 890, 575, 190; R7 = [at("s07", w) - .1 for w in ("رِيَاضَةِ", "وَالتَّكْرَارِ", "اللَّفْظِ")] + [at("s07", "الْمُحْسِنِ") - .6]; R7.append(R7[-1] + 1.7); CUTS = (.34, .52, .68, .82, .93, 1.12)
    B8 = [at("s08", w) - .25 for w in ("بِتَمْضِيغِ", "بِتَقْعِيرِ", "بِتَرْعِيدِ", "بِتَطْنِينِ")]; E8 = [B8[1] - .55, B8[2] - .55, B8[3] - .55, S["s09"] - .5]; c9 = at("s09", "السَّهْلَةُ") - .3
    def stand(o, x, i): shadow(o, x, 885, 160, 22, .5); stamp(o, ob("l2_stand", ((166, 110, 372, 586), (863, 110, 371, 586))[i], 270, 1., .86), x, 690)
    def pulse(o, t, t0, x, y, way, k=1., wob=0., c=GOLD, n=3, r0=128, reach=250, d=1.5):
        """a wave of voice that leaves a stone: way -1 to the left, 1 to the right"""
        for j in range(n):
            u = (t - t0 - .16 * j) / d
            if 0 < u < 1: R_ = r0 + reach * (1 - (1 - u) ** 1.6); m = math.pi if way < 0 else 0.; ring(o, x, y, R_, k * math.sin(math.pi * u) ** .7 * (.95 - .2 * j), 5, c, m - .62, m + .62, wob * u, t)
    def shop(o, t):
        """what stands in the workshop, scale 1"""
        bench(o, SX, 960, 1300)
        if t < S["s07"] + .2:   # one stone
            c = cut2(t); g = ez((t - T6 - D6) / .9); x = SX + (800 - SX) * g; hot = ez((t - L.quizzes["s06"][1]) / .5); mv = ez((t - S["s07"] + .1) / .3); shadow(o, x, GY_ + 200, 175, 22, .42); gem(o, x, GY_, GW, None if c >= 1 else c, .25 + .75 * c + 1.2 * hot * (.8 + .2 * math.sin(t * 3)), jim); hot > 0 and facets(o, x, GY_, GW, .8 * hot, t)
            q = win(t, a2 - .9, b2 + .1, .8, 1.); w_ = GW * (1.14 - 1.28 * c) / 2; x_ = SX + w_ - 10; y_ = GY_ + 118 * math.sin((t - a2) * 5.6) * win(t, a2, b2 - .3, .5, .5); cx, cy = REST[0] + (x_ - REST[0]) * q, REST[1] + (y_ - REST[1]) * q - 60 * math.sin(math.pi * q); shadow(o, REST[0], 905, 110, 16, .4 * (1 - q)); cloth(o, cx, cy, 0, CW, .10 * math.sin((t - a2) * 5.6 + 1) * q)
            if b2 < t < b2 + 1.6: facets(o, x, GY_, GW, math.sin(math.pi * (t - b2) / 1.6), t * 2)
            L.probe("stone", box=(x - GW / 2, GY_ - 197, x + GW / 2, GY_ + 197))
            return
        e = ez((t - S["s07"] - .2) / 1.1); x, y, w = 800 + (XM - 800) * e, GY_ + (YG - GY_) * e - 90 * math.sin(math.pi * e), round(GW + (WG - GW) * e)
        fade(o, ez((t - S["s07"] - .8) / .6), lambda c, d: stand(c, XM, 0), 26.); rs = (REST[0] + (1150 - REST[0]) * ez((t - S["s07"] - .1) / .9), REST[1]); shadow(o, rs[0], 905, 110, 16, .4)   # the cloth now rests between the two stands: it never passes in front of the model
        n = sum(t > q for q in R7); cu = CUTS[n - 1] + (CUTS[n] - CUTS[n - 1]) * ez((t - R7[n - 1] - .9) / .7) if n else CUTS[0]; bad = max(win(t, a, b - .5, .35, .45) for a, b in zip(B8, E8)); i8 = sum(t > b - .1 for b in B8) - 1; shake = 3.2 * math.sin(t * 47) * win(t, B8[2], E8[2] - .5, .3, .4)
        bx, by, bk = rs[0], rs[1], 0
        def pupil(c, d): stand(c, XL, 1); gem(c, XL + shake, YG + d, WG, None if cu >= 1.1 else cu, .5 + .5 * cl(cu) - .5 * bad, jim, GOLD + (CORAL - GOLD) * bad)
        fade(o, ez((t - S["s07"] - .9) / .8), pupil, 26.); stone_k = 1. + .8 * max([math.sin(math.pi * cl((t - q) / 1.1)) for q in R7 + [b - .55 for b in E8]] + [0.]); gem(o, x, y, w, None, stone_k, jim)
        [pulse(o, t, S["s07"] + 2.2 + 2.6 * j, XM, YG, -1, .8, d=2.) for j in range(int((R7[0] - S["s07"] - 3.) / 2.6))]   # the model speaks, the pupil listens
        for i, q in enumerate(R7): pulse(o, t, q, XM, YG, -1); pulse(o, t, q + .85, XL, YG, 1, .8, max(0., 15 - 4.6 * i) if i < 4 else 0., CREAM, 2, reach=170, d=1.2)   # model first, then the learner: nearer every time
        if i8 >= 0:
            a, b = B8[i8], E8[i8]; u = t - a; k = win(t, a, b - .5, .35, .45)
            if i8 == 0: bk = 1; q = k; bx, by = rs[0] + (XL + 30 * math.sin(t * 13) - rs[0]) * q, rs[1] + (YG + 40 + 22 * math.sin(t * 17) - rs[1]) * q
            elif i8 == 1: bk = 2; q = k; bx, by = rs[0] + (XL - rs[0]) * q, rs[1] + (YG + 70 + 5 * math.sin(t * 5) - rs[1]) * q
            elif i8 == 2 and k > .01: [ring(o, XL, YG, 165 + 46 * j, .8 * k * (1 - .2 * j), 5, CORAL, -.7, .7, 11, t) for j in range(4)]; [ring(o, XL, YG, 165 + 46 * j, .8 * k * (1 - .2 * j), 5, CORAL, math.pi - .7, math.pi + .7, 11, t) for j in range(2)]
            elif i8 == 3 and k > .01: [ring(o, XL, YG, 160 + 260 * v, .85 * k * (1 - v) ** .5, 5, CORAL, -.62, .62) for j in range(9) for v in (((t * .55 + j / 9) % 1),)]; [ring(o, XL, YG, 160 + 110 * v, .85 * k * (1 - v) ** .5, 5, CORAL, math.pi - .62, math.pi + .62) for j in range(4) for v in (((t * .55 + j / 4) % 1),)]
            pulse(o, t, b - .55, XM, YG, -1, 1., 0., GOLD, 2, d=.9)
        c_ = win(t, c9, c9 + 2.6, .8, .9)
        if c_ > 0 and i8 == 3 and t > c9: bk = 0; u = cl((t - c9 - .5) / 1.7); bx, by = rs[0] + (XL + 95 - 190 * u * u * (3 - 2 * u) - rs[0]) * c_, rs[1] + (YG + 20 - rs[1]) * c_ - 50 * math.sin(math.pi * c_)
        if t > S["s09"]: cloth(o, bx, by, 0)
        else: cloth(o, bx, by, bk if math.hypot(bx - rs[0], by - rs[1]) > 40 or bk == 0 else 0, CW if bk != 1 else 178)
        if t > c9 + 2.2: v = ((t - c9 - 2.2) % 2.3); T_ = t - v; [pulse(o, t, T_, xx, YG, w_, .9, 0., GOLD, 2, reach=120, d=2.0) for xx, w_ in ((XM, -1), (XL, 1))] if T_ < T10 - 1.4 else None
        L.probe("stones", box=(XL - 135, YG - 150, XM + 135, YG + 150))
    # ---- 4. inside the stone
    gone = at("s05", "إِدْغَامُ") - 1.7; back = S["s06"] - 1.9; I5 = [at("s05", w, nth=n) - .35 for w, n in (("إِدْغَامُ", 1), ("اللَّامِ", 1), ("وَالْمِيمِ", 1), ("وَالنُّونِ", 1), ("وَالْمَدِّ", 1))]; X5 = (1640, 1300, 960, 620, 280); FV = ((138, 61, 229, 308), (999, 85, 262, 267), (115, 450, 267, 273), (566, 418, 234, 327), (946, 495, 367, 186))
    near = lambda t: max(win(t, n3, S["s04"] - .1, 1.3, 1.1), win(t, n4, gone, 1.3, 1.1))   # a neighbour is there
    def five(o, t, i, k, y0=470):
        """the five subjects, each does its own thing"""
        x = X5[i]; u = max(0., t - I5[i] - .5); y = y0 + 30 * (1 - k); st = lambda j, w: lapis(w) if j == 4 else ob("l2_five", FV[j], w, .78, .86); T_ = lambda j, xx, yy, h, kk=1., c=CREAM: text(o, j, xx, yy, h, c, kk)
        I.glow(o, x, y, 210, GOLD, .20)
        if i == 0:   # two twins become one
            q = ez((u - .5) / 1.1); d = 78 * (1 - q); [(stamp(o, st(0, 128), x + s * d, y), q < .97 and T_(ba, x + s * d, y, 44, 1 - q)) for s in (1, -1)]; q > .5 and T_(baa, x, y, 84, ez((q - .6) / .4)); v = (u - 1.4) / .9; 0 < v < 1 and ring(o, x, y, 90 + 60 * v, .8 * (1 - v), 5)
        elif i == 1:   # the lam before a sun letter is not heard, before a moon letter it is
            q = ez((u - .6) / .8); stamp(o, st(1, 138), x + 78, y); stamp(o, st(2, 138), x - 78, y); T_(lam, x + 78, y, 76, .95 - .72 * q, WD.hx("#3A2608")); T_(lam, x - 78, y, 76, 1., WD.hx("#0B3A2C")); ring(o, x - 78, y, 84 + 5 * math.sin(t * 3), .8 * q, 5)
        elif i == 2: stamp(o, st(3, 158), x, y); T_(mim, x, y + 26, 92, 1., WD.hx("#06302B")); ring(o, x, y + 14, 122 + 6 * math.sin(t * 2.4), .5 * ez(u / .8), 4)
        elif i == 3:   # the noon changes with the letter that comes after it: neighbours pass, the light between them changes
            stamp(o, st(0, 168), x + 40, y); T_(nun, x + 40, y, 104); a = t * 1.0
            for j in range(4):
                th = a + j * math.pi / 2; w_ = .5 + .5 * math.cos(th - math.pi); px, py = x + 40 + 142 * math.cos(th), y + 142 * math.sin(th) * .95; I.glow(o, px, py, 34 + 26 * w_, GOLD, .75 * w_ * ez(u / .8)); I.put_e(o, px, py, 10 + 5 * w_, 10 + 5 * w_, (CREAM, GOLD, F((.62, .82, .60)), F((.62, .72, .95)))[j], .95 * ez(u / .8))
        else:   # long light, short light
            b = st(4, 260); stamp(o, b, x, y - 62); stamp(o, lapis(130), x + 65, y + 72)
            for yy, ln, d_, x1 in ((y - 62, 196, 2.2, x + 98), (y + 72, 86, .75, x + 108)): v = ((max(0., t - I5[4] - .5)) % 3.2) / d_; q = cl(v); f = 1 - ez((v * d_ - 2.5) / .4); xx = np.linspace(x1, x1 - ln * q, 24); q > .03 and f > .02 and I.line_(o, F(np.stack([xx, np.full(24, yy)], 1)), WD.CREAM, 13, .95 * f)
    def cave(o, t):
        inside(o, t, 1.02 + .02 * math.sin((t - T3) * .22)); q = near(t); out_ = ez((t - gone) / 1.) * (1 - ez((t - back) / 1.3)); x = IX - 200 * q - 1200 * out_; xn = 2150 - 910 * q
        pk = max(win(t, p3, f3 + .1), win(t, p4, f4 + .1)); fk = max(win(t, f3, S["s04"] - .2, .7, .7), win(t, f4, gone, .7, .7))
        if x > -250:
            I.glow(o, x, IY, 420, GOLD, .16); gem(o, x, IY, IW, None, 1., jim); facets(o, x, IY, IW, fk * (.9 if q < .5 else .55), t)
            if pk > .01: px, py = x - 30, IY + 70; I.glow(o, px, py, 150, CREAM, .9 * pk); I.put_e(o, px, py, 9, 9, CREAM, pk); [ring(o, px, py, 34 + 92 * v, .8 * pk * (1 - v), 4) for v in (((t - p3) * .55) % 1, ((t - p3) * .55 + .5) % 1)]
            L.probe("stone", box=(x - 165, IY - 260, x + 165, IY + 260))
        if xn < 2100:
            gem(o, xn, IY, IW, None, .6, nun); facets(o, xn, IY, IW, .5 * fk, t); g = ez((q - .82) / .18); L.probe("noon", box=(xn - 165, IY - 260, xn + 165, IY + 260))
            if g > .01: I.glow(o, (x + xn) / 2, IY - 10, 210, GOLD, .5 * g); L.ghunna(o, t, (xn - 172, IY - 10), (x + 172, IY - 10), g, g, 24, 3.2, 9)
        for i in range(5):
            k = win(t, I5[i], back - .6, .7, .5); fade(o, k, lambda c, d: five(c, t, i, 1., 450 + d), 30.); L.say(o, f"c{i}", X5[i], 780 + 24 * (1 - k), k, CREAM)
    # ---- 5. the roof: one string, three speeds; the case
    ROW, X1, X0, NB, STOP = (300, 465, 630), 1160, 130, 13, 8; SP = (.62, .36, .19); LV = [at("s11", w) - .4 for w in ("التَّحْقِيقُ", "التَّدْوِيرُ", "الْحَدْرُ")]; stop_ = at("s12", "الْوُقُوفِ") - .3
    def beads(t, i, t0, hold=0.):
        """which beads are lit: one after the other, each by itself; at the star the light rests"""
        s = SP[i]; T_ = (NB + 2.6) * s + 1.1; v = ((t - t0) % T_) / s; lit = {}
        for j in range(NB):
            a = j + (1.6 if j > STOP else 0.); d = 2.6 if j == STOP else 1.; k = ez((v - a) / .45) * (1 - ez((v - a - d) / .6)) if t > t0 else 0.; k = k * (1 - hold) + (hold if j == STOP else 0.)
            if k > .01: lit[j] = k
        return lit
    AN = (1310, 920, 150, (330, 505, 680)); CP = lambda t: ez((t - S["s13"] - .1) / 1.3)
    def terr(o, t, dy=0.):
        lay(o, "l2b_hills", 1.01 + .01 * math.sin((t - T11) * .2), 960, 800, 0, dy - 40); lay(o, "l2b_terrace", 1., 960, 1000, 0, dy)
        if dy > -20 and dy <= 0:
            c = ez((t - case0) / 1.5); p = CP(t); off = ez((t - S["s15"] + .1) / 1.3); cx, cy, w = 960 + (440 - 960) * p, 690 + 760 * (1 - c) + 130 * p + 900 * off, 1240 + (690 - 1240) * p; q = w / 1360; Y = lambda b: cy + (b - 351) * q; Xx = lambda a: cx + (a - 680) * q
            rows = win(t, LV[0], S["s13"], .8, .1); dk = win(t, LV[0] - .4, case0 + 1.4, .8, .8); dk > .01 and dark(o, 960, 560, 1000, 330, .38 * dk)
            if c > .003 and cy < 1500: c > .9 and shadow(o, cx, cy + 351 * q + 2, w * .52, 16, .55 * (c - .9) * 10); stamp(o, ob("l2_case", (20, 45, 1360, 702), round(w, 1), .82, .86), cx, cy); L.probe("case", box=(cx - w / 2, cy - 351 * q, cx + w / 2, cy + 351 * q)) if p > .5 else None
            e = ez((t - case0 - .35) / 1.4); SL = ((377, 200, 1160), (448, 180, 1180), (523, 160, 1200)); h = win(t, stop_, at("s12", "مَهْمَا") - .2, .4, .6); hot = {st: ez((t - L.quizzes[st][1]) / .5) for st in ("s13", "s14")}
            for i in range(3):
                k = ez((t - LV[i]) / .7)
                if k < .01 or cy > 1450: continue
                b, a0, a1 = SL[i]; y = ROW[i] + (Y(b) - ROW[i]) * e; xa, xb = X0 + (Xx(a0) - X0) * e, X1 + (Xx(a1) - X1) * e; s = 74 + (58 * q - 74) * e; run = 1. if t < S["s13"] else (1. if t > S["s14"] and hot["s14"] > .5 else hot["s13"] * (i == 1) if t < S["s14"] else 0.); lit = {j: v * run for j, v in beads(t, i, LV[i] + .5, h).items() if v * run > .01}
                fade(o, k, lambda c_, d: strand(c_, y + d, xa, xb, NB, lit, round(s, 1), (STOP,)), 24.); e < .02 and L.probe("beads", box=(xa - 40, y - 40, xb + 40, y + 40))
    # ---- 6. everything, along the way
    Z1, Z2 = 5.8, 10.5
    def answers(o, t):
        for st, (x, w, h, ys) in (("s06", (1370, 660, 138, (325, 487, 649))), ("s13", AN), ("s14", AN)):
            a, b = L.quizzes[st]; ri = "abc".index(Q[st]["correctId"])
            for i, y in enumerate(ys):
                k = win(t, n0[st] - .3 + .22 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5)
                def one(c, d, i=i, y=y): plate(c, x, y + d, w, h, 0); hot > .004 and fade(c, hot, lambda q, _: plate(q, x, y + d, w, h, 1 if i == ri else 2))
                fade(o, k, one, 30.); hot > 0 and i == ri and I.glow(o, x, y, 420, GOLD, .16 * hot); L.say(o, st + "abc"[i], x, y - 2 + 30 * (1 - k), k * (1 - .55 * hot * (i != ri)), (WD.hx("#0A2A1C") * hot + CREAM * (1 - hot)) if i == ri else CREAM)
    def scene(o, t):
        if t < T2 + D2:
            u = .035 * cl((t - D + 1) / (T2 - D + 1)); u = u + (1 - u) * ez((t - T2) / D2); u = min(1., u)
            if u < .9995: street(o, t, u, lambda r_: shop(r_, t), 0., ez((u - .35) / .4)); return
        if t < T3 + D3:   # the workshop, and into the stone
            u = ez((t - T3) / D3)
            if u <= 0: idle(o, t, T2 + D2, T3); shop(o, t); return
            into(o, t, u); return
        if t < T6: cave(o, t); return
        if t < T6 + D6: into(o, t, 1 - ez((t - T6) / D6)); return
        if t < T10: idle(o, t, T6 + D6, T10); shop(o, t); answers(o, t); return
        if t < T10 + D10:   # out of the window, the sky, back in through the arch of the hall
            v = t - T10; far(o, t, ez((v - .6) / 2.8), fly=ez(v / 1.1) * (1 - ez((v - 2.7) / 1.5))); e1, e2 = ez(v / 2.), 1 - ez((v - 2.1) / 2.1)
            if e1 < 1: n = plain(o, t, e1, 402, 470, Z1, lambda c: (lay(c, "l2b_room"), shop(c, t))[0])
            if e2 < 1: plain(o, t, e2, 1320, 430, Z2, lambda c: hallin(c, t))
            return
        if t < T11: far(o, t, 1.); hallin(o, t); return
        e = ez((t - T11) / D11); far(o, t, 1., 1080 * e, ez((t - T11) / D11))
        if e < 1: c = clear(lambda q: hallin(q, t)); m = F([[1, 0, 0], [0, 1, 1080 * e]]); c = cv2.warpAffine(c, m, (W, H)); o *= 1 - c[..., 3:]; o += c[..., :3]
        terr(o, t, -1080 * (1 - e)); answers(o, t)
    def idle(o, t, a, b): z = 1 + .016 * (.5 - .5 * math.cos(2 * math.pi * cl((t - a) / (b - a)) * max(1, round((b - a) / 14)))); room(o, t, z, 960, 700)
    def into(o, t, u):
        r_ = np.zeros((H, W, 3), F); room(r_, t); shop(r_, t); z = math.exp(math.log(13.) * u); px, py = SX + (960 - SX) * u, GY_ + (540 - GY_) * u; o[:] = warp(r_, z, SX, GY_, px, py)
        g = table(GW); h, w = g.shape; m = cv2.warpAffine(g, F([[z, 0, px - z * w / 2], [0, z, py - z * h / 2]]), (W, H))[..., None]; c = np.zeros((H, W, 3), F); cave(c, t); s = GW / IW + (1 - GW / IW) * u; c = warp(c, s, IX, IY, px + (IX - px) * u, py + (IY - py) * u); o += (c - o) * m
    def plain(o, t, e, x, y, Z, fn):
        """a room with an opening, the camera e of the way into the opening at x, y"""
        c = clear(fn); z = math.exp(math.log(Z) * e); c = cv2.warpAffine(c, F([[z, 0, x + (960 - x) * e - z * x], [0, z, y + (540 - y) * e - z * y]]), (W, H)); o *= 1 - c[..., 3:]; o += c[..., :3]
    def hallin(c, t):
        lay(c, "l2b_hall", 1., 960, 540, 0, 0, .92); a = _c.get("rec")
        if a is None: a = matte(E.img("reciter"), .95, .95); f = 560 / a.shape[1]; a = _c["rec"] = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
        shadow(c, 1500, 945, 330, 34, .5); b = 1 + .004 * math.sin(t * 1.6); h, w = a.shape[:2]; stamp(c, cv2.warpAffine(a, F([[1, 0, 0], [0, b, h * (1 - b)]]), (w, h)), 1500, 965 - h / 2); g = win(t, r - .4, T11 - .3, 1., .6); g > .01 and I.glow(c, 1400, 640, 230, GOLD, .30 * g * (1 + .1 * math.sin(t * 2)))
        L.probe("reciter", box=(1220, 965 - h, 1780, 965))
    V.scene = scene
    # ---- 7. the words that uncover from the right
    def over(fg, t):
        L.say(fg, "j1", 1200, 330, win(t, a2, h2, .4, .4), CREAM, wipe=cl((t - a2) / .8)); L.say(fg, "j2", 1200, 330, win(t, h2 + .2, T3 - .1, .4, .4), CREAM, wipe=cl((t - h2 - .2) / .8))
        q = at("s03", "عِلْمٌ") - .1; L.say(fg, "def", 960, 945, win(t, q, S["s04"] - .1), CREAM, wipe=cl((t - q) / 2.8))
        L.say(fg, "r1", 1200, 285, win(t, R7[0], R7[1] - .3, .4, .35), CREAM, wipe=cl((t - R7[0]) / .9)); L.say(fg, "r2", 1200, 285, win(t, R7[1] + .1, S["s08"] - .1, .4, .4), CREAM, wipe=cl((t - R7[1] - .1) / 1.6))
        for i in range(4): L.say(fg, f"e{i}", 1200, 285, win(t, B8[i], (B8[i + 1] if i < 3 else S["s09"]) - .4, .35, .35), F((.60, .66, 1.)), wipe=cl((t - B8[i]) / .7))
        z1, z2 = at("s09", "تَعَسُّفَ") - .5, at("s09", "طِبَاعِ") - .5; L.say(fg, "z1", 1200, 300, win(t, z1, z2 - .35, .4, .35), CREAM, wipe=cl((t - z1) / 1.3)); L.say(fg, "z2", 1200, 300, win(t, z2, T10 - .1, .4, .4), CREAM, wipe=cl((t - z2) / 1.6))
        q = at("s10", "الْفَاتِحَةِ") - .5; L.say(fg, "su", 615, 662, win(t, q, T11 - .1), CREAM, wipe=cl((t - q) / .9))
        for i in range(3): k = win(t, LV[i] + .1, case0 - .1); L.say(fg, f"v{i}", 1490, ROW[i] - 54 * win(t, LV[i] + .5, (LV[i + 1] if i < 2 else case0) + .2, .5, .5), k, GOLD); L.say(fg, f"w{i}", 1490, ROW[i] + 54, win(t, LV[i] + .9, (LV[i + 1] if i < 2 else case0) - .1, .5, .4), CREAM)
        q = at("s12", "تَجْوِيدُ") - .3; L.say(fg, "a1", 960, 125, win(t, q, S["s13"] - .1), CREAM, wipe=cl((t - q) / 1.8)); q = at("s12", "مَهْمَا") - .3; L.say(fg, "a2", 960, 262, win(t, q, S["s13"] - .1), GOLD, wipe=cl((t - q) / 1.3))
        L.think(fg, "s06", 772, t, 1370); [L.think(fg, st, 800, t, 1310) for st in ("s13", "s14")]
    L.over.append(over); L.answers("s06", [(1370, y, 330, 75) for y in (325, 487, 649)]); [L.answers(st, [(AN[0], y, 460, 80) for y in AN[3]]) for st in ("s13", "s14")]
    # ---- 8. the sounds of things, softly
    sf = lambda q, n, v, tr=None: L.AU.append((q, f"audio/sfx/{n}.wav", str(v), tr))
    [sf(T2 + .3 + .5 * i, f"step{i % 4 + 1}", .22) for i in range(5)]; [sf(a2 + .56 * i, "page", .16) for i in range(int((b2 - a2) / .56) + 1)]; [sf(q, "air", v) for q, v in ((T3 + .6, .5), (T6 + .4, .4), (T10 + .3, .5), (T11 + .3, .5), (b2 + .1, .3))]
    [sf(q, "stone", v) for q, v in ((S["s07"] + 1.2, .22), (S["s07"] + 1.5, .18))]; [sf(q, "air", .18) for q in R7]; [sf(q, "flame", .24) for q in I5 + [p3, f3, p4, f4]]; [sf(q + .9, "drop", .14) for q in (n3, n4)]; sf(B8[0], "page", .3); sf(B8[0] + .5, "page", .3); sf(c9 + .5, "page", .2)
    sf(T10 + 1., "wind", .30); sf(T11 + 1.6, "wings", .30); sf(T11 + 2.4, "leaves", .22); sf(case0 + .2, "slide", .26); sf(case0 + 1.45, "latch", .22); sf(S["s15"] + .1, "slide", .2)
    for i in range(3): sf(LV[i] + .5, "drop", .12)
    [L.sound(q, "bird", v) for q, v in ((D + .8, "0.6"), (T10 + 1.5, "0.5"), (T11 + 2.6, "0.8"), (S["s13"] + .6, "0.5"), (S["s15"] + .8, "0.8"))]; [L.sound(q, "chime", "0.22") for q in (b2, n3 + 1.2, n4 + 1.2, stop_)]
    for a_, b_ in ((D, T2 + 1.), (T11 + 1., L.t - 1.)):
        while a_ < b_ - 1: L.AU.append((a_, "audio/birds.wav", "0.32", (10, min(44, 10 + b_ - a_)))); a_ += 34
    # ---- 9. the closing: every thing learned comes back as its object and becomes its sentence
    O = [at("s15", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]; st = L.steps["s15"]
    def polished(out, t, k, u):
        def f(c, d): v = cl((u - .5) / 1.5); v = v * v * (3 - 2 * v); gem(c, MX, MY + d, 200, None if v >= 1 else v, .4 + .5 * v, jim); q = 1 - ez((u - 1.95) / .35); q > .01 and fade(c, q, lambda e, _: cloth(e, MX + 200 * (1.14 - 1.28 * v) / 2, MY + d + 80 * math.sin(u * 5.6), 0, 160))
        fade(out, k, f, 24.)
    def spoken(out, t, k, u):
        def f(c, d):
            q = ez((u - 1.6) / 1.2); x, xn = MX - 150 * q, MX + 150 + 330 * (1 - q); q > .02 and fade(c, q, lambda e, _: gem(e, xn, MY + d, 190, None, .5, nun)); gem(c, x, MY + d, 190, None, .7, jim); facets(c, x, MY + d, 190, .7 * ez((u - .9) / .6), t); p = win(u, .1, 1.5); p > .01 and (I.glow(c, x - 17, MY + 40 + d, 90, CREAM, .9 * p), I.put_e(c, x - 17, MY + 40 + d, 6, 6, CREAM, p)); g = ez((u - 2.6) / .5); g > .01 and L.ghunna(c, t, (xn - 98, MY - 6 + d), (x + 98, MY - 6 + d), g, g, 17, 2.8, 6)
        fade(out, k, f, 24.)
    def speeds(out, t, k, u): t0 = IN[2]; fade(out, k, lambda c, d: [strand(c, MY - 120 + 115 * i + d, MX - 470, MX + 470, NB, beads(t, i, t0 + .3), 62, (STOP,)) for i in range(3)], 24.)
    def cased(out, t, k, u):
        def f(c, d):
            w = 700; q = w / 1360; y = MY + 8 + d; stamp(c, ob("l2_case", (20, 45, 1360, 702), w, .82, .86), MX, y); h = win(u, 1.7, 2.9, .4, .4)
            for i, (b, a0, a1) in enumerate(((377, 200, 1160), (448, 180, 1180), (523, 160, 1200))): strand(c, y + (b - 351) * q, MX + (a0 - 680) * q, MX + (a1 - 680) * q, NB, beads(t, i, IN[3] + .3, h), 58 * q, (STOP,))
        fade(out, k, f, 24.)
    IN = [q - .15 for q in O]; closing(L, "s15", [(p.replace("،", "<q>،</q>"), q) for p, q in zip(st["points"], O)], [polished, spoken, speeds, cased], at("s15", "بَارَكَ") - .3, at("s15", "أَحْسَنْتَ")); E.DUCK = 6.; return _quieter(L)
def lapis(w):
    """the bar of the madd, painted rose, in lapis blue: rose is near the coral of the mistakes"""
    if ("lapis", w) not in _c:
        a = ob("l2_five", (946, 495, 367, 186), w, .78, .86).copy(); al = np.maximum(a[..., 3:], 1e-3); h = cv2.cvtColor(np.clip(a[..., :3] / al, 0, 1), cv2.COLOR_BGR2HSV); h[..., 0] = 214; h[..., 1] = np.clip(h[..., 1] * 1.3 + .1, 0, .6); a[..., :3] = cv2.cvtColor(h, cv2.COLOR_HSV2BGR) * al; _c["lapis", w] = a
    return _c["lapis", w]
def clear(fn):
    """what fn paints, with its holes: painted once on black and once on white"""
    a, b = np.zeros((H, W, 3), F), np.ones((H, W, 3), F); fn(a); fn(b); return np.dstack([a, np.clip(1 - (b - a).mean(2), 0, 1)]).astype(F)
# the surroundings under the voice (owner, 2026-12-24): everything that is not voice at half; the bell of the right answer stays
def _quieter(L, q=.5):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q:.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
