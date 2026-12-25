"""U0.L3 «حُكْمُ التَّجْوِيدِ». Story in NOTES.md: a balance weighs the LETTER. Jali = the letter becomes another one and the beam falls; khafi = the letter stays, only the needle is out.
One way through painted places, no cut: harbour -> house of weights -> out of the window, three arches -> through an arch, the stairs -> up along them, the sea wall at dawn."""
import json, math, types, cv2, numpy as np, world as WD
from kit import Stage, ez, cl
from scenes import *
from scenes import F, _c
nz = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1).astype(F))
cl = lambda x, a=0., b=1.: max(a, min(b, x))   # the one of the engine takes no limits
from opening import opening
from recap import closing, CX as MX, CY as MY
BX, BY, BQ = 930, 1022, 1.05   # the balance in the house of weights
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "quay", (0, 0))]; s.stops = [dict(name="quay", kind="city", t0=0.)]; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0))); s.stops.append(dict(name=name, kind="land", t0=t))
    def visible(s, *a): return True
    def background(s, t): o = np.zeros((H, W, 3), F); s.scene(o, t); return o
    def front(s, out, t): pass
def keys(t, K, swing=.18):
    """a lean that goes from one value to the next one: K = [(second, value, how long)]; it swings a little when it arrives"""
    v = 0.
    for t0, a, d in K:
        if t > t0: u = t - t0; p = v; v = p + (a - p) * ez(u / d); u > d * .8 and (v := v + (a - p) * swing * math.exp(-1.9 * (u - d * .8)) * math.sin(5.2 * (u - d * .8)))
    return v
def smooth(t, K):
    v = K[0][1]
    for t0, a, d in K[1:]: v = v + (a - v) * ez((t - t0) / d)
    return v
