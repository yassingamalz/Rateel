"""U2.L1 «الْمَخَارِجُ الْعَامَّةُ الْخَمْسَةُ». Story in NOTES.md: the five springs of the valley stand where the five places of the head are.
One way, no cut: valley before dawn, five lights -> the lights go to the head -> from spring to spring and every time into its place on the head -> pool (first question) -> cave, nose -> tree, al-Husary -> pool -> the head: point yourself -> the valley by day."""
import math, types, cv2, numpy as np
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
class Ride:
    """a title that goes away with the place"""
    def __init__(s, q, k): s.k, s.q, s.id, s.x, s.y = k, q, q.id, q.x, q.y
    def draw(s, cv, t):
        k = s.k(t)
        if k > .01: b = np.zeros_like(cv); s.q.draw(b, t); b *= k; cv *= 1 - b[..., 3:]; cv += b
QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(0., .95), vel=(0., .9))   # from a closed letter into its vowel, as in the movement test
FIVE_ = ("jawf", "halq", "lisan", "shafatan", "khayshum"); NAMES = dict(jawf="الْجَوْفُ", halq="الْحَلْقُ", lisan="اللِّسَانُ", shafatan="الشَّفَتَانِ", khayshum="الْخَيْشُومُ"); SX = 350   # the column beside the head
AT = dict(SPOTS, jawf=(1080, 665)); BY = dict(jawf=(1240, 575), halq=(1570, 705), lisan=(955, 905), shafatan=(406, 555), khayshum=(860, 340))   # where the camera looks for each spring; where its name stands in the valley
def setup(E):
    L = Stage(E, drift=0.); at_, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>"); say = L.say
    # ---- 1. the clock
    D = entry(L, E, 2, 0, UNIT, lambda o, t, u: valley(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=HEART, style="map", heart=20, spaced=True)
    L.nar("s01", D + .4, .9); L.nar("s02", .8, 1.3); L.nar("s03", 3.1, 1.0); L.nar("s04", 3.9, 1.5); L.nar("s05", 3.9, 1.4); L.nar("s06", 3.9, 1.3); L.nar("s07", .9, 1.2); L.quiz("q1", 2.9)
    L.nar("s08", 4.1, 1.5); L.nar("s09", 2.9, .6); NAS = ("114001", .39, 7.30); r1 = L.recite("s09", *NAS, 1.3); r2 = L.recite("s09", *NAS, 1.3); L.quiz("q2", 3.0); L.nar("s10", 2.9, 4.6); L.nar("s14", 3.4, 3.4)
    n = lambda st, x: n0[st] + x; tw = lambda st, w, nth=1, k="n": at_(st, w, k, nth); DV, HOP = 2.2, 3.6; T0 = V.t0 = D - .45   # the light opens while the entrance hands over
    T3, T4, T5, T6, T7, TQ1, T8, T9, TQ2, T10, T14 = [S[k] - .1 for k in ("s03", "s04", "s05", "s06", "s07", "q1", "s08", "s09", "q2", "s10", "s14")]
    for q, d, m in ((T3, DV, "slope"), (T4, HOP, "slope"), (T5, HOP, "slope"), (T6, HOP, "slope"), (TQ1, DV, "pool"), (T8, HOP, "slope"), (T9, DV, "tree"), (TQ2, DV, "pool"), (T10, DV, "slope"), (T14, DV, "valley")): V.move(q, d, m)
    L.PLACES = [("valley", D + 4), ("head jawf", T3 + 2.5), ("halq", T4 + 3), ("lisan", T5 + 3), ("shafatan", T6 + 3), ("first quiz", TQ1 + 1.6), ("khayshum", T8 + 3), ("tree", T9 + 1.6), ("second quiz", TQ2 + 1.6), ("your turn", T10 + 1.6), ("valley by day", T14 + 1.6)]
    DAY = lambda t: float(np.interp(t, (T3, T6, T8, T14), (0., .22, .4, 1.)))   # it becomes day while one learns
    # ---- 2. the mouth: every position ENDS at its second (the sounds are read on the recordings, wave.py)
    s3, s4, s5, s6, s7, s8 = [(lambda st: lambda x: n0[st] + x)(k) for k in ("s03", "s04", "s05", "s06", "s07", "s08")]
    AA, AYN, QAF, BA, NUN = s3(10.64), s4(13.74), s5(13.81), s6(15.43), s8(11.46); UU, WA = s7(11.84), s7(19.04); NU2 = s8(27.30); RC = lambda x: r2 + x - NAS[1] + .03   # RC: a second of al-Husary's file, second time
    KEYS = [(0, "rest", 1), (s3(3.0), "fatha", .9), (s3(4.4), "rest", .8), (s3(6.85), "alif", .8), (s3(7.85), "waw", .7), (s3(8.86), "ya", .7), (s3(9.9), "rest", .7), (AA - .02, "alif", .65), (s3(12.7), "rest", .8), (s3(17.2), "alif", .8), (s3(22.6), "rest", .8), (s3(23.7), "tha", .7), (s3(25.35), "dal", .5), (s3(27.6), "rest", .7),
        (s4(12.4), "ayn", 1.2), (AYN + .16, "fatha", .26, QUICK), (s4(15.3), "rest", .7), (s5(12.5), "qaf", 1.1), (QAF + .25, "fatha", .30, QUICK), (s5(15.4), "rest", .7),
        (s6(5.6), "fa", .5), (s6(6.75), "wawl", .55), (s6(8.0), "ba", .55), (s6(9.1), "meem", .5), (s6(10.3), "rest", .6), (s6(12.3), "ba", .7), (s6(14.1), "fatha", .6), (s6(15.1), "ba", .5), (BA + .17, "fatha", .24, QUICK), (s6(17.0), "rest", .7),
        (s7(8.2), "waw", .8), (UU - .02, "waw", .3), (s7(13.6), "rest", .7), (s7(15.3), "wawl", .8), (s7(18.92), "wawl", .3), (WA + .14, "fatha", .24, QUICK), (s7(20.4), "rest", .7), (s7(22.9), "ya", .7), (s7(25.0), "yal", .6), (s7(28.0), "rest", .7),
        (s8(11.30), "ya", .5), (NUN + .04, "noon", .22), (s8(13.4), "rest", .7), (s8(14.9), "noon", .7), (s8(18.4), "meem", .8), (s8(22.9), "rest", .7), (s8(27.14), "ya", .5), (NU2 + .03, "noon", .2), (s8(31.0), "rest", .6),
        (RC(.40), "qaf", .45), (RC(.56), "waw", .15), (RC(.67), "lam", .15), (RC(1.12), "fatha", .28), (RC(1.40), "ayn", .24), (RC(1.64), "waw", .24), (RC(1.95), "thal", .24), (RC(2.16), "waw", .2), (RC(2.49), "ba", .22), (RC(2.66), "ya", .16, QUICK), (RC(2.82), "ra", .16), (RC(3.02), "fathas", .20), (RC(3.22), "ba", .22), (RC(3.86), "ya", .17, QUICK), (RC(4.05), "noon", .2), (RC(5.12), "alif", .26, QUICK), (RC(6.60), "seen", .3), (RC(7.9), "rest", .7),
        (n("s10", 28.9), "fatha", .8)]; KEYS.sort(key=lambda k: k[0])
    HEARD = [(AA, s3(11.44)), (s4(13.56), s4(14.26)), (s5(13.82), s5(14.40)), (s6(15.24), s6(15.90)), (UU, s7(12.60)), (s7(18.88), s7(19.18)), (s8(11.32), s8(12.12)), (s8(27.16), s8(27.46)), (RC(.44), RC(.96)), (RC(1.09), RC(6.56))]   # the sounds of the voice
    TOLD = [(s3(17.3), s3(21.0)), (s7(8.4), s7(10.9)), (s7(15.4), s7(17.6))]   # what is told, slowly: the sound runs in the open way, or is pressed between the lips
    pose = lambda t: O.act(KEYS, t, HEARD + TOLD); HOLD = lambda t: win(t, s8(26.1), S["s09"] + 9, .3, .3)   # the fingers on the nose
    def flow(o, p, t, x=HX, y=HY, s=HS):
        W_ = P.way(p)
        for a, b in HEARD + TOLD:
            if a - .45 < t < b + .45:
                for i, (l, q) in enumerate(W_):
                    if q > .02: f = O.at_folds(l, P.FOLD); end = .86 if i == 0 and HOLD(t) > .5 else 1.06; O.stream(o, l, x, y, s, t, grow=f * ez((t - a + .45) / .4) + (end - f) * ez((t - a + .02) / (.9 if (a, b) in TOLD else .14)), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / .28)), fold=P.FOLD, amp=.5, wide=.7)
    TIP = {}
    def tip(name):
        """where the tip of the tongue stands in a position"""
        if name not in TIP: a = O.curve(P.place(O.pose(name))["T"], True, 8); TIP[name] = a[a[:, 0].argmin()]
        return TIP[name]
    # what works, and when: (from, to) of every light on the head
    LJ = [(s3(.96), s3(22.0), .8), (s7(4.6), s7(13.2), 1.), (s7(22.5), s7(24.2), 1.)]
    SPARK = [((1284, 640), 170, s4(.9), s4(4.9), 0), ("folds", 95, s4(5.2), s4(6.5), 0), ((1284, 640), 120, s4(6.75), s4(7.95), 0), ("adna", 120, s4(8.2), s4(9.7), 0), ((1284, 640), 135, s4(11.3), AYN + .3, 1),
        ("lisan", 230, s5(.9), s5(6.9), 0), ((1238, 392), 130, s5(11.4), QAF + .1, 1), ("lips", 130, s6(1.0), s6(10.2), 0), ("lips", 100, s6(11.7), BA + .1, 1), ("lips", 110, s7(2.6), s7(4.5), 0), ("lips", 110, s7(15.1), s7(19.5), 1), ("middle", 130, s7(24.8), s7(28.), 1),
        ("dal", 85, s3(23.4), s3(28.), 1), ("noon", 85, NUN, s8(12.6), 1), ("noon", 95, s8(15.5), s8(17.5), 1), ("lips", 100, s8(18.5), s8(22.4), 1), ("noon", 85, NU2, s8(31.), 1), ("khayshum", 240, s8(1.35), s8(9.3), 0), ("khayshum", 240, s8(16.0), s8(17.5), 0), ("khayshum", 240, s8(19.1), s8(22.4), 0)]
    def spark(o, name, r, k, p, x=HX, y=HY, s=HS):
        q = px_(PLACE[name], x, y, s) if name in PLACE else px_(tip(name), x, y, s) if name in ("dal", "noon") else px_((1010, 345), x, y, s) if name == "middle" else px_((784, 440), x, y, s) if name == "lips" else P.at(name, p, x, y, s) if isinstance(name, str) else px_(name, x, y, s); lamp(o, *q, r * s / 5.3, k)
    def mouth(o, t):
        p = pose(t); no = O.way(p)[0][1] * p["voice"] * (1 - HOLD(t)); P.head(o, HX, HY, HS, p, t, lit=dict(nose=.85 * no))
        k = max(win(t, a, b, .5, .7) * q for a, b, q in LJ); k > .01 and hollow(o, p, k * (1 + .08 * math.sin(t * 2.4)))
        flow(o, p, t); sw = win(t, s5(7.1), s5(8.7), .3, .5)
        if sw > .01: u = cl((t - s5(7.2)) / 1.3) * 3; q = [P.at(z, p, HX, HY, HS) for z in ("back", "middle", "front", "tip")]; i = min(2, int(u)); f = u - i; lamp(o, q[i][0] * (1 - f) + q[i + 1][0] * f, q[i][1] * (1 - f) + q[i + 1][1] * f, 120, sw)   # from the farthest back to the tip
        for name, r, a, b, fast in SPARK:
            if a - .5 < t < b + .8: spark(o, name, r, win(t, a, b, .15 if fast else .4, .35 if fast else .5), p)
        for name, a in ASK:
            k = win(t, a, T14 + 9, .35); k *= .32 + .68 * (1 - ez((t - a - 2.2) / .8)); k > .01 and at_place(o, name, p, k)
        h = win(t, s8(25.2), T9 + 9, .9); h > .01 and hand(o, 850 - 960 * (1 - h), 286, 1000, 1.)
    ASK = list(zip(("khayshum", "halq", "shafatan", "lisan", "jawf"), [n("s10", x) + 2.3 for x in (7.12, 11.94, 16.82, 21.68, 26.40)]))
    ASKW = [n("s10", x) - .05 for x in (6.38, 11.38, 16.04, 21.32, 25.92)]; ASKZ = [a - .45 for a in ASKW[1:]]; ASKED = list(zip([q for q, _ in ASK], ASKW, [a for _, a in ASK], ASKZ + [T14 - .05]))   # name, when it is said, when its place lights, when the name goes
    # ---- 3. going through things
    def zoomed(c, fn, u, z1, cx, cy):
        """fn's frame, nearer round cx, cy; u 0 = as it is, 1 = z1 times"""
        if u <= .001: return fn(c)
        a = new(); fn(a); z = math.exp(math.log(z1) * min(u, 1.)); w = (1 / z - 1) / (1 / z1 - 1); X, Y = 960 + (cx - 960) * w, 540 + (cy - 540) * w; c[:] = cv2.warpAffine(a, F([[z, 0, 960 - X * z], [0, z, 540 - Y * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def over_(o, fn, q):
        if q >= 1: return fn(o)
        if q > 0: c = new(); fn(c); o += (c - o) * q
    def dive(o, t, T, A, B, d=DV):
        """A, B = (frame, z1, cx, cy): into A at that point, B is found inside it"""
        p = cl((t - T) / d); q = ez((p - .40) / .20); q < 1 and zoomed(o, A[0], (2 * p) ** 2, *A[1:]); over_(o, lambda c: zoomed(c, B[0], (2 * (1 - p)) ** 2, *B[1:]), q)
    def hop(o, t, T, A, i, j):
        """out of the place A into the valley at spring i, along the valley to spring j, and into its place on the head"""
        p = cl((t - T) / HOP); e = ez((p - .18) / .60); z = 2.3 - .75 * math.sin(math.pi * e) - .5 * (i is None) * (1 - e); a = AT[i] if i else (960, 600); b = AT[j]; c = nearer(z, a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)
        q0, q1 = ez((p - .08) / .16), ez((p - .76) / .16); q0 < 1 and zoomed(o, now(A, t), (p / .24) ** 2, 1.5, SX if i else 960, 850); q0 > 0 and q1 < 1 and over_(o, lambda v: land(v, t, c), q0); over_(o, lambda v: zoomed(v, now(side, t), ((1 - p) / .24) ** 2, 1.5, SX, 850), q1)
    now = lambda f, t: (lambda c: f(c, t))
    # ---- 4. the places
    WORDS = [tw("s02", w) for w in ("الْجَوْفْ،", "وَالْحَلْقْ،", "وَاللِّسَانْ،", "وَالشَّفَتَانْ،", "وَالْخَيْشُومْ.")]; ALL5 = tw("s01", "خَمْسُ"); LIT = dict(zip(FIVE_, (T3, T4 + 1.9, T5 + 1.9, T6 + 1.9, T8 + 1.9)))   # when each light comes for good
    def light_of(name, t):
        i = FIVE_.index(name)
        if t < T3 + DV: return max(.34 * win(t, ALL5 + .15 * i, S["s02"] + 5.5, .6, .8), win(t, WORDS[i] - .05, 1e6, .5))
        return ez((t - LIT[name]) / .5)
    def land(o, t, c=(1., 960, 540)):
        day = DAY(t); valley(o, t, c, day)
        ks = {q: light_of(q, t) for q in FIVE_}
        if max(ks.values()) > .01 and not (T3 <= t < T3 + DV + 1):
            if c[0] == 1.: [spring_light(o, q, k, t) for q, k in ks.items() if k > .01]
            else:
                f = at(*cam(*c)); z = c[0]
                for q, k in ks.items():
                    if k < .01: continue
                    if q == "jawf": pts = [f(*v) for v in RUN]; ribbon(o, pts, 26 * z, .55 * k, 9 * z); ribbon(o, pts, 8 * z, .5 * k, 3 * z, CREAM)
                    else: I.glow(o, *f(*SPOTS[q]), 190 * z, GOLD, .75 * k)
        k = win(t, tw("s14", "أَوَّلًا") - .8, tw("s14", "بَارَكَ") - 1., 1., 1.)
        if k > .01: o *= 1 - .52 * k * np.exp(-((WO.X[None] - 960) / 520) ** 4 - ((WO.Y - 740) / 230) ** 4)[..., None]   # the things of the closing stand in the dark, not on the springs of the valley
    def start(o, t): land(o, t); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); u < 9 and doves(o, t, T0, T0 + 3.6)
    GAPS = lambda t: 70 * (1 - win(t, s6(11.6), s6(13.3), .7, .7)) * (1 - win(t, s6(14.6), BA - .1, .4, .2)) + 8   # the two stones of the gate do what the lips do
    # the thing beside the head
    BESIDE = [("jawf", T3 + 1.0, T4 + 1.3), ("halq", T4 + 1.3, T5 + 1.3), ("lisan", T5 + 1.3, T6 + 1.3), ("shafatan", T6 + 1.3, s7(5.2)), ("jawf", s7(5.2), s7(13.7)), ("shafatan", s7(13.7), s7(21.9)), ("jawf", s7(21.9), s7(24.5)), ("lisan", s7(24.5), TQ1 + 3), ("khayshum", T8 + 1.3, T9 + 3)] + [(q, a - .1, z if z < T14 - 1 else T14 + 3) for q, _, a, z in ASKED]
    def side(o, t):
        slope(o); q = 1.
        for name, a, b in BESIDE:
            if a - .01 < t < b + .5: k = win(t, a, b, .45, .4); k > .01 and (I.glow(o, SX, 850, 240, GOLD, .26 * k), spring(o, name, SX, 985, k, GAPS(t) if name == "shafatan" else 70))
        mouth(o, t)
    def travel(o, t):
        """the five lights leave the valley and stand on the head, each one in its place"""
        u = (t - T3) / DV; start(o, t) if u < .75 else None; over_(o, lambda c: side(c, t), ez((u - .15) / .55)); e = ez((u - .10) / .75); p = pose(t); g = 1 - ez((t - T3 - DV - .5) / .7); m = 40
        a, b = [O.curve(np.array(v, float), n=12) for v in (RUN, hollow_pts(O.pose("alif")))]; a, b = [v[np.linspace(0, len(v) - 1, m).astype(int)] for v in (a, b)]; ribbon(o, a + (b - a) * e, 26 + 36 * e, .55 - .1 * e, 9 + 8 * e); ribbon(o, a + (b - a) * e, 8 + 10 * e, .5 * (1 - e), 3 + 6 * e, CREAM)
        for q in FIVE_[1:]: x, y = SPOTS[q]; X, Y = px_(PLACE[q]); I.glow(o, x + (X - x) * e, y + (Y - y) * e, 190, GOLD, .75 * g)
    # al-Husary: the head in a round window, the letters one after the other
    WX, WY, WR, WS = 330, 730, 285, 3.05; HX2, HY2 = WX - 118, WY - 52; PLN = [("lisan", .40, .98), ("halq", 1.0, 1.52), ("jawf", 1.56, 1.88), ("lisan", 1.90, 2.12), ("shafatan", 2.44, 2.60), ("lisan", 2.74, 2.96), ("shafatan", 3.18, 3.74), ("lisan", 4.0, 4.92), ("khayshum", 4.0, 4.92), ("jawf", 4.98, 6.54), ("lisan", 6.58, 7.3)]
    def works(name, t): return max(win(t, RC(a) - .05, RC(b), .10, .22) for q, a, b in PLN if q == name)
    def window(o, t, k):
        p = pose(t); no = O.way(p)[0][1] * p["voice"]; a, b = new(), np.ones((H, W, 3), F)
        for v in (a, b): P.head(v, HX2, HY2, WS, p, t, lit=dict(nose=.85 * no))
        al = (1 - (b - a)).clip(0, 1); c = L8.img("l7b_inside")[:, :, :3] * .8; c = c * (1 - al) + a
        for q in FIVE_: w = works(q, t); w > .01 and at_place(c, q, p, w, HX2, HY2, WS)
        flow(c, p, t, HX2, HY2, WS); m = np.clip(WR - np.hypot(WO.X[None] - WX, WO.Y - WY), 0, 1).astype(F)[..., None] * k; o *= 1 - m; o += c * m; I.ring(o, WX, WY, WR + 4, WR + 4, GOLD, k, 9)
    def under_tree(o, t):
        tree(o, t); g = max(win(t, r - .3, r + 6.9, .8, .8) for r in (r1, r2)); g > .01 and I.glow(o, 1655, 640, 190, GOLD, .28 * g * (1 + .1 * math.sin(t * 2))); T9 + DV < t < TQ2 and L.probe("reciter", box=(1315, 390, 1870, 910)); k = win(t, r2 - 1.2, TQ2 + 9, .8); k > .01 and window(o, t, k)
    def water(o, t): pool(o); answers(o, t)
    # ---- 5. everything
    def scene(o, t):
        if t < T3: return start(o, t)
        if t < T3 + DV + 1.2: return travel(o, t) if t < T3 + DV else (side(o, t), [I.glow(o, *px_(PLACE[q]), 190, GOLD, .75 * (1 - ez((t - T3 - DV - .5) / .7))) for q in FIVE_[1:]], hollow(o, pose(t), .8 * (1 - ez((t - T3 - DV - .5) / .7))))[0]
        for T, i, j in ((T4, "jawf", "halq"), (T5, "halq", "lisan"), (T6, "lisan", "shafatan")):
            if t < T: return side(o, t)
            if t < T + HOP: return hop(o, t, T, side, i, j)
        if t < TQ1: return side(o, t)
        if t < TQ1 + DV: return dive(o, t, TQ1, (now(side, t), 5., SX, 900), (now(water, t), 4., 960, 900))
        if t < T8: return water(o, t)
        if t < T8 + HOP: return hop(o, t, T8, water, None, "khayshum")
        if t < T9: return side(o, t)
        if t < T9 + DV: return dive(o, t, T9, (now(side, t), 5., SX, 900), (now(under_tree, t), 4., 500, 880))
        if t < TQ2: return under_tree(o, t)
        if t < TQ2 + DV: return dive(o, t, TQ2, (now(under_tree, t), 5., 700, 1000), (now(water, t), 4., 960, 900))
        if t < T10: return water(o, t)
        if t < T10 + DV: return dive(o, t, T10, (now(water, t), 5., 960, 900), (now(side, t), 4., SX, 900))
        if t < T14: return side(o, t)
        if t < T14 + DV: return dive(o, t, T14, (now(side, t), 5., SX, 900), (now(land, t), 4., 960, 700))
        land(o, t)
    L.pose_ = pose; L.HEARD_ = HEARD; L.G_ = dict(AA=AA, AYN=AYN, QAF=QAF, BA=BA, UU=UU, WA=WA, NUN=NUN, NU2=NU2, REC=RC(0)); V.scene = scene
    # ---- 6. the titles, the verse and the questions
    Q = {k: L.steps[k] for k in ("q1", "q2")}; UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)   # three stars: letters are born from them and go back into them
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None, lh=1.5): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col, lh=lh), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, None)); BORN(tw("s01", "الْمَخَارِجُ") - .75, "الْمَخَارِجُ الْعَامَّةُ الْخَمْسَةُ", 118, 960, 150, 1.3, tw("s01", "فَمِنْ") - .3); BORN(tw("s02", "الْمَخْرَجْ.") - .7, "الْمَخْرَجُ", 130, 960, 130, 1.2, WORDS[0] - .3)
    BORN(TQ1 + 1.2, SAW(Q["q1"]["question"]), 88, 960, 140, 1.2, T8 + .1); BORN(T9 + DV - .7, "سُورَةُ النَّاسِ", 88, 620, 110, 1.2, TQ2 + .1); BORN(TQ2 + 1.2, SAW(Q["q2"]["question"]), 88, 960, 140, 1.2, T10 + .1); BORN(T14 + DV - .9, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 170, 1.3)
    VW = ["قُلۡ", "أَعُوذُ", "بِرَبِّ", "ٱلنَّاسِ"]; SEG = [(.40, 1.0), (1.02, 2.46), (2.48, 3.98), (4.0, 6.95)]; w_ = lambda i, h: " ".join(f"<w>{h}</w>" if j == i else f"<w><i>{v}</i></w>" for j, v in enumerate(VW))
    FO_ = [(w_(0, "قُ<i>لۡ</i>"), .40, .63), (w_(0, "<i>قُ</i>لۡ"), .64, .98), (w_(1, "أَ<i>عُوذُ</i>"), 1.0, 1.36), (w_(1, "<i>أَ</i>عُ<i>وذُ</i>"), 1.36, 1.55), (w_(1, "<i>أَعُ</i>و<i>ذُ</i>"), 1.55, 1.90), (w_(1, "<i>أَعُو</i>ذُ"), 1.90, 2.44), (w_(2, "بِ<i>رَبِّ</i>"), 2.46, 2.73), (w_(2, "<i>بِ</i>رَ<i>بِّ</i>"), 2.74, 3.18), (w_(2, "<i>بِرَ</i>بِّ"), 3.20, 3.98), (w_(3, "<i>ٱل</i>نَّ<i>اسِ</i>"), 4.0, 4.93), (w_(3, "<i>ٱلنَّ</i>ا<i>سِ</i>"), 4.94, 6.55), (w_(3, "<i>ٱلنَّا</i>سِ"), 6.57, 6.95)]
    va = L.verse(VW, 140, 620, 310, r1, NAS[1] - .03, SEG, (), until=r2 - .75); vb = L.verse(VW, 140, 620, 310, r2, NAS[1] - .03, SEG, FO_, until=TQ2 + .1); L.B += [(T9 + DV - .2, 1.2, pl(va), SEED(620, 310)), (r2 - .75, .4, pl(vb), None), (TQ2 + .1, .8, None, SEED(620, 310))]
    AN = {st: [(960 + (1 - i) * 540, 815, 235, 58) for i in range(3)] for st in ("q1", "q2")}; EN = dict(q1=T8 + .1, q2=T10 + .1); L.QUIZ_IN = (.04, .12, .04, .12)
    for st in AN: [lab(st + o["id"], SAW(o["text"]), 150) for o in Q[st]["options"]]
    def inkoff(key): A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); return (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
    def answers(o, t):
        for st in AN:
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); slab(o, x, y + dy, 510, 0, k); hot > .004 and slab(o, x, y + dy, 510, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 330, GOLD, .12 * hot * k)
                m = st + "abc"[i]; s = min([1.] + [1.06 * ry / inkoff(st + c)[2] for c in "abc"] + [1.45 * rx / inkoff(st + c)[3] for c in "abc"]); ox, oy, _, _ = inkoff(m); say(o, m, x - ox * s, y - oy * s + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
    # ---- 7. the words beside
    for k, h, s in [(q, NAMES[q], 104) for q in FIVE_] + [("v" + q, NAMES[q], 78) for q in FIVE_] + [("l" + q, NAMES[q], 66) for q in FIVE_] + [("ask0", "مِنْ أَيْنَ يَخْرُجُ الْحَرْفُ<q>؟</q>", 104), ("khala", "خَلَاءُ الْحَلْقِ وَالْفَمِ", 76), ("mA", "ا", 170), ("mU", "و", 170), ("mI", "<q>ي</q>", 160), ("AA", "آ", 260), ("aqall", "أَقَلُّ انْضِغَاطًا", 84), ("yadiq", "يَضِيقُ", 110), ("yughlaq", "يُغْلَقُ", 110), ("hh", "ء هـ", 118), ("eh", "ع ح", 118), ("gk", "غ خ", 118), ("E", "عَ", 250), ("E0", "ع", 230),
        ("n18", "<q>١٨</q> حَرْفًا", 120), ("Q0", "ق", 230), ("Q", "قَ", 240), ("fF", "ف", 130), ("fW", "و", 130), ("fB", "ب", 130), ("fM", "م", 130), ("B0", "ب", 230), ("B", "بَ", 240), ("W", "و", 230), ("Y", "<q>ي</q>", 210), ("Oo", "أُو", 230), ("Wa", "وَ", 240), ("madd", "الْمَدِّيَّةُ", 92), ("nomadd", "غَيْرُ الْمَدِّيَّةِ", 84), ("wasat", "وَسَطُ اللِّسَانِ", 84), ("anf", "التَّجْوِيفُ الأَنْفِيُّ", 76), ("ghun", "الْغُنَّةُ", 124), ("N", "ن", 200), ("Mm", "م", 200), ("Nn", "إِنّْ", 220), ("cut", "تَنْقَطِعُ الْغُنَّةُ", 88), ("Hq", "ح", 230), ("wst", "وَسَطُ الْحَلْقِ<q>،</q> مَعَ الْعَيْنِ", 84), ("yawm", "يَوْم", 200), ("fth", "قَبْلَهَا فَتْحَةٌ", 84), ("ashir", "أَشِرْ بِإِصْبَعِكَ", 100)]: lab(k, h, s)
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=.8, sc=1., o=.4: a - .1 < t < b + .6 and say(fg, k, x, y, win(t, a, b, .35, o), c, sc, wipe=cl((t - a) / d))
        def mid(k, x, y, a, b, c=GOLD, d=.15): a - .1 < t < b + .6 and say(fg, k, x - inkoff(k)[0], y - inkoff(k)[1], win(t, a, b, d, .4), c)
        W_("ask0", 960, 150, tw("s01", "فَمِنْ") - .1, S["s02"] + .7, GOLD, 1.4); [W_("v" + q, *BY[q], a - .05, T3 + .1, CREAM, .5, 1., .5) for q, a in zip(FIVE_, WORDS)]
        W_("jawf", SX, 540, s3(.9), T4 - .05); W_("khala", SX, 680, s3(2.2), s3(6.3), GOLD, 1.); [mid(k, x, 235, s3(a), s3(9.8)) for k, x, a in (("mA", 520, 6.7), ("mU", 360, 7.75), ("mI", 180, 8.75))]; mid("AA", SX, 235, AA - .04, s3(14.2)); W_("aqall", SX, 250, s3(17.3), s3(21.8), GOLD); W_("yadiq", SX, 250, s3(23.5), s3(25.0)); W_("yughlaq", SX, 250, s3(25.2), T4 - .05)
        W_("halq", SX, 555, s4(.85), T5 - .05); [mid(k, SX, y, s4(a), s4(10.2), GOLD, .3) for k, y, a in (("hh", 395, 5.25), ("eh", 252, 6.8), ("gk", 104, 8.22))]; mid("E0", SX, 235, s4(10.5), AYN - .5, GOLD, .3); mid("E", SX, 235, AYN - .18, T5 - .05)
        W_("lisan", SX, 555, s5(.9), T6 - .05); W_("n18", SX, 250, s5(4.8), s5(9.4), GOLD); mid("Q0", SX, 235, s5(9.85), QAF - .4, GOLD, .3); mid("Q", SX, 235, QAF, T6 - .05)
        W_("shafatan", SX, 555, s6(1.0), T7 + .3); [mid(k, x, 235, s6(a), s6(10.2)) for k, x, a in (("fF", 560, 5.45), ("fW", 415, 6.6), ("fB", 280, 7.85), ("fM", 140, 9.0))]; mid("B0", SX, 235, s6(10.65), BA - .4, GOLD, .3); mid("B", SX, 235, BA, T7 + .3)
        mid("W", SX, 235, s7(.4), UU - .42, GOLD, .3); W_("madd", SX, 540, s7(5.0), s7(13.4)); mid("Oo", SX, 235, UU - .02, s7(13.4)); mid("W", SX, 235, s7(13.8), s7(18.48), GOLD, .3); W_("nomadd", SX, 540, s7(14.0), s7(21.2)); mid("Wa", SX, 235, s7(18.88), s7(21.2)); mid("Y", SX, 235, s7(21.7), TQ1 - .05, GOLD, .3); W_("madd", SX, 540, s7(22.7), s7(24.3)); W_("nomadd", SX, 540, s7(24.7), s7(25.85)); W_("wasat", SX, 540, s7(25.95), TQ1 - .05)
        W_("khayshum", SX, 555, s8(1.35), s8(13.8)); W_("anf", SX, 690, s8(3.4), s8(6.2), GOLD, 1.); W_("ghun", SX, 235, s8(6.45), s8(9.45), GOLD); mid("N", 480, 235, s8(9.5), NUN - .3); mid("Mm", 230, 235, s8(9.95), NUN - .3); mid("Nn", SX, 235, s8(11.3), s8(13.9))
        k = win(t, s8(14.4), s8(24.2), .3, .4)
        if k > .01: a, b = win(t, s8(14.4), s8(17.7), .3, .4), win(t, s8(17.8), s8(20.6), .3, .4); c = win(t, s8(20.8), s8(24.2), .3, .4); say(fg, "N", 480 - inkoff("N")[0], 235 - inkoff("N")[1], k * (.35 + .65 * max(a, c)), GOLD); say(fg, "Mm", 230 - inkoff("Mm")[0], 235 - inkoff("Mm")[1], k * (.35 + .65 * max(b, c)), GOLD)
        W_("lisan", SX, 460, s8(15.6), s8(17.6), CREAM, .5); W_("shafatan", SX, 460, s8(18.5), s8(20.6), CREAM, .5); W_("khayshum", SX, 610, s8(16.1), s8(17.6), CREAM, .5); W_("khayshum", SX, 610, s8(19.2), s8(20.6), CREAM, .5); W_("ghun", SX, 555, s8(23.2), s8(25.0), GOLD); mid("Nn", SX, 605, NU2 - .14, s8(28.4)); W_("cut", SX, 640, s8(28.6), T9 - .05, GOLD)
        k = win(t, r2 - .9, TQ2, .5, .4)
        if k > .01: [say(fg, "l" + q, 800, 505 + 82 * i, k * (.38 + .62 * works(q, t)), CREAM * (1 - works(q, t)) + GOLD * works(q, t)) for i, q in enumerate(FIVE_)]
        mid("Hq", 960, 435, n0["q1"] + 2.7, T8 - .05, GOLD, .3); W_("wst", 960, 608, n0["q1x"] + 1.2, T8 - .05); mid("yawm", 960, 435, n0["q2"] + 1.6, T10 - .05, GOLD, .3); W_("fth", 960, 608, n0["q2x"] + 1.7, T10 - .05)
        W_("ashir", SX, 420, n("s10", 1.8), n("s10", 5.6), GOLD, 1.)
        for q, w0, a, z in ASKED:
            W_(q, SX, 420, w0, z, GOLD if t > a else CREAM, .6)
            k = ez((t - w0 - .5) / .3) * (1 - ez((t - a) / .25)); w = 200 * (1 - cl((t - w0 - .6) / (a - w0 - .6))); k > .01 and w > 2 and thread(fg, SX, 560, w, k)
        for st in AN: a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a))); k > .01 and w > 2 and thread(fg, 960, 270, w, k)
    def thread(fg, x, y, w, k): L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 8. the sounds of things, softly; every place its own surroundings
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); sf(T0, "wings", .35); sf(T0 + 3.6, "wings", .25)
    [sf(q + .2, "air", .42) for q in (T3, T4, T5, T6, TQ1, T8, T9, TQ2, T10, T14)]; [sf(q, "drop", .26) for q in WORDS]; [sf(LIT[q] + .1, "drop", .26) for q in FIVE_[1:]]; [sf(a, "drop", .30) for _, a in ASK]; [sf(q, "stone", .10) for q in (s6(12.2), s6(14.9))]; [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in AN for i in range(3)]; sf(T9 + 1.5, "leaves", .30)
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.   # the surroundings go down while somebody speaks and come back in the pauses (thinking time too)
    PL = [(T3, "water", 1.1, 4.), (T4, "night", 2.3, 6.), (T5, "water", 1.0, 16.), (T6, "wind", .85, 4.), (TQ1, "night", 2.0, 14.), (T8, "wind", .95, 16.), (T9, "birds", .6, 8.), (TQ2, "night", 1.8, 22.), (T10, "water", 1.0, 26.), (T14, "birds", .55, 2.), (L.t - .3, "", 0, 0)]   # two neighbours never the same
    bed("night", 1.6, D - .3, T3 + 1.5, 3.); bed("wind", .40, D - .3, T3 + 1.5, 10.); [bed(f, v, a + 1.2, b[0] + 1.6 if b[1] else b[0], fr) for (a, f, v, fr), b in zip(PL, PL[1:])]; bed("water", .5, T14 + 1.2, L.t - .3, 9.); L.sound(T14 + 2.4, "bird", "0.5")
    # ---- 9. the closing
    OQ = [tw("s14", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا", "خَامِسًا")]
    def show(q):
        def fn(c, d, t, u): I.glow(c, MX, MY - 10 + d, 230 * (1 + .05 * math.sin(u * 2.4)), GOLD, .42 * ez((u - .4) / .6)); spring(c, q, MX, MY + 150 + d, 1., 14 + 60 * (.5 + .5 * math.cos(max(0., u - 1.) * 1.6)))
        def g(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return g
    closing(L, "s14", [(SAW(q), x) for q, x in zip(L.steps["s14"]["points"], OQ)], [show(q) for q in FIVE_], tw("s14", "بَارَكَ") - .3, tw("s14", "أَحْسَنْتَ"), YS=(80, 172, 264, 356, 448), size=58); return _quieter(L)
# everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays
def _quieter(L, q=.4):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S["s14"]) < 5 else .45 if t > L.S["s14"] else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
