"""U1.L2 «أَعْضَاءُ النُّطْقِ». Story in NOTES.md: one breath on a mirror. We go into the mirror and follow the breath: folds, epiglottis, door of the soft palate, roof, tongue, teeth, lips; there it is a letter.
One way, no cut: room at night, the sky in the mirror -> fog -> into the mirror (one head, the camera goes along the breath; into the tongue and out of it seen from above; into a tooth and out of the two rows) -> out of the mirror, dawn -> through the plain wall to the roof, al-Husary -> over the parapet, the town."""
import json, math, os, types, cv2, numpy as np, world as WD
from kit import Stage, ez
from scenes import *
from scenes import F, _q
import scenes as SC
from entry import entry
from recap import closing, CX as MX, CY as MY
cl = lambda x, a=0., b=1.: max(a, min(b, x)); win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1)); MINT = F((.74, 1., .62)); INK = F((.16, .24, .10))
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
DAD = [(1075, 226, 46)] + [(960 + x * 1.5, 435 + y * 1.5, r * 1.35) for x, y, r in ((178, -30, 17), (118, -72, 14), (48, -46, 13), (-14, 8, 17), (72, 24, 13), (150, 16, 14), (-20, -44, 15), (-30, 62, 13), (-82, 106, 16), (-150, 98, 13), (-196, 46, 15), (-190, -14, 18))]   # the sign of unit 1 stands in the mirror
WAYS = [[4, 3, 2, 1, 6, 5, 4], [7, 4, 8, 9, 10, 11, 12]]
def setup(E):
    L = Stage(E, drift=0.); at_, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>"); say = L.say
    # ---- 1. the clock
    UNIT = [("u1pen", (128, 13, 855, 595), 330), ("u1mirror", (198, 9, 695, 600), 300), ("u1anvil", (169, 19, 749, 582), 300)]
    D = entry(L, E, 1, 1, UNIT, lambda o, t, u: night(o, t, 1 + .5 * (1 - ez(u / .98)) ** 2), moon=(1075, 226), style="map", heart=46)
    L.nar("s01", D + .4, 1.7); L.nar("s02", 1.0, 1.0); L.nar("s03", .6, .9); L.nar("s04", .4, 1.0); L.nar("s05", .4, 1.5); L.nar("s06", .5, .9); L.nar("s07", .6, 1.1); L.nar("s08", 1.7, 1.2); L.quiz("q1", 1.5); again = L.t - .4; L.t += 1.4
    L.nar("s09", 2.0, 1.0); L.nar("s10", .9, .5); last = L.t; L.t += 2.2; L.quiz("q3", 3.0); L.nar("s11", 2.6, .5); r1 = L.recite("s11", "090008", .22, 7.02, .5); r2 = L.recite("s11", "090009", .60, 7.0, 1.0); L.quiz("q2", 1.6); L.nar("s14", 3.2, 4.2)
    n = lambda st, x: n0[st] + x; end = lambda st, k="n": n0[st if k == "n" else st + "x"] + L.dur(st, k)
    T1, T8, TQ1, T9, TB9, T3, T11, T14 = S["s02"] - .9, S["s08"] - .2, S["q1"] - .1, S["s09"] - .1, n("s09", 19.72), S["q3"] - .1, S["s11"] - .1, S["s14"] - .1; D1, D8, D9, DB9, D3, D11, D14 = 2.6, 2.2, 2.3, 1.9, 2.9, 2.8, 3.4
    for q in ((T1, D1, "mirror"), (T8, D8, "above"), (TQ1, 1.6, "three"), (T9, D9, "teeth"), (TB9, DB9, "head"), (T3, D3, "room dawn"), (T11, D11, "roof"), (T14, D14, "town")): V.move(*q)
    L.PLACES = [("room", D), ("mirror", T1 + 1.5), ("tongue above", T8 + 1.4), ("mirrors", TQ1 + 1.), ("teeth", T9 + 1.4), ("head", TB9 + 1.2), ("room dawn", T3 + 1.5), ("roof", T11 + 1.5), ("town", T14 + 2.)]
    # ---- 2. the mouth: every position ENDS at its second (the sounds are read on the recordings)
    a5, m5, m5b, i7, u7, th9 = n("s05", 11.14), n("s05", 18.20), n("s05", 19.12), n("s07", 15.34), n("s07", 18.57), n("s09", 26.63); x1 = n0["q1x"]; ag0 = again + .15   # ag0: «أَمْ» is heard once more after the explanation: 18.10 of s05 at ag0
    KEYS = [(0, "rest", 1), (n("s02", 5.2), "alif", .9), (n("s02", 6.9), "rest", .8), (n("s02", 11.2), "alif", 1.1), (n("s02", 17.6), "rest", 1.1),
        (n("s04", 5.2), "hold", .8), (n("s04", 6.9), "swallow", 1.0), (n("s04", 9.7), "rest", .8),
        (n("s05", 5.95), "alif", 1.1), (n("s05", 13.75), "rest", 1.3), (m5, "fatha", .5), (m5 + .16, "meem", .26), (m5b + 1.0, "rest", .7),
        (n("s06", 2.0), "alif", 1.1), (n("s06", 11.7), "jeem", 1.2), (n("s06", 13.6), "alif", 1.1), (n("s06", 16.6), "nas", .8), (n("s06", 17.7), "alif", .8), (n("s06", 19.2), "nas", 1.0), (n("s07", .6), "rest", 1.1),
        (i7 - .08, "ya", 1.5), (n("s07", 16.5), "rest", .8), (u7 - .05, "waw", 1.4), (n("s07", 19.9), "rest", .9),
        (TQ1 + 2., "rest", .5), (x1 - .3, "meem", .5), (ag0 + .10, "fatha", .5), (ag0 + .26, "meem", .26), (ag0 + 2.0, "rest", .8),
        (n("s09", 23.9), "tha", 1.0), (th9 - .1, "fatha", .7), (th9 + .22, "tha", .28), (n("s09", 28.3), "rest", .8),
        (n("s10", 1.6), "alif", .9), (n("s10", 3.3), "meem", .8), (n("s10", 7.0), "waw", 1.2), (n("s10", 9.2), "rest", .9), (last + .12, "waw", 1.3), (last + 1.9, "rest", 1.0)]
    HEARD = [(a5, n("s05", 11.84)), (m5, m5b), (i7, n("s07", 15.88)), (u7, n("s07", 19.08)), (ag0 + .10, ag0 + 1.02), (th9, th9 + .19), (last + .10, last + .61)]   # the sounds of the voice
    TOLD = [(n("s03", 11.6), n("s03", 15.6))]   # what is told: the folds tremble in slow motion
    BREATH = [(n("s02", 2.6), n("s02", 6.1), 1), (n("s02", 6.5), n("s02", 9.8), 0), (n("s03", 7.1), n("s03", 10.4), 0), (n("s05", 7.3), n("s05", 9.9), 1), (n("s05", 15.2), n("s05", 17.4), 0), (th9 + .17, th9 + .75, 1)]   # (from, to, 0 through the nose / 1 through the mouth)
    def pose(t): p = O.act(KEYS, t, HEARD + TOLD, [(a, b) for a, b, _ in BREATH[:-1]]); return dict(p, folds=max(p["folds"], ez(p["cover"]))) if p.get("cover", 0.) > .01 else p
    def flow(o, p, x, y, s, t):
        W_ = P.way(p)
        for a, b, i in BREATH:
            if a - .1 < t < b + .6: short = b - a < 1; O.stream(o, W_[i][0], x, y, s, t, grow=1.06 if short else (.60 if i == 0 and s > 7.8 else 1.06) * cl((t - a) / 1.5) ** .8, k=win(t, a, b, .10 if short else .3, .2 if short else .5), wide=.85, fold=P.FOLD)
        a, b = n("s10", 9.7), last - .1   # «وَهٰكَذَا صَارَ النَّفَسُ حَرْفًا»: the breath comes up and waits under the folds
        if a < t < b + .3: l = W_[0][0]; O.stream(o, l, x, y, s, t, grow=O.at_folds(l, P.FOLD) * cl((t - a) / 1.6), k=win(t, a, b, .3, .25), wide=.85, fold=P.FOLD)
        for a, b in HEARD + TOLD:
            if a - .45 < t < b + .45:
                for l, q in W_:
                    if q > .02: f = O.at_folds(l, P.FOLD); O.stream(o, l, x, y, s, t, grow=f * ez((t - a + .45) / .4) + ((.60 if (a, b) in TOLD else 1.06) - f) * ez((t - a + .02) / (.14 if b - a < 3 else .9)), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b) / (.12 if a == th9 else .3))), fold=P.FOLD, amp=.5, wide=.7)
    # ---- 3. the camera inside the mirror: (from, how long, size, x, y of the upper front teeth)
    HK = [(0, 1, 5.5, 860, 441), (S["s03"] - .3, 1.9, 8., 720, 152), (S["s04"] - .1, 1.6, 8., 720, 250), (n("s04", 9.5), 1.6, 6.6, 800, 330), (S["s05"] - .3, 1.5, 5.5, 900, 441), (S["s06"] - .4, 1.7, 7.4, 800, 470), (S["s07"] - .1, 1.7, 7.4, 800, 370), (T8 + 3, .1, 5.5, 900, 441), (TB9 - .5, .1, 8.8, 640, 510), (S["s10"] - .2, 1.6, 7.5, 760, 470), (n("s10", 8.6), 1.7, 5.5, 900, 441), (last + .85, 1.35, 8., 722, 498)]
    def hcam(t):
        s, x, y = HK[0][2:]
        for t0, d, a, b, c in HK[1:]:
            e = ez((t - t0) / d)
            if e <= 0: break
            z = s * (a / s) ** e; w = e if abs(a - s) < .3 else (z - s) / (a - s); s, x, y = z, x + (b - x) * w, y + (c - y) * w
        return s, x, y
    tw = lambda st, w, nth=1, k="n": at_(st, w, k, nth)
    def lit(t):
        g = lambda *q: max([win(t, a, b, .4, .5) for a, b in q] + [0.]); s2, s4, s5, s6, s7 = (lambda st: lambda x: n(st, x))("s02"), (lambda x: n("s04", x)), (lambda x: n("s05", x)), (lambda x: n("s06", x)), (lambda x: n("s07", x))
        return dict(nose=.9 * g((s2(6.8), s2(9.9)), (s5(15.6), s5(20.2)), (x1 + 5.6, ag0 + 1.6)), folds=g((n("s03", 5.3), n("s03", 15.6))), epiglottis=g((s4(1.6), s4(9.0))), soft=g((s5(2.8), s5(7.2)), (s5(12.5), s5(14.2)), (s6(13.7), s6(17.4))), hard=.9 * g((s6(7.6), s6(12.9))), tongue=.6 * g((s7(1.2), s7(5.6))), teeth=.8 * g((n("s09", 21.2), n("s09", 25.6))))
    def food(t):
        """a bite of a date: ON the tongue, under the soft palate, over the bent epiglottis, into the gullet behind the windpipe"""
        u = (t - n("s04", 4.5)) / 3.9
        if not 0 < u < 1: return None
        q_ = P.place(pose(t)); T_ = O.curve(q_["T"], True, 10); X = np.arange(880, 1236, 8.); top_ = np.array([T_[abs(T_[:, 0] - x) < 7][:, 1].min() if (abs(T_[:, 0] - x) < 7).any() else 560. for x in X]) - 15; roof_ = np.interp(X, (866, 890, 922, 978, 1040, 1098, 1300), (396, 366, 345, 337, 337, 344, 362)) + 15
        Q = np.vstack([np.stack([X, np.maximum(top_, roof_)], 1)[:-6], [(1262, 560), (1280, 640), (1290, 700), (1304, 780), (1306, 850), (1308, 960)]]); Q = O.curve(Q, n=8); d_ = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; e = d_[-1] * (.10 + .20 * ez(u / .36) + .70 * ez((u - .34) / .66)); at__ = lambda z: np.array([np.interp(z, d_, Q[:, i]) for i in (0, 1)]); a, b, q = at__(e - 22), at__(e + 22), at__(e); k = ez(u / .10) * (1 - ez((u - .88) / .10))
        return lambda v: date(v, q[0], q[1], 64, math.atan2(b[1] - a[1], b[0] - a[0]), k)
    def cavity(o, p, x, y, s, k):
        """«الْجَوْفُ»: the empty room of throat and mouth shines"""
        if k > .01: l = P.way(p)[1][0]; q = O.px(l, x, y, s); m = np.zeros((H, W), F); c = np.cumsum(np.r_[0, np.hypot(*np.diff(q, axis=0).T)]); a, b = np.argmin(abs(l[:, 1] + 62)), np.argmin(abs(l[:, 0] - 6) + 40 * (np.arange(len(l)) < 60)); cv2.polylines(m, [np.round(q[a:b] * 16).astype(np.int32)], False, 1., int(17 * s), cv2.LINE_AA, 4); m = cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 2.); m = cv2.resize(m, (W, H))[..., None]; dk = np.clip(1.6 - cv2.GaussianBlur(o.max(-1), (0, 0), 1.2)[..., None] * 3.6, 0, 1); o += (GOLD * .82 - o) * m * dk * k * .46
    def head(o, t, z=None, c=None):
        """z = ready matrix of a zoom (from cam) put over the camera of the lesson"""
        s, x, y = c or hcam(t)
        if z: s, x, y = s * z[0], x * z[0] + z[3], y * z[0] + z[4]
        p = pose(t); f = food(t); P.head(o, x, y, s, p, t, lit=lit(t), under=f); cavity(o, p, x, y, s, win(t, n("s02", 10.5), n("s02", 17.3), .7, .6)); flow(o, p, x, y, s, t); return p, x, y, s
    # ---- 4. inside the mirror, along the way
    zo = lambda z1, u: math.exp(math.log(z1) * u)
    def aim(z1, cx, cy, u): z = zo(z1, u); w = (1 / z - 1) / (1 / z1 - 1); return cam(z, 960 + (cx - 960) * w, 540 + (cy - 540) * w)
    def dive(o, t, T, d, A, B):
        p = cl((t - T) / d); q = ez((p - .42) / .16)
        if q < 1: A(o, (2 * p) ** 2)
        if q > 0:
            c = o if q >= 1 else new(); B(c, (2 * (1 - p)) ** 2)
            if q < 1: o += (c - o) * q
    def on(c, u, z1, cx, cy, fn):
        """a flat picture on the ground of the mirror, nearer round cx, cy"""
        if u <= .001: inside(c); return fn(c)
        a, b = new(), np.ones((H, W, 3), F); fn(a); fn(b); m = np.float32(aim(z1, cx, cy, u)); m = F([[m[0], 0, m[3]], [0, m[0], m[4]]]); a, b = [cv2.warpAffine(v, m, (W, H), flags=cv2.INTER_LINEAR, borderValue=(e, e, e)) for v, e in ((a, 0.), (b, 1.))]; inside(c); c[:] = c * (b - a).clip(0, 1) + a
    G9 = [("thanaya", "الثَّنَايَا", "٤", 1, "ثَنَايَا"), ("rabaiyat", "الرَّبَاعِيَاتُ", "٤", -1, "رَبَاعِيَات"), ("anyab", "الأَنْيَابُ", "٤", 1, "أَنْيَاب"), ("dawahik", "الضَّوَاحِكُ", "٤", -1, "ضَوَاحِك"), ("tawahin", "الطَّوَاحِنُ", "١٢", 1, "الطَّوَاحِن"), ("nawajidh", "النَّوَاجِذُ", "٤", -1, "نَوَاجِذ")]
    G0 = [n("s09", x) for x in (4.2, 6.8, 8.8, 10.65, 12.5, 17.2)]; G1 = G0[1:] + [TB9 + .3]
    def rows(o, t, k=1.): teeth(o, k, {g[0]: win(t, a, b - .1, .35, .35) for g, a, b in zip(G9, G0, G1)})
    TT = tooth(0, 1, False); XQ = (1430, 960, 490); YQ, WQ = 610, 410
    def top(o, t, dy=0.): SC.TGY, z = SC.TGY + dy, SC.TGY; above(o, 1., ez((t - tw("s08", "الْحَافَّة") + .15) / 1.9), t); SC.TGY = z
    def three(o, t):
        """the first question: three small mirrors; the right one stays, and the head comes to show it"""
        a, b = L.quizzes["q1"]; go = ez((t - x1 + .5) / 1.3); out_ = ez((t - T9 + .55) / .5)
        for i, x in enumerate(XQ):
            k = win(t, n0["q1"] - .5 + .2 * i, 1e9, .6); dy = 60 * (1 - k)
            if k < .01: continue
            hot = ez((t - b) / .5); X = x; k *= (1 - go) if i != 1 else (1 - out_); X = 960 + (285 - 960) * go if i == 1 else x; w = WQ * (1 - .10 * go)
            glass3(o, X, YQ + dy, w, 0, k); hot > .004 and glass3(o, X, YQ + dy, w, 1 if i == 1 else 2, k * hot); hot > 0 and i == 1 and I.glow(o, X, YQ, 330, GOLD, .16 * hot * k)
    def inner(o, t):
        if t < T8: inside(o); return head(o, t)
        if t < T8 + D8:
            s, x, y = hcam(T8); q = O.px(F([[52, -12]]), x, y, s)[0]
            def A(c, u): inside(c); head(c, t, aim(5.2, q[0], q[1], min(u, 1.)))
            return dive(o, t, T8, D8, A, lambda c, u: on(c, min(u, 1.), 3.4, 960, 330, lambda v: top(v, t)))
        if t < TQ1: inside(o); return top(o, t)
        if t < T9 + D9:
            e = ez((t - x1 + .7) / 1.7); c = (5.5, 900 + 1500 * (1 - e), 441.)
            def A(v, u):
                inside(v)
                if t < TQ1 + 1.7: top(v, t, 1250 * ez((t - TQ1) / 1.6))
                three(v, t); e > .001 and head(v, t, aim(9., 900 + 12, 441 - 42, min(u, 1.)) if u > 0 else None, c)
            return A(o, 0.) if t < T9 else dive(o, t, T9, D9, A, lambda v, u: on(v, min(u, 1.), 5.0, TT[0], TT[1], lambda w: rows(w, t)))
        if t < TB9: inside(o); return rows(o, t)
        if t < TB9 + DB9:
            s, x, y = hcam(t)
            def B(c, u): inside(c); head(c, t, aim(6., x + 19, y - 66, min(u, 1.)) if u > 0 else None)
            return dive(o, t, TB9, DB9, lambda c, u: on(c, min(u, 1.), 5.0, TT[0], TT[1], lambda w: rows(w, t)), B)
        inside(o); return head(o, t)
    # ---- 5. the room
    tf = tw("s01", "تَنَفَّسْ") + .1; FX, FY = 960, 690
    def sky_(o, t): lay(o, "l2b_sky"); stars(o, t)
    def night(o, t, z=1.):
        def glass(v): sky_(v, t); fog(v, FX, FY, .60 * ez((t - tf) / 2.6), 0., .93)
        room(o, t, (z, 960, 540 + (494 - 540) * min(1., z - 1)), glass)
    def go_in(o, t):
        u = (t - T1) / D1; e = ez(u); c = between((1., 960, 540), (2.85, *DISC[:2]), e)
        def glass(v):
            q = .74 + .26 * ez(u * 1.02); a = new(); inner(a, t); f = at(*cam(*c)); X, Y = f(*DISC[:2]); X, Y = X + (960 - X) * e, Y + (540 - Y) * e; v[:] = cv2.warpAffine(a, F([[q, 0, X - 960 * q], [0, q, Y - 540 * q]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            s = 1 - ez((u - .02) / .16)
            if s > 0: b = new(); sky_(b, t); v += (b - v) * s
            fog(v, FX, FY - 30 * e, .60, ez((u - .06) / .74), .93)
        room(o, t, c, glass, 0.)
    R0, R1 = (2.85, *DISC[:2]), (1.5, 646.2, 494.2)
    def dawn(o, t, c=None):
        c = c or between(R0, R1, ez((t - T3) / D3))
        def glass(v):
            inside(v); p, x, y, s = head(v, t); g = win(t, tw("q3", "الْجُزْء") - .5, T11 - .5, .7, .4)
            if g > .01: X, Y = P.at("uvula", p, x, y, s); Y -= 8; r = np.exp(-((WO.X[None] - X) / 34) ** 4 - ((WO.Y - Y) / 62) ** 4)[..., None]; a = v.max(-1, keepdims=True) > .16; v += (np.minimum(v * F((.7, 1.5, 1.5)) + F((.05, .30, .42)), 1) - v) * r * cv2.GaussianBlur(np.float32(a), (0, 0), 2.)[..., None] * g; I.glow(v, X, Y, 130 * (1 + .06 * math.sin(t * 3)), GOLD, .42 * g)
        room(o, t, c, glass, ez((t - T3) / 1.2)); answers(o, t)
    # ---- 6. everything
    def scene(o, t):
        if t < T1: return night(o, t)
        if t < T1 + D1: return go_in(o, t)
        if t < T3: return inner(o, t)
        if t < T11: return dawn(o, t)
        if t < T11 + D11:
            def A(c, u): u = min(u, 1.); z = 1.5 * zo(4., u); w = (1 / z - 1 / 1.5) / (1 / 6. - 1 / 1.5); dawn(c, t, (z, 646.2 + (250 - 646.2) * w, 494.2 + (420 - 494.2) * w))
            def B(c, u): u = min(u, 1.); z = zo(5., u); w = (1 / z - 1) / (1 / 5. - 1); roof(c, t, (z, 960 + (480 - 960) * w, 540 + (430 - 540) * w))
            return dive(o, t, T11, D11, A, B)
        if t < T14 + D14:
            e = ez((t - T14) / D14); roof(o, t, (1., 960, 540 - 1130 * e), e); g = max(win(t, r1 - .4, r1 + 6.8, .8, .8), win(t, r2 - .4, r2 + 6.4, .8, .8)); g > .01 and I.glow(o, 1600, 745, 230, GOLD, .30 * g * (1 + .1 * math.sin(t * 2))); t < T14 and L.probe("reciter", box=(1300, 400, 1790, 1012))
            g = win(t, b2 + .3, T14 - .3, .6, .4); g > .01 and P.folds_top(o, 1530, 178, 138, dict(O.pose("rest"), voice=ez((t - tw("q2", "يَهْتَزّ", 1, "x") + .3) / .4) * g, folds=ez((t - tw("q2", "يَهْتَزّ", 1, "x") + .6) / .5)), t, k=g); return answers(o, t)
        town(o)
    L.pose_ = pose; V.scene = scene; b2 = L.quizzes["q2"][1]
    # ---- 7. the titles and the questions
    Q = {k: L.steps[k] for k in ("q1", "q2", "q3")}; UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)   # three stars: letters are born from them and go back into them
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, pl(L.sh(L.E.constellation(DAD, WAYS, D - .62))))); M.append((tw("s01", "أَعْضَاءُ") - .75, 1.3, pl(Ride(tx("أَعْضَاءُ النُّطْقِ", 132, 960, 330, GOLD), lambda t: UP(t, T1 + .2)))))
    BORN(TQ1 + 1.0, SAW(Q["q1"]["question"]), 84, 960, 170, 1.2, x1 - .3); BORN(T3 + D3 - .6, SAW(Q["q3"]["question"]), 72, 375, 190, 1.2, T11 + .1); BORN(T11 + D11 - .7, "سُورَةُ الْبَلَدِ", 96, 580, 150, 1.2, S["q2"] + .2); BORN(S["q2"] + 1.0, SAW(Q["q2"]["question"]), 84, 580, 150, 1.2, T14 + .2); BORN(T14 + D14 - 1.0, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, 1.4)
    va = L.verse("أَلَمۡ نَجۡعَل لَّهُۥ عَيۡنَيۡنِ".split(), 128, 580, 390, r1, .22, [(.28, 1.25), (1.25, 2.25), (2.25, 3.75), (3.75, 6.65)], (), until=S["q2"] + .1); vb = L.verse("وَلِسَانٗا وَشَفَتَيۡنِ".split(), 150, 580, 660, r2, .60, [(.68, 2.55), (2.55, 6.6)], [("<w>وَلِسَانٗا</w> <w><i>وَشَفَتَيۡنِ</i></w>", .72, 2.5), ("<w><i>وَلِسَانٗا</i></w> <w>وَشَفَتَيۡنِ</w>", 2.6, 6.5)], until=S["q2"] + .1); L.B += [(T11 + D11 - .2, 1.3, pl(va, vb), SEED(580, 500)), (S["q2"] + .1, .9, None, SEED(580, 150))]   # the verses go into the stars from which the question is born
    PW, PH = 620, 173; PY = {"q3": (400, 620, 840), "q2": (355, 555, 755)}; PX = {"q3": 375, "q2": 580}; AN = {"q1": [(x, YQ, WQ / 2, WQ / 2) for x in XQ]}; AN.update({st: [(PX[st], y, PW / 2, PH / 2) for y in PY[st]] for st in PY}); EN = dict(q3=T11 - .1, q2=T14 - .1); L.QUIZ_IN = dict(q1=(.13,) * 4, q2=(.05, .11, .05, .11), q3=(.05, .11, .05, .11))
    for st, z in (("q1", 190), ("q2", 100), ("q3", 100)): [lab(st + o["id"], SAW(o["text"]), z) for o in Q[st]["options"]]
    def inkoff(key): A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); return (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
    def answers(o, t):
        for st in ("q3", "q2"):
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, _, _) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); plaque(o, x, y + dy, PW, 0, k); hot > .004 and plaque(o, x, y + dy, PW, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 400, GOLD, .12 * hot * k)
                m = st + "abc"[i]; s = min(1., 92 / max(inkoff(st + c)[2] for c in "abc")); ox, oy, _, _ = inkoff(m); say(o, m, x - ox * s, y - oy * s + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
    # ---- 8. the names: a line goes from the name and ENDS on the organ
    NM = 100; NAMES = []   # (label, x, y, organ or None, from, to, meaning label or None, side)
    def name(key, html, x, y, organ, a, b, mean=None, size=NM, side=None): lab(key, html, size); mean and lab(key + "_", mean, 80); NAMES.append((key, x, y, organ, a, b, bool(mean), side))
    s2, s3, s4, s5, s6, s7, s9 = [(lambda st: lambda x: n(st, x))(k) for k in ("s02", "s03", "s04", "s05", "s06", "s07", "s09")]
    name("fam", "الْفَمُ", 330, 560, "lips", s2(5.2), s2(9.9)); name("khay", "الْخَيْشُومُ", 330, 190, "khayshum", s2(6.7), s2(10.0), "أَقْصَى الأَنْفِ مِنَ الدَّاخِلِ"); name("jawf", "الْجَوْفُ", 330, 700, "jawf", s2(12.7), s2(17.5), "خَلَاءُ الْحَلْقِ وَالْفَمِ")
    name("aqsa", "أَقْصَى الْحَلْقِ", 330, 860, "folds", s3(1.25), s3(5.0), "أَبْعَدُهُ عَنِ الْفَمِ"); name("watar", "الْوَتَرَانِ الصَّوْتِيَّانِ", 320, 900, "folds", s3(5.5), S["s04"] - .1)
    name("mizmar", "لِسَانُ الْمِزْمَارِ", 320, 960, "epiglottis", s4(1.35), s4(9.0), None); name("adna", "أَدْنَى الْحَلْقِ", 300, 860, "root", s4(10.25), S["s05"] - .2, "أَقْرَبُهُ إِلَى الْفَمِ")
    name("rikhw", "الْحَنَكُ الرِّخْوُ", 300, 560, "soft", s5(3.1), s5(8.2)); name("mfam", "مِنَ الْفَمِ", 300, 700, None, s5(9.5), s5(12.4)); name("mkhay", "مِنَ الْخَيْشُومِ", 300, 700, None, s5(16.4), s5(20.6))
    z = S["s07"] - .15; name("lith", "اللِّثَةُ", 250, 690, "gum", s6(4.15), s6(12.9), None, 88); name("muq", "مُقَدَّمُ الْحَنَكِ", 290, 530, "fore", s6(5.6), s6(12.9), None, 88); name("azm", "الْحَنَكُ الْعَظْمِيُّ", 290, 260, "hard", s6(7.4), s6(12.9), "الصُّلْبُ<q>،</q> ثَابِتٌ", 80); name("lah", "الْحَنَكُ اللَّحْمِيُّ", 290, 260, "soft", s6(13.6), z, "الرِّخْوُ<q>،</q> يَتَحَرَّكُ", 80); name("lahat", "اللَّهَاةُ", 290, 620, "uvula", s6(17.9), z, "لَحْمَةٌ مُتَدَلِّيَةٌ", 88)
    z = s7(13.0); name("jidh", "جِذْرُهُ", 300, 960, "root", s7(6.7), z); name("aq", "أَقْصَاهُ", 300, 800, "back", s7(8.7), z); name("wa", "وَسَطُهُ", 300, 240, "middle", s7(9.95), z); name("tar", "طَرَفُهُ", 300, 400, "front", s7(11.2), z); name("ras", "رَأْسُهُ", 300, 560, "tip", s7(12.4), z + .5)
    name("wa2", "يَرْتَفِعُ وَسَطُهُ", 300, 240, "middle", s7(13.4), s7(16.2)); name("aq2", "يَرْتَفِعُ أَقْصَاهُ", 300, 240, "back", s7(16.5), s7(19.4)); name("lips", "الشَّفَتَانِ", 290, 220, "lips", n("s10", 1.0), n("s10", 9.0))
    name("ath", "أَطْرَافُ الثَّنَايَا", 335, 115, "teeth", s9(21.6), s9(28.0), None, 86); name("atl", "طَرَفُ اللِّسَانِ", 270, 900, "tip", s9(23.5), s9(28.0))
    for i, (g, h, c, sd, w) in enumerate(G9): lab("t" + g, h, 92); lab("n" + g, f"<q>{c}</q>", 130)
    for k, h, s in (("how", "كَيْفَ يَصِيرُ<br>النَّفَسُ حَرْفًا<q>؟</q>", 88), ("nafas", "نَفَسٌ", 110), ("sawt", "صَوْتٌ", 110), ("A", "ا", 300), ("Mm", "مۡ", 300), ("I", "إِيـ", 240), ("U", "أُو", 260), ("Th", "أَثۡ", 260), ("Me", "م", 300), ("Wa", "و", 300), ("haf", "الْحَافَّةُ", 110), ("h1", "أَقْصَى", 92), ("h2", "أَدْنَى", 92), ("h3", "مُنْتَهَى", 92), ("n32", "<q>٣٢</q>", 230), ("sinn", "سِنًّا", 100), ("harf", "حَرْفٌ", 110)): lab(k, h, s)
    def half(key, s=1.): return inkoff(key)[3] / 2 * s
    def thread(fg, a, b, u, k, col=CREAM):
        """the line grows from the name to the organ and ends there with a point"""
        if k < .01 or u <= 0: return
        a, b = np.asarray(a, float), np.asarray(b, float); q = a + (b - a) * u; I_ = lambda v: tuple(int(round(z * 16)) for z in v)
        for w, c, r in ((9, F((.05, .09, .03)), 15), (4, col, 10)):
            y = np.zeros((H, W), np.uint8); cv2.line(y, I_(a), I_(q), 255, w, cv2.LINE_AA, 4); u > .98 and cv2.circle(y, I_(b), r * 16, 255, -1, cv2.LINE_AA, 4); x0, x1_ = sorted((int(a[0]), int(b[0]))); y0, y1 = sorted((int(a[1]), int(b[1]))); sl = np.s_[max(0, y0 - 20):y1 + 21, max(0, x0 - 20):x1_ + 21]; m = (y[sl].astype(F) / 255 * k * (.55 if w == 9 else 1.))[..., None]; fg[sl] = fg[sl] * (1 - m) + np.concatenate([m * c, m], 2)
    def names(fg, t):
        for key, x, y, organ, a, b, mean, side in NAMES:
            if not a - .1 < t < b + .5: continue
            k = win(t, a, b, .35, .35); wx = x
            if organ:
                s, hx, hy = hcam(t); to = P.at(organ, pose(t), hx, hy, s); w = half(key) + 22; e = ez((t - a - .1) / .55); thread(fg, (wx + w, y), to, e, k)
            say(fg, key, wx, y, k, GOLD if not organ else CREAM, 1., wipe=cl((t - a) / .7)); mean and say(fg, key + "_", wx, y + 122, win(t, a + .75, b, .4, .35), GOLD, 1., wipe=cl((t - a - .75) / .9))
    def big(fg, k, x, y, a, b, col=GOLD, sc=1., d=.15, o=.4): a - .1 < t_[0] < b + .6 and say(fg, k, x, y, win(t_[0], a, b, d, o), col, sc)
    t_ = [0.]
    def over(fg, t):
        t_[0] = t; W_ = lambda k, x, y, a, b, c=CREAM, d=.9, sc=1., o=.4: a - .1 < t < b + .6 and say(fg, k, x, y, win(t, a, b, .4, o), c, sc, wipe=cl((t - a) / d))
        W_("how", 960, 690, tw("s01", "فَكَيْفَ") - .1, T1 - .05, INK, 1.6, 1., .35); names(fg, t)
        W_("nafas", 330, 130, s3(8.9), s3(10.5)); W_("sawt", 330, 130, s3(13.8), S["s04"] - .2, GOLD)
        big(fg, "A", 300, 300, a5 - .03, s5(12.4)); big(fg, "Mm", 300, 320, m5 + .14, s5(20.6), GOLD, .85); big(fg, "I", 300, 600, i7 - .03, s7(16.3)); big(fg, "U", 300, 620, u7 - .03, s7(19.4), GOLD, .85); big(fg, "Th", 235, 390, th9 - .03, s9(28.3), GOLD, .85)
        g = win(t, s7(19.7), T8 - .1, .4, .4)
        if g > .01: q = ez((t - s7(20.6)) / 1.2); [say(fg, k, 300 + dx, 420, g * (1 - .55 * q), GOLD * (1 - q) + F((.55, .60, .52)) * q, .75) for k, dx in (("I", 150), ("U", -140))]
        z = TQ1 + .1; h0 = tw("s08", "الْحَافَّة"); k = win(t, h0 - .1, z, .4, .3); yh = 420
        if k > .01: X = edge(yh, -1); thread(fg, (330 + half("haf") + 22, yh), (X, yh), ez((t - h0) / .6), k); thread(fg, (1920 - 330 - half("haf") - 22, yh), (edge(yh, 1), yh), ez((t - h0) / .6), k); [say(fg, "haf", x, yh, k, GOLD, 1., wipe=cl((t - h0 + .1) / .7)) for x in (330, 1590)]
        for i, w in enumerate(("أَقْصَى", "وَأَدْنَى", "وَمُنْتَهَى")): W_(f"h{i + 1}", 1590, 600 + 130 * i, tw("s08", w) - .1, z, CREAM, .6)
        for i, x in enumerate(XQ): k = win(t, n0["q1"] - .3 + .2 * i, 1e9, .5); go = ez((t - x1 + .5) / 1.3); out_ = ez((t - T9 + .55) / .5); X = 960 + (285 - 960) * go if i == 1 else x; hot = ez((t - L.quizzes["q1"][1]) / .5); m = "q1" + "abc"[i]; sc = min(1., 200 / max(inkoff("q1" + c)[2] for c in "abc")); ox, oy, _, _ = inkoff(m); k *= (1 - out_) if i == 1 else (1 - go) * (1 - .5 * hot); S["q1"] < t < T9 + 1 and say(fg, m, X - ox * sc, YQ - oy * sc + 60 * (1 - win(t, n0["q1"] - .5 + .2 * i, 1e9, .6)), k, CREAM, sc)
        k = win(t, s9(1.55), s9(4.2), .4, .3); k > .01 and (say(fg, "n32", 1660, 480, k, GOLD), say(fg, "sinn", 1660, 660, k, CREAM))
        for i, (g, h, c, sd, w) in enumerate(G9):
            a, b = G0[i], G1[i] - .1 if i < 5 else TB9 + .1; k = win(t, a, b, .35, .3)
            if k < .01: continue
            j = {"thanaya": 0, "rabaiyat": 1, "anyab": 2, "dawahik": 3, "tawahin": 5, "nawajidh": 7}[g]; x, y = 960 + 690 * sd, 440; say(fg, "t" + g, x, y, k, CREAM, 1., wipe=cl((t - a) / .7)); say(fg, "n" + g, x, y + 150, k, GOLD); [thread(fg, (x - sd * (half("t" + g) + 22), y + 10 * (1 if lo else -1)), tooth(j, sd, lo), ez((t - a - .1) / .5), k) for lo in (False, True)]
        W_("nafas", 290, 420, n("s10", 11.0), last - .05); W_("harf", 290, 850, last + .75, T3 + .1); big(fg, "Me", 290, 560, tw("s10", "الْمِيم") - .1, n("s10", 5.6)); big(fg, "Wa", 290, 560, tw("s10", "الْوَاو") - .1, n("s10", 9.0))
        # the letter that leaves the lips
        v = t - last - .16
        if -.1 < v < 3: hx_, hy_ = P.at("lips", pose(t), *[hcam(t)[i] for i in (1, 2, 0)]); e = ez(v / 1.1); k = win(t, last + .14, T3 + .1, .25, .35); say(fg, "Wa", hx_ - 70 + (290 - hx_ + 70) * e, hy_ + 10 + (520 - hy_) * e, k, GOLD, .25 + .85 * e)
        for st, x, y, hw in (("q1", 960, 290, 430), ("q3", 375, 285, 280), ("q2", 580, 238, 380)): think(fg, st, y, t, x, hw)
    def think(fg, st, y, t, x, hw):
        a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = hw * (1 - cl((t - a) / (b - a)))
        if k <= .01 or w <= 2: return
        L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    def circle(o, t):
        """the folds from above, beside the head"""
        k = win(t, s3(5.6), S["s04"] - .1, .6, .4)
        if k > .01: P.folds_top(o, 330, 520, 235, pose(t), t, k)
    L.behind.append(lambda out, fg, t: circle(out, t))
    # ---- 9. the sounds of things, softly
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); s05 = f"audio/{L.voice}-{L.steps['s05']['id']}-n.wav"; s07 = f"audio/{L.voice}-{L.steps['s07']['id']}-n.wav"; AU += [(ag0, s05, "voice", (18.10, 19.24)), (last, s07, "voice", (18.47, 19.16))]
    [sf(q + .2, "air", v) for q, v in ((tf, .35), (T1, .5), (T8, .35), (T9, .35), (TB9, .3), (T3, .45), (T11, .45), (T14, .45))]; [sf(a + .1, "air", .16) for a, b, _ in BREATH[:-1]]; sf(n("s04", 6.7), "drop", .24); [sf(q, "drop", .16) for q in (s6(4.2), s6(5.6), s6(7.4), s6(13.6), s6(17.9), s7(6.7), s7(8.7), s7(9.95), s7(11.2), s7(12.4), *G0)]; [sf(n0["q1"] - .4 + .2 * i, "stone", .10) for i in range(3)]; [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in ("q2", "q3") for i in range(3)]
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.   # the surroundings go down while somebody speaks and come back in the pauses (thinking time too)
    PL = [(T1 + 1.2, "wind", .95, 4.), (T8 + 1.3, "water", 1.2, 6.), (TQ1 + .9, "night", 2.3, 8.), (T9 + 1.3, "wind", .85, 20.), (TB9 + 1.1, "water", 1.1, 14.), (T3 + 1.4, "birds", 1.0, 6.), (T11 + 1.4, "wind", .65, 12.), (T14 + 1.5, "birds", .65, 14.), (L.t - .3, "", 0, 0)]   # every place its own, two neighbours never the same
    bed("night", 2.4, D - .3, T1 + 1.6); [bed(f, v, a, b[0] + .4, fr) for (a, f, v, fr), b in zip(PL, PL[1:])]; bed("wind", .55, T1 + 1.2, T8 + 1.7, 22.); bed("water", .45, T14 + 1.5, L.t - .3, 9.); sf(T14 + 1.6, "wings", .28); L.sound(T14 + 2.6, "bird", "0.5")
    # ---- 10. the closing
    OQ = [tw("s14", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def show(fn):
        def g(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return g
    def clip(c, d, x, y, s, p, t, rx, ry, cx=MX, cy=MY, lit_={}, extra=None):
        """a round window on the head"""
        a, b = new(), np.ones((H, W, 3), F); [(P.head(v, x, y + d, s, p, t, lit=lit_), extra and extra(v, x, y + d, s)) for v in (a, b)]; m = np.clip((1 - np.sqrt(((WO.X[None] - cx) / rx) ** 2 + ((WO.Y - cy - d) / ry) ** 2)) * min(rx, ry) / 3, 0, 1).astype(F)[..., None]; al = (1 - (b - a)).clip(0, 1); g = img("l7b_inside")[:, :, :3] * .8; pic_ = g * (1 - al) + a; c[:] = c * (1 - m) + pic_ * m; I.ring(c, cx, cy + d, rx + 4, ry + 4, GOLD, 1., 9)
    def throat(c, d, t, u): p = dict(O.pose("rest"), voice=1., folds=1.); clip(c, d, 960 - 440 * 6.6 / 5.5, 655 - 325 * 6.6 / 5.5, 6.6, p, t, 212, 212, lit_=dict(folds=1., epiglottis=.5)); 
    def door(c, d, t, u): v = .5 + .5 * math.cos(max(0., u - 1.2) * 1.5); p = O.mix(O.pose("nas"), O.pose("alif"), v); clip(c, d, 960 - 440 * 6.6 / 5.5, 655 + 40, 6.6, p, t, 212, 212, lit_=dict(soft=1.))
    def oval(c, d, cx, rx, ry, q, fn):
        """a round window on a whole frame drawn by fn, q times smaller"""
        v = new(); v[:] = img("l7b_inside")[:, :, :3] * .8; fn(v); v = cv2.warpAffine(v, F([[q, 0, cx - 960 * q], [0, q, MY + d - 540 * q]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); m = np.clip((1 - np.sqrt(((WO.X[None] - cx) / rx) ** 2 + ((WO.Y - MY - d) / ry) ** 2)) * min(rx, ry) / 3, 0, 1).astype(F)[..., None]; c[:] = c * (1 - m) + v * m; I.ring(c, cx, MY + d, rx + 4, ry + 4, GOLD, 1., 9)
    def tongue_(c, d, t, u): oval(c, d, MX, 212, 212, .41, lambda v: above(v, 1., ez((u - 2.6) / 1.6), t))
    def jaws(c, d, t, u):
        q = .40; a, b = new(), np.ones((H, W, 3), F); [teeth(v, 1., {}) for v in (a, b)]; al = cv2.warpAffine(1 - (b - a).clip(0, 1), F([[q, 0, MX + 235 - 960 * q], [0, q, MY + d - 551 * q]]), (W, H), flags=cv2.INTER_AREA); a = cv2.warpAffine(a, F([[q, 0, MX + 235 - 960 * q], [0, q, MY + d - 551 * q]]), (W, H), flags=cv2.INTER_AREA); c[:] = c * (1 - al) + a; p = O.mix(O.pose("alif"), O.pose("meem"), .5 - .5 * math.cos(max(0., u - 3.) * 1.6)); clip(c, d, MX - 175, MY - 12, 6.6, p, t, 190, 190, MX - 215, MY)
    closing(L, "s14", [(SAW(q), x) for q, x in zip(L.steps["s14"]["points"], OQ)], [show(throat), show(door), show(tongue_), show(jaws)], tw("s14", "بَارَكَ") - .3, tw("s14", "أَحْسَنْتَ"), size=62); return _quieter(L)
# everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays
def _quieter(L, q=.4):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S['s14']) < 5 else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
