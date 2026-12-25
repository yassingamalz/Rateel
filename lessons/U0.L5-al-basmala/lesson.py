"""U0.L5 «الْبَسْمَلَةُ وَأَحْكَامُهَا بَيْنَ السُّورَتَيْنِ». Story in NOTES.md: a boat with a lantern = the basmala.
One way, no cut: the shore -> the islands (each one a surah) -> at-Tawba, on foot -> its pavilion -> the open sea -> the long island (one surah, its beginning and its middle) -> the open sea -> dawn, two quays with their planks -> the boat goes on."""
import math, types, cv2, numpy as np
from kit import Stage, ez
from scenes import *
from scenes import F, _c
from opening import opening
from recap import closing
MX, MY = 960, 655
cl = lambda x, a=0., b=1.: max(a, min(b, x))
win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
MINT = F((.74, 1., .62))
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene(); the surroundings are ours"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "shore", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0)))
    def visible(s, *a): return True
    def background(s, t): o = np.zeros((H, W, 3), F); s.scene(o, t); return o
    def front(s, out, t): pass
def smooth(t, K):
    """K = [(0, value)] + [(second, value, how long)]: numbers or tuples"""
    v = np.asarray(K[0][1], float)
    for t0, a, d in K[1:]:
        if t > t0: v = v + (np.asarray(a, float) - v) * (ez((t - t0) / d) if d > 0 else 1.)
    return v
def clear(fn):
    """what fn paints, with its holes: painted once on black and once on white"""
    a, b = np.zeros((H, W, 3), F), np.ones((H, W, 3), F); fn(a); fn(b); return np.dstack([a, np.clip(1 - (b - a).mean(2), 0, 1)]).astype(F)
def over_(o, a, k=1.): o *= 1 - a[..., 3:] * k; o += a[..., :3] * k
def shifted(a, dx, dy=0.): return cv2.warpAffine(a, F([[1, 0, dx], [0, 1, dy]]), (W, H), flags=cv2.INTER_LINEAR)
def line(o, p, col=GOLD, w=9, k=1.):
    k > .01 and len(p) > 1 and I.line_(o, F(p), col, max(1, int(round(w))), k)
def way_(P, u):
    """the first part u (0..1) of a broken line"""
    P = np.asarray(P, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, s[-1] * u, 70); return np.stack([np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1])], 1)
def run(o, P, t, a, d, k=1., w=8, col=GOLD):
    """a light walks along P from second a in d seconds and leaves its line"""
    u = cl((t - a) / d)
    if u <= .01 or k < .01: return
    q = way_(P, u); line(o, q, col, w, .85 * k); u < 1 and I.glow(o, *q[-1], 70, CREAM, .7 * k)
