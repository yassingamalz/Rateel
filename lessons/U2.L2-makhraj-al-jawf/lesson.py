"""U2.L2 «مَخْرَجُ الْجَوْفِ». Story in NOTES.md. One way, no cut: the valley in the evening -> down to the channel (water = sound, stone = tongue) -> the channel becomes the small one beside the head: ا ي و -> the word with all three -> ا has no point -> the way gets narrow -> basin, first question -> al-Husary under the arbour -> basin -> say it yourself -> the valley under the stars.
Seconds in the pieces of the voice are read on align.json; the letters on voce.json."""
import json, math, subprocess, types, cv2, numpy as np
from kit import Stage, ez
from scenes import *
from scenes import F
from entry import entry
from recap import closing, CX as MX, CY as MY
cl = lambda x, a=0., b=1.: max(a, min(b, x)); win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0)))
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
DV = 3.4   # slower than U2.L1 (2.2), asked by the owner
def zoomed(c, fn, u, z1, cx, cy):
    """fn's frame, nearer round cx, cy; u 0 = as it is, 1 = z1 times"""
    if u <= .001: return fn(c)
    a = new(); fn(a); z = math.exp(math.log(z1) * min(u, 1.)); w = (1 / z - 1) / (1 / z1 - 1); X, Y = 960 + (cx - 960) * w, 540 + (cy - 540) * w; c[:] = cv2.warpAffine(a, F([[z, 0, 960 - X * z], [0, z, 540 - Y * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def over_(o, fn, q):
    if q >= 1: return fn(o)
    if q > 0: c = new(); fn(c); o += (c - o) * q
def dive(o, t, T, A, B, d=DV):
    p = cl((t - T) / d); q = ez((p - .40) / .20); q < 1 and zoomed(o, A[0], (2 * p) ** 2, *A[1:]); over_(o, lambda c: zoomed(c, B[0], (2 * (1 - p)) ** 2, *B[1:]), q)
class Ride:
    """a title that goes away with the place"""
    def __init__(s, q, k): s.k, s.q, s.id, s.x, s.y = k, q, q.id, q.x, q.y
    def draw(s, cv, t):
        k = s.k(t)
        if k > .01: b = np.zeros_like(cv); s.q.draw(b, t); b *= k; cv *= 1 - b[..., 3:]; cv += b
SLOW = dict(jaw=(0., .9), tongue=(.04, 1.), lips=(.0, .92), vel=(0., .8)); QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(0., .95), vel=(0., .9))   # as in the movement test the owner approved
# al-Husary, seconds of his files, read on the wave (wave.py): when every letter is reached and how long the way to it takes
R1 = [(.36, "yaa", .5), (.60, "yal", .16), (1.00, "alif", .26), (1.19, "kaf", .24), (1.30, "fathas", .16), (1.41, "noon", .18), (1.53, "fathas", .17), (1.68, "ayn", .22), (1.77, "ba", .18), (1.95, "waa", .20), (2.02, "dal", .15), (2.13, "waa", .16), (2.21, "wawl", .12), (2.34, "fathas", .14), (2.52, "yaa", .2), (2.68, "yal", .14), (3.06, "alif", .26), (3.33, "kaf", .24), (3.44, "fathas", .16), (3.58, "noon", .18), (3.69, "fathas", .16), (3.82, "seen", .18), (3.96, "dal", .16), (4.09, "fathas", .17), (4.29, "ayn", .24), (4.50, "yaa", .26), (5.84, "noon", .28), (7.4, "rest", .8)]
R2 = [(.62, "fathas", .5), (.88, "lam", .22), (1.40, "fathas", .2), (1.60, "thal", .2), (1.82, "yaa", .24), (2.38, "yal", .16), (2.54, "waa", .2), (2.72, "wawl", .18), (2.90, "fathas", .16), (3.14, "seen", .24), (3.58, "wawl", .28), (3.78, "yaa", .22), (3.96, "seen", .2), (4.13, "waa", .22), (4.38, "fa", .22), (4.58, "yaa", .22), (5.22, "sad", .28), (5.42, "waa", .24), (5.60, "dal", .2), (5.82, "waa", .24), (6.43, "ra", .22), (6.56, "yaa", .16), (6.73, "noon", .2), (8.02, "alif", .30), (9.48, "seen", .36), (11., "rest", .8)]   # a short َ between two consonants: a small opening (fathas), as a quick mouth does
_f = {}
def like(p):
    """the shape of the channel for a position of the mouth: the tongue read as a mixture of the positions of this lesson, the lips on their own"""
    from scipy.optimize import nnls
    if not _f: N = ("rest", "alif", "yaa", "waa", "yal", "wawl"); _f["n"] = ("alif",) + N[1:]; _f["A"] = np.vstack([np.stack([O.pose(q)["tongue"].ravel() for q in N], 1), np.full((1, 6), 400.)])
    w = nnls(_f["A"], np.r_[p["tongue"].ravel(), 400.])[0]; w /= w.sum(); s = [sum(a * SHAPES[q][i] for a, q in zip(w, _f["n"])) for i in range(3)]; r = cl(-p["lab"][0] / 40); return (*s, r * (76 + 65 * cl((p["lab"][1] / max(r, .2) - 6) / 6)))
def shape_at(t, keys):
    """keys = [(second when it is reached, name, how long it takes)]"""
    s = SHAPES[keys[0][1]]
    for a, n, d in keys[1:]: s = mixs(s, SHAPES[n], ez((t - a + d) / d))
    return s
def clusters(w):
    """a word in letters, each with its signs"""
    import unicodedata as U; o = []
    for c in w:
        if o and (U.combining(c) or c in "ـٰۡ"): o[-1] += c
        else: o.append(c)
    return o
def setup(E):
    L = Stage(E, drift=0.); tx, pl, S, M, lab, n0, say = L.tx, L.pl, L.S, L.M, L.label, L.n0, L.say; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>")
    VO = {k.split("-")[0]: {n: (a, b) for n, a, b in v["letters"]} for k, v in json.load(open("voce.json")).items()}; SX = 350; DUY = 850
    # ---- 1. the clock
    D = entry(L, E, 2, 1, UNIT, lambda o, t, u: valley10(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=HEART, style="map", heart=20, spaced=True)
    L.nar("s01", D + .5, .9); L.nar("s02", 3.0, 1.0); L.nar("s03", 3.0, .7); L.nar("s04", .5, .7); L.nar("s05", .5, 1.2); L.nar("s06", 3.0, 1.0); L.nar("s07", 3.0, 1.0); L.nar("s08", 3.0, 1.3); L.quiz("q1", 3.2)
    L.nar("s09", 3.2, .8); r1 = L.recite("s09", "001005", .34, 6.30, 1.2); L.nar("s10", .4, .8); r2 = L.recite("s10", "114005", .58, 9.80, 1.4); r3 = L.recite("s10", "114005", .58, 9.80, 1.3); L.quiz("q2", 3.2); L.nar("s11", 3.0, .6); L.nar("s14", 3.6, 3.4)
    T0 = V.t0 = D - .45; T2, T3, T4, T5, T6, T7, T8, TQ1, T9, TQ2, T11, T14 = [S[k] - .1 for k in ("s02", "s03", "s04", "s05", "s06", "s07", "s08", "q1", "s09", "q2", "s11", "s14")]; T10 = S["s10"] - .1
    s1, s2, s3, s4, s5, s6, s7, s8, s9, s11, s14 = [(lambda st: lambda x: n0[st] + x)(k) for k in ("s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "s09", "s11", "s14")]; T8B = s8(10.25)
    for q, m in ((T2, "canal"), (T3, "side"), (T6, "bank"), (T7, "side"), (T8, "canal"), (T8B, "side"), (TQ1, "basin"), (T9, "arbour"), (TQ2, "basin"), (T11, "side"), (T14, "valley")): V.move(q, DV, m)
    L.PLACES = [("valley", D + 4), ("canal", T2 + 3), ("head", T3 + 3), ("word", T6 + 3), ("head muqaddar", T7 + 3), ("canal narrow", T8 + 3), ("head compare", T8B + 3), ("first quiz", TQ1 + 3), ("arbour", T9 + 3), ("second quiz", TQ2 + 3), ("your turn", T11 + 3), ("valley by night", T14 + 3)]
    # ---- 2. the mouth: every position ENDS at its second
    AA, II, UU = s3(VO["s03"]["A"][0]), s4(VO["s04"]["I"][0]), s5(VO["s05"]["U"][0]); I8, Y8, U8, W8 = [s8(VO["s08"][q][0]) for q in "IYUW"]; YO, WO_ = Y8 + .12, W8 + .16; TU, TA, TI = [s11(VO["s11"][q][0]) for q in "UAI"]
    RA, RB = (lambda x: r1 + x - .34 + .03), (lambda x: r3 + x - .58 + .03)
    KEYS = [(0, "rest", 1), (s3(3.4), "alif", 1.1), (T4 + .6, "rest", .9), (s4(6.9), "yaa", 4.2, dict(jaw=(0., .36), vel=(0., .4), tongue=(.55, 1.), lips=(0., .4))), (s5(8.3), "waa", 5.6, dict(jaw=(0., .3), vel=(0., .2), tongue=(0., .30), lips=(.66, 1.))), (T6 + 3.3, "rest", .8),
        (s7(1.9), "dal", 1.1), (s7(12.3), "rest", .9), (s7(14.0), "alif", 1.2), (T8 + 3.3, "rest", .8),
        (I8 - .1, "yaa", 1.5, SLOW), (s8(19.2), "yal", 1.9, SLOW), (YO + .12, "fatha", .24, QUICK), (U8 - .04, "waa", 1.5, SLOW), (s8(25.7), "wawl", 1.8, SLOW), (WO_ + .14, "fatha", .26, QUICK), (TQ1 + 3.3, "rest", .8),
        *[(RA(a), n, d) for a, n, d in R1], *[(RB(a), n, d) for a, n, d in R2],
        (s11(9.6), "waa", 1.4, SLOW), (s11(17.2), "alif", 1.4, SLOW), (s11(24.25), "yaa", 1.4, SLOW), (T14 + 3.3, "rest", .8)]; KEYS.sort(key=lambda k: k[0])
    LT = [(s3, "s03", "A"), (s4, "s04", "I"), (s5, "s05", "U"), *[(s8, "s08", q) for q in "IYUW"], *[(s11, "s11", q) for q in "UAI"]]; HEARD = sorted([(f(VO[k][q][0]), f(VO[k][q][1])) for f, k, q in LT] + [(RA(.36), RA(6.0)), (RB(.60), RB(9.45))])
    pose = lambda t: O.act(KEYS, t, HEARD)
    def flow(o, p, t, x=HX, y=HY, s=HS):
        for a, b in HEARD:
            if a - .45 < t < b + .45:
                for l, q in P.way(p):
                    if q > .02: f = O.at_folds(l, P.FOLD); O.stream(o, l, x, y, s, t, grow=f * ez((t - a + .45) / .4) + (1.06 - f) * ez((t - a + .02) / .14), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / .28)), fold=P.FOLD, amp=.5, wide=.7)
    MADD = [(AA, AA + .84), (II, II + 1.04), (UU, UU + 1.1), (I8, I8 + 1.04), (U8, U8 + 1.1), (TU, TU + 1.1), (TA, TA + .84), (TI, TI + 1.04)]; ALIF = (s7(13.6), s7(24.8))
    TIP = []
    def tip():
        if not TIP: a = O.curve(P.place(O.pose("dal"))["T"], True, 8); TIP.append(a[a[:, 0].argmin()])
        return TIP[0]
    def mouth(o, t):
        p = pose(t); P.head(o, HX, HY, HS, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"]))
        k = max([win(t, a - .05, b, .3, .4) for a, b in MADD] + [win(t, *ALIF, .8, .8)]); k > .01 and hollow(o, p, .8 * k)
        flow(o, p, t)
        for who, a, b in (("middle", s4(5.5), s4(7.4)), ("back", s5(2.9), s5(6.1)), ("back", s8(21.2), U8)):
            k = win(t, a, b, .5, .5); k > .01 and lamp(o, *P.at(who, p, HX, HY, HS), 105, .8 * k)
        k = win(t, s5(6.6), s5(8.6), .5, .4); k > .01 and lamp(o, *px_((738, 440)), 105, k)
        k = win(t, s8(18.0), YO + .05, .5, .2); k > .01 and lamp(o, *px_((1010, 345)), 110, k)   # the narrow places
        k = win(t, s8(24.3), WO_ + .05, .5, .2); k > .01 and lamp(o, *px_((728, 440)), 95, k)
        k = win(t, s7(2.0), s7(11.9), .5, .5); k > .01 and lamp(o, *px_(tip()), 90, k * (1 + .06 * math.sin(t * 3)))   # د: one point
        k = win(t, s7(15.2), s7(23.9), .5, .6)
        if k > .01: q = hollow_pts(p); u = .5 - .5 * math.cos((t - s7(15.2)) * .95); j = u * (len(q) - 1); i = min(int(j), len(q) - 2); lamp(o, *(q[i] * (1 - j + i) + q[i + 1] * (j - i)), 92, .8 * k)   # ا: the light looks for a point and does not stay on any
    DUCT = [(T3 - 1, T6 + 9), (s7(33.6), T8 + 9), (T8B - 1, TQ1 + 9), (TU - .1, s11(15.8)), (TA - .1, s11(22.8)), (TI - .1, T14 + 9)]; DUCT0 = lambda t: max(win(t, a, b, .5, .4) for a, b in DUCT)
    def side(o, t): hollow10(o); k = DUCT0(t); k > .01 and small_duct(o, t, like(pose(t)), SX, DUY, 600, k); mouth(o, t)
    # ---- 3. the other places
    NG = dict(canal=0., word=.2, canal2=.35)
    def land(o, t):
        n = 0. if t < T14 else .9; valley10(o, t, n=n); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); u < 40 and doves(o, t, T0, T0 + 4.2)
        k = win(t, s1(9.5), T2 + 9, 1.2); t < T14 and k > .01 and spring_light(o, "jawf", k)
        k = win(t, s14(6.0), s14(31.) - .5, 1., 1.)
        if k > .01: o *= 1 - .45 * k * np.exp(-((WO.X[None] - 960) / 620) ** 4 - ((WO.Y - 680) / 260) ** 4)[..., None]
    CS = [(0, "alif", 1), (s2(8.1), "yaa", 1.7), (s2(10.9), "waa", 1.9), (s2(14.6), "yaa", 1.8), (s2(18.7), "waa", 1.5), (s2(20.7), "alif", 1.6)]; CS2 = [(0, "alif", 1), (s8(6.4), "yaa", 2.2), (s8(9.9), "yal", 1.4)]
    def canal(o, t):
        first = t < T6; bank(o, t, NG["canal" if first else "canal2"])
        if first: 0 < t - T2 - 1.6 < 9 and [dove(o, 2060 + 118 * i - 330 * (t - T2 - 1.6), 150 + (46, 14, 0, 26, 60)[i] - 6 * math.cos(2 * math.pi * ((t / .66) + i * .29)), 92, t / .66 + i * .29) for i in range(5)]   # the five doves come down along the channel
        duct(o, t, shape_at(t, CS if first else CS2))
    LX = (1500, 960, 420); WD_ = [(s6(5.72), "waa"), (s6(8.31), "yaa"), (s6(10.49), "alif")]
    def word(o, t):
        bank(o, t, NG["word"], jars=True)
        for x, (a, q) in zip(LX, WD_): k = win(t, a - .2, T7 + 9, .6); k > .01 and small_duct(o, t, SHAPES[q], x, 700, 440, k)
    def water(o, t): basin(o); answers(o, t)
    WX, WY, WR, WS = 330, 745, 285, 3.05; HX2, HY2 = WX - 118, WY - 52
    def window(o, t, k):
        """the head in a round window, the letters one after the other"""
        p = pose(t); no = O.way(p)[0][1] * p["voice"]; a, b = new(), np.ones((H, W, 3), F)
        for v in (a, b): P.head(v, HX2, HY2, WS, p, t, lit=dict(nose=.85 * no))
        al = (1 - (b - a)).clip(0, 1); c = img("l10b_hollow")[:, :, :3] * .9; c = c * (1 - al) + a; w = max(works(q, t) for q in "aiuyI"); w > .01 and hollow(c, p, .8 * max(works(q, t) for q in "aiu"), HX2, HY2, WS); w = works("y", t); w > .01 and lamp(c, *px_((1010, 345), HX2, HY2, WS), 70, w)
        flow(c, p, t, HX2, HY2, WS); m = np.clip(WR - np.hypot(WO.X[None] - WX, WO.Y - WY), 0, 1).astype(F)[..., None] * k; o *= 1 - m; o += c * m; I.ring(o, WX, WY, WR + 4, WR + 4, GOLD, k, 9)
    PLN = [("y", RA(.52), RA(.80)), ("I", RA(4.34), RA(5.78)), ("i", RA(4.34), RA(5.78)), ("i", RB(1.68), RB(2.34)), ("i", RB(4.46), RB(5.14)), ("u", RB(5.68), RB(6.38)), ("a", RB(7.78), RB(9.42))]
    def works(name, t): return max([win(t, a - .05, b, .12, .25) for q, a, b in PLN if q == name] or [0.])
    def under(o, t):
        arbour(o, t); g = max(win(t, a - .3, a + d, .8, .8) for a, d in ((r1, 6.2), (r2, 9.4), (r3, 9.4))); g > .01 and I.glow(o, 1660, 640, 190, GOLD, .28 * g * (1 + .1 * math.sin(t * 2))); T9 + DV < t < TQ2 and L.probe("reciter", box=(1330, 400, 1870, 900))
        k = max(win(t, r1 - 1.1, r1 + 6.9, .8, .6), win(t, r3 - 1.2, TQ2 + 9, .8)); k > .01 and window(o, t, k)
    now = lambda f, t: (lambda c: f(c, t))
    LAND, CAN, SIDE, WORD_, BASIN, ARB = land, canal, side, word, water, under; IN = dict(land=(LAND, 8., 915, 628), canin=(CAN, 3.3, 960, 600), canout=(CAN, 1.2, 1050, 625), duct=(SIDE, 2.9, SX, DUY), deep=(SIDE, 6., SX, DUY), word=(WORD_, 5., 960, 700), basin=(BASIN, 4., 240, 945), grass=(SIDE, 5., 300, 985), bank=(ARB, 5., 640, 1010), night=(LAND, 4., 915, 628))
    TRIP = [(T2, "land", "canin", LAND), (T3, "canout", "duct", CAN), (T6, "deep", "word", SIDE), (T7, "word", "grass", WORD_), (T8, "duct", "canout", SIDE), (T8B, "canout", "duct", CAN), (TQ1, "deep", "basin", SIDE), (T9, "basin", "bank", BASIN), (TQ2, "bank", "basin", ARB), (T11, "basin", "grass", BASIN), (T14, "deep", "night", SIDE)]
    def scene(o, t):
        if t < D - .7: return   # the entrance hands over in the last .5 s: the place must already be there
        for T, a, b, f in TRIP:
            if t < T: return f(o, t)
            if t < T + DV: A, B = IN[a], IN[b]; return dive(o, t, T, (now(A[0], t), *A[1:]), (now(B[0], t), *B[1:]))
        land(o, t)
    V.scene = scene; L.pose_ = pose; L.HEARD_ = HEARD; L.D = D; L.G_ = dict(AA=AA, II=II, UU=UU, I8=I8, Y8=Y8, YO=YO, U8=U8, W8=W8, WO=WO_, TU=TU, TA=TA, TI=TI, RA=RA(0), RB=RB(0), DAL=s7(2.0))
    # ---- 4. the titles, the verses and the questions
    Q = {k: L.steps[k] for k in ("q1", "q2")}; UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None, lh=1.5): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col, lh=lh), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, None)); BORN(s1(6.6), "مَخْرَجُ الْجَوْفِ", 150, 960, 860, 1.3, s1(11.0)); BORN(s2(16.2), "طَرِيقٌ وَاحِدٌ<q>،</q> وَثَلَاثَةُ أَشْكَالٍ", 104, 960, 190, 1.3, T3 + .4)
    BORN(TQ1 + 2.2, SAW(Q["q1"]["question"]), 88, 960, 150, 1.2, T9 + .1); BORN(T9 + DV - .7, "سُورَةُ الْفَاتِحَةِ", 84, 640, 105, 1.2, T10 + .3); BORN(T10 + .9, "سُورَةُ النَّاسِ", 84, 640, 105, 1.2, TQ2 + .1); BORN(TQ2 + 2.2, SAW(Q["q2"]["question"]), 88, 960, 150, 1.2, T11 + .1); BORN(T14 + DV - .9, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 170, 1.3)
    AY = {z: " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", z], capture_output=True, text=True).stdout.strip().splitlines()).split() for z in ("1:5", "114:5")}; assert [len(v) for v in AY.values()] == [4, 5], AY
    def foc(ws, i, j): c = clusters(ws[i]); return " ".join(f"<w>{''.join(x if q == j % len(c) else f'<i>{x}</i>' for q, x in enumerate(c))}</w>" if m == i else f"<w><i>{w}</i></w>" for m, w in enumerate(ws))
    a5, n5 = AY["1:5"], AY["114:5"]; SG1 = [(.34, 1.33), (1.35, 2.14), (2.16, 3.48), (3.50, 6.2)]; SG2 = [(.58, 2.36), (2.38, 4.34), (4.36, 5.16), (5.18, 6.70), (6.72, 9.8)]
    va = L.verse(a5, 124, 640, 290, r1, .31, SG1, [(foc(a5, 0, 1), .50, .80), (foc(a5, 3, -2), 4.34, 5.8)], until=T10 + .3); FO2 = [(foc(n5, 0, -1), 1.68, 2.36), (foc(n5, 2, -1), 4.46, 5.14), (foc(n5, 3, 2), 5.66, 6.4), (foc(n5, 4, -2), 7.76, 9.44)]
    vb = L.verse(n5, 116, 640, 290, r2, .55, SG2, (), until=r3 - .9); vc = L.verse(n5, 116, 640, 290, r3, .55, SG2, FO2, until=TQ2 + .1)
    L.B += [(T9 + DV - .2, 1.2, pl(va), SEED(640, 290)), (T10 + .3, .8, None, SEED(640, 290)), (T10 + 1.6, 1.2, pl(vb), SEED(640, 290)), (r3 - .9, .4, pl(vc), None), (TQ2 + .1, .8, None, SEED(640, 290))]
    AN = {st: [(960 + (1 - i) * 590, 800, 215, 72) for i in range(3)] for st in ("q1", "q2")}; EN = dict(q1=T9 + .1, q2=T11 + .1); L.QUIZ_IN = (.05, .12, .05, .12)
    for st in AN: [lab(st + o["id"], SAW(o["text"]), 150) for o in Q[st]["options"]]
    def inkoff(key): A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); return (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
    def answers(o, t):
        for st in AN:
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); tray(o, x, y + dy, 560, 0, k); hot > .004 and tray(o, x, y + dy, 560, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 330, GOLD, .12 * hot * k)
                m = st + "abc"[i]; s = min([1.] + [77 / inkoff(st + c)[2] for c in "abc"] + [400 / inkoff(st + c)[3] for c in "abc"]); ox, oy, _, _ = inkoff(m); say(o, m, x - ox * s, y - oy * s + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
    # ---- 5. the words beside
    for k, h, s in [("mA", "ا", 230), ("mI", "<q>ي</q>", 220), ("mU", "و", 230), ("q", "<q>؟</q>", 230), ("AA", "آ", 300), ("II", "إِ<q>ي</q>", 270), ("UU", "أُو", 270), ("Wa", "وَ", 290), ("Ya", "<q>يَ</q>", 290), ("D", "د", 270), ("sawt", "الصَّوْتُ", 96), ("lisan", "اللِّسَانُ", 96), ("rah", "اللِّسَانُ فِي وَضْعِ الرَّاحَةِ", 66), ("was", "يَرْتَفِعُ وَسَطُ اللِّسَانِ", 76), ("aqs", "يَرْتَفِعُ أَقْصَى اللِّسَانِ", 76), ("shf", "تَنْضَمُّ الشَّفَتَانِ", 84), ("open", "طَرِيقٌ مَفْتُوحٌ", 88), ("tight", "طَرِيقٌ ضَيِّقٌ", 88), ("tight2", "طَرِيقٌ ضَيِّقٌ", 110),
        ("nuh", "نُوحِيهَا", 250), ("nuhU", "<i>نُ</i>و<i>حِيهَا</i>", 250), ("nuhI", "<i>نُوحِ</i>ي<i>هَا</i>", 250), ("nuhA", "<i>نُوحِيهَ</i>ا", 250), ("cU", "ـُ و", 130), ("cI", "ـِ <q>ي</q>", 130), ("cA", "ـَ ا", 130), ("jins", "حَرْفُ الْمَدِّ سَاكِنٌ<q>،</q> وَالْحَرَكَةُ قَبْلَهُ مِنْ جِنْسِهِ", 78), ("muh", "مَخْرَجٌ مُحَقَّقٌ", 92), ("muq", "مَخْرَجٌ مُقَدَّرٌ", 92), ("jaz", "ابْنُ الْجَزَرِيِّ", 92), ("sak", "سَاكِنَةٌ دَائِمًا", 92), ("hF", "ـَ", 150), ("hD", "ـُ", 150), ("hK", "ـِ", 150),
        ("vow", "وَ   <q>يَ</q>", 170), ("fth", "ـَوْ   ـَ<q>يْ</q>", 170), ("non", "غَيْرُ مَدِّيَّتَيْنِ", 110), ("din", "دِينِ", 170), ("suq", "سُوقٌ", 170), ("kas", "قَبْلَهَا كَسْرَةٌ", 84), ("dam", "قَبْلَهَا ضَمَّةٌ", 84), ("dawr", "دَوْرُكَ", 170), ("ma", "مَا هٰذَا<q>؟</q>", 170), ("yn", "يَاءٌ غَيْرُ مَدِّيَّةٍ", 88), ("ym", "يَاءٌ مَدِّيَّةٌ", 88), ("la", "ا", 130), ("li", "<q>ي</q>", 130), ("lu", "و", 130)]: lab(k, h, s)
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=.8, sc=1., o=.4: a - .1 < t < b + .6 and say(fg, k, x, y, win(t, a, b, .35, o), c, sc, wipe=cl((t - a) / d))
        def mid(k, x, y, a, b, c=GOLD, d=.22, sc=1.): a - .1 < t < b + .6 and say(fg, k, x - inkoff(k)[0] * sc, y - inkoff(k)[1] * sc, win(t, a, b, d, .3), c, sc)
        [mid(k, x, 850, s1(a), T2 + .1, d=.4) for k, x, a in (("mA", 1260, 12.3), ("mI", 980, 12.6), ("mU", 700, 12.9))]; mid("q", 440, 850, s1(17.4), T2 + .1, CREAM)
        W_("sawt", 1420, 590, s2(13.2), s2(17.0)); W_("lisan", 985, 728, s2(14.9), s2(17.0), F((.13, .20, .36)), .4, o=.2)
        LY, TY = 270, 575
        mid("mA", SX, LY, s3(1.2), AA - .55); mid("AA", SX, LY, AA - .42, T4 + .1); W_("rah", SX, TY, s3(4.1), T4 + .1)
        mid("mI", SX, LY, s4(1.1), II - .55); mid("II", SX, LY, II - .42, T5 + .2); W_("was", SX, TY, s4(5.3), T5 + .2)
        mid("mU", SX, LY, s5(1.1), UU - .55); mid("UU", SX, LY, UU - .42, T6 + .1); W_("aqs", SX, TY, s5(2.8), s5(6.1)); W_("shf", SX, TY, s5(6.5), T6 + .1)
        W_("nuh", 960, 270, s6(2.7), T7 + .1, CREAM, 1.2)
        for q, a in zip("UIA", (5.72, 8.31, 10.49)): k = win(t, s6(a), T7 + .1, .35, .4); k > .01 and say(fg, "nuh" + q, 960, 270, k, GOLD)
        [mid("c" + q, x, 500, s6(a), T7 + .1) for q, x, a in zip("UIA", LX, (6.6, 9.1, 11.3))]; W_("jins", 760, 950, s6(13.4), T7 + .1, CREAM, 3.)
        mid("D", SX, LY, s7(.9), s7(12.2)); W_("muh", SX, TY, s7(7.7), s7(12.2)); mid("mA", SX, LY, s7(13.3), T8 + .1); W_("muq", SX, TY, s7(18.9), s7(24.9)); W_("jaz", SX, TY, s7(25.7), s7(31.6)); W_("sak", SX, TY, s7(32.2), T8 + .1, GOLD)
        for i, (k, x0) in enumerate((("hF", 90), ("hD", 610), ("hK", 90))):   # the three signs come to the alif, find no place and fall
            u = t - s7(28.9) - .75 * i
            if 0 < u < 2.6: e = ez(u / 1.); d = max(0., u - 1.05); x1 = SX + (-1 if x0 < SX else 1) * 95; say(fg, k, x0 + (x1 - x0) * e + (x0 - x1) * .35 * min(1., d), 235 + 40 * i + 200 * d * d, ez(u / .4) * (1 - ez((d - .3) / .45)), CREAM)
        mid("vow", 960, 190, s8(2.4), s8(3.6)); mid("fth", 960, 190, s8(3.85), s8(6.3)); W_("non", 960, 190, s8(6.5), s8(8.5)); W_("tight2", 960, 190, s8(8.75), T8B + .3)
        mid("II", SX, LY, I8 - .42, Y8 - .55); W_("open", SX, TY, I8, s8(17.4)); W_("tight", SX, TY, s8(18.6), YO + .02, o=.25); mid("Ya", SX, LY, Y8 - .42, s8(20.75)); mid("UU", SX, LY, U8 - .42, W8 - .55); W_("open", SX, TY, U8, s8(24.1)); W_("tight", SX, TY, s8(24.9), WO_ + .02, o=.25); mid("Wa", SX, LY, W8 - .42, TQ1 + .1)
        mid("din", 960, 372, n0["q1"] + 1.6, T9 - .05, GOLD, .3, .82); W_("kas", 960, 610, n0["q1x"] + 2.8, T9 - .05); mid("suq", 960, 372, n0["q2x"] - .1, T11 - .05, GOLD, .3, .82); W_("dam", 960, 610, n0["q2x"] + 2.6, T11 - .05)
        W_("yn", 960, 640, RA(.45), RA(2.4), GOLD, .3); W_("ym", 960, 640, RA(4.3), T10 + .3, GOLD, .5)
        k = win(t, r3 - .9, TQ2, .5, .4)
        if k > .01:
            for q, x in (("a", 1130), ("i", 930), ("u", 730)): w = works(q, t); m = "l" + q; say(fg, m, x - inkoff(m)[0], 720 - inkoff(m)[1], k * (.38 + .62 * w), CREAM * (1 - w) + GOLD * w, 1 + .3 * w)
        mid("dawr", SX, 380, s11(1.1), s11(6.6), d=.4); [mid(m, SX + x, 380, s11(6.9), s11(9.3), CREAM, .4, .7) for m, x in (("mA", 170), ("mI", 0), ("mU", -170))]
        for m, a, b, z in (("UU", s11(9.8), TU, s11(15.7)), ("AA", s11(17.25), TA, s11(22.7)), ("II", s11(24.3), TI, T14 + .1)):
            W_("ma", SX, 330, a, b - .35, GOLD, .5, o=.25); mid(m, SX, LY, b - .02, z, d=.2); k = ez((t - a - .7) / .3) * (1 - ez((t - b + .1) / .25)); w = 200 * (1 - cl((t - a - .8) / (b - a - .9))); k > .01 and w > 2 and thread(fg, SX, 560, w, k)
        for st in AN: a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a))); k > .01 and w > 2 and thread(fg, 960, 246, w, k)
    def thread(fg, x, y, w, k): L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 6. the sounds of things, softly; every place its own surroundings
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); sf(T0, "wings", .35); sf(T0 + 4.2, "wings", .25); sf(T2 + 3.2, "wings", .22)
    [sf(q + .3, "air", .36) for q, *_ in TRIP]; [sf(a - 1.2, "stone", .12) for a, _, _ in CS[1:] + CS2[1:]]; [sf(a - .1, "drop", .26) for a, _ in WD_]; [sf(s1(a), "drop", .24) for a in (12.3, 12.6, 12.9)]; sf(s7(2.1), "drop", .24); [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in AN for i in range(3)]; sf(T9 + 2.4, "leaves", .30)
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.
    PL_ = [(T2, "water", 1.1, 4.), (T3, "wind", .85, 6.), (T6, "birds", .5, 8.), (T7, "night", 2.0, 6.), (T8, "water", 1.0, 16.), (T8B, "wind", .85, 20.), (TQ1, "water", .8, 24.), (T9, "night", 2.0, 14.), (TQ2, "water", .8, 10.), (T11, "wind", .9, 2.), (T14, "night", 1.8, 22.), (L.t - .3, "", 0, 0)]   # two neighbours never the same
    bed("birds", .45, D - .3, T2 + 1.9, 3.); bed("wind", .35, D - .3, T2 + 1.9, 10.); [bed(f, v, a + 1.6, b[0] + 2. if b[1] else b[0], fr) for (a, f, v, fr), b in zip(PL_, PL_[1:])]
    # ---- 7. the closing
    OQ = [s14(x) for x in (6.56, 11.76, 16.66, 22.92)]
    def show(q):
        def fn(c, d, t, u): small_duct(c, t, mixs(SHAPES["yaa"], SHAPES["yal"], ez((u - 1.6) / 1.6)) if q == "yal" else mixs(SHAPES["alif"], SHAPES[q], ez((u - .5) / 1.5)), MX, MY + 10 + d, 860, 1.)
        def g(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return g
    closing(L, "s14", [(SAW(q), x) for q, x in zip(L.steps["s14"]["points"], OQ)], [show(q) for q in ("alif", "yaa", "waa", "yal")], s14(31.5), s14(1.38), YS=(90, 196, 302, 408), size=62); return _quieter(L)
def _quieter(L, q=.4):
    """everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays"""
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S["s14"]) < 5 else .45 if t > L.S["s14"] else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
