"""U5.L6 al-iqlab as one uninterrupted take. Times come from the narration words (align.json) and the quran.com segments."""
import json, math, numpy as np
AL = json.load(open("align.json")); D = {s["id"].split("-")[0]: s["id"] for s in json.load(open("U5.L6.json"))["steps"]}
Q = dict(w8=["نُودِيَ", "أَنۢ", "بُورِكَ"], w33=["قَالَ", "يَٰٓـَٔادَمُ", "أَنۢبِئۡهُم", "بِأَسۡمَآئِهِمۡۖ"], w61=["وَأَنَّ", "ٱللَّهَ", "سَمِيعُۢ", "بَصِيرٞ"], w38=["جَزَآءَۢ", "بِمَا", "كَسَبَا"])
SEG = dict(w8=(5.39, 9.335, [(5.39, 6.85), (6.86, 7.94), (7.95, 9.33)]), w33=(.85, 12.8, [(.85, 1.76), (1.77, 5.01), (5.02, 7.86), (7.87, 12.5)]),
           w61=(16.22, 24.5, [(16.22, 17.96), (17.97, 19.40), (19.41, 22.01), (22.02, 24.10)]), w38=(10.69, 16.87, [(10.69, 14.10), (14.11, 15.15), (15.16, 16.87)]))
