"""U1.L1 «الْحُرُوفُ الْعَرَبِيَّةُ». Story in NOTES.md: a reed of the river becomes a pen; its golden drop gives the letters their dots.
One way, no cut: river at night -> back through the window of the workshop, the 29 tablets -> down on the desk, the sheet -> into its green, up from the water of the basin -> into the wall, the porch of al-Husary -> out over the land, the road that divides -> the porch at dawn -> out to the river at dawn."""
import json, math, os, types, cv2, numpy as np, world as WD
from kit import Stage, ez
from scenes import *
from scenes import F, _q
import scenes as SC, maps
from entry import entry
from recap import closing, CX as MX, CY as MY
cl = lambda x, a=0., b=1.: max(a, min(b, x))
win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
MINT = F((.74, 1., .62)); new = lambda: np.zeros((H, W, 3), F)
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "river", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0)))
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
def line(o, p, col=GOLD, w=9, k=1.): k > .01 and len(p) > 1 and I.line_(o, F(p), col, max(1, int(round(w))), k)
def cam(z, cx, cy): return (z, 0, 0, 960 - cx * z, 540 - cy * z)   # the point cx, cy of the place in the middle of the screen
def path(t, K):
    """camera: K = [(from, how long, z, cx, cy)]; the size changes by ratios"""
    z, x, y = math.log(K[0][2]), K[0][3], K[0][4]
    for t0, d, a, b, c in K[1:]:
        e = ez((t - t0) / d); z1 = math.log(a)
        if abs(z1 - z) > .05 and 0 < e < 1: w = (math.exp(-(z + (z1 - z) * e)) - math.exp(-z)) / (math.exp(-z1) - math.exp(-z))
        else: w = e
        z, x, y = z + (z1 - z) * e, x + (b - x) * w, y + (c - y) * w
    return math.exp(z), x, y
class Ride:
    """a title that goes away with the place"""
    def __init__(s, q, dy=lambda t: 0., k=lambda t: 1.): s.k = k; s.q, s.dy, s.id, s.x, s.y = q, dy, q.id, q.x, q.y
    def draw(s, cv, t):
        d, k = s.dy(t), s.k(t)
        if d > -400 and k > .01: b = np.zeros_like(cv); s.q.draw(b, t); b = cv2.warpAffine(b, F([[1, 0, 0], [0, 1, d]]), (W, H)) if d else b; b *= k; cv *= 1 - b[..., 3:]; cv += b
def ink(E, i):
    if ("ink", i) not in _q: a = E.tp(i)[0]; ys, xs = np.where(a > .2); _q["ink", i] = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return _q["ink", i]
def arr(o, a, x, y, q, col, k=1.):
    if k > .01: b = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC)[..., None].clip(0, 1) * k; stamp(o, np.dstack([b * col, b]).astype(F), x, y)
def dots(E, i):
    """a letter without its dots, and its dots"""
    if ("dots", i) not in _q: a = ink(E, i); n, m, s, _ = cv2.connectedComponentsWithStats((a > .15).astype(np.uint8)); j = 1 + s[1:, 4].argmax(); _q["dots", i] = (a * (m == j), a * (m != j))
    return _q["dots", i]
