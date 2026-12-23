"""Proof of the engine: U5.L6 told again with engine/kit.py; compare.py checks that the pictures are those of U5.L6-al-iqlab/B-flat.
It is also the long example of a complete lesson. DO NOT copy its story: every lesson has its own."""
import math, cv2, numpy as np, hinge, world as WD
from kit import Stage, MINT, CORAL, INK, W, H, F, ez, cl
def setup(E):
    L = Stage(E, drift=20.); at, tx, pl, S, r, M, B, C, MM = L.at, L.tx, L.pl, L.S, L.r, L.M, L.B, L.C, L.MM; GOLD, CREAM = L.GOLD, L.CREAM; X = lambda s, i: at(s, i, "x")
    # ---- the clock
    L.nar("s01", 1.6); L.nar("s02", .7, .9); L.nar("s03", .6); L.nar("s04", .5, 1.1); L.nar("s05", .6); L.recite("s05", "027008", 5.39, 12.42, .9)
    L.nar("s06", .5, .5); L.recite("s06", "002033", .85, 12.95, .7); L.nar("s07", .5, .5); L.recite("s07", "022061", 16.22, 24.4, .8); L.nar("s08", .5, 1.3); a9, b9 = L.quiz("s09", 1.5)
    L.nar("s10", .5, .7); L.nar("s11", .7, .9); L.nar("s12", 1.5, 1.0); L.nar("s13", 1.6, .5); L.recite("s13", "005038", 10.69, 22.95, .9); a14, b14 = L.quiz("s14", 1.7); L.nar("s15", .7, 4.2)
    c1 = S["s02"] - .15; c2 = at("s02", 6) - .5; c3 = at("s02", 14) - .65; c5 = S["s05"] - .1; c6, c7, c8, c9 = S["s09"] - .2, S["s12"] - .2, S["s13"] - .2, S["s14"] - .2
    m4, h4, k4, e4 = at("s04", 1) - .1, at("s04", 4) - .25, at("s04", 6) - .1, at("s04", 8) - .15; land = h4 + 1.15; one, two = at("s03", 10) - .55, at("s03", 12) - .6; hz = at("s02", 15)
    # ---- the places
    L.world.rest = r["s05"] + 14; hit_ = land + .78
    W_ = L.route(("city", 0, dict(anchor=7.)), ("garden", c1, dict(d=2.2, cd=2.1, arc=(0, 1))), ("lake", c2, dict(cd=2.2, anchor=3.2, arc=(1, 0))), ("sea", c3, dict(d=2.2, cd=2.1, anchor=10, dx=0)), ("hall", c5, dict(cd=2.3, anchor=r["s05"] + 1.5 - c5)))
    at_ = W_.cam.at; xh = at_(hit_)[0]
    L.route(("city", 0, dict(anchor=7.)), ("garden", c1, dict(d=2.2, cd=2.1, arc=(0, 1))), ("lake", c2, dict(cd=2.2, anchor=3.2, arc=(1, 0))), ("sea", c3, dict(d=2.2, cd=2.1, anchor=10, dx=0)), ("hall", c5, dict(cd=2.3, anchor=r["s05"] + 1.5 - c5)), ("sea", c6, dict(cd=2.3, goal=xh)), ("lake", c7, {}), ("garden", c8, dict(off=-90, arc=(-1, 0))), ("city", c9, dict(off=165, arc=(0, -1))))
    # ---- the object of this lesson: the shell
    SX = 1070 + xh * .85; foot = lambda t: (SX - L.cam.at(t)[0] * .85, 1012 + 1050 - L.cam.at(t)[1] + L.cam.at(t)[2])
    SH = hinge.Shell(foot, 400, hz - .1, one - .35, h4 - .45, land, e4 - .15); hit = SH.hit; L.heroes.append((h4 - .2, e4 + .8, 8.)); L.fish_flee, L.fish_high_after = hit, c6
    blow = at("s09", 2) - .1; SH2 = hinge.Shell(foot, 400, at("s11", 3) - .1, blow - .35, 1e6, 1e6 + 1, 1e6 + 3)
    # ---- the letters, first half
    M += [(0, 0, pl(L.moon()))]; six = [(960 + 330 * math.cos(math.radians(a)), 330 - 215 * math.sin(math.radians(a)), 27) for a in (200, 145, 90, 35, -20)]
    B += [(at("s01", 5) - .55, 1.1, pl(L.stars(six)), MM), (at("s01", 9) - .6, 1.2, pl(tx("م", 440, 720, 400))), (at("s01", 12) + .05, 1.15, None, MM), (at("s01", 16) - .35, .95, pl(tx("ـً ـٍ ـٌ", 250, 640, 420, GOLD)), MM), (at("s01", 17) - .5, 1.4, None, MM)]
    M += [(at("s01", 8) - .75, 1.25, pl(tx("ن", 440, 1210, 400, GOLD))), (at("s01", 12) + .05, 1.15, pl(L.stars([(1240, 400, 58), (960, 400, 58), (680, 400, 108)]))), (at("s01", 14) - .25, 1.1, pl(tx("نۡ", 440, 1230, 400, GOLD))), (at("s01", 17) - .5, 1.4, pl(tx("الإِقْلَابُ", 320, 960, 400, GOLD)))]
    f0 = at("s02", 2) - .1; fx = lambda t: 960 + 190 * math.sin(max(0, t - f0 - 1.3) * .9) * ez((t - f0 - 1.3) / .8); fy = lambda t: 430 - 60 * math.sin(max(0, t - f0 - 1.3) * 1.5)
    M += [(c1, 2.0, pl(E.Im("chrys", 950, 430, 470, sway=2.2))), (f0, 1.5, pl(E.Im("butterfly", fx, fy, 760, flap=f0 + 1.4))), (c2 + .1, 2.0, pl(tx("نۡ", 420, 1230, 400, GOLD))), (c3 + .25, 1.8, pl(tx("م", 420, 1230, 400, GOLD)))]; L.spin(c1, -1); L.spin(c3 + .25)
    bt, ba = at("s02", 8) - .2, at("s02", 12) - .1; bx = lambda t: -420 + 1120 * ez((t - bt) / (ba - bt)); B += [(bt, 0, pl(E.Im("boat", bx, lambda t: 655 + 7 * math.sin(t * 2.2), 560))), (ba, 1.1, pl(tx("ب", 420, 700, 400)))]; C += [(at("s02", 10) - .15, 1.0, pl(tx("ـً ـٍ ـٌ", 190, 1590, 430, GOLD)), MM), (c3 + .25, 1.8, None, MM)]
    s3 = S["s03"] + .1; M += [(s3, 1.5, pl(tx("ب", 520, 960, 400, GOLD))), (at("s03", 3) - .1, 1.2, pl(tx("نۡ", 420, 1230, 400, GOLD))), (at("s03", 7) - .05, .95, pl(tx("ـً ـٍ ـٌ", 280, 1230, 420, GOLD))), (one, 1.2, pl(tx("أَنۢبِئۡهُم", 230, 960, 430, GOLD))), (two, 1.3, pl(tx("أَنۢ", 230, 1290, 430, GOLD)))]
    B += [(s3, 1.5, None, MM), (at("s03", 3) - .1, 1.2, pl(tx("ب", 420, 680, 400)), MM), (one, 1.2, None, MM), (two, 1.3, pl(tx("بُورِكَ", 230, 640, 430)), MM), (S["s04"] - .1, 1.1, pl(tx("ب", 420, 680, 400))), (e4 + .15, 1.25, pl(tx("ب", 420, 800, 360))), (c5 + .5, 1.8, None, MM)]
    M += [(S["s04"] - .1, 1.1, pl(tx("نۡ", 420, 1240, 400, GOLD))), (m4, 1.25, pl(tx("م", 420, 1240, 400, GOLD))), (h4, 1.15, pl(hinge.Pearl(SH, land))), (e4 + .15, 1.25, pl(tx("م", 420, 1100, 360, GOLD)))]; L.spin(m4)
    # ---- the shaykh and the verses
    bk = L.shaykh("hall", 1480, 690, page=(c5 + 1.6, c6)); L.shaykh("garden", 1480 - 90 * .85, 700, t0=c8, page=(c8 + 1.6, c9)); star = lambda: pl(L.stars([(1376, 640, 30)]))
    I = lambda *w: " ".join(f"<w>{q}</w>" for q in w); off = 5.39; R = lambda s, o, i: at(s, i) - r[s] + o
    f1, f2 = I("<i>نُودِيَ</i>", "<i>أَ</i>نۢ", "<i>بُورِكَ</i>"), I("<i>نُودِيَ</i>", "<i>أَنۢ</i>", "بُ<i>ورِكَ</i>")
    V = L.verse(["نُودِيَ", "أَنۢ", "بُورِكَ"], 205, 700, 400, r["s05"], off, [(5.39, 6.85), (6.86, 7.94), (7.95, 9.33)], [(f1, R("s05", off, 7) + .35, R("s05", off, 9)), (f2, R("s05", off, 9), R("s05", off, 13) + .6), (f1, 7.15, 7.95), (f2, 7.93, 8.6)], (7.2, 7.95), S["s06"] + .6)
    M += [(c5 + .5, 1.8, star()), (at("s05", 6) - .7, 1.6, pl(V))]; L.quiet(at("s05", 6) - .5, c6, 700, 410)
    def ver(s, words, size, x, segs, fc, ls, o, hl, until): a, b = fc; f = [(a, hl[0] - r[s] + o, hl[1] - r[s] + o), (b, hl[1] - r[s] + o, hl[2] - r[s] + o), (a, *ls), (b, ls[1], ls[1] + .7)]; return L.verse(words, size, x, 400, r[s], o, segs, f, ls, until)
    M += [(at("s06", 1) - .55, 1.1, pl(tx("نۡ", 400, 920, 400, GOLD))), (at("s06", 5) - .1, 1.2, pl(tx("أَنۢبِئۡهُم", 225, 690, 410, GOLD)))]; B += [(at("s06", 4) - .75, 1.0, pl(tx("ب", 400, 420, 400)), MM), (at("s06", 5) - .1, 1.2, None, MM)]
    a, b, c, d = "قَالَ", "يَٰٓـَٔادَمُ", "أَنۢبِئۡهُم", "بِأَسۡمَآئِهِمۡۖ"; i_ = lambda w: f"<i>{w}</i>"
    V6 = ver("s06", [a, b, c, d], 128, 640, [(.85, 1.76), (1.77, 5.01), (5.02, 7.86), (7.87, 12.5)], (I(i_(a), i_(b), "<i>أَ</i>نۢ<i>بِئۡهُم</i>", i_(d)), I(i_(a), i_(b), "<i>أَنۢ</i>بِ<i>ئۡهُم</i>", i_(d))), (5.45, 6.6), .85, (at("s06", 9) + .3, at("s06", 10) + .1, r["s06"]), S["s07"]); M += [(at("s06", 8) - .1, 1.5, pl(V6))]
    M += [(at("s07", 1) - .65, 1.1, pl(tx("ـً ـٍ ـٌ", 250, 920, 420, GOLD)))]; B += [(at("s07", 3) - .75, 1.0, pl(tx("ب", 400, 380, 400)), MM), (at("s07", 4) - .05, 1.4, None, MM)]
    a, b, c, d = "وَأَنَّ", "ٱللَّهَ", "سَمِيعُۢ", "بَصِيرٞ"; V7 = ver("s07", [a, b, c, d], 160, 660, [(16.22, 17.96), (17.97, 19.40), (19.41, 22.01), (22.02, 24.10)], (I(i_(a), i_(b), "<i>سَمِي</i>عُۢ", i_(d)), I(i_(a), i_(b), i_(c), "بَ<i>صِيرٞ</i>")), (20.95, 22.0), 16.22, (at("s07", 7), at("s07", 11), r["s07"]), S["s08"]); M += [(at("s07", 4) - .05, 1.4, pl(V7))]
    M += [(at("s08", 1) - .1, 1.3, pl(tx("نۡ", 420, 900, 420, GOLD))), (at("s08", 8) - .1, 1.1, pl(tx("نۢ", 420, 900, 420, GOLD)))]; C += [(at("s08", 4) - .15, 1.0, pl(tx("م", 230, 420, 330)), MM), (at("s08", 8) - .1, 1.1, None, MM), (at("s08", 11) - .55, 1.0, pl(tx("ـٌ", 420, 400, 470, GOLD)), MM), (at("s08", 14) - .1, 1.1, pl(tx("ـُۢ", 420, 400, 470, GOLD)))]
    q9 = L.n0["s09"] - .2; dv = X("s09", 7) - .1; M += [(q9, 1.6, pl(tx("مَا عَلَامَةُ الإِقْلَابِ<q>؟</q>", 115, 960, 122))), (X("s09", 1) - .4, 1.5, pl(tx("نۢ", 330, 960, 430, GOLD))), (dv, 1.2, pl(tx("نۢ", 300, 1290, 420, GOLD)))]; C += [(q9, 1.6, None, MM), (dv, 1.2, pl(tx("ـُۢ", 330, 620, 470, GOLD)), MM), (at("s10", 2) - .35, 1.2, None, MM)]
    lc, lo, lz = at("s10", 8) - .1, at("s11", 3) - .1, at("s11", 13) + .6; gap = lambda t: 92 * (1 - ez((t - lc) / .9)) + 58 * ez((t - lo) / .6) * (1 - ez((t - lz) / .8)); M += [(at("s10", 2) - .35, 1.2, pl(tx("م", 420, 960, 390, GOLD))), (at("s10", 6) - .5, 1.1, pl(L.lips(gap))), (L.n0["s12"] - .7, 1.7, pl(L.level(1))), (c8 + .5, 1.7, star())]
    a, b, c = "جَزَآءَۢ", "بِمَا", "كَسَبَا"; V13 = ver("s13", [a, b, c], 200, 690, [(10.69, 14.10), (14.11, 15.15), (15.16, 16.87)], (I("<i>جَزَآ</i>ءَۢ", i_(b), i_(c)), I(i_(a), "بِ<i>مَا</i>", i_(c))), (12.9, 14.1), 10.69, (at("s13", 8), at("s13", 11), r["s13"]), S["s14"]); M += [(at("s13", 5) - .6, 1.5, pl(V13))]; L.quiet(at("s13", 5) - .6, c9, 690, 410, 560, 230, .5, 1.2, .8)
    q14 = L.n0["s14"] - .3; M += [(q14, 1.6, pl(tx("فِي أَيِّ مِثَالٍ إِقْلَابٌ<q>؟</q>", 115, 960, 132))), (X("s14", 0) - .5, 1.4, pl(tx("مِنۢ بَعۡدِ", 270, 960, 400, GOLD)))]
    L.closing("s15", [("الإِقْلَابُ: تَحْوِيلُ النُّونِ وَالتَّنْوِينِ عِنْدَ الْبَاءِ مِيمًا مُخْفَاةً", at("s15", 6)), ("عَلَامَتُهُ مِيمٌ صَغِيرَةٌ", at("s15", 15)), ("تَنْطَبِقُ الشَّفَتَانِ بِلَا فُرْجَةٍ", at("s15", 19)), ("الْغُنَّةُ فِيهِ كَامِلَةٌ", at("s15", 24))], at("s15", 28) - .3, praise=at("s15", 2))
    # ---- signs and answers
    for k, h, s in (("a9", "رَأْسُ خَاءٍ<br>بِلَا نُقْطَةٍ", 68), ("b9", "مِيمٌ<br>صَغِيرَةٌ", 68), ("c9", "تَشْدِيدُ<br>الْحَرْفِ التَّالِي", 68), ("ga", "نۡ", 190), ("gb", "نۢ", 190), ("gc", "بّ", 190), ("n1", "دُونَ مُجَافَاةٍ", 105), ("n2", "وَلَا كَزٍّ", 105), ("tn", "تَنْبِيهٌ", 135), ("fr", "لَا تَتْرُكْ فُرْجَةً بَيْنَ الشَّفَتَيْنِ", 105), ("l0", "أَكْمَلُ", 86), ("l1", "كَامِلَةٌ", 86), ("l2", "نَاقِصَةٌ", 86), ("l3", "أَنْقَصُ", 86), ("lx", "النُّونُ وَالْمِيمُ الْمُخْفَاتَانِ", 74), ("a14", "مِن مَّالٖ", 130), ("b14", "مِّنۡ خَيۡرٖ", 130), ("c14", "مِنۢ بَعۡدِ", 130), ("fn", "<i>مِ</i>نۢ <i>بَعۡدِ</i>", 270), ("fb", "<i>مِنۢ</i> بَ<i>عۡدِ</i>", 270)): L.label(k, h, s)
    CX = (1530, 960, 390); TB = [(1500, 465), (960, 465), (420, 465)]; up9 = at("s10", 2) - .4; LY = (125, 243, 361, 479); LEN = (900, 740, 470, 250); L.answers("s09", [(x, 490, 235, 215) for x in CX]); L.answers("s14", [(x, y, 225, 195) for x, y in TB]); lev = [L.level(i).fn for i in range(4)]
    def behind(out, fg, t):
        if bt < t < ba + .7:
            q = 1 - ez((t - ba) / .7); x, y = bx(t), 800; g0, g1 = E._g[0] - y, E._g[1] - x + 5 * np.sin(E._g[0] / 7 + t * 3); m = np.clip(1.2 - np.abs(g1) / (235 - np.clip(g0, 0, 60) * 1.4), 0, 1) * np.clip((g0 + 14) / 10, 0, 1) * np.exp(-np.maximum(g0, 0) / 42); out *= 1 - (.55 * q * m)[..., None]
            k = np.exp(-(g1 / 34) ** 2) * np.clip(g0 / 12, 0, 1) * np.exp(-np.maximum(g0, 0) / 95) * (.55 + .45 * np.sin(E._g[0] / 5.5 - t * 4)); out += (.5 * q * k)[..., None] * F((.35, .72, .95)); h = np.exp(-((E._g[1] - x) ** 2 + (E._g[0] - 575) ** 2) / 130. ** 2); out += (.30 * q * h)[..., None] * F((.20, .55, .80))
        t3 = S["s04"] - .1
        if one - .2 < t < t3 + 1.6:
            g = ez((t - one + .2) / 1.3); q = ez((t - two) / 1.2); up = ez((t - t3) / 1.6) * 1100; w = 10 * math.sin(t * 1.9)
            for sg, cx, a, b in ((1, 1290, 250, 235), (-1, 640, 345, 255)):
                if sg == -1 and q <= 0: continue
                X_ = 960 + (cx - 960) * q; A_, B_ = (430 + (a - 430) * q + w) * g, (270 + (b - 270) * q - w) * g; X_ = X_ + (SH.rim(one)[0] - X_) * (1 - g) if q <= 0 else X_; L.bubble(out, X_, 425 + (1 - g) * (SH.rim(one)[1] - 425) - up * (1 + .15 * sg) + 5 * math.sin(t + sg), max(A_, 5), max(B_, 5), 1.)
        if c3 < t < c5 + 2.4: SH.draw(out, t)
        gg = ez((t - hz) / .5) * (1 - ez((t - s3) / .5))
        if gg > .01: L.glow(out, 1230, 410, 210, 190, .34 * gg * (.8 + .2 * math.sin(t * 4))); L.ghunna(out, t, (1110, 400), (860, 400), gg)
        g = ez((t - hit - .1) / .4) * (1 - ez((t - e4) / .4))
        if g > .01: rx, ry = SH.rim(t); L.ghunna(out, t, (rx - 190, ry - 6), (rx - 305, ry - 268), g, wide=24, thick=5.)
        if c6 < t < c7 + 2.4: SH2.draw(out, t)
        for t0, x, y, t1 in ((at("s08", 9), 890, 268, c6), (at("s08", 15), 392, 330, c6), (X("s09", 2), 952, 320, dv), (dv + 1.2, 1284, 318, up9), (dv + 1.2, 614, 352, up9)):
            k = ez((t - t0) / .5) * (1 - ez((t - t1) / .4)); k > .01 and L.glow(out, x, y, 85, 75, .5 * k * (.8 + .2 * math.sin(t * 4)))
        if blow < t < up9 + 1.8:
            for i, x in enumerate(CX):
                t0 = blow + .28 * i; k = ez((t - t0) / 1.2); rx_, ry_ = SH2.rim(t0); X_ = rx_ + (x - rx_) * k; Y_ = ry_ + (490 - ry_) * k + 7 * math.sin(t * 1.3 + i * 2); s = max(k, .03); go = ez((t - b9) / 1.1) if i != 1 else 0.; a = 235 * s; b = 215 * s; Y_ -= go * 760
                if i == 1:
                    h = ez((t - b9) / .5); z = ez((t - X("s09", 1) + .4) / 1.3); a += (60 * z + 14 * h * (1 - z)); b += (65 * z + 14 * h * (1 - z)); Y_ -= 70 * z; q = ez((t - dv) / 1.2); u = ez((t - up9) / 1.5) * 1150
                    if q > 0:
                        for sg, cx, aa, bb in ((1, 1290, 255, 240), (-1, 630, 300, 240)): L.bubble(out, 960 + (cx - 960) * q, Y_ - u * (1 + .12 * sg), a + (aa - a) * q, b + (bb - b) * q, 1.)
                        continue
                    if h > 0: L.glow(out, X_, Y_, 270, 250, .34 * h)
                L.paint(out, np.clip((1 - np.hypot((WD.X[None] - X_) / max(a, 5), (WD.Y - Y_) / max(b, 5))) * 14, 0, 1), INK, .42 * k); L.bubble(out, X_, Y_, max(a, 5), max(b, 5), 1.); f = ez((t - t0 - .7) / .5) * (1 - (ez((t - X("s09", 1) + .4) / .5) if i == 1 else 0)); c = "abc"[i]
                L.say(out, "g" + c, X_, Y_ - 88, f, GOLD); L.say(out, c + "9", X_, Y_ + 78, f)
        if q14 + .4 < t < X("s14", 0) + 1.2:
            for i, (x, y) in enumerate(TB): k = ez((t - q14 - .7 - .25 * i) / .8) * (1 - ez((t - X("s14", 0) + .4) / .8)); ok = i == 2; h = ez((t - b14) / .4) * ok; d = ez((t - b14) / .5) * (not ok); k > .01 and (L.niche(out, x, y + 40 * (1 - k), 430, 350, k, h, d), L.say(out, "abc"[i] + "14", x, y + 45 + 40 * (1 - k), k * (1 - .65 * d), CREAM * (1 - h) + GOLD * h))
        k = ez((t - lo - .1) / .5) * (1 - ez((t - lz) / .6))
        if k > .01:
            L.paint(out, np.exp(-((WD.X[None] - 960) / 215) ** 4 - ((WD.Y - 350) / (6 + gap(t) * .5)) ** 2), CORAL, k * .85)
            for j in range(9): u = ((t - lo) * .55 + j / 9) % 1; L.bubble(out, 960 + (j - 4) * 34 * (1 + u) + 14 * math.sin(t * 3 + j), 345 - 330 * u, 5 + 9 * u, 5 + 9 * u, k * (1 - u) * .9)
        t4 = at("s12", 4) - .1; k4 = 1 - ez((t - c8 - .3) / .7)
        if t > at("s12", 3) - .5 and k4 > .01:
            for i in range(4):
                k = (ez((t - (at("s12", 3) - .4 if i == 1 else t4 + .22 * i)) / .7)) * k4
                if i != 1 and k > .01: L.paint(out, lev[i](t)[0] * np.clip((WD.X[None] - (1330 - LEN[i] * k)) / 40, 0, 1), CREAM, .55 * k)
                L.say(out, f"l{i}", 1500, LY[i] - 4, k * (1 if i == 1 else .75), GOLD if i == 1 else CREAM)
            h = ez((t - at("s12", 6)) / .5) * k4; WD.lit_(out, .34 * h * (.85 + .15 * math.sin(t * 4)) * np.exp(-((WD.X[None] - 1000) / 480) ** 4 - ((WD.Y - LY[1]) / 60) ** 2)); L.say(out, "lx", 300, LY[1] - 4, ez((t - at("s12", 10)) / .5) * k4, wipe=cl((t - at("s12", 10)) / 1.6))
        k = ez((t - X("s14", 0)) / 1.) * (1 - ez((t - S["s15"] - .3) / .8)); L.ghunna(out, t, (1050, 610), (860, 610), ez((t - X("s14", 7) + .2) / .4) * k, wide=15, thick=3.8, wave=9)
    def over(fg, t):
        if hit - .3 < t < hit + 2.2: hinge.burst(fg, SH, t, L.bubble)
        L.think(fg, "s09", 245, t); L.think(fg, "s14", 700, t)
        o = 1 - ez((t - S["s11"] + .1) / .5); L.say(fg, "n1", 1280, 580, o, GOLD, wipe=cl((t - at("s10", 10)) / 1.)); L.say(fg, "n2", 640, 580, o, GOLD, wipe=cl((t - at("s10", 12)) / .8))
        o = 1 - ez((t - c7) / .5); L.say(fg, "tn", 960, 140, o, CORAL, wipe=cl((t - S["s11"] - .3) / .8)); L.say(fg, "fr", 960, 580, o, wipe=cl((t - at("s11", 3)) / 2.2))
        o = (1 - ez((t - S["s15"] - .2) / .5)); k = ez((t - X("s14", 0) - .5) / .4) * o; L.say(fg, "fn", 960, 400, k * (.85 + .15 * math.sin(t * 7)), MINT); L.say(fg, "fb", 960, 400, ez((t - X("s14", 3)) / .4) * o, MINT)
    L.behind.insert(0, behind); L.over.append(over); return L
