"""U1.L3 «كَيْفِيَّةُ حُدُوثِ الصَّوْتِ وَالْحَرْفِ». Story in NOTES.md: the ways a sound is born in the coppersmith's workshop are found again in the mouth.
One way, no cut: court at dusk -> through its arch to the bench (dust, ear) -> into one grain -> back to the bench (four ways) -> through the torn sheet to the two niches, tool and mouth <-> the arcade, al-Husary -> court at night -> up to the map: the unit is finished."""
import json, math, os, types, cv2, numpy as np, world as WD
from kit import Stage, ez
from scenes import *
from scenes import F, _q
import scenes as SC
from entry import entry
from unitend import leave
from recap import closing, CX as MX, CY as MY
cl = lambda x, a=0., b=1.: max(a, min(b, x)); win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0)))
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
class Ride:
    """a title that goes away with the place"""
    def __init__(s, q, k): s.k, s.q, s.id, s.x, s.y = k, q, q.id, q.x, q.y
    def draw(s, cv, t):
        k = s.k(t)
        if k > .01: b = np.zeros_like(cv); s.q.draw(b, t); b *= k; cv *= 1 - b[..., 3:]; cv += b
DAD = [(1075, 96, 46)] + [(960 + x * 1.5, 305 + y * 1.5, r * 1.35) for x, y, r in ((178, -30, 17), (118, -72, 14), (48, -46, 13), (-14, 8, 17), (72, 24, 13), (150, 16, 14), (-20, -44, 15), (-30, 62, 13), (-82, 106, 16), (-150, 98, 13), (-196, 46, 15), (-190, -14, 18))]   # the sign of unit 1, as in U1.L1
WAYS = [[4, 3, 2, 1, 6, 5, 4], [7, 4, 8, 9, 10, 11, 12]]
UNIT = [("u1pen", (128, 13, 855, 595), 330), ("u1mirror", (198, 9, 695, 600), 300), ("u1anvil", (169, 19, 749, 582), 300)]
QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(.05, 1.), vel=(.0, .90))   # م with a vowel (moto.py): the soft palate closes the nose only when the lips have parted
def setup(E):
    L = Stage(E, drift=0.); at_, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>"); say = L.say
    # ---- 1. the clock
    D = entry(L, E, 1, 2, UNIT, lambda o, t, u: start(o, t, 1 + .5 * (1 - ez(u / .98)) ** 2), moon=(1075, 96), style="map", heart=46)
    L.nar("s01", D + .4, .9); L.nar("s02", 2.2, 1.0); L.nar("s03", 2.0, .9); L.nar("s04", 2.2, .8); L.nar("s05", 2.3, .9); L.quiz("q1", 2.9)
    L.nar("s06", 2.2, .5); ag0 = L.t; L.t += 1.5; L.nar("s07", 2.1, .5); r1 = L.recite("s07", "001002", .66, 5.55, .7); L.nar("s08", 2.2, 1.1); L.nar("s09", 2.2, .5); r2 = L.recite("s09", "001003", .08, 3.80, .7)
    L.nar("s10", 2.2, 1.0); L.quiz("q2", 1.6); ag2 = L.t - .3; L.t += 1.5; L.nar("s11", 2.2, .5); r3 = L.recite("s11", "018096", .28, 4.36, .7); L.quiz("q3", 1.6); L.nar("s14", 2.9, 1.9); L.nar("s15", 2.0, 4.2)
    n = lambda st, x: n0[st] + x
    T2, T3, T4, T5, TQ1, T6, T7, T8, T9, T10, T11, T14, TU = [S[k] - .1 for k in ("s02", "s03", "s04", "s05", "q1", "s06", "s07", "s08", "s09", "s10", "s11", "s14")] + [S["s15"] - .5]; DV = 2.2
    for q, m in zip((T2, T3, T4, T5, TQ1, T6, T7, T8, T9, T10, T11, T14), ("bench", "grain", "bench", "niche", "bench", "niche", "arcade", "niche", "arcade", "niche", "arcade", "court")): V.move(q, DV, m)
    L.PLACES = [("court dusk", D), ("bench", T2 + 1.3), ("grain", T3 + 1.3), ("four ways", T4 + 1.3), ("niches", T5 + 1.3), ("first quiz", TQ1 + 1.3), ("lips meet", T6 + 1.3), ("arcade", T7 + 1.3), ("lips part", T8 + 1.3), ("arcade 2", T9 + 1.3), ("cord, folds", T10 + 1.3), ("arcade 3", T11 + 1.3), ("court night", T14 + 1.3), ("map", TU + 1.5)]
    tw = lambda st, w, nth=1, k="n": at_(st, w, k, nth)
    # ---- 2. the mouth: every position ENDS at its second (the sounds are read on the recordings)
    a5, am, ma, mu, mi, a10, u10, i10 = n("s05", 22.46), n("s06", 12.96), n("s08", 11.50), n("s08", 14.90), n("s08", 18.12), n("s10", 15.98), n("s10", 21.21), n("s10", 26.46); g6 = ag0 + .20; g2 = ag2 + .35   # am: the vowel begins, the lips meet .095 later; ma, mu, mi: the lips part. g6 = «أَمْ» heard again, g2 = «مُ» heard again after the second question (its lips part)
    QA, QB = L.quizzes["q2"]; SIL = [n0["q2"] + 1.1 + 2.3 * i for i in range(12) if n0["q2"] + 1.1 + 2.3 * i < QB - .9]; x2 = n0["q2x"]   # the silent mouth: مُ again and again
    KEYS = [(0, "rest", 1), (n("s05", 11.35), "dal", .85), (n("s05", 14.9), "rest", 1.0), (a5 - .04, "alif", .95), (n("s05", 24.2), "rest", .9),
        (n("s06", 10.7), "fatha", .8), (n("s06", 11.95), "meem", .75), (am - .03, "fatha", .42), (am + .125, "meem", .24), (n("s06", 14.2), "rest", .7), (g6 - .03, "fatha", .5), (g6 + .125, "meem", .24), (g6 + 1.5, "rest", .7),
        (n("s08", 4.7), "meem", .8), (n("s08", 6.5), "fatha", 1.0), (n("s08", 8.6), "rest", .9), (ma - .30, "meem", .6), (ma + .17, "fatha", .25, QUICK), (n("s08", 12.7), "rest", .7), (mu - .30, "meem", .6), (mu + .17, "waw", .25, QUICK), (n("s08", 16.3), "rest", .7), (mi - .30, "meem", .6), (mi + .17, "ya", .25, QUICK), (n("s08", 19.6), "rest", .8),
        (n("s10", 6.45), "fatha", .8), (n("s10", 10.6), "rest", .9), (a10 - .04, "alif", 1.2),   # the letters of madd go out of the mouth: the nose is shut while it is told
         (n("s10", 17.6), "rest", .7), (u10 - .04, "waw", 1.3), (n("s10", 22.7), "rest", .7), (i10 - .04, "ya", 1.4), (n("s10", 28.2), "rest", .8)]
    for z in SIL: KEYS += [(z, "meem", .6), (z + .95, "waw", .6, QUICK), (z + 1.75, "rest", .5)]
    KEYS += [(x2 + 1.6, "meem", .6), (x2 + 2.7, "fatha", .6, QUICK), (x2 + 4.1, "waw", .6), (g2 - .30, "meem", .35), (g2 + .17, "waw", .25, QUICK), (g2 + 1.3, "rest", .7)]; KEYS.sort(key=lambda k: k[0])
    HEARD = [(a5, n("s05", 23.06)), (am, n("s06", 13.32)), (g6, g6 + .36), (ma - .11, n("s08", 11.62)), (mu - .15, n("s08", 15.03)), (mi - .03, n("s08", 18.31)), (a10, n("s10", 16.60)), (u10, n("s10", 21.78)), (i10, n("s10", 27.05)), (g2 - .15, g2 + .13)]   # the sounds of the voice
    TOLD = [(n("s10", 6.6), n("s10", 9.4))]   # what is told: the folds tremble in slow motion
    pose = lambda t: O.act(KEYS, t, HEARD + TOLD)
    def flow(o, p, t):
        W_ = P.way(p)
        for a, b in HEARD + TOLD:
            if a - .45 < t < b + .45:
                for l, q in W_:
                    if q > .02: f = O.at_folds(l, P.FOLD); told = (a, b) in TOLD; O.stream(o, l, HX, HY, HS, t, grow=f * ez((t - a + .45) / .4) + ((.60 if told else 1.06) - f) * ez((t - a + .02) / (.9 if told else .14)), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / .28)), fold=P.FOLD, amp=.5, wide=.7)
    contact = [(n("s06", 11.95), n("s06", 12.4)), (am + .1, n("s06", 14.0)), (g6 + .1, g6 + 1.0)]
    def lit(t, p): g = lambda *q: max([win(t, a, b, .2, .5) for a, b in q] + [0.]); return dict(nose=.85 * O.way(p)[0][1] * p["voice"], folds=g((n("s10", 3.4), n("s10", 9.6)), (a10, a10 + .8), (u10, u10 + .8), (i10, i10 + .8)), lips=.7 * g(*contact))
    def mouth(o, t):
        p = pose(t); P.head(o, HX, HY, HS, p, t, lit=lit(t, p)); flow(o, p, t); g = win(t, n("s05", 11.3), n("s05", 14.2), .3, .5)
        if g > .01: x, y = DP; I.glow(o, x, y, 95 * (1 + .06 * math.sin(t * 3)), GOLD, .75 * g)
        g = max(win(t, a, b, .12, .5) for a, b in contact)
        if g > .01: x, y = P.at("lips", p, HX, HY, HS); I.glow(o, x, y, 85, GOLD, .55 * g)
    q_ = P.place(O.pose("dal")); T_ = O.curve(q_["T"], True, 8); T_ = T_[T_[:, 0].argmin()]; DP = (HX + (T_[0] - P.TOOTH[0]) * HS / 5.5, HY + (T_[1] - P.TOOTH[1]) * HS / 5.5)   # where the tip of the tongue stands in د
    # ---- 3. going through things
    def zoomed(c, fn, u, z1, cx, cy):
        """fn's frame, nearer round cx, cy; u 0 = as it is, 1 = z1 times"""
        if u <= .001: return fn(c)
        a = new(); fn(a); z = math.exp(math.log(z1) * min(u, 1.)); w = (1 / z - 1) / (1 / z1 - 1); X, Y = 960 + (cx - 960) * w, 540 + (cy - 540) * w; c[:] = cv2.warpAffine(a, F([[z, 0, 960 - X * z], [0, z, 540 - Y * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def dive(o, t, T, A, B, back=False, d=DV):
        """A, B = (frame, z1, cx, cy): into A at that point, B is found inside it. back: out of B, back to A's place"""
        p = cl((t - T) / d)
        if back: p, A, B = 1 - p, B, A
        q = ez((p - .42) / .16)
        if q < 1: zoomed(o, A[0], (2 * p) ** 2, *A[1:])
        if q > 0:
            c = o if q >= 1 else new(); zoomed(c, B[0], (2 * (1 - p)) ** 2, *B[1:])
            if q < 1: o += (c - o) * q
    # ---- 4. the places
    hit1, hit2 = n("s01", 16.42), n("s02", 1.72); BX, BW = 800, 660; RIM = FLOOR - BW * 369 / 571; mal = tw("s01", "مِطْرَقَةٌ")
    def ripple(o, x, y, t, h, k=1., R=900.):
        """the trembling that leaves the copper"""
        for i in range(4):
            u = (t - h - .22 * i) / 1.7
            if 0 < u < 1: r = 60 + R * u; I.ring(o, x, y, r, r * .62, GOLD, .50 * (1 - u) ** 1.5 * k, 3)
    def start(o, t, z=1.):
        court(o, t, (z, 960, 540 + 160 * min(1., z - 1))); f = at(*cam(z, 960, 540 + 160 * min(1., z - 1))); x, y = f(BX, FLOOR); s = .012 * math.exp(-2.2 * max(0., t - hit1)) * math.sin(38 * (t - hit1)) * (t > hit1)
        bowl(o, x, y, BW * z * (1 + s)); g = ez((t - mal + .3) / 1.1); g > .003 and strike(o, t, [hit1], BX + BW * .42, RIM + 8, 900, down=-15., up=5., gone=g); ripple(o, BX, RIM + 90, t, hit1); u = t - hit1; 0 < u < 1 and I.glow(o, BX + BW * .42, RIM + 8, 170, GOLD, .5 * (1 - u))
    ea = n("s02", 7.9); DE = 1500 - 400 - 70; v_ = DE / (ea - hit2 - .15)   # the trembling reaches the ear when the voice says «أذنك»
    def dust(o, t):
        bench(o); bowl(o, 400, TOP + 6, 430); I.glow(o, 1040, 540, 620, GOLD, .10); lt = ez((t - ea) / .5); ear(o, 1545, TOP + 6, 400, lt * (.75 + .25 * math.sin(t * 5)))
        strike(o, t, [hit2], 400 + 175, TOP + 6 - 430 * 369 / 571 + 6, 560, down=-16., up=8., gone=ez((t - T2 - 1.1) / .8) * (1 - ez((t - hit2 - .7) / .9))); fr = v_ * max(0., t - hit2 - .15); grains(o, t, 400, 600, fr, 610, 1430, 310, 780); ripple(o, 400, 590, t, hit2, .8, 300)
    # one grain, very near: from the right to the left and back
    go_, ba_, zz = tw("s03", "ذَهَابٍ"), tw("s03", "وَرُجُوعٍ"), tw("s03", "ذَبْذَبَةْ"); num = n("s03", 5.95)
    def grain(o, t):
        lay(o, "l8b_bench", *cam(3.1, 760, 330)); r = np.random.default_rng(9)
        for x, y, z, p in r.random((26, 4)): I.glow(o, x * W + 26 * math.sin(t * 3.1 - x * 6), y * H, 18 + 34 * z, GOLD if p > .5 else CREAM, .16 + .14 * z)
        k = 1 - ez((t - num + .5) / .5)
        if k > .01:
            w = ba_ - go_ + .10; ph = (t - go_) / w; x = 960 + 330 * math.cos(math.pi * ph); I.line_(o, F([(630, 560), (1290, 560)]), CREAM, 3, .30 * k); [I.line_(o, F([(q, 535), (q, 585)]), CREAM, 4, .5 * k) for q in (630, 1290)]
            for i in range(1, 9): I.glow(o, 960 + 330 * math.cos(math.pi * (ph - .035 * i)), 560, 60, GOLD, .22 * k * (1 - i / 9))
            I.glow(o, x, 560, 190, GOLD, .45 * k); I.put_e(o, x, 560, 44, 44, GOLD, k); I.put_e(o, x - 12, 547, 15, 13, CREAM, .7 * k)
        g = win(t, num - .1, T4 + 9, .5)
        if g > .01:   # slow at the right (20), quick at the left (20000): one line of trembling
            u = np.linspace(0, 1, 1500); e = ez((t - num) / 2.0); ph = 2 * np.pi * (1.5 * u + 27 * u ** 3); xx = 1500 - 1080 * u; m = u <= e; am_ = 74 * np.sin(np.pi / 2 * np.clip(u * 7, 0, 1)) ** 2 * np.sin(np.pi / 2 * np.clip((1 - u) * 9, 0, 1)) ** 2; m.sum() > 2 and I.line_(o, F(np.stack([xx[m], 560 + am_[m] * np.sin(ph[m] - t * 5)], 1)), GOLD, 5, .95 * g)
    tK, tS, tC, tF = [tw("s04", w) for w in ("يَتَصَادَمَانْ", "تُشَقّْ", "يَهْتَزّْ", "يَحْتَكُّ")]; h4 = n("s04", 4.95); X4 = (1580, 1150, 720, 280)
    def ways(o, t):
        bench(o); q = lambda a: ez((t - a) / .7); bowl(o, X4[0], TOP + 6, 300); strike(o, t, [h4], X4[0] - 60, TOP + 6 - 300 * 369 / 571 + 4, 330, down=-14., up=8.); ripple(o, X4[0], 640, t, h4, .7, 230)
        paper(o, X4[1], 625, 270, 66 * ez((t - tS - .15) / .55)); cord(o, X4[2], TOP + 6, 300, t * 2.2, 18 * ez((t - tC) / .12) * math.exp(-max(0., t - tC) * .28), 250); sl = ez((t - tF + .3) / .4) * (1 - ez((t - tF - 2.6) / .5)); file(o, X4[3], TOP + 6, 340, -34 * math.sin((t - tF) * 5.7) * sl)
    def quizbench(o, t): bench(o); answers(o, t)
    # the two niches: what stands in the small one
    gC = tw("s10", "هُنَا") + .5; SM = SMALL[0]; tear = [n("s08", 4.15), ma, mu, mi]
    def small(o, t):
        if TQ1 + DV < t < S["s07"] + DV + 1: strikeL = [n("s06", 6.45), am + .095, g6 + .095]; bowl(o, SM - 30, 976, 230); strike(o, t, strikeL, SM + 14, 976 - 230 * 369 / 571 + 4, 200, down=-30., up=2.); [ripple(o, SM - 30, 860, t, h, .6, 100) for h in strikeL]
        elif T8 - .1 < t < T9 + DV + .5:
            i = max([j for j, h in enumerate(tear) if t > h - 1.0] + [0]); h = tear[i]; a = ez((t - h + 1.0) / .4) if i else 1.
            if a < 1: paper(o, SM, 770, 235, 46, 1 - a)
            paper(o, SM, 770, 235, 46 * ez((t - h + (.04 if i else 0)) / (.22 if i else .6)), a)
        elif T10 - .1 < t < T11 + DV:
            k = ez((t - gC) / .8); s = 20 * math.exp(-.5 * max(0., t - n("s10", .9))) * ez((t - n("s10", .8)) / .2)
            if k < .99: cord(o, SM, 976, 230, t * 2.2, s + 6 * k, 330, 1 - k)
            if k > .01: P.folds_top(o, SM, 760, 142, pose(t), t, k)
        elif T5 - .1 < t < TQ1 + DV:
            a, b = win(t, n("s05", 10.1), n("s05", 16.6), .4, .4), win(t, n("s05", 20.7), TQ1 + 9, .4); a > .01 and big3(o, "Ld", SM, 770, a); b > .01 and big3(o, "La", SM, 770, b)
    def big3(o, key, x, y, k): a = E.tp(L.LAB[key])[0]; ys, xs = np.where(a > .3); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; a = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); I.glow(o, x, y, 210, GOLD, .22 * k); stamp(o, np.dstack([a[..., None] * GOLD, a]).astype(F), x, y, k)
    def niches(o, t): inside(o); mouth(o, t); s = 1 - ez((t - S["q2"] - .2) / 1.); s > .01 and small(o, t); niche(o, s); answers(o, t)
    def arcade(o, t):
        riwaq(o, t); g = max(win(t, r - .3, r + d, .8, .8) for r, d in ((r1, 4.7), (r2, 3.5), (r3, 4.0))); g > .01 and I.glow(o, 1590, 780, 230, GOLD, .28 * g * (1 + .1 * math.sin(t * 2))); T14 > t > T7 + DV and L.probe("reciter", box=(1255, 420, 1760, 1035)); answers(o, t)
    def night(o, t): court(o, t, night=1.)
    # ---- 5. everything
    N_ = (niches, 5., 960, 640); R_ = (arcade, 5., 700, 760); BK = (900, 330)
    def scene(o, t):
        now = lambda f: (lambda c: f(c, t))
        if t < T2: return start(o, t)
        if t < T2 + DV: return dive(o, t, T2, (now(start), 6., 180, 520), (now(dust), 4., 960, 420))
        if t < T3: return dust(o, t)
        if t < T3 + DV: return dive(o, t, T3, (now(dust), 7., 1010, 560), (now(grain), 3., 960, 560))
        if t < T4: return grain(o, t)
        if t < T4 + DV: return dive(o, t, T4, (now(grain), 3., 960, 560), (now(ways), 7., 940, 420), True)
        if t < T5: return ways(o, t)
        if t < T5 + DV: return dive(o, t, T5, (now(ways), 14., X4[1], 625), (now(niches), 4., 640, 300))
        if t < TQ1: return niches(o, t)
        if t < TQ1 + DV: return dive(o, t, TQ1, (now(niches), 4., 640, 300), (now(quizbench), 5., *BK), True)
        if t < T6: return quizbench(o, t)
        if t < T6 + DV: return dive(o, t, T6, (now(quizbench), 5., *BK), (now(niches), 4., 640, 300))
        for a, b in ((T7, T8), (T9, T10), (T11, T14)):
            if t < a: return niches(o, t)
            if t < a + DV: return dive(o, t, a, (now(niches), 7., 930, 880), (now(arcade), 4., 560, 420))
            if t < b: return arcade(o, t)
            if b != T14 and t < b + DV: return dive(o, t, b, (now(arcade), 4., 560, 420), (now(niches), 7., 930, 880), True)
        if t < T14 + DV: return dive(o, t, T14, (now(arcade), 6., 1560, 420), (now(night), 3., 1000, 330))
        night(o, t)
    L.pose_ = pose; L.G_ = (am, g6, ma, mu, mi, g2); L.HEARD_ = HEARD; V.scene = scene
    # ---- 6. the titles and the questions
    Q = {k: L.steps[k] for k in ("q1", "q2", "q3")}; UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)   # three stars: letters are born from them and go back into them
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, pl(L.sh(L.E.constellation(DAD, WAYS, D - .62))))); M.append((tw("s01", "كَيْفِيَّةُ") - .75, 1.3, pl(Ride(tx("كَيْفِيَّةُ حُدُوثِ<br>الصَّوْتِ وَالْحَرْفِ", 118, 960, 290, GOLD, lh=1.35), lambda t: UP(t, mal - .1)))))
    BORN(TQ1 + 1.2, SAW(Q["q1"]["question"]), 90, 900, 180, 1.2, T6 + .1); BORN(T7 + DV - .7, "سُورَةُ الْفَاتِحَةِ", 92, 620, 130, 1.2, T8 + .1); BORN(T9 + DV - .7, "سُورَةُ الْفَاتِحَةِ", 92, 620, 130, 1.2, T10 + .1); BORN(S["q2"] + .7, SAW(Q["q2"]["question"]), 88, SM, 150, 1.2, T11 + .1)
    BORN(T11 + DV - .7, "سُورَةُ الْكَهْفِ", 92, 620, 130, 1.2, S["q3"] + .2); BORN(S["q3"] + .9, SAW(Q["q3"]["question"]), 74, 620, 120, 1.2, T14 + .1); BORN(T14 + DV - .9, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, 1.3)
    va = L.verse(["ٱلۡحَمۡدُ", "لِلَّهِ"], 136, 620, 370, r1, .66, [(.68, 1.44), (1.44, 2.18)], [("<w><i>ٱلۡحَ</i>مۡ<i>دُ</i></w> <w><i>لِلَّهِ</i></w>", 1.18, 1.44)], until=T8 + .2); vb = L.verse(["رَبِّ", "ٱلۡعَٰلَمِينَ"], 136, 620, 640, r1, .66, [(2.20, 2.80), (2.80, 5.35)], (), until=T8 + .2)
    vc = L.verse(["ٱلرَّحۡمَٰنِ", "ٱلرَّحِيمِ"], 136, 620, 480, r2, .08, [(.12, 1.40), (1.40, 3.60)], [("<w><i>ٱلرَّحۡ</i>مَ<i>ٰنِ</i></w> <w><i>ٱلرَّحِيمِ</i></w>", .92, 1.38)], until=T10 + .2)
    vd = L.verse(["ءَاتُونِي", "زُبَرَ", "ٱلۡحَدِيدِۖ"], 116, 620, 470, r3, .28, [(.32, 1.56), (1.58, 2.14), (2.16, 4.25)], [("<w><i>ءَ</i>ا<i>تُونِي</i></w> <w><i>زُبَرَ</i></w> <w><i>ٱلۡحَدِيدِۖ</i></w>", .36, .70), ("<w><i>ءَاتُ</i>و<i>نِي</i></w> <w><i>زُبَرَ</i></w> <w><i>ٱلۡحَدِيدِۖ</i></w>", .82, 1.10), ("<w><i>ءَاتُونِ</i>ي</w> <w><i>زُبَرَ</i></w> <w><i>ٱلۡحَدِيدِۖ</i></w>", 1.16, 1.54)], until=S["q3"] + .1)
    L.B += [(T7 + DV - .2, 1.2, pl(va, vb), SEED(620, 480)), (T8 + .1, .8, None, SEED(620, 480)), (T9 + DV - .2, 1.2, pl(vc), SEED(620, 480)), (T10 + .1, .8, None, SEED(620, 480)), (T11 + DV - .2, 1.2, pl(vd), SEED(620, 470)), (S["q3"] + .1, .9, None, SEED(620, 120))]
    AN = dict(q1=[(900 + (1 - i) * 540, 560, 250, 77) for i in range(3)], q2=[(SM, 420 + 200 * i, 230, 70) for i in range(3)], q3=[(620, 380 + 185 * i, 270, 83) for i in range(3)]); EN = dict(q1=T6 + .1, q2=T11 + .1, q3=T14 + .1); L.QUIZ_IN = (.04, .12, .04, .12)
    for st, z in (("q1", 96), ("q2", 170), ("q3", 96)): [lab(st + o["id"], SAW(o["text"]), z) for o in Q[st]["options"]]
    def inkoff(key): A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); return (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
    def answers(o, t):
        for st in AN:
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); tray(o, x, y + dy, 2 * rx, 0, k); hot > .004 and tray(o, x, y + dy, 2 * rx, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 330, GOLD, .12 * hot * k)
                m = st + "abc"[i]; s = min([1.] + [1.06 * ry / inkoff(st + c)[2] for c in "abc"] + [1.60 * rx / inkoff(st + c)[3] for c in "abc"]); ox, oy, _, _ = inkoff(m); say(o, m, x - ox * s, y - oy * s + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
    # ---- 7. the words beside
    for k, h, s in (("tkh", "تَخَلْخُلُ طَبَقَاتِ الْهَوَاءِ", 118), ("ihz", "اهْتِزَازُهَا", 100), ("sw", "الصَّوْتُ", 110), ("dhb", "ذَبْذَبَةٌ", 150), ("n20", "<q>٢٠</q>", 150), ("n20k", "<q>٢٠٠٠٠</q>", 150), ("sec", "ذَبْذَبَةٌ فِي الثَّانِيَةِ تَقْرِيبًا", 100), ("w1", "تَصَادُمٌ", 100), ("w2", "تَبَاعُدٌ", 100), ("w3", "اهْتِزَازٌ", 100), ("w4", "احْتِكَاكٌ", 100), ("ask", "أَيْنَ هٰذِهِ الأَدَوَاتُ فِي فَمِكَ<q>؟</q>", 92),
                    ("harf", "الْحَرْفُ", 120), ("har2", "صَوْتٌ يَعْتَمِدُ<br>عَلَى مَخْرَجٍ", 90), ("mhq", "مُحَقَّقٌ", 124), ("mhq2", "مَوْضِعٌ مُعَيَّنٌ", 92), ("mqd", "مُقَدَّرٌ", 124), ("mqd2", "نُقَدِّرُهُ تَقْدِيرًا", 92), ("Ld", "د", 330), ("La", "ا", 330), ("sak", "الْحَرْفُ السَّاكِنُ", 104), ("mut", "الْحَرْفُ الْمُتَحَرِّكُ", 100), ("m0", "مۡ", 190), ("ma", "مَ", 190), ("mu", "مُ", 190), ("mi", "مِ", 190), ("watar", "الْوَتَرَانِ<br>الصَّوْتِيَّانِ", 90), ("madd", "حُرُوفُ الْمَدِّ", 104), ("A", "ا", 230), ("U", "و", 220), ("I", "<q>ي</q>", 210), ("end", "أَتْمَمْتَ<br>الْوَحْدَةَ الأُولَى", 104)): lab(k, h, s)
    def dots(fg, a, b, u, k):
        """points of light from the thing to its place in the mouth"""
        m = 15
        for i in range(1, m):
            q = i / m; e = k * ez((u * 1.2 - q) / .15)
            if e > .02: x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q; c = tuple(float(v) * e for v in GOLD) + (e,); cv2.circle(fg, (int(x * 8), int(y * 8)), 36, c, -1, cv2.LINE_AA, 3)
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=.8, sc=1., o=.4: a - .1 < t < b + .6 and say(fg, k, x, y, win(t, a, b, .35, o), c, sc, wipe=cl((t - a) / d))
        def mid(k, x, y, a, b, c=GOLD, d=.15): a - .1 < t < b + .6 and say(fg, k, x - inkoff(k)[0], y - inkoff(k)[1], win(t, a, b, d, .4), c)
        W_("tkh", 1010, 135, tw("s02", "تَخَلْخُلُ") - .1, T3 - .05, GOLD, 1.5); W_("ihz", 1010, 262, tw("s02", "اهْتِزَازُهَا") - .1, T3 - .05); W_("sw", 1010, 190, tw("s02", "فَالصَّوْتُ") - .1, tw("s02", "تَخَلْخُلُ") - .5, GOLD, .6, 1., .3)
        W_("dhb", 960, 330, zz - .1, num - .5, GOLD); mid("n20", 1500, 380, tw("s03", "عِشْرِينَ") - .1, T4 - .05); mid("n20k", 420, 380, tw("s03", "عِشْرِينَ", 2) - .1, T4 - .05); W_("sec", 960, 760, tw("s03", "ذَبْذَبَةٍ", 2) - .1, T4 - .05, CREAM, 1.2)
        for k, x, a in zip(("w1", "w2", "w3", "w4"), X4, (tK, tw("s04", "يَتَبَاعَدَانْ"), tC, tF)): W_(k, x, 318, a - .1, T5 - .05, GOLD)
        W_("ask", 900, 150, tw("s04", "فَأَيْنَ") - .1, T5 - .05, CREAM, 1.4)
        s5, s6, s8, s10 = [(lambda st: lambda x: n(st, x))(k) for k in ("s05", "s06", "s08", "s10")]
        W_("harf", SM, 130, s5(0) - .1, s5(6.4), GOLD); W_("har2", SM, 320, s5(1.7), s5(6.4), CREAM, 1.2)
        W_("mhq", SM, 170, s5(9.1), s5(14.3), GOLD); W_("mhq2", SM, 330, s5(7.3), s5(14.3)); W_("mqd", SM, 170, s5(17.45), TQ1 - .05, GOLD); W_("mqd2", SM, 330, s5(18.65), TQ1 - .05)
        k = win(t, s5(11.0), s5(14.3), .3, .4); k > .01 and dots(fg, (SM + 95, 740), DP, cl((t - s5(11.0)) / .7), k)
        W_("sak", SM, 170, s6(4.0), s6(9.6), GOLD); W_("w1", SM, 350, s6(5.75), T7 - .05); mid("m0", SM, 178, s6(9.95), T7 - .05, GOLD, .4)
        W_("mut", SM, 170, s8(0) - .05, s8(9.0), GOLD); W_("w2", SM, 350, s8(2.2), T9 - .05); mid("ma", SM, 178, ma - .02, s8(12.3)); mid("mu", SM, 178, mu - .02, s8(15.6)); mid("mi", SM, 178, mi - .02, T9 - .05)
        W_("w3", SM, 350, s10(.9), gC - .2); W_("watar", SM, 350, s10(3.4), s10(7.6)); W_("madd", SM, 170, s10(8.2), s10(12.7), GOLD); W_("w3", SM, 380, s10(7.8), S["q2"] + .1); mid("A", SM, 165, a10 - .02, s10(17.5)); mid("U", SM, 165, u10 - .02, s10(22.6)); mid("I", SM, 165, i10 - .02, S["q2"] + .1)
        k = win(t, s10(3.7), S["q2"], .3, .4)
        if k > .01: f = P.at("folds", O.pose("rest"), HX, HY, HS); dots(fg, (SM + 170, 765), (f[0] - 60, f[1]), cl((t - s10(3.7)) / .8), k)
        for st, x, y, hw in (("q1", 900, 300, 430), ("q2", SM, 275, 220), ("q3", 620, 232, 380)): think(fg, st, y, t, x, hw)
    def think(fg, st, y, t, x, hw):
        a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = hw * (1 - cl((t - a) / (b - a)))
        if k <= .01 or w <= 2: return
        L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 8. the sounds of things, softly
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); nw = lambda st: f"audio/{L.voice}-{L.steps[st]['id']}-n.wav"; AU += [(g6 - .06, nw("s06"), "voice", (12.90, 13.38)), (g2 - .20, nw("s08"), "voice", (14.70, 15.10))]
    sf(hit1, "copper", 1.5); sf(hit2, "copper", .66); sf(h4, "copper", .55); sf(tS + .15, "tear", .36); sf(tC, "cord", .55); sf(tF - .1, "rasp", .35); sf(tF + 1.0, "rasp", .35); sf(n("s06", 6.55), "copper", .30); sf(am + .45, "copper", .22); sf(g6 + .45, "copper", .22); sf(tear[0], "tear", .30); sf(n("s10", .9), "cord", .40)
    [sf(q + .2, "air", .42) for q in (T2, T3, T4, T5, TQ1, T6, T7, T8, T9, T10, T11, T14)]; sf(n("s05", 11.35), "drop", .16); [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in AN for i in range(3)]
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.   # the surroundings go down while somebody speaks and come back in the pauses (thinking time too)
    PL = [(T2, "night", 2.3, 2.), (T3, "wind", .85, 4.), (T4, "night", 2.3, 12.), (T5, "water", 1.1, 6.), (TQ1, "night", 2.3, 20.), (T6, "wind", .85, 14.), (T7, "night", 1.3, 4.), (T8, "water", 1.1, 16.), (T9, "night", 1.3, 16.), (T10, "wind", .85, 22.), (T11, "night", 1.3, 24.), (T14, "birds", .6, 8.), (TU, "water", 1.2, 2.), (L.t - .3, "", 0, 0)]   # every place its own, two neighbours never the same
    bed("birds", .8, D - .3, T2 + 1.5, 3.); bed("wind", .45, D - .3, T2 + 1.5, 10.); [bed(f, v, a + 1.2, b[0] + 1.6 if b[1] else b[0], fr) for (a, f, v, fr), b in zip(PL, PL[1:])]; bed("wind", .45, T14 + 1.2, TU + 1.6, 9.)
    # ---- 9. the closing
    OQ = [tw("s14", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def show(fn):
        def g(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return g
    def clip(c, d, x, y, s, p, t, r, cx, cy, extra=None):
        """a round window on the head"""
        a, b = new(), np.ones((H, W, 3), F); [(P.head(v, x, y + d, s, p, t), extra and extra(v, x, y + d, s)) for v in (a, b)]; m = np.clip(r - np.hypot(WO.X[None] - cx, WO.Y - cy - d), 0, 1).astype(F)[..., None]; al = (1 - (b - a)).clip(0, 1); g = img("l7b_inside")[:, :, :3] * .8; pic_ = g * (1 - al) + a; c[:] = c * (1 - m) + pic_ * m; I.ring(c, cx, cy + d, r + 4, r + 4, GOLD, 1., 9)
    def bowl_(c, d, t, u):
        x, y = MX - 60, MY + 190 + d; stamp(c, piece("l8bowl", BOWL, 430), x, y - 139)
        for i in range(3): v = (max(0., u - .5) * .55 + i / 3) % 1; r = 40 + 330 * v; I.ring(c, x, y - 290, r, r * .30, GOLD, .75 * (1 - v) * ez((u - .4) / .4), 4)
    voice_ = lambda p, t: (lambda v, x, y, s: [O.stream(v, l, x, y, s, t, grow=1.06, voice=1., k=k, fold=P.FOLD, amp=.5, wide=.8) for l, k in P.way(p) if k > .02])
    def two(c, d, t, u): r = 178; p = dict(O.pose("alif"), voice=1., folds=1.); s = 4.2; clip(c, d, MX + 220 - 190 * s / 5.5, MY - 20, s, p, t, r, MX + 220, MY, voice_(p, t)); q = O.mix(O.pose("rest"), O.pose("dal"), ez((u - .6) / .9)); clip(c, d, MX - 220 - 110, MY + 20, 5.5, q, t, r, MX - 220, MY, lambda v, x, y, s: I.glow(v, x + 38, y - 24, 70, GOLD, .6 * ez((u - 1.4) / .4)))
    ta, tb = tw("s14", "بِالتَّصَادُمْ"), tw("s14", "بِالتَّبَاعُدْ")
    def pair(c, d, t, u): r = 178; x = MX + 170; stamp(c, piece("l8bowl", BOWL, 300), x, MY + 80 + d); strike(c, t, [ta + .5], x + 90, MY - 14 + d, 260, down=-14., up=6.); paper(c, MX - 230, MY + d, 330, 80 * ez((t - tb - .5) / .5))
    def folds_(c, d, t, u): p = dict(O.pose("rest"), voice=1., folds=1.); P.folds_top(c, MX, MY + d, 195, p, t); I.ring(c, MX, MY + d, 204, 204, GOLD, 1., 9)
    bk = tw("s14", "بَارَكَ") - .3; closing(L, "s14", [(SAW(q), x) for q, x in zip(L.steps["s14"]["points"], OQ)], [show(bowl_), show(two), show(pair), show(folds_)], bk, tw("s14", "أَحْسَنْتَ"), size=62)
    # ---- 10. the unit is finished: up to the map (owner, 2026-12-25)
    def words(out, t):
        k = ez((t - n("s15", 1.0)) / .5)
        if k > .01: out *= 1 - .45 * k * np.exp(-(((WO.X[None] - 420) / 430) ** 4 + ((WO.Y - 850) / 190) ** 4))[..., None]; b = np.zeros((H, W, 4), F); say(b, "end", 420, 850, k, GOLD, 1., wipe=cl((t - n("s15", 1.0)) / 1.6)); out *= 1 - b[..., 3:]; out += b[..., :3]
    L.wake = leave(L, E, 1, UNIT, TU, over=words); return _quieter(L)
# everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer and the mallet heard alone stay
def _quieter(L, q=.4):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S['s14']) < 5 else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