def setup(E):
    L = Stage(E, drift=0.); at_, tx, pl, S, M, lab, n0, say = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0, L.say; V = L.world = Way(E, L); QM = "<q>؟</q>"; SAW = lambda s: s.replace("؟", QM).replace(":", "")
    # ---- 1. the clock (the cuts of al-Husary: cuts.py)
    BSM, TWB, FUS, IKH, FLQ = ("001001", .05, 4.25), ("009001", 1.20, 16.75), ("041047", .30, 3.45), ("112004", .10, 5.00), ("113001", .15, 4.45)
    D = opening(L, E, 0, moon=(960, 190)); L.nar("s01", D + .5, 1.4); r0 = L.recite("s01", *BSM, 1.3); L.nar("s02", 2.7, 1.5); L.nar("s03", .9, 1.5); r1 = L.recite("s03", *TWB, 1.4)
    L.nar("s05", 4.2, 1.2); L.nar("s06", .8, 1.6); L.nar("s07", 1., 1.4); r2 = L.recite("s07", *FUS, 1.6); L.quiz("s04", 2.6)   # no question comes right after its explanation (owner, 2026-12-25): at-Tawba after the middle of the surah, the pronoun after the four ways, the forbidden way after another question
    L.nar("b0", 3.3, 1.2); L.nar("b1", .7, 1.3); ra = L.recite("b1", *IKH, 1.); rb = L.recite("b1", *BSM, 1.); rc = L.recite("b1", *FLQ, 1.4); L.nar("b2", .7, 3.4); L.nar("b3", .8, 3.6); L.nar("b4", .9, 2.2); L.quiz("s08", 2.2); L.quiz("s12", 1.9); L.nar("s13", 3.4, 4.2)
    T1, T2, T3, T4, T5, T8, TB, T13 = S["s02"] - .1, at_("s02", "إِلَّا") - .35, S["s03"] + .5, S["s05"] - .3, S["s05"] + 2., S["s04"] - .2, S["b0"] - .2, S["s13"] - .2; QZ = S["s08"]; D1, D2, D3, D4, D5, D8, DB, D13 = 2.7, 2.5, 4.2, 2.5, 2.8, 2.4, 3.2, 3.2
    for q in ((T1, D1, "isles"), (T2, D2, "tawba"), (T3, D3, "pavilion"), (T4, D4, "sea1"), (T5, D5, "long"), (T8, D8, "sea2"), (TB, DB, "quays"), (T13, D13, "dawn")): V.move(*q)
    L.PLACES = [("shore", D), ("islands", T1 + 1.4), ("at-Tawba", T2 + 1.3), ("pavilion", T3 + 2.8), ("long island", T5 + 1.6), ("open sea", T8 + 1.4), ("quays", TB + 1.8), ("dawn", T13 + 1.8)]
    end = lambda st: n0[st] + L.dur(st); Q4, Q8, Q12 = L.steps["s04"], L.steps["s08"], L.steps["s12"]
    # ---- 2. the words above
    HD = lambda t, html, size, x, y, col=None, d=1.3: M.append((t, d, pl(tx(html, size, x, y, GOLD if col is None else col))))
    BA = "بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ".split(); SB = [(.05, .82), (.83, 1.52), (1.53, 2.79), (2.80, 4.24)]
    M.append((0, 0, pl(L.moon(960, 190, 100)))); HD(at_("s01", "الْبَسْمَلَة") - .3, "الْبَسْمَلَةُ وَأَحْكَامُهَا", 156, 960, 146)
    v0 = L.verse(BA, 130, 960, 330, r0, BSM[1], SB, until=T1 + .3); L.B += [(r0 - 1.3, 1.1, pl(v0), L.MM), (T1 + .3, .9, None, L.MM)]
    HD(T1 + .5, "فِي ابْتِدَاءِ كُلِّ سُورَةٍ", 124, 960, 106, GOLD, 1.7); HD(at_("s02", "إِلَّا") - .2, "إِلَّا سُورَةَ التَّوْبَةِ", 140, 960, 190); HD(T3 + 1., "أَوَّلُ سُورَةِ التَّوْبَةِ", 104, 640, 150, GOLD, 2.)
    ST = [(1.25, 4.83), (4.84, 5.22), (5.23, 6.49), (6.50, 9.83), (9.84, 10.29), (10.30, 11.71), (11.72, 14.01), (14.02, 14.41), (14.42, 16.60)]; a1, a2 = "بَرَآءَةٞ مِّنَ ٱللَّهِ وَرَسُولِهِۦٓ إِلَى".split(), "ٱلَّذِينَ عَٰهَدتُّم مِّنَ ٱلۡمُشۡرِكِينَ".split()
    va = L.verse(a1, 128, 630, 390, r1, TWB[1], ST[:5], until=T4 + .3); vb = L.verse(a2, 128, 630, 635, r1, TWB[1], ST[5:], until=T4 + .3); L.B += [(r1 - 1.2, 1.1, pl(va, vb), L.MM), (T4 + .3, .9, None, L.MM)]
    HD(S["s04"] + .4, SAW(Q4["question"]), 92, 960, 135, GOLD, 1.7); HD(T4 + .9, "أَوَّلُ السُّورَةِ وَوَسَطُهَا", 110, 960, 110, GOLD, 2.); HD(at_("s06", "الأَوْلَى") - .3, "الأَوْلَى أَلَّا تُبَسْمِلَ", 110, 960, 110); HD(at_("s07", "تَتَعَيَّن") - .1, "قَدْ تَتَعَيَّنُ الْبَسْمَلَةُ", 110, 960, 110)
    k0 = at_("s06", "الشَّيْطَان") - .7; L.B += [(k0, 1.2, pl(tx("ٱلشَّيۡطَٰنُ يَعِدُكُمُ ٱلۡفَقۡرَ", 124, 960, 395)), L.MM), (S["s07"] - .3, .9, None, L.MM)]
    dm, ha = at_("s07", "وَالضَّمِير") - .2, at_("s07", "كَالْهَاء") - r2 + FUS[1]; FU = "إِلَيۡهِ يُرَدُّ عِلۡمُ ٱلسَّاعَةِ"
    v2 = L.verse(FU.split(), 150, 960, 320, r2, FUS[1], [(.35, .91), (.92, 1.69), (1.70, 2.25), (2.26, 3.35)], [("<w><i>إِلَيۡ</i>هِ</w> <i><w>يُرَدُّ</w> <w>عِلۡمُ</w> <w>ٱلسَّاعَةِ</w></i>", ha, 3.35)], until=T8 + .3); L.B += [(dm, 1.2, pl(v2), L.MM), (T8 + .3, .9, None, L.MM)]
    q1, q2 = "آيَةٌ فِي وَسَطِ السُّورَةِ أَوَّلُهَا ضَمِيرٌ يَعُودُ عَلَى اللَّهِ", "مَا الَّذِي قَدْ يَتَعَيَّنُ؟"; assert q1 + ": " + q2 == Q8["question"]
    M.append((S["s08"] + .5, 1.7, pl(tx(q1, 88, 960, 95, GOLD), tx(SAW(q2), 88, 960, 215, GOLD)))); HD(TB + .7, "أَوْجُهُ الْبَسْمَلَةِ بَيْنَ السُّورَتَيْنِ", 104, 960, 112, GOLD, 2.2)
    HD(at_("b1", "قَطْع") - .3, "قَطْعُ الْجَمِيعِ", 116, 960, 106); HD(at_("b2", "الْوَقْف") - .4, "قَطْعٌ ثُمَّ وَصْلٌ", 116, 960, 106); HD(at_("b3", "وَصْل") - .3, "وَصْلُ الْجَمِيعِ", 116, 960, 106); HD(at_("b4", "الْمَمْنُوع") - .3, "الْوَجْهُ الْمَمْنُوعُ", 116, 960, 106, CORAL)
    HD(S["s12"] + .4, SAW(Q12["question"]), 92, 960, 108, GOLD, 1.5); HD(T13 + .3, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, GOLD, 2.4)
    w1 = [L.verse(ws, 112, 960, 350, r, f[1], sg, until=u) for ws, r, f, sg, u in (("وَلَمۡ يَكُن لَّهُۥ كُفُوًا أَحَدُۢ".split(), ra, IKH, [(.15, .75), (.76, 1.48), (1.49, 2.71), (2.72, 3.98), (3.99, 4.79)], rb - .9), (BA, rb, BSM, SB, rc - .9), ("قُلۡ أَعُوذُ بِرَبِّ ٱلۡفَلَقِ".split(), rc, FLQ, [(.20, .65), (.66, 1.88), (1.89, 3.14), (3.15, 4.13)], S["b2"] - .1))]
    L.B += [(ra - 1.05, .95, pl(w1[0]), L.MM), (rb - .88, .8, pl(w1[1])), (rc - .88, .8, pl(w1[2])), (S["b2"] - .1, .9, None, L.MM)]
    for k, h, s in (("bas", "الْبَسْمَلَةُ", 200), ("n0", "الْفَاتِحَةُ", 100), ("n1", "الْبَقَرَةُ", 100), ("n2", "آلُ عِمْرَانَ", 100), ("aw", "أَوَّلُ السُّورَةِ", 96), ("aw2", "لَا بُدَّ مِنْهَا إِلَّا التَّوْبَةَ", 74), ("wa", "وَسَطُ السُّورَةِ", 96), ("wa2", "أَنْتَ مُخَيَّرٌ", 92), ("ta", "التَّعَوُّذُ", 92), ("k0", "الْكُفَّارُ", 88), ("k1", "الْمُنَافِقُونَ", 88), ("k2", "النَّارُ", 88), ("k3", "الشَّيْطَانُ", 88),
        ("ikh", "آخِرُ الإِخْلَاصِ", 92), ("fal", "أَوَّلُ الْفَلَقِ", 92), ("qat", "قَطْعٌ", 100), ("wasl", "وَصْلٌ", 100), ("why", "يُوهِمُ أَنَّ الْبَسْمَلَةَ لِلسُّورَةِ الْمُنْقَضِيَةِ", 86)): lab(k, h, s)
    # the difficult words and what they mean (rule of the owner, 2026-12-25): (word, meaning, from, to, x, y, on one line)
    B1 = (960, 986, True); BL = (322, 868, False); BU = (322, 822, False)
    GL = [("مُخَيَّرٌ", "لَكَ أَنْ تَقُولَهَا أَوْ تَتْرُكَهَا", at_("s05", "وَمُخَيَّر") - .1, at_("s05", "أَمَّا") - .3, *BL), ("التَّعَوُّذُ", "طَلَبُ الْحِمَايَةِ مِنَ اللَّهِ", at_("s05", "وَهُوَ") - .1, S["s06"] - .1, *BL),
          ("الأَوْلَى", "الأَفْضَلُ", at_("s06", "وَمَعْنَى") + .2, at_("s06", "وَالْمُنَافِق") - .5, *BL), ("الْمُنَافِقُ", "يُظْهِرُ الإِيمَانَ<br>وَيُخْفِي الْكُفْرَ", at_("s06", "وَالْمُنَافِق") - .1, S["s07"] - .2, *BU),
          ("تَتَعَيَّنُ", "تَصِيرُ لَازِمَةً", at_("s07", "وَتَتَعَيَّن") - .1, dm - .3, *BL), ("الضَّمِيرُ", "يَنُوبُ عَنِ الِاسْمِ", dm + .1, r2 - .8, *BL),
          ("الأَوْجُهُ", "الطُّرُقُ", at_("b0", "أَي") - .3, S["b1"] - .1, *B1), ("الْقَطْعُ", "أَنْ تَقِفَ", at_("b1", "وَالْقَطْع") - .1, ra - .6, *B1), ("الْمُنْقَضِيَةُ", "الَّتِي انْتَهَتْ", at_("b2", "الْمُنْقَضِيَة") - .1, at_("b2", "وَالْوَصْل") - .5, *B1),
          ("الْوَصْلُ", "أَنْ تُتَابِعَ بِلَا وَقْفٍ", at_("b2", "وَالْوَصْل") - .1, S["b3"] - .1, *B1), ("يُوهِمُ", "يَجْعَلُ السَّامِعَ يَظُنُّ ذٰلِكَ خَطَأً", at_("b4", "وَيُوهِم") - .1, QZ - .3, *B1)]
    for i, g in enumerate(GL): lab(f"g{i}", g[0], 96); lab(f"m{i}", g[1], 80)
    OT = dict(s04=88, s08=88, s12=70); QQ = dict(s04=Q4, s08=Q8, s12=Q12)
    for st, q in QQ.items(): [lab(st + o["id"], SAW(o["text"]), OT[st]) for o in q["options"]]
    # ---- 3. the boat along the whole lesson: x, waterline, width
    ar = at_("s01", "الْبَسْمَلَة") - 2.6; go1 = at_("s02", "ابْتِدَاء") - .3; go2 = go1 + 1.3; mid_ = at_("s05", "وَإِن") - .1; far = at_("s06", "الأَوْلَى") - .1; near_ = at_("s07", "تَتَعَيَّن"); joinb = at_("b4", "تَصِل") - .2
    KB = [(0, (2500, 905, 780)), (ar, (960, 905, 780), 2.9), (T1, (1540, 965, 470), D1), (go1, (930, 965, 470), 1.35), (go2, (330, 965, 470), 1.45), (T2, (2250, 965, 470), D2), (T4 - .01, (1570, 900, 420), 0), (T5, (1560, 860, 400), D5), (mid_, (1450, 872, 430), 1.7), (far, (1700, 848, 370), 1.9), (near_, (1450, 880, 470), 2.),
          (T8 + .5, (330, 900, 420), D8 + .3), (TB, (960, 912, 640), DB), (joinb, (984, 912, 640), 1.4), (QZ, (960, 912, 640), 1.2), (T13, (1130, 626, 60), D13)]
    def ship(o, t, still=False, k=1.):
        x, y, w = smooth(t, KB); k *= 1 - ez((t - T13 - D13 * .62) / (D13 * .3))   # at the end it goes towards the light
        if -w < x < W + w: boat(o, x, y, w, t, L.LAB["bas"], k, still=still); g = win(t, r0, r0 + 4.4, .5, .8); g > .01 and I.glow(o, x, y - .30 * w, 330, GOLD, .35 * g * (1 + .12 * math.sin(t * 2.4)))
        return x, y, w
    # ---- 4. shore, islands, at-Tawba
    IX = (1600, 960, 330); LIT = (at_("s02", "لَا") - .1, go1 + 1.1, go2 + .95); fade_ends = np.clip(np.minimum(np.arange(W), W - 1 - np.arange(W)) / 150., 0, 1).astype(F)
    def tawba_layer():
        if "taw" not in _c: a = img("l5b_tawba").copy(); g = np.clip((np.arange(H, dtype=F) - 752) / 26, 0, 1)[:, None]; a *= (1 - g * (1 - fade_ends[None]))[..., None]; _c["taw"] = a
        return _c["taw"]
    def isles(o, t, u, dx):
        """u 0..1 = how near they are"""
        s = .3 + .7 * u; f = lambda x, y: (960 + (x - 960) * s + dx, 594 + (y - 594) * s)
        for i in (0, 1, 2):
            x, y = f(IX[i], 760)
            if x - 300 > W: continue
            L_ = mip("l5isle", ISLE[i], .82, .88); b = ISLE[i]; q = 500 * s / b[2]; k = ez(u / .35); g = ez((t - LIT[i]) / .8); shadow(o, x, y - 14, 250 * s, 26 * s, .5 * k); spr(o, L_, b[2] / 2, b[3], x, y, q, 0., k); u > .5 and ripples(o, x, y - 16, 370 * s, t + i, .5 * k); g > .01 and I.glow(o, x, y - 170 * s, 280, GOLD, .30 * g * (.94 + .06 * math.sin(t * 2 + i)))
    def tawba_(o, t, z, dx):
        a = tawba_layer(); f = at(z, 960, 612, dx, -72 * (z - 1) / 10); m = F([[z, 0, f(0, 0)[0]], [0, z, f(0, 0)[1]]]); over_(o, cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR)); z < 4 and [I.glow(o, *f(x, 560), 130 * z, GOLD, .22 + .03 * math.sin(t * 2 + x)) for x in (745, 1175)]
        p = cl((t - at_("s02", "التَّوْبَة") + .3) / 1.6)
        if p > 0 and z < 6: q = [f(960, 1078 - (1078 - 712) * v) for v in np.linspace(0, p, 40)]; line(o, q, GOLD, 9 * min(z, 2.5), .85); I.glow(o, *q[-1], 90 * z, GOLD, .5)
    # ---- 5. the pavilion
    def seaz(o, t, z, moon):
        lay(o, "l5b_sea", z, 1500, 900); stars(o, t); moon and crescent(o, *moon)
    def room(o, t, dx=0.):
        a = img("l5b_pavilion"); over_(o, shifted(a, dx) if dx else a)
        if dx: # the edge of the wall is a pillar of the same pavilion
            if "pil" not in _c: p = a[:, 1206:1326].copy(); p[:, 108:] *= np.linspace(1, 0, 12, dtype=F)[None, :, None]; p[:, :12] *= np.linspace(0, 1, 12, dtype=F)[None, :, None]; _c["pil"] = np.pad(p, ((0, 0), (0, W - 120), (0, 0)))
            over_(o, shifted(_c["pil"], dx - 120 + min(14, dx)))
        if "rec" not in _c: q = matte(E.img("reciter"), .95, .95); f = 560 / q.shape[1]; _c["rec"] = cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
        q = _c["rec"]; shadow(o, 1530 + dx, 1010, 340, 34, .5); stamp(o, q, 1530 + dx, 1030 - q.shape[0] / 2); g = win(t, r1 - .5, r1 + 16., 1., .8); g > .01 and I.glow(o, 1430 + dx, 730, 240, GOLD, .28 * g * (1 + .1 * math.sin(t * 2)))
        dx == 0 and L.probe("reciter", box=(1255, 480, 1805, 1030))
    # ---- 6. the long island: the light of the one who reads
    STEP_R, STEP_M = (1782, 706), (960, 706); no_b = at_("s05", "وَعَدَمِهَا") - .3; yes_b = at_("s05", "بَيْن") - .1; tw = at_("s05", "أَمَّا") - .1
    def long_(o, t, u):
        """u 0..1 = how near it is; its ends are lost in the haze as long as they are seen"""
        if u <= .003: return
        s = .16 + .84 * u; a = img("l5b_long"); h = fade_ends[None, :, None] ** 1.; h = h + (1 - h) * ez((u - .80) / .2); m = F([[s, 0, 960 * (1 - s)], [0, s, 640 * (1 - s)]]); over_(o, cv2.warpAffine((a * h).astype(F), m, (W, H), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR), ez(u / .22)); u > .98 and ripples(o, 960, 756, 1900, t, .4)
    def leap(x, y): return [((1 - v) ** 2 * x + 2 * v * (1 - v) * (x + 985) / 2 + v * v * 985, (1 - v) ** 2 * y + 2 * v * (1 - v) * 560 + v * v * 704) for v in np.linspace(0, 1, 24)]   # the light goes from the lantern to the steps, over the bridge
    def lights5(o, t):
        k = win(t, S["s05"], mid_ - .1, .3, .5); run(o, [STEP_R, (1700, 690), (-20, 690)], t, at_("s05", "قَرَأْت") + .2, 2.6, k); k > .01 and I.glow(o, *STEP_R, 130, GOLD, .4 * k * ez((t - at_("s05", "قَرَأْت")) / .5))
        k = win(t, yes_b, far - .3, .3, .5); x, y, w = smooth(t, KB); lamp = (x - .50 * w, y - .20 * w); run(o, leap(*lamp) + [(940, 692), (-20, 690)], t, yes_b, 1.5, k); run(o, [(960, 1078), (960, 706), (940, 692), (-20, 690)], t, no_b, 1.5, k); k > .01 and I.glow(o, *STEP_M, 150, GOLD, .4 * k)
        k = win(t, far + .4, S["s07"], .5, .5); run(o, [(960, 1078), (960, 706), (940, 692), (-20, 690)], t, far + .5, 2., k); k = win(t, near_ + 1.4, T8, .5, .5); run(o, leap(*lamp) + [(940, 692), (-20, 690)], t, near_ + 1.6, 1.8, k); k > .01 and I.glow(o, *STEP_M, 150, GOLD, .4 * k)
        k = win(t, tw, S["s06"] - .1, .6, .5); k > .01 and [(I.glow(o, *p, 190, GOLD, .75 * k * (.94 + .06 * math.sin(t * 3))), I.put_e(o, p[0], p[1] - 18, 13, 18, CREAM, k)) for p in (STEP_R, STEP_M)]
    BY = [(0, 400.), (mid_ - .1, 0., 1.3), (T8, 400., .9)]
    # ---- 7. the two quays: plank up = stop, down = goes on
    QX = 1160; plr = [(0, 1.), (at_("b3", "وَصْل") - .1, 0., .9), (S["b4"] - .1, 1., .8), (joinb + .5, 0., .9), (QZ - .1, 1., .9), (n0["s12x"] - .1, 0., .9), (T13 - .3, 1., .8)]; pll = [(0, 1.), (at_("b2", "وَوَصْل") - .1, 0., .9), (at_("b4", "ثُمّ") - .1, 1., .9)]
    HR, HL, YP = W - 661 * .8 + 14, 662 * .8 - 14, 912 - 98; XL, XR = 960 + (75 - 512) * 640 / 955, 960 + (948 - 512) * 640 / 955; YB = YP - 22; ZR, ZL = HR + 170, HL - 170
    def quay_layer(side):
        k = f"quay{side}"
        if k not in _c: _c[k] = clear(lambda c: quay(c, side, 912)); 
        return _c[k]
    def quays(o, t, dx, a, b, bad, boat_=True, tt=None):
        """dx = how far they still are; a, b = plank at the right, at the left (0 lies, 1 is up)"""
        for sd, key, col, sx in ((1, "ikh", CREAM * (1 - bad) + CORAL * bad, W - 392.5 * .8), (-1, "fal", CREAM, 392.5 * .8)): d = dx * sd; q = quay_layer(sd); over_(o, shifted(q, d) if dx else q); say(o, key, sx + d, 912 - 108 - 529 * .8 + 426 * .8 + 6, 1., col, .75)
        if boat_: ship(o, t, True)
        plank(o, HR + dx, YP, XR + dx, a, 1); plank(o, HL - dx, YP, XL - dx, b, -1)
    R2, R3 = end("b2") + .5, end("b3") + .4; wb = at_("b2", "وَوَصْل") + .7
    def posts(o, t, ev, z, k_=1.):
        """ev = when the light is born at the right quay, on the boat, at the left quay; a tuple (from, seconds, x from, x to, colour) = the light goes on"""
        k = (1 - ez((t - z) / .4)) * k_
        if k < .01: return
        for e in ev:
            if len(e) == 2: g = win(t, e[1], z, .4, .4); g > .01 and spark(o, e[0], YB, GOLD, g * k_)
            else:
                t0, d, x0, x1, c = e; u = cl((t - t0) / d)
                if u > 0: x = x0 + (x1 - x0) * u; I.glow(o, (x0 + x) / 2, YB, 200, c, .18 * k); line(o, [(x0, YB), (x, YB)], c, 11, .95 * k); u < 1 and spark(o, x, YB, c, k)
    b4a, b4z = joinb + 1.2, at_("b4", "أَوَّل") - .1; x12 = n0["s12x"] + .7
    PS = [([(ZR, ra), (960, rb), (ZL, rc)], S["b2"]), ([(ZR, at_("b2", "آخِر")), (wb, 1.3, 960, ZL, GOLD)], R2 - .3), ([(ZR, R2), (R2 + 1., 1.4, 960, ZL, GOLD)], S["b3"] + .1), ([(at_("b3", "وَصْل") + .7, 1.5, ZR, ZL, GOLD)], R3 - .4), ([(R3, 2.1, ZR, ZL, GOLD)], S["b4"]), ([(b4a, 1.1, ZR, 850, CORAL), (ZL, b4z)], QZ - .1), ([(x12, 1.1, ZR, 850, CORAL), (ZL, x12 + 2.2)], T13)]
    dots = [at_("b0", "ثَلَاثَة") - .1 + .3 * i for i in range(3)] + [at_("b0", "وَوَاحِد")]; told = [at_("b1", "قَطْع"), at_("b2", "الْوَقْف"), at_("b3", "وَصْل"), at_("b4", "الْمَمْنُوع")]
    def two(o, t):
        dx = 760 * (1 - ez((t - TB) / DB)) + 960 * ez((t - T13) / D13); bad = max(win(t, b4a, QZ, .5, .5), win(t, x12, T13, .5, .5))
        if dx < 955: quays(o, t, dx, float(smooth(t, plr)), float(smooth(t, pll)), bad)
        else: ship(o, t)
        [posts(o, t, *p) for p in PS]
        if dx == 0: L.probe("quay right", box=(1392, 385, 1919, 912)); L.probe("quay left", box=(0, 385, 528, 912)); L.probe("sail", box=(748, 588, 1160, 912))
        k = win(t, dots[0], at_("b4", "لِأَنَّهُ") - .4, .3, .4)
        if k > .01:
            for i, q in enumerate(dots): c = CORAL if i == 3 else GOLD; g = ez((t - told[i]) / .5); x = 960 + (1.5 - i) * 56; v = ez((t - q) / .3) * k; I.put_e(o, x, 230, 11, 11, c * (.55 + .45 * g), v); g > .01 and I.glow(o, x, 230, 46, c, .6 * g * v)
        hid = 1 - ez((t - QZ) / .5)
        for K, x in ((plr, (HR + XR) / 2 + 6), (pll, (HL + XL) / 2 - 6)):
            v = float(smooth(t, K)); k = max(win(t, at_("b1", "وَالْقَطْع") - .1, ra - 1.1, .5, .4), win(t, S["b2"] + .5, 1e9, .5, .5)) * hid; c = CREAM * (1 - bad) + CORAL * bad if K is plr else CREAM; g_ = c if bad > .01 and K is plr else GOLD
            u0, u1 = ez((v - .65) / .35), ez((.35 - v) / .35); u0 > .01 and say(o, "qat", x, 470, k * u0, CREAM); u1 > .01 and say(o, "wasl", x, 470, k * u1, g_)
        k = win(t, at_("b4", "يُوهِم") - .1, QZ - .1, .6, .5)
        if k > .01: u = cl((t - at_("b4", "يُوهِم") + .1) / 1.2); P = [(1850, 384), (1850, 346), (766, 346), (766, 384)]; line(o, way_(P, u), CORAL, 6, .95 * k); L.probe("bracket", box=(766, 343, 1850, 349))
    # ---- 8. everything, along the way
    def moon_at_(t):
        x, y = smooth(t, [(0, (1530, 250)), (T4, (1745, 165), D4), (T5, (2100, 150), D5 * .7), (T8 - .01, (-160, 150), 0), (T8, (175, 330), D8), (TB, (175, 420), DB)]); return float(x), float(y), 44
    def scene(o, t):
        if t < T2 + D2:   # shore -> islands -> at-Tawba
            u = ez((t - T1) / D1); e = ez((t - T2) / D2); sea(o, t); u > 0 and e < 1 and isles(o, t, u, 1920 * e); ship(o, t)
            if u < 1: z = 1 + .9 * u; lay(o, "l5b_shore", z, 960, 480, 0, 560 * u * u)
            e > 0 and tawba_(o, t, 1., -1920 * (1 - e)); return
        if t < T4:
            u = ez((t - T3) / D3); k = ez((u - .40) / .35)
            if u < 1: sea(o, t); tawba_(o, t, math.exp(math.log(11.) * u), 0.)
            if k > 0:
                c = np.zeros((H, W, 3), F); seaz(c, t, .8, moon_at_(t)); room(c, t)
                if u < 1: q = .80 + .20 * ez((u - .5) / .5); c = cv2.warpAffine(c, F([[q, 0, 960 * (1 - q)], [0, q, 540 * (1 - q)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                if u < 1: z = math.exp(math.log(11.) * u); y0 = -72 * (z - 1) / 10; sf_ = 4 + 5 * z; bx = np.clip((90 * z - np.abs(WO.X - 960)) / sf_ + .5, 0, 1)[None, :] * np.clip((WO.Y.reshape(-1, 1) - (612 + y0 - z * (60 + 36 * np.clip(1 - ((WO.X.reshape(1, -1) - 960) / (90 * z)) ** 2, 0, 1)))) / sf_ + .5, 0, 1) * np.clip((612 + y0 + 92 * z - WO.Y) / sf_ + .5, 0, 1).reshape(-1, 1); k = (np.maximum(bx, ez((u - .88) / .12)) * k)[..., None]   # seen through the door until one is in it
                o *= 1 - k; o += c * k
            return
        if t < TB:
            e = ez((t - T4) / D4); seaz(o, t, .8 + .2 * e, moon_at_(t)); u = ez((t - T5) / D5) * (1 - ez((t - T8 - .3) / (D8 - .3)))
            for a, b, i, x in ((T4 - 1, T5 + D5 * .6, 1, 330), (T8 + D8 * .5, TB + 1.5, 2, 1590)):
                k = win(t, a, b - 1., .9, 1.); k > .01 and t < b + .1 and (spr(o, mip("l5isle", ISLE[i], .82, .88), ISLE[i][2] / 2, ISLE[i][3], x, 742, 400 / ISLE[i][2], 0., k), ripples(o, x, 728, 300, t + i, .5 * k))
            long_(o, t, u); u > .98 and lights5(o, t); by = float(smooth(t, BY))
            e > .02 and ship(o, t); by < 395 and T5 < t < T8 + 1.2 and bridge(o, 960, 752 + by)
            if u > .98: L.probe("trees", box=(90, 500, 1826, 505))
            e < 1 and room(o, t, 2040 * e); sails(o, t); return
        if t < TB + 1.6:   # the moon of the last sea and its island go on while the day comes
            k = 1 - ez((t - TB) / 1.5)
        else: k = 0
        day = ez((t - TB - .2) / 5.); sea(o, t, day, moon=None if day > .98 else moon_at_(t))
        k > .01 and spr(o, mip("l5isle", ISLE[2], .82, .88), ISLE[2][2] / 2, ISLE[2][3], 1590, 742, 400 / ISLE[2][2], 0., k)
        t < T13 + D13 and two(o, t); sails(o, t)
    AN = dict(s04=[(960, y, 350, 88) for y in (398, 588, 778)], s08=[(x, 404, 225, 78) for x in (1500, 960, 420)], s12=[(1680, 305, 205, 76), (1240, 305, 205, 76), (525, 305, 480, 76)])
    L.QUIZ_IN = (.06, .19, .06, .08); FIT = dict(s04=(.78, 8), s08=(.70, 9), s12=(.76, 5))   # the words stay inside the cloth, free on every side (tools/quizfit.py; owner, 2026-12-25): size, height
    EN = dict(s04=TB + .1, s08=S["s12"] - .3, s12=T13 + .1)
    def banner(o, x, y, w, h, kind, k):
        q = ("ban", kind, w, h)
        if q not in _c: _c[q] = cv2.resize(ob("l5sail", ANS[kind], w, (.85, .7, .7)[kind], (.95, .95, .75)[kind]), (w, h), interpolation=cv2.INTER_AREA)
        stamp(o, _c[q], x, y, k)
    def sails(o, t):
        for st, q in QQ.items():
            a, b = L.quizzes[st]; ri = "abc".index(q["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .3 + .22 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); w, h = 2 * rx, 2 * ry; hot < 1 and banner(o, x, y + dy, w, h, 0, k); hot > .004 and banner(o, x, y + dy, w, h, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 420, GOLD, .14 * hot * k)
                L.probe(f"{st} answer {i}", ring=None, box=(x - rx, y - ry, x + rx, y - ry + 6)); say(o, st + "abc"[i], x, y + FIT[st][1] + dy, k * (1 - .5 * hot * (i != ri)), CREAM, FIT[st][0])
    V.scene = scene
    # ---- 9. the words that open from the right, and the difficult words with their meaning
    cat = [at_("s06", w) - .2 for w in ("بِالْكُفَّار", "الْمُنَافِقِين", "النَّار", "الشَّيْطَان")]
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=1., o=.4, sc=1.: say(fg, k, x, y, win(t, a, b, .4, o), c, sc, wipe=cl((t - a) / d))
        for i in range(3): W_(f"n{i}", (1590, 960, 330)[i], 258, LIT[i], T2 + .25)
        e5 = S["s06"] - .1; W_("aw", 1655, 270, at_("s05", "أَوَّل") - .2, e5, GOLD); W_("aw2", 1655, 385, at_("s05", "فَلَا") - .1, tw - .2, CREAM, 1.4); W_("wa", 960, 270, at_("s05", "وَسَطِهَا") - .2, e5, GOLD); W_("wa2", 960, 393, at_("s05", "فَأَنْت") - .1, tw - .2)
        for x in (1655, 960): W_("ta", x, 385, tw + .2, e5)
        for i, x in enumerate((1600, 1170, 740, 330)): W_(f"k{i}", x, 250, cat[i], S["s07"] - .2, CREAM, .8)
        W_("why", 1000, 256, at_("b4", "لِأَنَّهُ") + .1, QZ - .1, CREAM, 2.)
        for i, (w, m, a, b, x, y, one) in enumerate(GL):
            if not a < t < b + .5: continue
            k = win(t, a, b, .4, .4); q = cl((t - a) / .7); p = cl((t - a - .7) / 1.1)
            if one:
                g, n = L.label_size(f"g{i}")[0] / 2, L.label_size(f"m{i}")[0] / 2; s = g + n + 70; x0 = x + s; dark_(fg, x, y - 6, s + 90, 62, .22 * k); say(fg, f"g{i}", x0 - g, y, k, GOLD, 1., q); say(fg, f"m{i}", x0 - 2 * g - 70 * 2 + 0 - n + 0, y, k, CREAM, 1., p); u = ez((t - a - .5) / .4); u > .01 and dash(fg, x0 - 2 * g - 40, x0 - 2 * g - 40 - 60 * u, y - 2, k)
            else: dark_(fg, x, y + 40, 330, 130, .16 * k); say(fg, f"g{i}", x, y, k, GOLD, 1., q); u = ez((t - a - .4) / .5); dash(fg, x + 110 * u, x - 110 * u, y + 62, k * u); say(fg, f"m{i}", x, y + (144 if "<br>" in m else 130), k, CREAM, .88 if "<br>" in m else 1., p)
        for st, y, x in (("s04", 268, 960), ("s08", 298, 960), ("s12", 206, 960)): L.think(fg, st, y, t, x)
    def dark_(fg, x, y, rx, ry, k): m = (k * np.exp(-(((WO.X[None] - x) / rx) ** 4 + ((WO.Y - y) / ry) ** 4)))[..., None]; fg[..., 3:] = fg[..., 3:] + (1 - fg[..., 3:]) * m
    def dash(fg, x0, x1, y, k): cv2.line(fg, (int(x0 * 8), int(y * 8)), (int(x1 * 8), int(y * 8)), tuple(float(v) * k for v in GOLD) + (k,), 5, cv2.LINE_AA, 3)
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 10. the sounds: things softly, and every place its own surroundings (owner, 2026-12-25)
    sf = lambda q, n, v, tr=None: L.AU.append((q, f"audio/sfx/{n}.wav", str(v), tr))
    [sf(q, "air", v) for q, v in ((T1 + .2, .5), (T2 + .2, .15), (T3 + .4, .4), (T4 + .2, .5), (T5 + .3, .5), (T8 + .3, .5), (TB + .3, .5), (T13 + .3, .4))]; [sf(T3 + .5 + .55 * i, f"step{i % 4 + 1}", .24) for i in range(6)]
    [sf(q, "bubbles", v) for q, v in ((ar + .8, .22), (go1 + .2, .18), (go2 + .2, .18), (mid_ + .2, .16), (far + .2, .16), (near_ + .2, .16), (TB + 1.2, .18))]; [sf(q, "flame", .24) for q in LIT + (tw, ra - .1, rb - .1, rc - .1)]; [sf(no_b + .1 + .5 * i, f"step{i % 4 + 1}", .20) for i in range(3)]; sf(mid_ + .8, "stone", .16); sf(T8 + .1, "slide", .12)
    for K in (plr, pll): [(sf(q + .05, "slide", .13), sf(q + d * .85, "stone", .13)) for q, v, d in K[1:]]
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); L.AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    bed("water", .55, D - .3, T1 + 1.7, 3.); bed("night", .7, D - .3, T1 + 1.7, 8.)                                  # the shore: small waves and crickets
    bed("water", .8, T1 + 1.4, T2 + 1.5, 20.); L.sound(T1 + 2.9, "bird", ".30")                                     # among the islands: water, one bird
    bed("night", 1.2, T2 + 1.2, T3 + 3., 22.); sf(T2 + 2., "leaves", .22)                                           # the garden of at-Tawba: crickets, leaves
    bed("wind", .16, T3 + 2.8, T4 + 1.6, 6.)                                                                       # the pavilion: almost silence round the recitation
    bed("water", .7, T4 + 1.3, T5 + 1.8, 9.)                                                                       # the open sea
    bed("birds", .24, T5 + 1.5, T8 + 1.6, 14.); bed("wind", .28, T5 + 1.5, T8 + 1.6, 12.); [sf(q, "leaves", .18) for q in (T5 + 3.4, S["s06"] + 8., S["s07"] + 9.)]   # the long island: trees, wind, far birds
    bed("water", .6, T8 + 1.3, TB + 2., 25.); bed("night", .6, T8 + 1.3, TB + 2., 15.)                              # the open sea before dawn
    bed("water", .45, TB + 1.7, T13 + 2., 4.); bed("birds", .20, TB + 1.7, T13 + 2., 26.)                           # the quays at first light
    bed("birds", .34, T13 + 1.7, L.t - .3, 4.); bed("wind", .25, T13 + 1.7, L.t - .3, 20.); [L.sound(q, "bird", v) for q, v in ((T13 + 2.6, "0.6"), (S["s13"] + 9., "0.4"))]; sf(T13 + 1.6, "wings", .30)
    L.sound(R3 + 1.9, "chime", "0.22")
    # ---- 11. the closing: every thing learned comes back as its object and becomes its sentence
    O = [at_("s13", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def one_(out, t, k, u):
        def f(c, d): b = ISLE[0]; spr(c, mip("l5isle", b, .82, .88), b[2] / 2, b[3], MX - 200, 800 + d, 400 / b[2]); g = ez((u - 1.6) / .8); I.glow(c, MX - 200, 660 + d, 240, GOLD, .4 * g); boat(c, MX + 330 - 110 * ez((u - .5) / 1.6), 830 + d, 380, t, L.LAB["bas"], still=True)
        fade(out, k, f, 24.)
    def two_(out, t, k, u):
        def f(c, d):
            boat(c, MX + 280, 800 + d, 420, t, L.LAB["bas"], still=True); a = _c.setdefault("brs", cv2.resize(ob("l5plank", BRIDGE, 620, .85, .85), (430, 240), interpolation=cv2.INTER_AREA)); stamp(c, a, MX - 290, 690 + d)
            g1, g2 = win(u, .8, 2.4, .5, .5) + ez((u - 3.4) / .5), ez((u - 2.4) / .5); I.glow(c, MX + 280, 690 + d, 240, GOLD, .4 * min(g1, 1)); I.glow(c, MX - 290, 660 + d, 240, GOLD, .4 * g2)
        fade(out, k, f, 24.)
    def small(out, k, a, b, bad, light, extra=None):
        """the two quays and the boat, small, in the middle"""
        def p(c):
            [over_(c, quay_layer(sd)) for sd in (1, -1)]; [say(c, n, x, 912 - 108 - 529 * .8 + 426 * .8 + 6, 1., cc, .75) for n, x, cc in (("ikh", W - 314, CREAM * (1 - bad) + CORAL * bad), ("fal", 314, CREAM))]
            boat(c, 960, 912, 640, 0., L.LAB["bas"], still=True); plank(c, HR, YP, XR, a, 1); plank(c, HL, YP, XL, b, -1); light(c)
        def f(c, d): s = .56; q = clear(p); over_(c, cv2.warpAffine(q, F([[s, 0, MX - 960 * s], [0, s, 668 - 690 * s + d]]), (W, H), flags=cv2.INTER_AREA))
        fade(out, k, f, 24.)
    def three_(out, t, k, u):
        a, b = float(smooth(u, [(0, 1.), (3.6, 0., .6)])), float(smooth(u, [(0, 1.), (2.1, 0., .6)]))
        def li(c): [spark(c, x, YB, GOLD, ez((u - .5 - .2 * i) / .3)) for i, x in enumerate((ZR, 960, ZL))]; g = ez((u - 2.6) / .4); line(c, [(960, YB), (ZL, YB)], GOLD, 12, g); line(c, [(ZR, YB), (960, YB)], GOLD, 12, ez((u - 4.1) / .4))
        small(out, k, a, b, 0., li)
    def four_(out, t, k, u):
        a, b = float(smooth(u, [(0, 1.), (1.2, 0., .6)])), float(smooth(u, [(0, 0.), (3.6, 1., .6)])); g = ez((u - 1.9) / .5)
        small(out, k, a, b, g, lambda c: (line(c, [(ZR, YB), (850, YB)], CORAL, 12, g), spark(c, ZL, YB, GOLD, ez((u - 4.2) / .3))))
    closing(L, "s13", list(zip(L.steps["s13"]["points"], O)), [one_, two_, three_, four_], at_("s13", "بَارَكَ") - .3, at_("s13", "أَحْسَنْتَ"), size=66); return _quieter(L)
# everything that is not voice well under it (owner, 2026-12-24 and 25: ../tools/under.py measures it); the bell of the right answer stays
def _quieter(L, q=.37):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q:.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