ANG = np.arange(16) * math.pi / 8; STAR = np.where(np.arange(16) % 2, 95, 124)
SIGN = os.environ.get("SIGN", "dad")   # what stands in the sky after the entrance: the sign of the unit
DAD = [(1075, 96, 46)] + [(960 + x * 1.5, 305 + y * 1.5, r * 1.35) for x, y, r in ((178, -30, 17), (118, -72, 14), (48, -46, 13), (-14, 8, 17), (72, 24, 13), (150, 16, 14), (-20, -44, 15), (-30, 62, 13), (-82, 106, 16), (-150, 98, 13), (-196, 46, 15), (-190, -14, 18))]   # the letter of the island of unit 1; the first star is its dot
WAYS = [[4, 3, 2, 1, 6, 5, 4], [7, 4, 8, 9, 10, 11, 12]]
def setup(E):
    L = Stage(E, drift=0.); at_, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>")
    # ---- 1. the clock (al-Husary read on the spectrogram: cuts.py; the numbers and the abjad on the pauses of the voice: put.py)
    NAS, IKH = ("114001", .39, 7.30), ("112001", .74, 5.30)
    UNIT = [("u1pen", (128, 13, 855, 595), 330), ("u1mirror", (198, 9, 695, 600), 300), ("u1anvil", (169, 19, 749, 582), 300)]
    D = entry(L, E, 1, 0, UNIT, lambda o, t, u: bank(o, t, 0, -.55 * (1 - ez(u / .98)) ** 2), moon=(1075, 96) if SIGN == "dad" else (960, 250), near=lambda o, t, v: passing(o, t, v), style=os.environ.get("ENTRY", "map"), heart=19 if SIGN == "dad" else 56); L.nar("s01", D + .5, .9); L.nar("s02", .5, 1.9); L.nar("s03", 3.7, 1.0); L.nar("s04", 2.0, 1.1); L.nar("s05", 3.5, 1.2); L.nar("s06", 1.4, 2.6)
    L.nar("s08", 3.2, 1.6); L.nar("s09", 1.3, 3.2); L.nar("s10", 3.0, 2.2); r1 = L.recite("s10", *NAS, 1.6); L.quiz("q1", 1.7); L.nar("s11", 4.0, .3); L.nar("s12", 0., .7); L.nar("s12m", 2.7, 1.0); L.nar("s12f", 2.7, 1.0); L.nar("s13", .4, 2.0); L.quiz("q2", 4.0)
    L.nar("q3", 1.7, 1.3); r2 = L.recite("q3", *IKH, .4); a = L.t; L.t += L.THINK; b = L.t; L.t += 1.5; n0["q3x"] = L.t; L.AU += [(L.t, "audio/orus-q3-shadda-x.wav", "voice", None), (b + .05, "audio/chime.wav", "0.7", None)]; L.t += L.dur("q3", "x") + .9; L.quizzes["q3"] = (a, b)
    L.nar("s15", 3.6, 4.2); end = lambda st, k="n": n0[st if k == "n" else st + "x"] + L.dur(st, k)
    T1, T3, T4, T5, T8, T10, T12, TF, TQ, T15 = S["s03"] - .1, n0["s03"] + .1, end("s03") + .2, S["s05"] - .1, S["s08"] - .1, S["s10"] - .1, S["s11"] - .1, n0["s12"] + 8.75, S["q2"] - .1, S["s15"] - .1; D1, D5, D8, D10, D12, DQ, D15 = 3.3, 2.7, 3.0, 2.8, 4.0, 4.0, 3.3; TM, DM, TB, DB = S["s12m"] - .1, 2.7, S["s12f"] - .1, 2.7   # into the map of the peoples, back to the road
    for q in ((T1, D1, "window"), (T3, 2.2, "near"), (T4, 2.2, "back"), (T5, D5, "sheet"), (T8, D8, "basin"), (T10, D10, "porch"), (T12, D12, "road"), (TF, 2.2, "fork"), (TM, DM, "map"), (TB, DB, "fork2"), (TQ, DQ, "porch2"), (T15, D15, "dawn")): V.move(*q)
    L.PLACES = [("river", D), ("workshop", T1 + 1.5), ("sheet", T5 + 1.5), ("basin", T8 + 1.5), ("porch", T10 + 1.5), ("road", T12 + 2.), ("map", TM + 1.4), ("road again", TB + 1.4), ("porch dawn", TQ + 2.), ("river dawn", T15 + 1.6)]
    # ---- 2. the words
    HD = lambda t, html, size, x, y, col=None, d=1.3: M.append((t, d, pl(tx(html, size, x, y, GOLD if col is None else col)))); Q1, Q2, Q3 = L.steps["q1"], L.steps["q2"], L.steps["q3"]
    def GO(t, T, d, html, size, x, y, col=None, gone=0.):
        """a title that goes away when the camera leaves at T"""
        M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col), k=lambda t: 1 - ez((t - T + .15) / .5)))))
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, dy=lambda t: 0.):
        """a title born from three sparks where it will stand, when the camera has arrived"""
        p = pl(L.stars([(x + i * 120, y, 8) for i in (1, 0, -1)])); M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD), dy, lambda t: 1 - ez((t - gone + .15) / .5))), types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)))
    M.append((0, 0, pl(L.sh(L.E.constellation(DAD, WAYS, D - .62)) if SIGN == "dad" else L.poly(lambda t: [np.stack([960 + STAR * np.sin(ANG), 250 - STAR * np.cos(ANG)], 1)])))); HD(at_("s01", "الْحُرُوف", nth=2) - .4, "الْحُرُوفُ الْعَرَبِيَّةُ", 180, 930, 270); GO(S["s02"] + .1, T1, 1., "الْحُرُوفُ الْعَرَبِيَّةُ", 96, 930, 100, CREAM)
    BORN(T1 + D1 - 1.0, "نَصْرُ بْنُ عَاصِمٍ اللَّيْثِيُّ", 72, 1198, 80, 1.1, T3); BORN(T3 + 1.2, "نَصْرُ بْنُ عَاصِمٍ اللَّيْثِيُّ", 120, 960, 840, 1.2, T4); BORN(T4 + 1.5, "الْحُرُوفُ الْهِجَائِيَّةُ", 72, 1198, 80, 1.2, 1e9, lambda t: -1080 * ez((t - T5) / D5)); spk = pl(L.stars([(x, 168, 8) for x in (1080, 960, 840)])); M.append((T5 + D5 - .3, 1.2, pl(tx("أَلِفَانِ مُخْتَلِفَتَانِ", 92, 960, 168, CREAM)), types.SimpleNamespace(snap=lambda t: spk.draw(t), rel=lambda t: spk.rel))); HD(S["s06"] + .1, "الأَلِفُ الْمَدِّيَّةُ", 100, 960, 168, GOLD, 1.)
    HD(T8 + .7, "حَالَاتُ الْحَرْفِ", 104, 960, 112, GOLD, 2.6); GO(S["s09"] + .1, T10, 1.1, "الْحَرْفُ الْمُشَدَّدُ", 104, 960, 112); BORN(T10 + D10 - .7, "سُورَةُ النَّاسِ", 92, 600, 118); GO(S["q1"] + .3, T12, 1.3, SAW(Q1["question"]), 72, 600, 128)
    BORN(T12 + D12 - .9, "الْحُرُوفُ الأَبْجَدِيَّةُ", 110, 960, 140); GO(TF + .1, TM, 2.0, "الْحُرُوفُ الأَبْجَدِيَّةُ", 92, 1480, 150); BORN(TB + DB - .9, "الْحُرُوفُ الأَبْجَدِيَّةُ", 92, 1480, 150, 1.2, TQ); BORN(TQ + DQ - .9, SAW(Q2["question"]), 72, 600, 128); HD(S["q3"] + .2, SAW(Q3["question"]), 72, 600, 128, GOLD, 1.4); HD(n0["q3x"] - .9, "قُلۡ هُوَ ٱللَّهُ أَحَدٌ", 96, 600, 122, CREAM, 1.1)
    HD(T15 + .4, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, GOLD, 2.7)
    w1, w2 = "قُلۡ أَعُوذُ".split(), "بِرَبِّ ٱلنَّاسِ".split(); va = L.verse(w1, 165, 600, 332, r1, NAS[1], [(.44, .96), (.97, 2.49)], [("<w><i>قُلۡ</i></w> <w>أَ<i>عُوذُ</i></w>", .97, 1.40)], until=S["q1"] + .1)
    vb = L.verse(w2, 165, 600, 578, r1, NAS[1], [(2.5, 3.99), (4.0, 6.80)], [("<w><i>بِرَ</i>بِّ</w> <w><i>ٱلنَّاسِ</i></w>", 3.2, 3.98), ("<w><i>بِرَبِّ</i></w> <w><i>ٱل</i>نَّ<i>اسِ</i></w>", 4.0, 4.95), ("<w><i>بِرَبِّ</i></w> <w><i>ٱلنَّ</i>ا<i>سِ</i></w>", 4.95, 6.55)], until=S["q1"] + .1)
    L.B += [(at_("s10", "سُورَةِ") - .3, 1.3, pl(va, vb), L.MM), (S["q1"] + .1, .9, None, L.MM)]
    PRE = [("v0", "<w><i>قُلۡ</i></w> <w>أَ<i>عُوذُ</i></w>", 332, "الْهَمْزَة"), ("v1", "<w><i>بِرَ</i>بِّ</w> <w><i>ٱلنَّاسِ</i></w>", 578, "وَالْبَاء"), ("v2", "<w><i>بِرَبِّ</i></w> <w><i>ٱل</i>نَّ<i>اسِ</i></w>", 578, "وَالنُّون"), ("v3", "<w><i>بِرَبِّ</i></w> <w><i>ٱلنَّ</i>ا<i>سِ</i></w>", 578, "وَالأَلِف")]; [lab(k, h, 165) for k, h, *_ in PRE]; lab("lam", "<i>قُلۡ هُوَ ٱ</i>للَّ<i>هُ أَحَدٌ</i>", 96)
    ROW = [w.split() for w in ROWS]
    for r, w in enumerate(ROW):
        for c, h in enumerate(w): lab(f"L{r}{c}", h, 330 if (r, c) in ((0, 0), (3, 5)) else 200)
    COM, EAST, WEST = "أَبْجَدْ هَوَّزْ حُطِّي كَلَمُنْ".split(), "سَعْفَصْ قَرَشَتْ ثَخَذْ ضَظَغْ".split(), "صَعْفَضْ قَرَسَتْ ثَخَذْ ظَغَشْ".split()
    for k, h, s in ([("how", SAW("كَمْ عَدَدُهَا؟"), 130), ("n29", "<q>٢٩</q>", 300), ("n28", "<q>٢٨</q>", 300), ("hij", "الْهِجَائِيَّةُ", 100), ("man", "الْمَنْطُوقَةُ", 100), ("abj", "الأَبْجَدِيَّةُ", 100), ("mak", "الْمَكْتُوبَةُ", 100), ("hz", "أ", 200), ("al", "ا", 200), ("hmz", "الْهَمْزَةُ", 110), ("fst", "أَوَّلُ الْحُرُوفِ", 88), ("mad", "الأَلِفُ الْمَدِّيَّةُ", 110), ("lst", "قَبْلَ الْحَرْفِ الأَخِيرِ", 88),
        ("ba", "بَ", 330), ("bf", "<i>ب</i>َ", 330), ("baa", "بَا", 330), ("bal", "مَا قَبْلَهَا مَفْتُوحٌ", 96), ("sk", "سَاكِنَةٌ دَائِمًا", 96), ("m0", "مۡ", 200), ("m1", "مَ", 200), ("m2", "مُ", 200), ("m3", "مِ", 200), ("l0", "سَاكِنٌ", 92), ("l1", "مَفْتُوحٌ", 92), ("l2", "مَضْمُومٌ", 92), ("l3", "مَكْسُورٌ", 92), ("mut", "مُتَحَرِّكٌ", 92),
        ("b0", "بۡ", 240), ("b1", "بِ", 240), ("bb", "بِّ", 240), ("f0", "الْهَمْزَةُ", 92), ("f1", "بَاءٌ مُشَدَّدَةٌ", 92), ("f2", "نُونٌ مُشَدَّدَةٌ", 92), ("f3", "الأَلِفُ الْمَدِّيَّةُ", 92), ("a0", "أ", 130), ("a1", "ب", 130), ("a2", "ج", 130), ("a3", "د", 130), ("jam", "حُرُوفٌ جُمِعَتْ فِي كَلِمَاتٍ", 92), ("mas", "أَهْلُ الْمَشْرِقِ", 88), ("mgs", "أَهْلُ الْمَغْرِبِ وَالأَنْدَلُسِ", 88), ("sham", "الشَّامُ", 80), ("iraq", "الْعِرَاقُ", 80), ("magh", "الْمَغْرِبُ", 80), ("anda", "الأَنْدَلُسُ", 80), ("ma", "الْمَشَارِقَةُ", 96), ("mg", "الْمَغَارِبَةُ", 96), ("sh", "الشَّاطِبِيُّ", 104), ("jz", "ابْنُ الْجَزَرِيِّ", 104), ("qa", "<i>قَ</i>ا<i>لَ</i>", 116), ("ah", "أَ<i>حَدٌ</i>", 116)]
        + [(f"{p}{i}", h, 130) for p, w in (("co", COM), ("ea", EAST), ("we", WEST)) for i, h in enumerate(w)]): lab(k, h, s)
    for st, q, z in (("q1", Q1, 82), ("q2", Q2, 116), ("q3", Q3, 108)): [lab(st + o["id"], SAW(o["text"]), z) for o in q["options"]]
    say, J = L.say, L.LAB
    # ---- 3. the river
    A2 = lambda x: n0["s02"] + x
    def bank(o, t, day, op, moon=0., rise=1.):
        """op = the reeds move aside; rise = they come up from below"""
        river(o, t, day, 0, moon); a = img("l6b_reeds"); s = 6 * math.sin(t * .7)
        for x0, x1, d in ((0, 900, -1), (900, 1920, 1)): b = np.zeros_like(a); b[:, x0:x1] = a[:, x0:x1]; b = cv2.warpAffine(b, F([[1, 0, d * op * (230 if d < 0 else 430) + s * d], [0, 1, 700 * (1 - rise)]]), (W, H), flags=cv2.INTER_LINEAR); o *= 1 - b[..., 3:]; o += b[..., :3]
    def passing(o, t, v):
        """reeds very near: they grow and go out at the two sides while we go in"""
        a = img("l6b_reeds")
        for d, q0, z0, len_ in ((1, .12, 1.25, .46), (-1, .20, 1.4, .46), (1, .36, 1.5, .46), (-1, .46, 1.45, .46)):   # they stand cut at the edge of the sheet: that edge always stays outside the screen
            u = cl((v - q0) / len_)
            if not 0 < u < 1: continue
            z = z0 * 2.5 ** (u ** 1.3); k = ez(u / .3); go = 60 + 900 * u ** 2; rise = 620 * (1 - ez(u / .45)); b = a.copy(); b[:, 480:1430] = 0; b[:, 960:] *= d > 0; b[:, :960] *= d < 0; X = go if d > 0 else -go
            b = cv2.warpAffine(b, F([[z, 0, X + (1920 * (1 - z) if d > 0 else 0)], [0, z, 1090 + 200 * u + rise - 1062 * z]]), (W, H), flags=cv2.INTER_LINEAR); b[..., :3] *= .66 - .2 * u; b = cv2.GaussianBlur(b, (0, 0), .6 + 5 * u) * k; o *= 1 - b[..., 3:]; o += b[..., :3]
    tp = at_("s01", "الْحُرُوف") - .6; td = at_("s01", "الْحُرُوف", nth=2) - .7
    def night(o, t):
        bank(o, t, 0, 0.)
        e = ez((t - tp) / 2.2); u = ez((t - S["s02"] + .1) / 1.4); x, y = 1560 + (660 - 1560) * e, 1010 + (800 - 1010) * e - 90 * math.sin(math.pi * e) + 520 * u; y += 7 * math.sin(t * 1.3)
        t > D - .6 and u < 1 and pen(o, x, y, 620, -1.35 * (1 - e) - .12 * e, ez((t - D + .4) / .8), 1 - ez((t - tp - 1.1) / .9))
        k = win(t, D - .4, td + .5); x0, y0 = (1075, 96) if SIGN == "dad" else (960, 250); I.glow(o, x0, y0, (210 if SIGN == "dad" else 420) * (1 + .06 * math.sin(t * 2.2)), GOLD, .42 * k)
        for q in (td, at_("s01", "فَكَم") - .3):
            v = t - q
            if 0 < v < .55: drop(o, x - 10, y + 24 + 1000 * v * v * .62, 50, min(1., v / .12))
            if .5 < v < 3.2: w = v - .5; rings(o, x - 10, y + 215, 30 + 85 * w, 3, (1 - w / 2.7) * .9, 40, GOLD); w < .8 and I.glow(o, x - 10, y + 215, 150, GOLD, .5 * (1 - w / .8))
    # ---- 4. the workshop: camera, tablets, dots
    KC = [(0, 1, 7.2, 261, 477), (T1, D1, 1., 960, 540), (T3, 2.2, 2.7, slot(0, 2, 7)[0], 320), (T4, 2.2, 1., 960, 540)]; tn = at_("s03", "وَنَقَطَهَا"); DOT = [tn + .15, tn + .95, tn + 1.75]; seen = {}; i = 0
    for r, w in enumerate(ROW):
        for c in range(len(w)): seen[r, c] = T4 + 1.8 + .085 * i; i += 1
    for j in range(3): seen[0, 1 + j] = T3 - .9 + .28 * j
    ya = at_("s04", "وَآخِرُهَا") + 1.0; fa = at_("s04", "الْهَمْزَة") - .1
    def tablet(o, x, yb, h, r, c, t, k=1., tile_=1., gold=0., hot=0.):
        i = J[f"L{r}{c}"]; z = 330 if (r, c) in ((0, 0), (3, 5)) else 200; tab(o, x, yb, h, "green", None, k * tile_); hot > .01 and tab(o, x, yb, h, "cream", None, k * hot * tile_); a = ink(E, i); q = min(h * .0026 * 200 / z, h * .50 / a.shape[1], h * .60 / a.shape[0]); y = yb - h * .5; col = (CREAM * (1 - hot) + INK * hot) * (1 - gold) + GOLD * gold
        if r == 0 and c in (1, 2, 3):
            A, B = dots(E, i); v = ez((t - DOT[c - 1] - .30) / .25); g = win(t, DOT[c - 1] + .25, T4 - .2, .2, .8); arr(o, A, x, y, q, col, k); arr(o, B, x, y, q, col * (1 - g) + GOLD * g, k * v)
        else: arr(o, a, x, y, q, col, k)
        return q
    def work(o, t, dy=0.):
        z, cx, cy = path(t, KC); c = list(cam(z, cx, cy)); c[4] += dy; f = at(*c); X, Y = f(261, 477)
        if t < T1 + D1: r = new(); night(r, t); q = min(.5 * z, 1 + .12 * cl((7.2 - z) / 2)); lay_(o, r, q, X, Y)
        elif X + 160 * z > 0: r = new(); bank(r, t, 0, 0.); lay_(o, r, .5 * z, X, Y)
        lay(o, "l6b_shop", *c)
        fl = f(560, 0)
        for (r, cc), s in seen.items():
            k = ez((t - s) / .45)
            if k <= .01 or (t > T5 and (r, cc) in ((0, 0), (3, 5))): continue
            x, y = slot(r, cc, len(ROW[r])); X, Y = f(x, y - 46 * (1 - k) * (1 if r or cc not in (1, 2, 3) else .6)); hot = win(t, fa, T5 + 99, .4, .4) if (r, cc) == (0, 0) else win(t, ya, T5 - .6, .4, .6) if (r, cc) == (3, 6) else 0.
            -200 < X < W + 200 and -300 < Y < H + 400 and tablet(o, X, Y, 140 * z, r, cc, t, k, 1., 0., hot)
        if T3 + .8 < t < T4 + 1.2:   # the pen gives the dots
            e = ez((t - T3 - 1.2) / 1.6) * (1 - ez((t - T4) / 1.1)); P = [f(slot(0, j, 7)[0], 0)[0] for j in (1, 2, 3)]; x = P[0] + (P[1] - P[0]) * ez((t - DOT[0] - .45) / .4) + (P[2] - P[1]) * ez((t - DOT[1] - .45) / .4); yt = f(0, 209)[1]; dip = sum(math.sin(math.pi * cl((t - q + .15) / .4)) for q in DOT); Y0 = yt - 18 + 16 * dip - 420 * (1 - e); pen(o, x, Y0, 600, -.95, e)
            for q, x_, low in zip(DOT, P, (1, 0, 0)):
                v = (t - q) / .33; y1 = f(0, 279 + 22 * low)[1]
                if 0 < v < 1: drop(o, x_, yt + (y1 - yt) * v * v, 40)
                g = win(t, q + .3, q + .5, .1, .8); g > .01 and I.glow(o, x_, y1, 190, GOLD, .7 * g)
    def lay_(o, r, q, x, y): o[:] = cv2.warpAffine(r, F([[q, 0, x - 960 * q], [0, q, y - 540 * q]]), (W, H), flags=cv2.INTER_AREA if q < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    # ---- 5. the sheet
    XH, XA, YT = 1370, 550, 415; zz = S["s06"]; t6 = lambda w, n=1: at_("s06", w, nth=n)
    def paper(o, t):
        e = ez((t - T5) / D5)
        if e < 1: work(o, t, -1080 * e); s = new(); lay(s, "l6b_sheet"); d = 1080 * (1 - e); m = (np.clip(WO.Y - d + .5, 0, 1) if np.ndim(WO.Y) == 1 else np.clip(WO.Y - d + .5, 0, 1)); m = np.broadcast_to(np.asarray(m, F).reshape(H, 1, 1) if np.size(m) == H else m[..., None], (H, W, 1)); q = cv2.warpAffine(s, F([[1, 0, 0], [0, 1, d]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o[:] = o * (1 - m) + q * m
        else: lay(o, "l6b_sheet")
        out = 1 - ez((t - zz - .1) / .7)
        if out > .01:
            v = ez((t - T5 - D5 - .1) / .9)
            for (r, c), x1 in (((0, 0), XH), ((3, 5), XA)):
                x, y = slot(r, c, 7); g = ez((t - T5 - .1) / (D5 - .1)); h = 140 + 330 * g; X, Y = x + (x1 - x) * g, y + (YT + 235 - y) * g - 60 * math.sin(math.pi * g); h0 = max(ez((t - fa) / .4) if r == 0 else 0., ez((t - T5 + .1) / .4)); tablet(o, X, Y, h, r, c, t, out, 1 - v, v, h0)
            for a, b, x in ((at_("s05", 1), at_("s05", "أَمَّا"), XH), (at_("s05", "الْمَدِّيَّة"), 1e9, XA)): g = win(t, a, b, .5, .6) * out; g > .01 and I.glow(o, x, YT, 330, GOLD, .22 * g)
        if t > zz + .4:
            k = ez((t - zz - .5) / .7) * (1 - ez((t - T8 + .6) / .5)); arr(o, ink(E, J["ba"]), XH - 40, 480, .62, CREAM, k)
            g = win(t, t6("مَا") - .1, T8 - .55, .4, .4); g > .01 and I.glow(o, XH - 40, 370, 200, GOLD, .35 * g)
            a = ink(E, J["baa"]); w = int(a.shape[1] * .16); ra = np.clip((np.arange(a.shape[1]) - w) / 2 + .5, 0, 1)[None].astype(F); k2 = ez((t - t6("سَاكِنَة") + 1.0) / .6) * (1 - ez((t - T8 + .6) / .5)); arr(o, a * ra, XA, 440, .62, CREAM, k2)
            u = cl((t - t6("سَاكِنَة") + .3) / .7); b = a * (1 - ra) * np.clip((u * (a.shape[0] + 40) - np.arange(a.shape[0]))[:, None] / 40, 0, 1).astype(F); arr(o, b, XA, 440, .62, GOLD, k2 if u > 0 else 0.)
    # ---- 6. the basin: still water, water that moves
    MXS = (1470, 1130, 790, 450); mt = [at_("s08", w) - .15 for w in ("سَاكِن", "مَفْتُوح", "مَضْمُوم", "مَكْسُور")]; tm = at_("s08", "وَمُتَحَرِّك") - .1; z9 = S["s09"]; t2 = at_("s09", "حَرْفَيْن") - .3; ta, tb = at_("s09", "سَاكِن") - .1, at_("s09", "مُتَحَرِّك") - .1; tj = end("s09") + .5
    def wave(o, t, x, t0, z0, col=GOLD):
        g = win(t, t0, z0, .5, .5)
        for i in range(3): p = ((t - t0) / 2.4 + i / 3) % 1; g > .01 and t - t0 > (p - i / 3) * 0 and rings(o, x, 862, 14 + 120 * p, 1, g * math.sin(math.pi * p) ** .7, 0, col)
    def court6(o, t, z=1., cx=960, cy=540):
        lay(o, "l2b_sky"); stars(o, t); lay(o, "l6b_basin", *cam(z, cx, cy))
        if z == 1:
            for x, q in zip(MXS[1:], mt[1:]): wave(o, t, x, q, z9 - .1)
            wave(o, t, 960 - 260, tb, tj + .5); v = t - tj - .75; g = win(t, tj + .7, T10 - .7, .4, .6); g > .01 and I.glow(o, 960, 490, 330, GOLD, .22 * g)
    # ---- 7. the porch: he recites; day = the second time, at dawn
    def port(o, t, day, z=1., cx=960, cy=540, bx=560., by=150., u=0.):
        lay(o, "l6b_dawn" if day else "l6b_river", 1., 960, 540, bx, by); day or crescent(o, 1700, 300, 32, max(0., 1 - 3 * u)); c = cam(z, cx, cy); lay(o, "l6b_porch", *c); f = at(*c); X, Y = f(1500, 1005); a = _p_rec(); Y - 700 * z < H and (shadow(o, X, Y - 15, 270 * z, 30 * z, .5), spr(o, a, a[0].shape[1] / 2, a[0].shape[0], X, Y, 500 * z / a[0].shape[1]))
        if z == 1:
            g = max(win(t, r1 - .5, r1 + 7., .8, .8), win(t, r2 - .5, r2 + 5., .8, .8)); g > .01 and I.glow(o, 1560, 740, 230, GOLD, .32 * g * (1 + .1 * math.sin(t * 2))); L.probe("reciter", box=(1255, 392, 1745, 1005))
    def _p_rec():
        if "recm" not in _q: _q["recm"] = [np.ascontiguousarray(b[:, ::-1]) for b in SC._rec()]
        return _q["recm"]
    def fly(o, t, day, u, tilt, rise=0.):
        """out of the opening, over his head: u 0..1; tilt = up to the plain sky; rise = the reeds of the river come"""
        z = math.exp(math.log(5.7) * u); w = (1 / z - 1) / (1 / 5.7 - 1); cx, cy = 960 + (1515 - 960) * w, 540 + (285 - 540) * w; b = new() if rise > 0 or u > .97 else None
        if u < 1: port(o, t, day, z, cx, cy, 560 * (1 - u), 150 * (1 - u) + tilt * u, u)
        else: lay(o, "l6b_dawn" if day else "l6b_river", 1., 960, 540, 0, tilt)
    def dive(o, t, T, d, A, B):
        """into something plain and out of something plain of the same green: A(o, u), B(o, u), u 0 = at rest, 1 = inside"""
        p = cl((t - T) / d); q = ez((p - .43) / .14); 
        if q < 1: A(o, (2 * p) ** 2)
        if q > 0:
            c = o if q >= 1 else new(); B(c, (2 * (1 - p)) ** 2)
            if q < 1: o += (c - o) * q
    zo = lambda z1, u: math.exp(math.log(z1) * u)
    def aim(o, n, z1, cx, cy, u): z = zo(z1, u); w = (1 / z - 1) / (1 / z1 - 1); return z, 960 + (cx - 960) * min(w, 1.), 540 + (cy - 540) * min(w, 1.)
    # ---- 8. the road that divides
    A12, AF = lambda x: n0["s12"] + x, lambda x: n0["s12f"] + x; TC = [A12(x) for x in (3.40, 4.66, 6.05, 7.55)]; TE = [AF(x) for x in (2.09, 3.56, 4.93, 6.18)]; TW_ = [AF(x) for x in (9.30, 10.64, 11.93, 13.03)]; tma, tmg = AF(.53), AF(8.08)
    LANDS = maps.Wide(E); tea, twe = at_("s12m", "الْمَشَارِقَة") - .4, at_("s12m", "الْمَغَارِبَة") - .4; GREEN = WD.hx("#06302B")
    def lands(o, t, z=1.):
        """the map: a lamp for the East, a lamp for the West, the same light (two orders, neither is wrong); z = nearer, into the plain land of the south"""
        b = o if z == 1. else new(); LANDS.draw(b, maps.CAM["all"], t)
        for q, lon, lat, gx in ((tea, 40.6, 36.2, 41), (twe, 4.2, 33.0, -1)): on = ez((t - q) / .7); X, Y = LANDS.p(gx, 34.5); I.glow(b, X, Y, 420, GOLD, .34 * on); X, Y = LANDS.p(lon, lat); post(b, X, Y, 150, on)
        v = np.clip((455 - np.arange(H, dtype=F)) / 140, 0, 1); v = (v * v * (3 - 2 * v) * .97)[:, None, None]; b[:] = b * (1 - v) + GREEN * v
        if z != 1.: o[:] = cv2.warpAffine(b, F([[z, 0, 1010 * (1 - z)], [0, z, 960 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR)
    XC = [1920 - (1920 - (1690 - 390 * i)) / 1.75 for i in range(4)]; XL = [(890 - 232 * i) / 1.5 for i in range(4)]; tsh, tjz = at_("s13", "الشَّاطِبِي") - .3, at_("s13", "ابْن") - .2
    def mid():
        """the middle of the western road, measured on the picture"""
        a = img("l6b_road")[..., :3]; m = (a.min(-1) > .45); xs = np.arange(1900, 10, -10); ys = []
        for x in xs: r = np.where(m[540:1000, x])[0]; up = m[530:550, x].all(); e = r[np.r_[True, np.diff(r) < 12]] if len(r) else r; ys.append(540. if up else 540 + (e[0] + e[-1]) / 2)
        y = np.array(ys); tip = np.where(y > 541)[0][0]; y[tip - 9:tip] = np.linspace(540, y[tip], 9); return np.stack([np.r_[1920, xs, -20], np.r_[540, cv2.GaussianBlur(np.pad(y, 12, mode="edge").reshape(1, -1), (0, 0), 3).ravel()[12:-12], y[-1]]], 1)
    LOW = mid()
    def way(o, t, z, cx, cy):
        c = cam(z, cx, cy); f = at(*c); lay(o, "l6b_road", *c)
        if z > 2.4: return
        g = win(t, tsh - .3, TQ + .4, .5, .6)
        if g > .01:
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(LOW, axis=0).T))]; s = np.linspace(0, d[-1] * cl((t - tsh + .3) / 4.6), 160); from_ = np.stack([np.interp(s, d, LOW[:, i]) for i in (0, 1)], 1); P = np.array([f(*q) for q in from_]); I.line_(o, F(P), GOLD, 9, .75 * g); I.glow(o, *P[-1], 90, GOLD, .8 * g)
        for X0, T0, y, h in ((XC, TC, 520., 143.), (XL, TE, 308., 93.), (XL, TW_, 738.7, 93.)):
            for x, q in zip(X0, T0): X, Y = f(x, y); -100 < X < W + 100 and post(o, X, Y, h * z, ez((t - q + .1) / .4))
    KR = [(0, 1, 4.2, 1500, 800), (T12, D12, 1.75, 1371.4, 540), (TF, 2.2, 1.5, 640, 540)]
    def rcam(t): return path(t, KR[1:] and [(0, 1, 1.75, 1371.4, 540), KR[2]])
    # ---- 9. everything, along the way
    def scene(o, t):
        if t < T1: return night(o, t)
        if t < T5: return work(o, t)
        if t < T8: return paper(o, t)
        def sheet_(c, u): lay(c, "l6b_sheet", *cam(*aim(c, 0, 4., 960, 800, u))); u < .3 and None
        def water_(c, u): court6(c, t, *aim(c, 0, 9., 960, 857, u))
        def wall_(c, u): court6(c, t, *aim(c, 0, 3., 960, 480, u))
        def porch_(c, u): port(c, t, 0, *aim(c, 0, 3., 600, 500, u))
        if t < T8 + D8: return dive(o, t, T8, D8, sheet_, water_)
        if t < T10: return court6(o, t)
        if t < T10 + D10: return dive(o, t, T10, D10, wall_, porch_)
        if t < T12: port(o, t, 0); return answers(o, t)
        def road_(c, u): z = 1.75 * zo(2.5, u); w = min(1., (1 / z - 1 / 1.75) / (1 / 4.375 - 1 / 1.75)); way(c, t, z, 1371.4 + (1500 - 1371.4) * w, 540 + 300 * w)
        def road2(c, u): z = 1.5 * zo(2.8, u); w = min(1., (1 / z - 1 / 1.5) / (1 / 4.2 - 1 / 1.5)); way(c, t, z, 640 + (1500 - 640) * w, 540 + 300 * w)
        def out_(c, u): fly(c, t, 0, min(1., u), 640)
        def in_(c, u): fly(c, t, 1, min(1., u), 640)
        if t < T12 + D12: return dive(o, t, T12, D12, out_, road_)
        def map_(c, u): lands(c, t, zo(7., u))
        if t < TM: return way(o, t, *rcam(t))
        if t < TM + DM: return dive(o, t, TM, DM, road2, map_)
        if t < TB: return lands(o, t)
        if t < TB + DB: return dive(o, t, TB, DB, map_, road2)
        if t < TQ: return way(o, t, *rcam(t))
        if t < TQ + DQ: return dive(o, t, TQ, DQ, road2, in_)
        if t < T15: port(o, t, 1); return answers(o, t)
        if t < T15 + D15: u = ez((t - T15) / (D15 - .6)); return fly(o, t, 1, u, 0.) if u < .999 else bank(o, t, 1, .78, 0., 0.)
        bank(o, t, 1, .78, 0., ez((t - T15 - D15) / 1.8))
    V.scene = scene
    SW, SH = 720, 205; AN = {st: [(600, y, SW / 2, SH / 2) for y in (337, 547, 757)] for st in ("q1", "q2", "q3")}; EN = dict(q1=T12 - .55, q2=S["q3"] + .1, q3=T15 - .55); QQ = dict(q1=Q1, q2=Q2, q3=Q3); L.QUIZ_IN = (.075, .235, .075, .195)
    def scr(o, x, y, kind, k): b = SCROLL[kind]; c = ("scr", kind); c in _q or _q.__setitem__(c, cv2.resize(mip("l6plate", b, .7, (.85, .95, .7)[kind])[0], (SW, SH), interpolation=cv2.INTER_AREA)); stamp(o, _q[c], x, y, k)
    def inkoff(key):
        A = E.tp(J[key])[0]; ys, xs = np.where(A > .3); return (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
    def answers(o, t):
        for st, q in QQ.items():
            a, b = L.quizzes[st]; ri = "abc".index(q["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .22 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); scr(o, x, y + dy, 0, k); hot > .004 and scr(o, x, y + dy, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 420, GOLD, .12 * hot * k)
                n = st + "abc"[i]; h = [inkoff(st + c)[2] for c in "abc"]; s = min(1., 74 / max(h)); ox, oy, _, _ = inkoff(n); X, Y = x - ox * s, y + 4 - oy * s + dy; say(o, n, X, Y, k * (1 - .5 * hot * (i != ri)), CREAM, s)
                if st == "q2":
                    for key, j, w in (("qa", 1, 1), ("ah", 0, "فَهَمْزَة")): i == j and say(o, key, X, Y, k * win(t, at_("q2", w, "x") - .1, EN[st], .4, .4), MINT if j else F((.42, .74, .90)), s)
    # ---- 10. the words above
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=1.0, sc=1., o=.4: a - .1 < t < b + .6 and say(fg, k, x, y, win(t, a, b, .4, o), c, sc, wipe=cl((t - a) / d))
        W_("how", 930, 480, at_("s01", "فَكَم") - .1, S["s02"]); z = T1 - .3
        for x, n, a, b, q in ((1180, "n29", "hij", "man", 2.75), (560, "n28", "abj", "mak", 8.1)): j = 0. if x > 900 else 5.23; W_(n, x, 295, A2(q), z, GOLD, .6); W_(a, x, 455, A2(j + .5), z); W_(b, x, 580, A2(j + 1.75), z, GOLD)
        W_("hz", 1255, 850, A2(10.6), z, GOLD, .5); W_("al", 1105, 850, A2(11.15), z, GOLD, .5); W_("al", 560, 850, A2(13.8), z, GOLD, .5)
        z = S["s06"]; W_("hmz", XH, 722, at_("s05", "الْهَمْزَة") - .2, z); W_("fst", XH, 868, at_("s05", "أَوَّل") - .1, z, GOLD); W_("mad", XA, 722, at_("s05", "الْمَدِّيَّة") - .3, z); W_("lst", XA, 868, at_("s05", "قَبْلَ") - .1, z, GOLD)
        z = T8 - .4; W_("sk", XA, 850, t6("سَاكِنَة") + .1, z, GOLD); W_("bal", XH - 40, 850, t6("مَا") - .1, z)
        z = z9 - .1
        for i, x in enumerate(MXS): W_(f"m{i}", x, 480, mt[i], z, GOLD if i else CREAM, .6); W_(f"l{i}", x, 716, mt[i] + .1, z, CREAM, .8, .92)
        W_("mut", 790, 290, tm, z, GOLD); u = cl((t - tm - .3) / .9); g = win(t, tm + .2, z, .4, .4); w = 370 * u; g > .01 and w > 2 and cv2.line(fg, (int(790 - w), 350), (int(790 + w), 350), tuple(float(v) * g for v in GOLD) + (g,), 5, cv2.LINE_AA)
        z = T10 - .2; e = ez((t - t2) / .9) * (1 - ez((t - tj) / .8)); two = e > .02 or t2 < t < tj + .8
        if at_("s09", "الْمُشَدَّد") - .2 < t < t2 + .5: say(fg, "bb", 960, 470, win(t, at_("s09", "الْمُشَدَّد") - .2, t2, .4, .15), GOLD)
        if t2 < t < tj + 1.: k = win(t, t2, tj + .45, .35, .35); s = 260 * e; say(fg, "b0", 960 + s, 470, k, CREAM); say(fg, "b1", 960 - s, 470, k, GOLD)
        t > tj + .4 and say(fg, "bb", 960, 470, win(t, tj + .45, z, .4, .4), GOLD); W_("l0", 1220, 716, ta, tj - .1); W_("mut", 700, 716, tb, tj - .1, GOLD)
        for i, (k, _, y, w) in enumerate(PRE): q = at_("s10", w) - .05; q - .1 < t < r1 and say(fg, k, 600, y, win(t, q, (at_("s10", PRE[i + 1][3]) - .25) if i < 3 else end("s10") + .5, .3, .3), MINT)
        q = at_("q3", "لَفْظ", "x"); q < t < T15 + 1 and say(fg, "lam", 600, 122, win(t, q, T15 + .1, .4, .3), MINT)
        F_ = [r1 - NAS[1] + x for x in (.97, 3.2, 4.0, 4.95)] + [S["q1"] - .1]; F_[1:1] = []
        for i in range(4): W_(f"f{i}", 600, 822, F_[i], (F_[i + 1] - .25) if i < 3 else F_[4], MINT, .35, 1., .2)
        if T12 + D12 - .6 < t < TQ + .6:
            z, cx, cy = rcam(t); f = at(*cam(z, cx, cy)); fin = 1 - ez((t - TQ + .1) / .5); fin *= 1 - ez((t - TM + .15) / .4) * (1 - ez((t - TB - DB + .5) / .5))
            # what «abjad» is: four letters come together in a word, the word goes under its lamp
            ta0, tj0, tg0 = at_("s11", "حُرُوف") - .1, at_("s11", "جُمِعَت") - .1, TC[0] - .55; j_ = ez((t - tj0) / 1.3); wd = ez((t - tj0 - .95) / .4); gone = t > TC[0] + .15
            for i in range(4): j_ < 1 and say(fg, f"a{i}", 960 + (390 - 260 * i) * (1 - j_) + (105 - 70 * i) * j_, 800, ez((t - ta0 - .14 * i) / .4) * (1 - wd), GOLD, 1.7)
            if wd > 0 and not gone: e = ez((t - tg0) / .7); X1, Y1 = f(XC[0], 648.6); say(fg, "co0", 960 + (X1 - 960) * e, 800 + (Y1 - 800) * e - 40 * math.sin(math.pi * e), wd, GOLD, 1.9 + (1.18 - 1.9) * e)
            W_("jam", 960, 975, tj0 + .2, S["s12"] - .1)
            for i in range(4):
                hot = lambda q: ez((t - q + .1) / .35)
                X, Y = f(XC[i], 648.6); k = (hot(TC[i]) if i else float(gone)) * (1 if i < 3 else 1 - ez((t - S["s13"]) / .5)) * fin * ez((1800 - X) / 60); X < W and say(fg, f"co{i}", X, Y, k, GOLD, z / 1.75 * 1.18, cl((t - TC[i] + .1) / .5) if i else 1.)
                for p, T_, y in (("ea", TE, 418.), ("we", TW_, 844.)): X, Y = f(XL[i], y); say(fg, f"{p}{i}", X, Y, hot(T_[i]) * fin, GOLD, .66, cl((t - T_[i] + .1) / .5))
        z = TB - .1; W_("ma", 1560, 120, tea, z, GOLD, .7, 1.3); W_("mas", 1560, 268, at_("s12m", "أَهْل") - .1, z); W_("mg", 420, 120, twe, z, GOLD, .7, 1.3); W_("mgs", 420, 268, at_("s12m", "أَهْل", nth=2) - .1, z)
        if TM + 1 < t < TB + 1: [W_(k, *LANDS.p(lo, la), at_("s12m", w) - .1, z, CREAM, .5, .9) for k, lo, la, w in (("sham", 39.0, 33.1, "كَالشَّام"), ("iraq", 44.4, 29.6, "وَالْعِرَاق"), ("magh", -3.6, 31.6, "الْمَغْرِب"), ("anda", -4.1, 40.0, "وَالأَنْدَلُس"))]
        z = TQ - .1; W_("ma", 545, 487, tma, z); W_("mg", 545, 622, tmg, z); W_("sh", 1530, 800, tsh, z, GOLD); W_("jz", 1530, 940, tjz, z, GOLD)
        [L.think(fg, st, 221, t, 600) for st in QQ]
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 11. the sounds of things, softly; every place its own surroundings
    sf = lambda q, n, v, tr=None: L.AU.append((q, f"audio/sfx/{n}.wav", str(v), tr))
    [sf(q + .2, "air", v) for q, v in ((T1, .5), (T5, .4), (T8, .4), (T10, .35), (T12, .5), (TF, .18), (TM, .4), (TB, .4), (TQ, .45), (T15, .45))]; sf(tp + .3, "leaves", .30); [sf(q + .5, "drop", .28) for q in (td, at_("s01", "فَكَم") - .3)]; [(sf(q + .3, "drop", .30), sf(q, "quill", .16, (0, .5))) for q in DOT]
    [sf(T4 + 1.9 + .5 * i, "stone", .07) for i in range(5)]; sf(T5 + 1.6, "page", .34); sf(t6("سَاكِنَة") - .3, "quill", .30, (0, .9)); [sf(q, "drop", .24) for q in (*mt[1:], tb)]; sf(tj + .45, "drop", .34); [sf(q - .05, "flame", .20) for q in (*TC, *TE, *TW_, tea, twe)]; [sf(TF + .3 + .5 * i, f"step{i % 4 + 1}", .10) for i in range(4)]
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); L.AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    bed("water", .65, D - .3, T1 + 1.7); bed("night", .75, T1 + 1.5, T5 + 1.6, 5.); bed("wind", .16, T5 + 1.4, T8 + 1.7, 6.); bed("water", .34, T8 + 1.5, T10 + 1.5, 9.); bed("night", .35, T8 + 1.5, T10 + 1.5, 20.); bed("wind", .13, T10 + 1.4, T12 + 2.2, 3.)
    bed("night", 1.0, T12 + 2., TM + 1.6, 11.); bed("water", .30, TM + 1.4, TB + 1.6, 5.); bed("night", 1.0, TB + 1.4, TQ + 2.2, 14.); bed("birds", .20, TQ + 2., T15 + 1.8, 14.); bed("water", .42, T15 + 1.6, L.t - .3, 12.); bed("birds", .30, T15 + 1.6, L.t - .3, 4.); L.sound(T15 + 2.4, "bird", "0.5"); sf(T15 + 1.6, "wings", .28); L.sound(fa, "chime", "0.22"); L.sound(tj + .6, "chime", "0.22")
    # ---- 12. the closing
    O = [at_("s15", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def nums(out, t, k, u):
        def f(c, d): [(say(c, n, MX + x, MY - 40 + d, 1., GOLD), say(c, m, MX + x, MY + 118 + d, 1., CREAM, .8)) for n, m, x in (("n29", "man", 270), ("n28", "mak", -270))]
        fade(out, k, f, 24.)
    def ends(out, t, k, u):
        def f(c, d): [(I.glow(c, MX + x, MY + d, 230, GOLD, .3 * ez((u - q) / .6)), tablet(c, MX + x, MY + 160 + d, 320, r, cc, 1e6, 1., 1., 0., 1.)) for r, cc, x, q in ((0, 0, 270, .8), (3, 5, -270, 2.9))]
        fade(out, k, f, 24.)
    def states(out, t, k, u):
        def f(c, d):
            say(c, "m0", MX + 400, MY - 10 + d, 1., CREAM, 1.1); say(c, "m1", MX, MY - 10 + d, 1., GOLD, 1.1); [rings(c, MX, MY + 165 + d, 14 + 110 * ((u / 2.4 + i / 3) % 1), 1, .9 * math.sin(math.pi * ((u / 2.4 + i / 3) % 1)), 0, GOLD) for i in range(3)]; a = ink(E, J["baa"]); w = np.clip((np.arange(a.shape[1]) - a.shape[1] * .16) / 2 + .5, 0, 1)[None].astype(F); arr(c, a * w, MX - 400, MY - 5 + d, .46, CREAM); arr(c, a * (1 - w), MX - 400, MY - 5 + d, .46, GOLD)
        fade(out, k, f, 24.)
    def double(out, t, k, u):
        def f(c, d): e = ez((u - 2.4) / .9); q = ez((u - 2.9) / .4); s = 240 * (1 - e); say(c, "b0", MX + s, MY + d, 1 - q, CREAM); say(c, "b1", MX - s, MY + d, 1 - q, GOLD); q > .01 and (I.glow(c, MX, MY + d, 260, GOLD, .3 * q), say(c, "bb", MX, MY + d, q, GOLD))
        fade(out, k, f, 24.)
    closing(L, "s15", [(p.replace("،", "<q>،</q>"), q) for p, q in zip(L.steps["s15"]["points"], O)], [nums, ends, states, double], at_("s15", "بَارَكَ") - .3, at_("s15", "أَحْسَنْتَ"), size=62); return _quieter(L)
# everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays
def _quieter(L, q=.4):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * (.6 if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