def setup(E):
    Tx, Im, Sh, Plate, Track, GOLD, CREAM, DIMC = E.Tx, E.Im, E.Sh, E.Plate, E.Track, E.GOLD, E.CREAM, E.DIMC
    J = []; seen = {}
    def job(html, size, lh=1.5):
        k = (html, size)
        if k not in seen: seen[k] = f"j{len(J)}"; J.append(dict(id=seen[k], html=html, size=size, lh=lh))
        return seen[k]
    tx = lambda h, size, x, y, col=CREAM, **k: Tx(job(h, size, k.pop("lh", 1.5)), x, y, col, **k)
    ws = lambda w: " ".join(f"<w>{x}</w>" for x in w)
    dur = lambda s, k="n": AL[f"orus-{D[s]}-{k}"]["dur"]; at = lambda s, i, k="n": n0[s] + AL[f"orus-{D[s]}-{k}"]["words"][i][1]
    AU = []; n0 = {}; S = {}; r = {}; an = {}; t = 0.
    def nar(s, lead=.45, tail=.6):
        nonlocal t
        S[s] = t; n0[s] = t + lead; AU.append((n0[s], f"audio/orus-{D[s]}-n.wav", "voice", None)); t = n0[s] + dur(s) + tail
    def verse(s, key, f):
        nonlocal t
        a, b, sg = SEG[key]; r[s] = t; AU.append((t, f"audio/husary-{f}.mp3", "voice", (a - .03, b))); t += b - a + .8
    def quiz(s):
        nonlocal t
        an[s] = t + 2.6; AU.append((an[s], "audio/chime.wav", "0.8", None)); AU.append((an[s] + .3, f"audio/orus-{D[s]}-x.wav", "voice", None)); t = an[s] + .3 + dur(s, "x") + .5
    nar("s01", 1.6); nar("s02"); nar("s03"); nar("s04", tail=1.0); nar("s05"); verse("s05", "w8", "027008"); nar("s06"); verse("s06", "w33", "002033"); nar("s07"); verse("s07", "w61", "022061")
    nar("s08"); nar("s09", tail=0); quiz("s09"); nar("s10"); nar("s11"); nar("s12"); nar("s13"); verse("s13", "w38", "005038"); nar("s14", tail=0); quiz("s14"); nar("s15", tail=2.6); TOTAL = t
    M, B, C, R, O = [], [], [], [], []
    G = 330; TR = {}
    for k in "MBCRO": TR[k] = Track.__new__(Track)
    MM, BB, CC, RR, OO = (TR[k] for k in "MBCRO")
    pl = lambda *i: Plate(*i)
    # 1 moon -> nun -> title
    M += [(0, 0, pl(Sh(E.moon(960, 330, 125), GOLD))), (at("s01", 4) - .5, 1.6, pl(tx("ن", 430, 960, 400, GOLD))), (at("s01", 13) + .2, 1.2, pl(tx("نۡ", 430, 960, 400, GOLD))),
          (at("s01", 17) - .5, 1.3, pl(tx("الْقَلْبُ", 280, 960, 400, GOLD))), (at("s01", 19) - .75, 1.3, pl(tx("الإِقْلَابُ", 300, 960, 400, GOLD)))]
    # 2 chrysalis -> butterfly -> nun beside ba -> mim
    a = at("s02", 6)
    M += [(at("s02", 1) - .55, 1.35, pl(Im("chrys", 960, 420, 620))), (at("s02", 2) + .05, 1.35, pl(Im("butterfly", 960, 420, 860, flap=at("s02", 2) + 1.45))), (a, 1.35, pl(tx("نۡ", G, 1190, 420, GOLD)))]
    B += [(at("s02", 12) - .6, 1.1, pl(tx("ب", G, 730, 420)), MM)]
    M += [(at("s02", 14) - .55, 1.2, pl(tx("م", G, 1190, 420, GOLD)))]
    C += [(at("s02", 15) - .1, 1.1, pl(tx("مُخْفَاةٌ بِغُنَّةٍ", 110, 960, 800)), MM)]
    # 3 ba, one word, two words
    M += [(S["s03"] + .2, 1.5, pl(tx("ب", 520, 960, 380, GOLD)))]; B += [(S["s03"] + .2, 1.5, None, MM)]; C += [(S["s03"] + .2, 1.5, None, MM)]
    one, two = at("s03", 10) - .5, at("s03", 12) - .55
    M += [(one, 1.1, pl(tx("أَنۢبِئۡهُم", 260, 960, 400, GOLD))), (two, 1.2, pl(tx("أَنۢ", 260, 1210, 400, GOLD), tx("بُورِكَ", 260, 760, 400)))]
    # 4 the transformation
    M += [(S["s04"] - .1, 1.0, pl(tx("نۡ", 420, 1240, 390, GOLD)))]; B += [(S["s04"] - .1, 1.0, pl(tx("ب", 420, 700, 390)), MM)]
    m4 = at("s04", 2) - .25; M += [(m4, 1.35, pl(tx("م", 420, 1240, 390, GOLD)))]
    C += [(at("s04", 4) - .3, 1.2, pl(tx("بِغُنَّةٍ", 130, 960, 815)), MM)]
    M += [(at("s04", 8) - .3, 1.1, pl(tx("م", 420, 1090, 390, GOLD)))]; B += [(at("s04", 8) - .3, 1.1, pl(tx("ب", 420, 790, 390)))]
    # 5-7 verses with the reciter
    def vline(key, s, size):
        a_, b_, sg = SEG[key]; return tx(ws(Q[key]), size, 610, 500, words=[(r[s] + x - a_, r[s] + y - a_) for x, y in sg], lh=1.6)
    def gbar(v, wi, s, key, g0, g1, frac):
        a_ = SEG[key][0]
        def f(t):
            A, m = E.tp(v.id); x, y, w, h = m["words"][wi]; X = v.x - m["w"] / 2; x1 = X + x + w * frac[1]; x0 = X + x + w * frac[0]; u = E.cl((t - (r[s] + g0 - a_)) / (g1 - g0)); L = np.zeros((40, int(w) + 60), np.float32)
            if u > .02: xb = int(30 + (x1 - x0)); cv = E.cv2; cv.line(L, (int(xb - u * (x1 - x0)), 20), (xb, 20), 1., 11, cv.LINE_AA)
            return L, (x0 - 30, 500 + 135)
        return Sh(f, GOLD)
    rec = pl(Im("reciter", 1545, 735, 690, breathe=.006)); v8, v33, v61, v38 = vline("w8", "s05", 196), vline("w33", "s06", 120), vline("w61", "s07", 152), vline("w38", "s13", 196)
    M += [(at("s05", 6) - .6, 1.4, pl(v8, gbar(v8, 1, "s05", "w8", 7.2, 7.95, (0, 1))))]
    R += [(S["s05"] - .05, 1.7, rec, BB)]; B += [(S["s05"] - .05, 1.7, None, RR)]; C += [(S["s05"] - .05, 1.7, None, RR)]
    M += [(S["s06"] - .3, 1.4, pl(v33, gbar(v33, 2, "s06", "w33", 5.45, 6.6, (.3, 1)))), (S["s07"] - .3, 1.4, pl(v61, gbar(v61, 2, "s07", "w61", 20.95, 22.0, (0, .55))))]
    # 8 the sign: sukun -> small mim ; second damma -> small mim
    M += [(S["s08"] - .3, 1.5, pl(tx("نۡ", 400, 1240, 390, GOLD)))]; R += [(S["s08"] - .3, 1.5, pl(tx("عٞ", 400, 690, 390)))]
    s1, s2 = at("s08", 4) - .2, at("s08", 12) - .2
    M += [(s1, 1.5, pl(tx("نۢ", 400, 1240, 390, GOLD)))]; R += [(s2, 1.5, pl(tx("عُۢ", 400, 690, 390, lit=s2 + 1.2)))]
    C += [(at("s08", 9) - .5, 1.1, pl(tx("بَدَلَ السُّكُونِ", 92, 1240, 835)), MM), (at("s08", 14) - .5, 1.1, pl(tx("بَدَلَ السُّكُونِ", 92, 1240, 835), tx("بَدَلَ الْحَرَكَةِ الثَّانِيَةِ", 92, 690, 835)))]
    # 9 quiz on the sign
    q = S["s09"] - .1; A_ = an["s09"]; C += [(q, 1.3, pl(tx("مَا عَلَامَةُ الْقَلْبِ<q>؟</q>", 120, 960, 210)))]
    M += [(q, 1.3, pl(tx("نۡ", 330, 1430, 520)))]; R += [(q, 1.3, pl(tx("نۢ", 330, 960, 520)))]; O += [(q, 1.3, pl(tx("نّ", 330, 490, 520)), RR)]
    R += [(A_, 1.2, pl(tx("نۢ", 430, 960, 520, GOLD)))]; M += [(A_, 1.2, None, RR)]; O += [(A_, 1.2, None, RR)]
    # 10-11 lips
    q = S["s10"] - .2; M += [(q + .1, 1.4, pl(Im("lipsgap", 960, 400, 780)), RR)]; R += [(q + .1, 1.4, None, MM)]; C += [(q + .1, 1.4, None, MM)]
    M += [(at("s10", 6) - .3, 1.1, pl(Im("lips", 960, 400, 780)))]
    B += [(at("s10", 11) - .7, 1.1, pl(Im("lipsgap", 1330, 800, 270, al=.75), tx("مُجَافَاةٌ", 84, 1040, 800)), MM)]; O += [(at("s10", 13) - .7, 1.1, pl(Im("lipshard", 720, 800, 270, al=.75), tx("كَزٌّ", 84, 490, 800)), MM)]
    q = S["s11"]; B += [(q, 1.2, None, MM)]; O += [(q, 1.2, None, MM)]
    gap0, gap1 = at("s11", 4) - .3, at("s11", 14) - .1
    M += [(gap0, 1.0, pl(Im("lipsgap", 960, 420, 980)))]; C += [(at("s11", 5) - .1, 1.0, pl(tx("فُرْجَةٌ", 130, 960, 800, E.RED)), MM)]
    M += [(gap1, 1.1, pl(Im("lips", 960, 420, 980)))]; C += [(gap1, 1.1, None, MM)]
    # 12 four levels
    q = S["s12"] - .1; hi = at("s12", 6); wd = [860, 650, 440, 250]; ty = [260, 390, 520, 650]
    M += [(q, 1.5, pl(Sh(E.bars(1240, 195, wd, 130, 46, None, 1, hi), GOLD)))]; C += [(q + .2, 1.5, pl(*[tx(n, 96, 1430, y, GOLD if i == 1 else CREAM) for i, (n, y) in enumerate(zip(("أَكْمَلُ", "كَامِلَةٌ", "نَاقِصَةٌ", "أَنْقَصُ"), ty))]), MM)]
    # 13 verse 5:38
    q = S["s13"] - .15; R += [(q, 1.7, rec, CC)]; C += [(q, 1.7, None, RR)]; M += [(at("s13", 5) - .7, 1.5, pl(v38, gbar(v38, 0, "s13", "w38", 12.9, 14.1, (0, .45))))]
    # 14 quiz
    q = S["s14"] - .2; A_ = an["s14"]; R += [(q, 1.4, pl(tx("فِي أَيِّ مِثَالٍ قَلْبٌ<q>؟</q>", 120, 960, 210)))]
    M += [(q, 1.4, pl(tx("مِن مَّالٖ", 150, 1450, 520)))]; O += [(q, 1.4, pl(tx("مِّنۡ خَيۡرٖ", 150, 960, 520)), MM)]; B += [(q, 1.4, pl(tx("مِنۢ بَعۡدِ", 150, 470, 520)), MM)]
    B += [(A_, 1.3, pl(tx("مِنۢ بَعۡدِ", 280, 960, 540, GOLD)))]; M += [(A_, 1.3, None, BB)]; O += [(A_, 1.3, None, BB)]
    # 15 summary and back to the moon
    q = S["s15"] - .1; M += [(q, 1.4, pl(tx("أَحْسَنْتَ", 260, 960, 410, GOLD)), BB)]; B += [(q, 1.4, None, MM)]; R += [(q, 1.4, None, MM)]
    q = at("s15", 7) - .2; M += [(q, 1.3, pl(tx("نۡ", G, 1190, 410, GOLD)))]; B += [(q, 1.3, pl(tx("ب", G, 730, 410)), MM)]; M += [(at("s15", 13) - .5, 1.2, pl(tx("م", G, 1190, 410, GOLD)))]
    q = at("s15", 16) - .4; M += [(q, 1.3, pl(tx("نۢ", 430, 960, 410, GOLD)))]; B += [(q, 1.3, None, MM)]
    M += [(at("s15", 19) - .5, 1.3, pl(Im("lips", 960, 410, 820))), (at("s15", 23) - .4, 1.3, pl(Sh(E.bars(1390, 345, [860], 130, 60, None), GOLD)))]
    M += [(at("s15", 27) - .1, 1.8, pl(tx("ن", 430, 960, 400, GOLD))), (TOTAL - 4.2, 1.8, pl(Sh(E.moon(960, 330, 125), GOLD)))]
    for k, L in zip("MBCRO", (M, B, C, R, O)): Track.__init__(TR[k], k, *L)
    BG = [(0, "mosque"), (S["s02"] - .4, "garden"), (S["s03"] - .2, "page"), (S["s04"] - .4, "waves"), (S["s05"] - .4, "hall"), (S["s08"] - .5, "page"), (S["s09"] - .4, "arches"), (S["s10"] - .4, "waves"), (S["s12"] - .4, "levels"), (S["s13"] - .4, "hall"), (S["s14"] - .4, "arches"), (S["s15"] - .3, "garden"), (at("s15", 27) - .4, "mosque")]
    # voice ribbon driven by the real loudness of the recitation; light through the gap of the lips; ripples at the transformation
    env = {}
    def load(f):
        import subprocess
        if f not in env:
            x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); e = np.sqrt(np.convolve(x * x, np.ones(800) / 800, "same")); env[f] = e / np.percentile(e, 97)
        return env[f]
    V = [(r["s05"], "w8", "027008", v8), (r["s06"], "w33", "002033", v33), (r["s07"], "w61", "022061", v61), (r["s13"], "w38", "005038", v38)]
    cv2 = E.cv2
    def ribbon(fg, t):
        for t0, k, f, v in V:
            a_, b_, _ = SEG[k]; T1 = t0 + b_ - a_
            if t0 - .3 < t < T1 + .4:
                e = load(f"audio/husary-{f}.mp3"); lv = float(np.clip(e[min(len(e) - 1, int((t - t0 + a_) * 8000))], 0, 1.2)) if t0 <= t <= T1 else 0.; g = E.ez((t - t0 + .3) / .6) * (1 - E.ez((t - T1) / .4)); xe = v.x + E.tp(v.id)[1]["w"] / 2 - 40
                x = np.linspace(1512, 1512 - (1512 - xe) * g, 90); p = (1512 - x) / (1512 - xe); L = np.zeros((420, 700), np.float32); ox, oy = int(xe) - 60, 330
                for j, (am, w) in enumerate(((1., 7), (-.7, 4), (.45, 2))):
                    y = 637 - 137 * E.nez(p) + am * (6 + 46 * lv) * np.sin(p * 11 + t * 9 + j) * np.sin(math.pi * np.clip(p, 0, 1)); pts = (np.stack([x - ox, y - oy], 1) * 8).astype(np.int32); cv2.polylines(L, [pts], False, 1. - .3 * j, w, cv2.LINE_AA, 3)
                E.put(fg, np.dstack([L[..., None] * GOLD, L]) * .95, ox, oy)
    def ripple(fg, t):
        for t0, x, y in ((m4 + .75, 1240, 400), (s1 + .9, 1240, 300), (s2 + .9, 640, 260)):
            for j in range(3):
                u = (t - t0 - j * .22) / 1.3
                if 0 < u < 1:
                    L = np.zeros((900, 900), np.float32); cv2.circle(L, (450, 450), int(60 + 370 * E.ez(u * .5 + .5) * u), 1., max(1, int(6 * (1 - u))), cv2.LINE_AA); L *= .55 * (1 - u); E.put(fg, np.dstack([L[..., None] * GOLD, L]), x - 450, y - 450)
    RN = np.random.default_rng(3).random((26, 3))
    def leak(fg, t):
        g = E.ez((t - gap0 - .9) / .6) * (1 - E.ez((t - gap1) / .5))
        if g > .01:
            for j in range(26):
                p = (t * .5 + RN[j, 0]) % 1; an_ = (RN[j, 1] - .5) * 2.; x = 960 + (RN[j, 2] - .5) * 600; y = 428; x2, y2 = x + math.sin(an_) * 200 * p, y + (90 + 200 * p) * p; cv2.circle(fg, (int(x2), int(y2)), int(3 + 6 * (1 - p)), tuple(float(c) * g * (1 - p) for c in E.RED) + (g * (1 - p),), -1, cv2.LINE_AA)
    def count(fg, t):
        for s in ("s09", "s14"):
            t1 = an[s]; t0 = n0[s] + dur(s)
            if t0 < t < t1:
                for j in range(3):
                    u = E.cl((t - t0) / (t1 - t0) * 3 - j); R_ = 13 * (1 - E.ez(u)) * E.ez((t - t0) / .3)
                    if R_ > .5: cv2.circle(fg, (960 + (1 - j) * 60, 790), int(R_), tuple(float(c) for c in GOLD) + (1.,), -1, cv2.LINE_AA)
    # ambience and one soft swish per change of shape
    q0 = [(0, r["s05"] - .3, "night"), (S["s08"] - .5, r["s13"] - .3, "wind"), (S["s14"], TOTAL, "night")]
    for a, b, f in q0:
        x = a
        while x < b: L = min(44, b - x); AU.append((x, f"audio/{f}.wav", "0.8", (0, L))); x += L
    quiet = [(r[s] - .2, r[s] + SEG[k][1] - SEG[k][0] + .3) for s, k in (("s05", "w8"), ("s06", "w33"), ("s07", "w61"), ("s13", "w38"))]
    for k in M:
        if k[1] > 0 and not any(a < k[0] + k[1] and k[0] < b for a, b in quiet): AU.append((k[0], "audio/swish.wav", "0.5", None))
    return [TR[k] for k in "RMBOC"], [ribbon, ripple, leak, count], BG, TOTAL, AU, J