win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
SX_ = (1920, 1648, 1374, 1101, 827, 555, 280, 0); SY_ = (790, 790, 693, 598, 501, 405, 309, 212)   # the seven steps, from the right: edges and height (SY_[i + 1])
def setup(E):
    L = Stage(E, drift=0.); at, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; V = L.world = Way(E, L); QM, CM = "<q>؟</q>", "<q>،</q>"
    # ---- 1. the clock
    VS = json.load(open("verse.json")); v1, v2 = VS["madd"], VS["nun"]
    D = opening(L, E, 0, moon=(960, 190)); L.nar("s01", D + .5, .9); L.nar("s02", 3.0, 1.3); L.nar("s03", 1.2, 3.2); L.nar("s04", 1.5, 1.6); L.nar("s05", 2.6, 1.5); r1 = L.recite("s05", v1["file"], v1["from"], v1["to"], 1.3)
    L.nar("s06", .9, 1.4); r2 = L.recite("s06", v2["file"], v2["from"], v2["to"], 1.5); L.quiz("s07", 2.6); L.nar("s08", 2.0, 1.3); L.nar("s09", .9, 2.2); L.nar("s10", 4.2, 1.0); L.nar("s11", 1.0, 2.2); L.quiz("s12", 2.0); L.nar("s13", 3.6, 1.0); L.nar("s14", .6, 2.4); L.nar("s15", 3.8, 2.0); L.nar("s16", 1.0, 4.2)
    T2, T10, T13, T15 = S["s02"] - .3, S["s10"] - .2, S["s13"] - .2, S["s15"] - .2; D2, D10, D13, D15 = 3.2, 4.2, 3.6, 3.8
    for q in ((T2, D2, "house"), (T10, D10, "doors"), (T13, D13, "stairs"), (T15, D15, "wall")): V.move(*q)
    # ---- 2. the words
    HD = lambda t, html, size, x, y, col=None, d=1.3: M.append((t, d, pl(tx(html, size, x, y, GOLD if col is None else col))))
    Q7, Q12 = L.steps["s07"], L.steps["s12"]; SAW = lambda s: s.replace("؛", CM).replace("،", CM).replace("؟", QM)
    M.append((0, 0, pl(L.moon(960, 190, 100)))); HD(at("s01", "مَوْضُوعُنَا") - .2, "حُكْمُ التَّجْوِيدِ", 170, 960, 170, GOLD); HD(T2 + .2, "اللَّحْنُ", 116, BX, 113, GOLD, 1.9)
    HD(S["s03"] + .3, "اللَّحْنُ الْجَلِيُّ", 106, BX, 108, CORAL); HD(S["s04"] + .4, "اللَّحْنُ الْخَفِيُّ", 106, 960, 108, AMBER)
    HD(S["s05"] + .4, "انْتَبِهْ لِلْمَدِّ", 124, 720, 390, GOLD, 1.5)
    v_1 = L.verse(v1["words"], 180, 720, 390, r1, v1["from"], v1["seg"], [("سُ<b>وٓ</b>ءَ ٱلۡعَذَابِ", *v1["focus"])] if 0 else [], until=S["s06"] + .5); M.append((r1 - 1.45, 1.25, pl(v_1)))
    HD(S["s06"] + .1, "انْتَبِهْ لِلنُّونِ", 124, 720, 390, GOLD, 1.3); v_2 = L.verse(v2["words"], 200, 720, 390, r2, v2["from"], v2["seg"], [], until=S["s07"] + .5); M.append((r2 - 1.35, 1.2, pl(v_2)))
    HD(S["s07"] + .3, SAW(Q7["question"]), 88, 900, 130, GOLD, 1.6); HD(S["s08"] + .2, "حُكْمُ الِالْتِزَامِ بِالتَّجْوِيدِ", 98, BX - 30, 105, GOLD); HD(S["s09"], "صِفَةٌ تُغَيِّرُ الْحَرْفَ", 98, BX, 105, GOLD)
    HD(T10 + .4, "الصِّفَاتُ التَّزْيِينِيَّةُ", 106, 960, 108, GOLD, 3.3); HD(S["s11"], "حُكْمُ اللَّحْنِ الْخَفِيِّ", 94, 960, 99, AMBER); HD(S["s12"] + .3, SAW(Q12["question"]), 80, 960, 105, GOLD, 1.5)
    HD(T13 + .5, "طَبَقَاتُ الصَّوْتِ", 130, 1270, 140, GOLD, 1.7); mz = at("s14", "وَفِي") - .3; HD(mz, "مَوَازِينُ الأَئِمَّةِ", 130, 1270, 140, GOLD, 1.3); HD(T15 + 2.5, "لُحُونُ الْعَرَبِ", 170, 960, 230, GOLD, 1.5)
    for k, h, s in (("a1", "لُغَةً: الْمَيْلُ عَنِ الصَّوَابِ", 88), ("a2", "اصْطِلَاحًا: الْخَطَأُ فِي تِلَاوَةِ الْقُرْآنِ", 80), ("a3", "جَلِيٌّ", 110), ("a4", "خَفِيٌّ", 110), ("b1", "يُخِلُّ بِالْمَعْنَى أَوْ بِالإِعْرَابِ", 84), ("w1", "فَكَثَّرَكُمۡ", 116), ("w2", "فَكَسَّرَكُمْ", 116),
        ("c1", "يُخِلُّ بِكَمَالِ صِفَاتِ اللَّفْظِ", 88), ("c2", "وَلَا يُخْرِجُهُ عَنْ حَيِّزِهِ", 88), ("c3", "كَتَرْكِ زِيَادَةِ الْمَدِّ", 88), ("c4", "أَوْ إِظْهَارِ النُّونِ فِي غَيْرِ مَوْضِعِهِ", 84), ("su", "سُورَةُ الْبَقَرَةِ", 76), ("d1", "مَخَارِجُ الْحُرُوفِ", 88), ("d2", "صِفَاتٌ تُغَيِّرُ الْحَرْفَ", 84), ("d3", "الِالْتِزَامُ بِهِمَا وَاجِبٌ", 92), ("d4", "وَالإِخْلَالُ بِهِمَا حَرَامٌ", 92),
        ("e1", "ٱلرَّحۡمَٰنُ", 100), ("e2", "عَسَىٰ", 100), ("e3", "ٱلطَّلَٰقُ", 100), ("e4", "ٱلتَّلَاقِ", 100), ("f1", "الإِخْلَالُ بِهَا لَحْنٌ خَفِيٌّ", 92), ("f2", "كَتَرْقِيقِ الرَّاءِ الْمَفْتُوحَةِ وَالْمَضْمُومَةِ", 84), ("f3", "وَعَدَمِ تَبْيِينِ الْهَمْسِ وَالتَّفَشِّي", 84),
        ("g1", "فِي التَّلَقِّي", 88), ("g2", "فِي التِّلَاوَةِ الْمُعْتَادَةِ", 88), ("g3", "كَذِبٌ فِي الرِّوَايَةِ", 64), ("g4", "مِنَ الْمُتْقِنِ الْعَالِمِ", 64), ("g5", "مِنْ عَامَّةِ الْمُسْلِمِينَ", 64), ("k1", "حَرَامٌ", 84), ("k2", "مَعِيبٌ", 84), ("k3", "تَرَكَ الأَكْمَلَ", 56), ("k4", "وَلَا شَيْءَ عَلَيْهِ", 56),
        ("m1", "مِنْ حَرْفٍ إِلَى حَرْفٍ: لَا مَانِعَ", 76), ("m2", "ضِمْنَ الْحَرْفِ: طَبَقَةٌ وَاحِدَةٌ", 76), ("m3", "تَغْيِيرُهَا يُقَطِّعُ الْحَرْفَ", 80), ("m4", "لِلْمُدُودِ وَالْغُنَّاتِ", 84), ("m5", "مَنْ قَدَّمَ الْحُكْمَ الْمُوسِيقِيَّ أَثِمَ", 72), ("z1", "الْقِرَاءَةُ بِالطَّبْعِ وَالسَّلِيقَةِ", 104)): lab(k, h, s)
    for st, q, z in (("s07", Q7, 55), ("s12", Q12, 47)): [lab(st + o["id"], SAW(o["text"]), z) for o in q["options"]]
    J = {k: L.job(h, 330) for k, h in dict(tha="ث", sin="س", hha="ح", kha="خ", sad="ص", taa="ط", ta="ت").items()}
    # ---- 3. what the balance weighs: right = the letter as it is, left = the letter as it is read
    fall = at("s03", "سِينًا") - .1; back = S["s04"] - 1.1; h1 = at("s08", "فَمَخَارِجُ") - .1; h2 = at("s08", "وَالصِّفَاتُ") - .2; wj = at("s08", "وَاجِبٌ") - .9; hr = at("s08", "حَرَامٌ") - .3; ta1 = at("s09", "حَتَّى") - .3; tb = at("s09", "تَفْخِيمُ") + .25; t9 = at("s09", "أَوْ") + .35; ta2 = at("s09", "طَاءً") - .3; end9 = S["s10"] - 1.2; hot7 = L.quizzes["s07"][1]
    PAIR = [(S["s03"] + 1.0, "tha"), (S["s08"] + .3, "hha"), (h2 + .5, "sin"), (S["s09"] + .1, "taa"), (tb, "ta")]   # the letter that is right, on both pans
    TURN = [(fall, back, "tha", "sin"), (S["s07"] + 1.6, S["s08"] - .2, "tha", "sin"), (h1 - .65, h2 - .35, "hha", "kha"), (at("s08", "تَغْيِيرُهَا") - .1, wj - .2, "sin", "sad"), (hr, S["s09"] - .5, "sin", "sad"), (ta1, t9, "taa", "ta"), (ta2, end9, "ta", "taa")]   # on the left it becomes another one, then it is put right
    PAIR.insert(1, (S["s07"] + .2, "tha")); m_on, m_off = at("s02", "الْمَيْلُ") - .3, at("s02", "وَهُوَ") - .5
    TH = [(m_on, .15, 1.2), (m_off + .5, 0., 1.1)]; ND = []
    for a, b, *_ in TURN: TH += [(a + (hot7 - a if a == TURN[1][0] else 0) + .25, -.19, .9), (b + .1, 0., .9)]
    TH.sort(); nd4 = at("s04", "بِكَمَالِ") - .5; KH = [(nd4, -.13, 1.6), (S["s05"] + .1, 0., 1.2)]
    TURN[1] = (hot7, *TURN[1][1:])
    def lean(t): return keys(t, TH) + .004 * math.sin(t * 1.1)
    def cur(t):
        i = [j for j, q in enumerate(PAIR) if t > q[0]]; return (PAIR[i[-1]][1], ez((t - PAIR[i[-1]][0]) / .6), PAIR[i[-2]][1] if len(i) > 1 else None) if i else (None, 0., None)
    def pans(t):
        a, u, p = cur(t); gone = 1 - ez((t - end9 - .4) / .7); wq = win(t, m_on - .2, m_off, .1, .6)
        def right(o, x, y, q):
            if t < m_off + 1.2:
                f = ez((t - m_on + .7) / .9); g = ez((t - m_off) / .9); f *= 1 - g
                f > .98 and weight(o, x, y, 74 * q)
            if a: tile(o, x, y, 122 * q, "green", J[p] if p else J[a], gone * (u if p is None else 1.), "green", J[a], u if p else 0.)
        def left(o, x, y, q):
            if not a: return
            for s0, s1, k0, k1 in TURN:
                e = ez((t - s0) / .8) * (1 - ez((t - s1) / .7))
                if e > .001: tile(o, x, y, 122 * q, "green", J[k0], gone, "coral", J[k1], e); return
            tile(o, x, y, 122 * q, "green", J[p] if p else J[a], gone * (u if p is None else 1.), "green", J[a], u if p else 0.)
        return left, right
    # ---- 4. the house of weights
    Z0, Z1 = S["s04"] + .5, S["s05"] + .3; ZM = 3.45; PV = pivot(BY, BQ)
    def camera(t): u = ez((t - Z0) / 2.4) * (1 - ez((t - Z1) / 1.9)); return math.exp(math.log(ZM) * u), BX + (960 - BX) * u, PV + (905 - PV) * u, u
    out5, in7 = S["s05"] + .2, S["s07"] + .3; WD_ = 250 * BQ
    def spot(t): """the balance: x, foot, size. At the first question it stands aside"""; u = ez((t - in7) / .1) * (1 - ez((t - S["s08"] + .3) / 1.3)); return BX + (690 - BX) * u, BY, BQ + (.62 - BQ) * u
    def weights(o, t):
        """the balance and the shaykh, at any camera"""
        z, cx, cy, u = camera(t); X = lambda x: cx + (x - BX) * z; Y = lambda y: cy + (y - PV) * z; house(o, t, z, BX, PV, cx, cy); x, yb, q = spot(t); th = lean(t); l, r = pans(t); near = ez((t - Z0 - .8) / 1.4)
        kk = 1 - ez((t - out5 - .5) / .8) * (1 - ez((t - in7 - .5) / .9)); free = Z1 < t < in7 + 1.6; nd = keys(t, KH) if Z0 < t < in7 + 2 else 2.6 * th
        top = near if t < in7 else 1 - ez((t - in7 - 1.7) / .5); nd = cl(nd + .5, 0, 1.) - .5 if abs(nd) < .5 else math.copysign(.5, nd); cc = AMBER if Z0 < t < in7 else (CORAL if t > S["s03"] else GOLD)
        balance(o, X(x), Y(yb), q * z, th, l, r, None if free else nd, cc, kk, top)
        f = win(t, m_on - .7, m_off + 1.0, .01, .01)
        if f > 0:   # the odd weight goes from the cupboard to the pan and back
            a = ez((t - m_on + .7) / .9); b = ez((t - m_off) / .9)
            if a <= .98 or b > .02:
                p = a * (1 - b); hx = x + 344 * q * math.cos(th) - 44 * q * math.sin(th); hy = yb - 569 * q + 62 * q + 344 * q * math.sin(th) + 44 * q * math.cos(th) + 290 * q; weight(o, X(295 + (hx - 295) * p), Y(842 + (hy - 842) * p - 250 * math.sin(math.pi * p)), 74 * BQ * z)
        else: weight(o, X(295), Y(842), 74 * BQ * z)
        s_ = win(t, out5 + .8, in7 - .1, 1., .8)
        if s_ > .01:
            a = _c.get("rec")
            if a is None: a = matte(E.img("reciter"), .95, .95); f_ = 520 / a.shape[1]; a = _c["rec"] = cv2.resize(a, None, fx=f_, fy=f_, interpolation=cv2.INTER_AREA)
            def rec(c, d): shadow(c, 1540, 1010, 330, 34, .5); b = 1 + .004 * math.sin(t * 1.6); h, w = a.shape[:2]; stamp(c, cv2.warpAffine(a, F([[1, 0, 0], [0, b, h * (1 - b)]]), (w, h)), 1540, 1030 - h / 2)
            fade(o, s_, rec); g = max(win(t, r1 - .4, r1 + 4.4, 1., .6), win(t, r2 - .4, r2 + 3., 1., .6)); g > .01 and I.glow(o, 1440, 720, 230, GOLD, .30 * g * (1 + .1 * math.sin(t * 2))); L.probe("reciter", box=(1280, 1030 - a.shape[0], 1800, 1030))
        if free:   # the dial alone: from the balance to its place on the wall, then back on the small balance
            a = ez((t - Z1) / 1.9); b = ez((t - in7) / 1.6); xs, ys, qs = 690, pivot(BY, .62), 155; x0, y0, w0 = 960 + (720 - 960) * a, 905 + (885 - 905) * a, WD_ * ZM + (430 - WD_ * ZM) * a; dial(o, x0 + (xs - x0) * b, y0 + (ys - y0) * b, w0 + (qs - w0) * b, nd, AMBER); L.probe("dial", box=(x0 - w0 / 2, y0 - w0 * .53, x0 + w0 / 2, y0 + 12)) if b < .01 else None
        elif u < .02 or u > .98: L.probe("dial", box=(X(x) - WD_ * z * q / BQ / 2, Y(pivot(yb, q)) - WD_ * z * q / BQ * .53, X(x) + WD_ * z * q / BQ / 2, Y(pivot(yb, q))))
        w = win(t, wj + .5, hr - .3, .6, .5); w > .01 and I.glow(o, BX, 620, 520, GOLD, .16 * w)
    # ---- 5. the three arches
    AX = (1580, 960, 340); a1, a2, a3 = at("s11", "التَّلَقِّي") - .4, at("s11", "الْمُتْقِنِ") - .5, at("s11", "عَامَّةِ") - .5; ord_ = at("s11", "وَفِي") - .1; sh = at("s10", "فَالإِخْلَالُ") + .6; hot12 = L.quizzes["s12"][1]; Q12z = 2.6
    DK = [(sh, -.13, 1.5)]
    def camd(t): u = ez((t - S["s12"] - .1) / 1.8); return math.exp(math.log(Q12z) * u), 1580 + (1400 - 1580) * u, 640 + (872 - 640) * u, u
    def arches(c, t):
        z, bx, by, u = camd(t); lay(c, "l3b_doors", z, 1580, 640, bx - 1580, by - 640); X = lambda x: bx + (x - 1580) * z; Y = lambda y: by + (y - 640) * z; k = ez((t - T10 - 3.2) / .8) * (1 - ez((t - T13 + .5) / .6))
        for i, x in enumerate(AX):
            a = (a1, a2, a3)[i]; e = (ord_, a3, S["s12"])[i]; g = win(t, a, e, .7, .7)
            g > .01 and I.glow(c, X(x), Y(640), 260 * z, GOLD, .22 * g); k > .01 and -200 < X(x) < W + 200 and dial(c, X(x), Y(675), 250 * z, keys(t, DK) + .004 * math.sin(t + i), AMBER, k * (1 - u * (i != 0)))
            if u < .02 and k > .5: L.probe(f"dial{i}", box=(x - 125, 540, x + 125, 680))
        if u > .5 and i == 2: hh = ez((t - hot12) / .5) * (1 - ez((t - T13 + .4) / .4)); hh > .01 and I.glow(c, X(1580), Y(640), 520, CORAL, .10 * hh)
    # ---- 6. the stairs: a step = a letter, the height of the light = the height of the voice
    vo = at("s13", "يَنْتَقِلَ") - .2; one = at("s13", "أَمَّا") - .1; SEQ = (1, 2, 3, 4, 5, 4, 3, 2, 2); dv = (one - vo - .3) / len(SEQ); brk = at("s14", "تَغْيِيرَ") - .1; cutt = at("s14", "يُقَطِّعُهُ") - .2; mzn = at("s14", "مَوَازِينَ") - .4; mus = at("s14", "قَدَّمَ") - .3; F3 = 3
    def bar(o, i, a, b, k=1., col=GOLD, wave=0., split=0., t=0., hold=1.):
        """the light of one letter over step i, drawn from a to b (0 = where it begins, on the right; 1 = its end)"""
        x1, x0 = SX_[i] - 34, SX_[i + 1] + 34; y = SY_[i + 1] - 44; u = np.linspace(a, b, 90)
        if b - a < .02 or k < .01: return y
        yy = y - wave * 30 * np.sin(u * 2 * math.pi * 1.5 + t * 3.); I.glow(o, (x0 + x1) / 2, y, 150, col, .22 * k)
        for j in range(3):
            m = (u >= a + (b - a) * j / 3 - 1e-6) & (u <= a + (b - a) * (j + 1) / 3 + 1e-6); g = split * 11; xx = x1 - (x1 - x0) * u[m]; dy = (0, -30, 8)[j] * split; xx = np.clip(xx, xx.min() + g * (j < 2), xx.max() - g * (j > 0)); I.line_(o, F(np.stack([xx, yy[m] + dy], 1)), col, 13, .95 * k)
        return y
    def steps(o, t, dx=0., dy=0.):
        lay(o, "l3b_stairs", 1., 0, 0, dx, dy)
        if abs(dx) + abs(dy) > 1: return
        if vo - .2 < t < one + .8:
            for j, i in enumerate(SEQ):
                s = vo + dv * j; k = win(t, s, s + dv * 2.0, .05, .5)
                if k > .01: bar(o, i, 0., cl((t - s) / (dv * .82)), k)
            j = min(len(SEQ) - 1, int(max(0, (t - vo) / dv))); u = cl((t - vo - dv * j) / dv); i = SEQ[j]; n = SEQ[min(j + 1, len(SEQ) - 1)]; x1, x0 = SX_[i] - 34, SX_[i + 1] + 34; y = SY_[i + 1] - 44; f = cl(u / .82); k = win(t, vo - .1, one - .2, .3, .3)
            x = x1 - (x1 - x0) * f; g = ez((u - .82) / .18); nx, ny = SX_[n] - 34, SY_[n + 1] - 44; x, y = x + (nx - x) * g, y + (ny - y) * g - 40 * math.sin(math.pi * g); I.glow(o, x, y, 70, CREAM, .8 * k); I.put_e(o, x, y, 12, 12, CREAM, k)
        hd = one + .9
        if t > hd:
            e = ez((t - T15 + .5) / .5); b = ez((t - hd) / 1.8); w = win(t, brk + .2, mz - .1, 1.2, .7); s_ = win(t, cutt, mz, .8, .7); c = GOLD + (CORAL - GOLD) * max(.0, w)
            if t < mz + .9: bar(o, F3, 0., b, (1 - e) * (1 - ez((t - mz - .3) / .6)), c, w, s_, t)
            if t > mz + .5:   # the measure: the light goes to the mark and stops there
                k = (1 - e) * ez((t - mz - .5) / .6); L_ = .80; g = ez((t - mzn) / 1.6); over = win(t, mus + .5, at("s14", "أَثِمَ") + 1.1, 1.1, .8); y = bar(o, F3, 0., L_ * g, k); x1, x0 = SX_[F3] - 34, SX_[F3 + 1] + 34; xm = x1 - (x1 - x0) * L_
                over > .01 and I.line_(o, F(np.stack([np.linspace(xm, xm - 60 * over, 40), np.full(40, y)], 1)), CORAL, 13, .95 * k); [I.line_(o, F([[x, y - 30], [x, y + 30]]), CREAM, 5, .9 * k) for x in (x1 + 12, xm)]
                balance(o, 1778, SY_[1] + 4, .235, -.16 * over + .006 * math.sin(t), needle=-.42 * over + .01 * math.sin(t), col=CORAL, k=k)
    # ---- 7. the wall at dawn
    def wall(o, t, dx, dy):
        if "wallm" not in _c:   # while the camera moves, its floor flows into the green of the stairs
            a = img("l3b_wall"); st = img("l3b_stairs"); g = np.vstack([np.zeros((684, 1, 4), F), st[:, :6].mean(1, keepdims=True)]); b = np.vstack([a, np.repeat(a[-30:].mean((0, 1), keepdims=True), 760, 0).repeat(1920, 1)])[:1764]
            v = nz((np.arange(1764) - 1000) / 190)[:, None, None]; h = nz((np.arange(1920) - 1500) / 400)[None, :, None] * (np.arange(1764) >= 896)[:, None, None]; m = np.maximum(v, h); _c["wallm"] = (b * (1 - m) + g * m).astype(F)
        if abs(dx) < .01: lay(o, "l3b_wall")
        else:
            r = 1 - ez((t - T15 - D15 + 1.3) / 1.3); m_ = F([[1, 0, dx], [0, 1, dy]]); a = cv2.warpAffine(_c["wallm"], m_, (W, H), flags=cv2.INTER_LINEAR)
            if r < 1: a = a * r + cv2.warpAffine(img("l3b_wall"), m_, (W, H), flags=cv2.INTER_LINEAR) * (1 - r)
            o *= 1 - a[..., 3:]; o += a[..., :3]
        k = win(t, T15 + D15 + .02, S["s16"] - .1, .9, .8); k > .01 and dx == 0 and (balance(o, 960, 1012, .72, .006 * math.sin(t * .9), needle=.012 * math.sin(t * .9), k=k), L.probe("balance", box=(960 - 366 * .72, 1012 - 569 * .72 - 50, 960 + 366 * .72, 1012)))
    # ---- 8. everything, along the way
    a = img("l3b_sea"); _c["l3b_sea"] = np.vstack([a, np.repeat(a[-1:], 900, 0)])   # the water goes on below the picture
    Z7 = 9.2
    def plain(o, e, x, y, Z, fn, z0=1.):
        """a room with an opening, the camera e of the way into the opening at x, y"""
        c = clear(fn); z = math.exp(math.log(Z) * e); c = cv2.warpAffine(c, F([[z, 0, x + (960 - x) * e - z * x], [0, z, y + (540 - y) * e - z * y]]), (W, H)); o *= 1 - c[..., 3:]; o += c[..., :3]
    def into(o, t, u):
        z = math.exp(math.log(Z7) * u); py = 575; sky(o, t, 1560 + 900 * u, 190 - 300 * u, 58, 0., ez((t - at("s01", "مَوْضُوعُنَا") - .2) / 1.3))   # never two moons: the one of the lesson becomes the title first
        q = .32 ** (1 - u); r = np.zeros((H, W, 3), F); weights(r, t); f = lambda x, y: (960 * (1 - z) + z * x, py * (1 - z) + z * y); x0, y0 = f(826, 410); x1, y1 = f(1092, 748)
        s = warp(r, q, 960, 1022, 960, 744 + (1022 - 744) * u); x0, y0, x1, y1 = (int(np.clip(v, 0, m)) for v, m in ((x0, W), (y0, H), (x1, W), (y1, H))); o[y0:y1, x0:x1] = s[y0:y1, x0:x1]; lay(o, "l3b_quay", z, 960, py); u < .9 and [I.glow(o, *f(x, 525), 130 * z, GOLD, .10) for x in (700, 1216)]
    def scene(o, t):
        if t < T2 + D2:
            u = .035 * cl((t - D + 1) / (T2 - D + 1)); u = u + (1 - u) * ez((t - T2) / D2)
            if u < .9995: into(o, t, u); return
        if t < T10: weights(o, t); answers(o, t); return
        if t < T10 + D10:   # out of the window, over the sea, back through the middle arch
            v = t - T10; e1, e2 = ez(v / 2.1), 1 - ez((v - 1.9) / 2.3); g = ez((v - .3) / 3.); sky(o, t, 1690 + 60 * e1, 330 - 620 * e1, 44); lay(o, "l3b_sea", .7 + .3 * e1, 0, 0, 510 * (1 - e1), 54 + 6 * e1)
            if e1 < 1:
                z = math.exp(math.log(8.) * e1); mx, my = 1700, 482; bx, by = mx + (960 - mx) * e1 ** 1.6, my + (540 - my) * e1
                def fl(c): house(c, t, z, mx, my, bx, by, 1.); X = lambda x: bx + (x - mx) * z; Y = lambda y: by + (y - my) * z; l, r = pans(t); X(BX) > -900 * z and balance(c, X(BX), Y(BY), BQ * z, lean(t), l, r, cl(2.6 * lean(t), -.5, .5), CORAL)
                c = clear(fl); o *= 1 - c[..., 3:]; o += c[..., :3]
            if e2 < 1: plain(o, t and e2, 960, 660, 7.6, lambda c: arches(c, t))
            return
        if t < T13: sky(o, t, 600, -400); lay(o, "l3b_sea", 1., dy=60); arches(o, t); answers(o, t); return
        if t < T13 + D13:   # through the arch of the teacher
            v = t - T13; e = ez(v / 2.2); g = ez((v - .5) / 3.); sky(o, t, 1690, 150 - 500 * (1 - g), 54); lay(o, "l3b_sea", 1., dy=60 - 20 * g); steps(o, t, 0., 900 * (1 - g))
            if e < 1:
                z0, bx, by, _ = camd(t); z = z0 * math.exp(math.log(4.2) * e); px, py = bx + (960 - bx) * e, by + (540 - by) * e; c = clear(lambda c: lay(c, "l3b_doors", z, 1580, 650, px - 1580, py - 650 + 10 * z0 * (1 - e))); o *= 1 - c[..., 3:]; o += c[..., :3]
            return
        e = ez((t - T15) / D15)
        if e <= 0: sky(o, t, 1690, 150, 54); lay(o, "l3b_sea", 1., dy=40); steps(o, t); return
        sky(o, t, 1690 + 400 * e, 150 + 300 * e, 54, e); lay(o, "l3b_sea", 1., dy=40 + 20 * e + 50 * math.sin(math.pi * e), tone=1 + .08 * e); e < 1 and steps(o, t, 1920 * e, 684 * e); wall(o, t, -1920 * (1 - e), -684 * (1 - e))
    EN = dict(s07=S["s08"] - .2, s12=T13 - .3); AN = dict(s07=(1262, 476, 178, (346, 527, 708)), s12=(594, 616, 178, (604, 784, 964)))   # words inside the plate, with room (owner, 2026-12-25)
    def answers(o, t):
        for st, q in (("s07", Q7), ("s12", Q12)):
            x, w, h, ys = AN[st]; a, b = L.quizzes[st]; ri = "abc".index(q["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, y in enumerate(ys):
                k = win(t, n0[st] - .3 + .22 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); sign(o, x, y + dy, w, h, 0, k); hot > .004 and sign(o, x, y + dy, w, h, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 420, GOLD, .14 * hot * k)
                L.say(o, st + "abc"[i], x, y + (17 if st == "s07" else 20) + dy, k * (1 - .55 * hot * (i != ri)), CREAM)
    V.scene = scene
    # ---- 9. the words that uncover from the right
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=1.1, o=.4: L.say(fg, k, x, y, win(t, a, b, .4, o), c, wipe=cl((t - a) / d))
        W_("a1", BX, 236, m_on - .1, at("s02", "وَفِي") - .3); W_("a2", BX, 236, at("s02", "الِاصْطِلَاحِ") - .1, m_off - .2, d=1.8); q = at("s02", "جَلِيٌّ") - .2; W_("a3", 1180, 240, q, S["s03"] - .1, CORAL, .6); W_("a4", 680, 240, at("s02", "وَخَفِيّْ") - .1, S["s03"] - .1, AMBER, .6)
        W_("b1", BX, 236, at("s03", "فَيُخِلُّ") - .2, at("s03", "كَإِبْدَالِ") - .3, d=1.5); W_("w1", 1300, 245, at("s03", "كَإِبْدَالِ") + .1, S["s04"] - .1, GOLD, .8); W_("w2", 530, 262, fall + .2, back + .2, CORAL, .8)
        c = [at("s04", w) - .3 for w in ("بِكَمَالِ", "يُخْرِجَهُ", "كَتَرْكِ", "إِظْهَارِ")] + [S["s05"] - .1]; [W_(f"c{i + 1}", 960, 262, c[i], c[i + 1] - .4, d=1.3) for i in range(4)]
        W_("su", 720, 205, r1 - .6, in7 - .1, d=.8)
        W_("d1", BX, 236, h1 - .1, h2 - .5, d=.9) if t < h1 + 1.2 else L.say(fg, "d1", 600, 245, 0.); W_("e1", 1300, 245, h1 + 99, 0)
        W_("d2", BX, 236, h2 + .1, wj - .4, d=1.2); W_("d3", BX, 236, wj, at("s08", "وَالإِخْلَالُ") - .1, GOLD, 1.1); W_("d4", BX, 236, at("s08", "وَالإِخْلَالُ") + .3, S["s09"] - .1, CORAL, 1.2)
        W_("e3", 1300, 245, S["s09"] + .6, tb - .3, GOLD, .7); W_("e4", 1300, 245, tb + .3, T10 - .1, GOLD, .7)
        W_("f1", 960, 262, sh - .5, at("s10", "كَتَرْقِيقِ") - .4, AMBER, 1.3); W_("f2", 960, 262, at("s10", "كَتَرْقِيقِ") - .1, at("s10", "وَعَدَمِ") - .3, d=1.8); W_("f3", 960, 262, at("s10", "وَعَدَمِ") - .05, S["s11"] - .1, d=1.5)
        e = S["s12"] - .2; W_("g1", 1580, 225, a1, e, GOLD, .7); W_("g2", 650, 225, ord_ + .6, e, GOLD, 1.); W_("g3", 1580, 338, at("s11", "كَذِبٌ") - .3, e, CREAM, .9); W_("g4", 960, 338, a2, e, CREAM, .8); W_("g5", 340, 338, a3, e, CREAM, .8)
        for q_, x0, x1 in ((a1 + .2, 1720, 1440), (ord_ + .8, 1000, 300)): k = win(t, q_, e, .4, .4); u = ez((t - q_) / .8); k > .01 and u > .02 and cv2.line(fg, (x0, 286), (int(x0 + (x1 - x0) * u), 286), tuple(float(v) * k for v in GOLD) + (k,), 4, cv2.LINE_AA)
        W_("k1", 1580, 772, at("s11", "حَرَامٌ") - .3, e, CORAL, .6); W_("k2", 960, 772, at("s11", "مَعِيبٌ") + .4, e, AMBER, .6); W_("k3", 340, 742, at("s11", "تَرَكَ") - .2, e, CREAM, .7); W_("k4", 340, 819, at("s11", "وَلَا") - .1, e, CREAM, .7)
        W_("m1", 1290, 300, vo + .2, one - .2, d=1.6); W_("m2", 1290, 300, at("s13", "ضِمْنَ") - .1, brk - .2, d=1.5); W_("m3", 1290, 300, brk + .5, mz - .1, CORAL, 1.2); W_("m4", 1290, 300, mz + .9, mus - .1, d=1.); W_("m5", 1290, 300, mus + .3, T15 - .1, CORAL, 1.6)
        W_("z1", 960, 420, at("s15", "الْقِرَاءَةُ") - .2, S["s16"] - .1, CREAM, 1.6)
        L.think(fg, "s07", 222, t, 900); L.think(fg, "s12", 188, t, 960)
    L.QUIZ_IN = (.08, .30, .08, .07); L.over.append(over); [L.answers(st, [(AN[st][0], y, AN[st][1] // 2, AN[st][2] // 2) for y in AN[st][3]]) for st in AN]
    # ---- 10. the sounds of things, softly
    sf = lambda q, n, v, tr=None: L.AU.append((q, f"audio/sfx/{n}.wav", str(v), tr))
    [sf(T2 + .3 + .5 * i, f"step{i % 4 + 1}", .22) for i in range(5)]; [sf(q, "air", v) for q, v in ((Z0, .4), (Z1, .35), (T10 + .3, .5), (T13 + .3, .5), (T15 + .3, .5))]; [sf(a + .35, "stone", .22) for a, *_ in TURN]; [sf(b + .2, "latch", .12) for _, b, *_ in TURN]; sf(m_on + .2, "stone", .26); sf(m_off + .9, "stone", .20)
    [sf(q + .3, "slide", .12) for q, _ in PAIR]; [sf(vo + dv * j, "drop", .12) for j in range(len(SEQ))]; [sf(q, "flame", .24) for q in (a1, a2, a3, one + .9, mzn)]; sf(cutt, "stone", .16); sf(sh, "air", .18); sf(T10 + 1., "wind", .30); sf(T13 + 1.2, "wind", .22); sf(T15 + 1.6, "wings", .30); sf(T15 + 2.4, "leaves", .22)
    [L.sound(q, "bird", v) for q, v in ((D + .8, "0.6"), (T10 + 1.5, "0.5"), (T15 + 2.6, "0.8"), (S["s16"] + .8, "0.8"))]; L.sound(S["s08"] + .4, "chime", "0.22"); L.sound(wj + .6, "chime", "0.22")
    for a_, b_ in ((D, T2 + 1.), (T15 + 1., L.t - 1.)):
        while a_ < b_ - 1: L.AU.append((a_, "audio/birds.wav", "0.32", (10, min(44, 10 + b_ - a_)))); a_ += 34
    # ---- 11. the closing: every thing learned comes back as its object and becomes its sentence
    O = [at("s16", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]; IN = [q - .15 for q in O]; YB = MY + 200; xo = at("s16", "وَخَفِيٌّ") - IN[0] - .3
    def fell(out, t, k, u):
        def f(c, d): e = ez((u - 1.2) / .8) * (1 - ez((u - xo) / .7)); n = -.42 * e - .13 * ez((u - xo - .5) / .8); balance(c, MX, YB + d, .60, -.19 * e, lambda o, x, y, q: tile(o, x, y, 122 * q, "green", J["tha"], 1., "coral", J["sin"], e), lambda o, x, y, q: tile(o, x, y, 122 * q, "green", J["tha"]), n, CORAL if e > .3 else AMBER)
        fade(out, k, f, 24.)
    def level(out, t, k, u):
        def f(c, d): g = win(u, 3.4, 9., .6, .6); g > .01 and I.glow(c, MX, MY, 330, GOLD, .3 * g); balance(c, MX, YB + d, .60, .05 * math.exp(-1.2 * u) * math.sin(u * 4), *[lambda o, x, y, q: tile(o, x, y, 122 * q, "green", J["taa"])] * 2, .1 * math.exp(-1.2 * u) * math.sin(u * 4))
        fade(out, k, f, 24.)
    def three(out, t, k, u): fade(out, k, lambda c, d: [(I.glow(c, MX + s, MY + 20, 190, GOLD, .25 * win(u, .8 + 1.4 * i, 9., .5, .5)), dial(c, MX + s, MY + 95 + d, 300, -.13 * ez((u - .4) / .9), AMBER)) for i, s in enumerate((360, 0, -360))], 24.)
    def measure(out, t, k, u):
        def f(c, d):
            v = ez((u - .6) / 1.8); x1, xm = MX + 330, MX - 330; y = MY + d; I.glow(c, MX, y, 330, GOLD, .25 * v); v > .02 and I.line_(c, F(np.stack([np.linspace(x1, x1 + (xm - x1) * v, 60), np.full(60, y)], 1)), GOLD, 15, .95); [I.line_(c, F([[x, y - 42], [x, y + 42]]), GOLD, 7, .95) for x in (x1 + 14, xm - 14)]
        fade(out, k, f, 24.)
    closing(L, "s16", [(p.replace("،", CM), q) for p, q in zip(L.steps["s16"]["points"], O)], [fell, level, three, measure], at("s16", "بَارَكَ") - .3, at("s16", "أَحْسَنْتَ"), size=62); E.DUCK = 8.; return _quieter(L)
def clear(fn):
    """what fn paints, with its holes: painted once on black and once on white"""
    a, b = np.zeros((H, W, 3), F), np.ones((H, W, 3), F); fn(a); fn(b); return np.dstack([a, np.clip(1 - (b - a).mean(2), 0, 1)]).astype(F)
# the surroundings under the voice (owner, 2026-12-24): everything that is not voice at half; the bell of the right answer stays
def _quieter(L, q=.5):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q:.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
