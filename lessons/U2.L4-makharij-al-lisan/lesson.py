"""U2.L4 «مَخَارِجُ اللِّسَانِ», part 1. Story in NOTES.md. One way, no cut: the rock in the valley -> the rock from above, ten springs; it becomes the tongue and its four parts are named -> the mouth: ق, one step forward ك, the middle of the tongue -> three windows, one place: ج ش ي -> al-Husary under the olive, 84:1 -> the mouth: the edge seen from above, ض; then ل -> ground, first question -> al-Husary, 93:7, every letter lights its spring -> ground, second question -> the viewer: the place is described, he says the letter -> the valley.
Seconds: c("s03")(x) = second x of the piece AS IT CAME from the voice (whole/pieces), carried by voce.json. The letters are those of the approved test."""
import json, math, subprocess, types, cv2, numpy as np
from kit import Stage, ez
from scenes import *
from scenes import F, _bk
from entry import entry
from recap import closing, CX as MX
cl = lambda x, a=0., b=1.: max(a, min(b, x)); win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0)))
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
DV = 3.6   # seconds between two places (owner, 2026-12-25)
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
DEEP = F((.13, .22, .06)); HOLD = .95; BREATH = ("kaf", "shin")
def clusters(w):
    """a word in letters, each with its signs"""
    import unicodedata as U; o = []
    for c in w:
        if o and (U.combining(c) or c in "ـٰۡ"): o[-1] += c
        else: o.append(c)
    return o
WX = dict(jim=1540, shin=960, yal=380); WY, WR, HX2, HY2, HS2 = 530, 226, 775, 515, 4.1   # the three windows; the small head drawn in each
RX_, RY_, RW = 960, 562, 1080   # the rock from above = the tongue from above
LX, LY = 350, 225   # beside the head: the letter; under it the same place from above, and its name
def setup(E):
    L = Stage(E, drift=0.); tx, pl, S, M, lab, n0, say = L.tx, L.pl, L.S, L.M, L.label, L.n0, L.say; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>")
    VO = {k.split("-")[0]: v for k, v in json.load(open("voce.json")).items()}
    def old(st, x):
        for a, b, m in VO[st]["map"]:
            if x <= b: return m + max(0., x - a)
        return m + x - a
    c = lambda st: (lambda x: n0[st] + old(st, x)) if st in VO and st != "s14" else (lambda x: n0[st] + x)
    # ---- 1. the clock
    D = entry(L, E, 2, 3, UNIT, lambda o, t, u: arrive12(o, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=HEART, style="map", heart=20, spaced=True)
    L.nar("s01", D + .5, .5); L.nar("s02", 1.5, .8); L.nar("s03", 2.7, 1.6); L.nar("s04", .4, .9); L.nar("s05", .9, 1.9); L.nar("s06", 3.3, .9); r1 = L.recite("s06", "084001", .45, 7.75, 1.); L.nar("s07", .3, 1.); r2 = L.recite("s07", "084001", .45, 7.75, 1.4)
    L.nar("s08", 3.4, 1.6); L.nar("s09", .5, 1.8); L.quiz("q1", 3.4); L.nar("s10", 3.4, .9); r3 = L.recite("s10", "093007", .10, 8.40, 1.6); r4 = L.recite("s10", "093007", .10, 8.40, 1.6); L.quiz("q2", 3.4); L.nar("s11", 1.5, 1.8); L.nar("s14", 3.6, 3.4)
    s1, s2, s3, s4, s5, s7, s8, s9, s11, s14 = map(c, ("s01", "s02", "s03", "s04", "s05", "s07", "s08", "s09", "s11", "s14")); w14 = lambda w, nth=1: L.at("s14", w, nth=nth)
    T0 = V.t0 = D - .45; T2 = s1(14.35); T3, T6, T8, TQ1, T10, TQ2, T14 = [S[k] - .1 for k in ("s03", "s06", "s08", "q1", "s10", "q2", "s14")]; T5 = s5(5.9) + .5; T11 = S["s11"]
    for q, m in ((T2, "above"), (T3, "head"), (T5, "windows"), (T6, "tree"), (T8, "head"), (TQ1, "ground"), (T10, "tree"), (TQ2, "ground"), (T14, "valley")): V.move(q, DV, m)
    L.PLACES = [("valley", D + 4), ("rock from above", T2 + 3), ("head, back", T3 + 3), ("windows", T5 + 3), ("tree", T6 + 3), ("head, edge", T8 + 3), ("first quiz", TQ1 + 3), ("tree 2", T10 + 3), ("second quiz", TQ2 + 3), ("your turn", T11 + 2), ("valley again", T14 + 3)]
    # ---- 2. the mouth. Z[letter] = sound, end of the vowel, opening of the closed place, end
    Z = {}; [Z.update({(q, k): tuple(v and n0[k] + v for v in x)}) for k in ("s03", "s04", "s05", "s08", "s09", "s11") for q, x in VO[k]["letters"].items()]; Z = {q if k != "s11" else "a_" + q: v for (q, k), v in Z.items()}
    says = lambda l: [(Z[l][0] - .10, "fatha", .75), (Z[l][1] + .02, l, .27, QUICK)]; rest = lambda l: [(Z[l][3] + HOLD + .85, "rest", .85)]
    KH = sorted([(0, "rest", 1), (s3(16.7), "qaf", 1.9, SLOW)] + says("qaf") + rest("qaf") + [(s4(5.2), "kaf", 1.4, SLOW)] + says("kaf") + rest("kaf") + [(s5(4.1), "yal", 1.3, SLOW), (T6, "rest", 1.), (s8(13.6), "dad", 1., SLOW)] + says("dad") + rest("dad") + [(s9(6.5), "lami", 1.3, SLOW)] + says("lami"), key=lambda k: k[0])
    KW = {l: sorted([(0, "rest", 1), (s5(x), l, 1., SLOW)] + says(l), key=lambda k: k[0]) for l, x in (("jim", 22.4), ("shin", 26.5), ("yal", 33.9))}
    HEAD = ("qaf", "kaf", "dad", "lami"); SHOW = [("shin", s5(27.4), s5(30.2)), ("yal", s5(34.7), s5(35.6)), ("jim", s5(22.0), s5(22.75)), ("lami", s9(19.2), s9(21.4))]   # the way of the sound shown while the voice tells it
    VOICED = lambda l: [(Z[l][0], Z[l][1])] if l in BREATH else [(Z[l][0], Z[l][1]), (Z[l][2], Z[l][3])] if l == "qaf" else [(Z[l][0], Z[l][3])]
    VOICE = {l: sorted(VOICED(l) + [(a, b) for q, a, b in SHOW if q == l and l != "shin"]) for l in HEAD + tuple(WX)}; FOLDS = {l: [(Z[l][1], Z[l][3] + HOLD, .15, 0.)] + [(a, b, .15, 0.) for q, a, b in SHOW if q == l] for l in BREATH}
    def opened(p, l, t):
        """a closed letter: the place opens a little, the jaw does not move (book pp. 185, 187)"""
        _, _, r, e = Z[l]; u = .30 * ez((t - r + .03) / .07) * (1 - ez((t - e - HOLD + .25) / .3)); return O.mix(p, O.pose("fatha"), dict(tongue=u, all=0.)) if u > .005 else p
    HV = sorted(q for l in HEAD for q in VOICE[l])
    def pose(t): p = O.folds_at(O.act(KH, t, HV), t, FOLDS["kaf"]); return opened(opened(p, "qaf", t), "kaf", t)
    def posew(l, t): p = O.act(KW[l], t, VOICE[l]); p = O.folds_at(p, t, FOLDS[l]) if l in FOLDS else p; return opened(p, l, t) if l == "jim" else p
    def part_at(line, g): d = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]; q = (F(AT12[g][:2]) - P.TOOTH) / P.S0 * (1, -1); return d[np.hypot(*(line - q).T).argmin()] / d[-1]
    def flow(o, p, t, LL, X=HX, Y=HY, s=HS):
        mouth = P.way(p)[1][0]; f = O.at_folds(mouth, P.FOLD)
        for l in LL:
            z, v1, r, e = Z[l]; g = OF[l]; ct = part_at(mouth, g) + .015; br = l in BREATH; side = .6 if g in ("dad", "lami") else 1.; wd = dict(shin=1.35, yal=.8).get(l, 1. if br else .75)   # at the sides of the tongue the sound is behind the middle slice: paler
            if z - .4 < t < e + .6:
                on = ez((t - v1 + .06) / .08); shut = on * (1 - ez((t - r) / .06)) if r else 0.; off = 1 - ez((t - e + (0 if br else .02)) / (.35 if br else .18)); far = 1.06 * (1 - shut) + ct * shut
                O.stream(o, mouth, X, Y, s, t, grow=f * ez((t - z + .4) / .36) + (far - f) * ez((t - z + .02) / .1), voice=((1 - on) if br else 1.) * ez((t - z + .05) / .08), k=off * (1 - on * (1 - side)), fold=P.FOLD, amp=.5, wide=.7 * (1 - on) + wd * on)
            for q, a, b in SHOW:
                if q == l and a - .4 < t < b + .5: O.stream(o, mouth, X, Y, s, t, grow=f * ez((t - a + .4) / .36) + ((ct if r else 1.06) - f) * ez((t - a + .02) / .3), voice=0. if br else 1., k=side * (1 - ez((t - b) / .4)), fold=P.FOLD, amp=.5, wide=wd)
    def ink_(key):
        k_ = ("ink", key)
        if k_ not in _bk: A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); _bk[k_] = (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
        return _bk[k_]
    def ink(o, key, x, y, k, c=GOLD, sc=1., like=None):
        """centred on its strokes; like = the whole word of which this is a part"""
        if k > .01: a, b, _, _ = ink_(like or key); say(o, key, x - a * sc, y - b * sc, k, c, sc)
    now = lambda f, t: (lambda c: f(c, t))
    # ---- 3. the rock from above, that becomes the tongue
    spot = [on_rock(g, RX_, RY_, RW) for g in SPR] + [(RX_ - RW / 2 + u * RW, RY_ + v * RW * .235) for u, v in TIPS]; TURN = s2(3.7)
    ZN = [("z_aqsa", "back", 1345, 562, s2(13.55)), ("z_wasat", "wasat", 985, 562, s2(19.14)), ("z_hafa", "edge", 985, 906, s2(20.57)), ("z_taraf", "tip", 607, 562, s2(26.02))]
    def above(o, t):
        ground(o); u = ez((t - TURN) / 1.6); u < 1 and rock(o, RX_, RY_, RW)
        for i, (x, y) in enumerate(spot):
            p = t - s2(.75) - .17 * i; k = ez(p / .35); w_ = (128 if i < 5 else 74) * (1 + .12 * math.sin(math.pi * cl(p / .5)))
            if k > .01 and u < 1: basin12(o, x, y, round(w_), 1, k)
        if u > .01:
            top_view(o, "none", RX_, RY_, RW, u); [I.glow(o, x, y, 62, GOLD, .75 * u * (1 - ez((t - s2(11.8)) / .7)) * (.6 + .4 * ez((t - s2(6.9) - .11 * i) / .25))) for i, (x, y) in enumerate(spot)]
            for i, (n, kd, x, y, a) in enumerate(ZN * 2): j, i = i, i % 4; b = ZN[i + 1][4] - .1 if i < 3 else s2(28.4); on = win(t, a - .15, b, .5, .5); j < 4 and top_view(o, kd, RX_, RY_, RW, on * (.62 if i != 2 else 1.)); k = ez((t - a + .1) / .5) * (j > 3) * (1 - ez((t - T3) / .9)); ink(o, n, x + 4, y + 5, .8 * k * (i != 2), F((.08, .06, .30))); ink(o, n, x, y, k, CREAM)
            k = ez((t - s2(13.4)) / .8); [I.line_(o, np.array([(x, RY_ - 262), (x, RY_ + 262)]), CREAM, 3, .35 * k) for x in (RX_ - RW / 2 + q * RW for q in (.33, .66)) if k > .01]
        ink(o, "ask1", 1300, 204, ez((t - s2(30.7)) / .4), GOLD); ink(o, "ask2", 610, 204, ez((t - s2(32.5)) / .4), GOLD)
    # ---- 4. the head, and beside it the same place from above
    PIC = [("qaf", s3(14.4), s4(3.7)), ("kaf", s4(3.7), S["s05"] + .5), ("wasat", s5(.9), T6), ("dad", T8, s9(2.6)), ("lami", s9(2.9), T10)]; NM = [("p_qaf", s3(14.4), S["s05"] + .5), ("p_wasat", s5(.9), T6), ("p_edge", T8, T10)]
    GL = [("l_qaf", s3(18.4), Z["qaf"][0] - .45), ("s_qaf", Z["qaf"][0] - .40, s4(1.2)), ("l_kaf", s4(10.3), Z["kaf"][0] - .45), ("s_kaf", Z["kaf"][0] - .40, s4(12.9)), ("two", s4(13.1), S["s05"] + .5), ("l_dad", s8(20.7), Z["dad"][0] - .45), ("s_dad", Z["dad"][0] - .40, s9(2.4)), ("gum", s9(10.5), s9(13.3)), ("l_lami", s9(14.2), Z["lami"][0] - .45), ("s_lami", Z["lami"][0] - .40, T10)]
    TT = [("qaf", s3(16.0), Z["qaf"][3] + HOLD), ("kaf", s4(4.7), Z["kaf"][3] + HOLD), ("qaf", s4(13.1), s4(14.6)), ("kaf", s4(14.7), S["s05"] + .4), ("wasat", s5(3.5), T6), ("dad", Z["dad"][0] - 1.5, Z["dad"][3] + HOLD), ("lami", s9(5.7), s9(17.0)), ("lami", s9(10.4), s9(13.4)), ("lami", s9(17.3), s9(19.0))]
    B0, B1 = s8(4.6), s8(20.15); PRESS, FRONT_ = s8(12.9), s8(15.8)   # the place from above comes to the middle, large; goes back beside the head
    def soft_(o, p, k):
        """the soft end of the palate shines"""
        if k < .01: return
        q = P.place(p); v = O.curve(np.vstack([q["v1"][:len(P.VTOP)], q["v1"][len(P.VTOP):][::-1]]), True, 6); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([px_(z) for z in v])], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 9).astype(F)[..., None] / 255 * k * .62; o += (F(GOLD) - o) * m
    HARD = [(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)]
    def hard_(o, k):
        if k < .01: return
        m = np.zeros((H, W), np.uint8); q = O.curve(np.array(HARD, float), n=12) - (0, 14); cv2.polylines(m, [np.int32([px_(z) for z in q])], False, 255, 34, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 9).astype(F)[..., None] / 255 * k * .72; o += (F(GOLD) - o) * m
    def threads(o, k, t, x, y, w):
        """ل: the sound goes out at the two sides of the tongue"""
        if k < .01: return
        for f in (lambda v: v, lambda v: 1100 - v):
            q = O.curve(np.array([top_at("lami", f(a), b, x, y, w) for a, b in ((420, 900), (352, 760), (322, 620), (322, 500), (338, 400), (322, 318), (285, 250), (225, 190))]), n=10); g = np.gradient(q, axis=0); nn = np.stack([-g[:, 1], g[:, 0]], 1) / (np.hypot(*g.T)[:, None] + 1e-6); n = max(3, int(len(q) * cl(k * 1.3))); j = np.arange(len(q)); q = q + nn * (4 * np.sin(j * .55 - t * 14))[:, None]; I.line_(o, q[:n], F((.10, .35, .55)), 11, .55 * k); I.line_(o, q[:n], GOLD, 6, k)
    def side(o, t):
        A = ez((t - B0) / 1.1) * (1 - ez((t - B1) / 1.1)); hollow10(o); p = pose(t)
        if A < 1:
            a = o if A == 0 else o.copy(); P.head(a, HX, HY, HS, p, t); soft_(a, p, max(win(t, s3(8.1), s3(11.9), .4, .4), .8 * win(t, s3(17.0), s3(18.3), .4, .5), .7 * win(t, s4(8.2), s4(8.95), .3, .3))); hard_(a, max(win(t, s3(12.2), s3(14.4), .4, .4), .9 * win(t, s4(8.95), s4(10.1), .3, .4)))
            k = win(t, s3(3.0), s3(5.9), .5, .4); soft_(a, p, k); hard_(a, k); flow(a, p, t, HEAD); [touch(a, g, .8 * win(t, u, v, .3, .4), t) for g, u, v in TT]
            if A > 0: o += (a - o) * (1 - A)
        for n, y, u, v, col in (("hanak", 330, s3(2.6), s3(14.0), CREAM), ("lahmi", 560, s3(8.1), s3(14.0), GOLD), ("azmi", 760, s3(12.2), s3(14.0), GOLD), ("layyin", 645, s3(6.7), s3(14.0), CREAM), ("sulb", 845, s3(11.3), s3(14.0), CREAM)): ink(o, n, LX, y, win(t, u, v, .4, .4), col)
        w_ = 410 + 230 * A; x_, y_ = LX + (900 - LX) * A, 585 + (540 - 585) * A
        for g, u, v in PIC:
            k = win(t, u, v, .45, .4)
            if k < .01: continue
            if g == "dad":
                if t < B0: continue
                top_view(o, "arch", x_, y_, round(w_), ez((t - B0) / .7) * k); top_view(o, "molars", x_, y_, round(w_), win(t, s8(6.9), PRESS, .5, .4) * k); q = ez((t - PRESS - .4) / .7); top_view(o, "press", x_, y_, round(w_), q * k); top_view(o, "dad", x_, y_, round(w_), ez((t - FRONT_ - .3) / .7) * k)
            elif g == "lami": top_view(o, "arch", LX, 585, 410, k); top_view(o, "lami", LX, 585, 410, k * ez((t - s9(5.7)) / .6)); threads(o, ez((t - s9(19.2)) / .8) * k, t, LX, 585, 410)
            else: top_view(o, g, LX, 585, 480, k)
        for n, u, v in NM: ink(o, n, LX, 885, win(t, u, v, .4, .4) * (1 - A), CREAM)
        for n, u, v in GL: ink(o, n, LX, LY + 18 * (n[:2] == "s_"), win(t, u, v, .2, .25) * (1 - A), CREAM if n == "gum" else GOLD, .79 if n[:2] == "s_" else 1.)
        for n, x, y, u, v, col in (("adras", 1500, 400, s8(6.9), PRESS + .1, GOLD), ("grind", 1500, 525, s8(9.8), PRESS + .1, CREAM), ("press", 1390, 270, PRESS + .4, B1, GOLD), ("press", 1390, 815, PRESS + .4, B1, GOLD), ("light", 330, 540, FRONT_ + .3, B1, CREAM)): ink(o, n, x, y, win(t, u, v, .4, .35) * A, col)
    # ---- 5. three windows, one place
    TELL = dict(jim=(s5(20.4), s5(23.9)), shin=(s5(24.2), s5(31.5)), yal=(s5(31.8), T6 + 9)); NAMED = dict(jim=s5(10.45), shin=s5(11.57), yal=s5(12.73)); HOW = dict(jim=("shut", s5(21.3)), shin=("narrow", s5(25.3)), yal=("wider", s5(32.9))); GRID = np.mgrid[-WR:WR, -WR:WR]; DISC = np.clip(WR - 2 - np.hypot(*GRID), 0, 1).astype(F)[..., None]
    def windows(o, t):
        hollow10(o); ink(o, "one", 900, 195, win(t, T5, s5(19.9), .5, .4), CREAM)
        for l, x in WX.items():
            p = posew(l, t); key = tuple(np.round(np.concatenate([np.ravel(v) for v in (p[k] for k in sorted(p))]), 2)); q = _bk.get(("w", l))
            if q is None or q[0] != key: a = new(); hollow10(a); P.head(a, HX2, HY2, HS2, p, t); q = _bk[("w", l)] = (key, a)
            a = q[1].copy(); flow(a, p, t, (l,), HX2, HY2, HS2); near = win(t, *TELL[l], .4, .4); on = near if s5(20.4) < t < Z["yal"][3] + 1.3 else 1.; touch(a, "wasat", (.35 + .4 * on) * ez((t - T5 - 2.) / .8), t, HX2, HY2, HS2); v = a[500 - WR:500 + WR, 880 - WR:880 + WR] * (.62 + .38 * on); near > .01 and I.glow(o, x, WY, 330, GOLD, .30 * near); stamp(o, np.dstack([v * DISC, DISC]).astype(F), x, WY); I.ring(o, x, WY, WR, WR, GOLD, .55 + .4 * on, 5)
            sk = win(t, Z[l][0] - .42, Z[l][3] + 1.2, .2, .25); by = win(t, s5(14.6), s5(16.4), .3, .3) if l == "yal" else 0.; ink(o, "l_" + l, x, 880, ez((t - NAMED[l] + .1) / .4) * (1 - sk) * (1 - by), GOLD, .84); ink(o, "s_" + l, x, 856, sk, GOLD, .58); ink(o, "bayt", x, 880, by, CREAM, .8); ink(o, "bayt1", x, 880, by, GOLD, .8, "bayt"); ink(o, HOW[l][0], x - 50 * (l == "jim"), 222, ez((t - HOW[l][1]) / .4), CREAM)
    # ---- 6. the olive tree
    RA = lambda x: r2 + x - .45; RD = lambda q, x: q + x - .10; MET = (("jim", "wasat", .80, 1.2), ("kaf", "kaf", 1.52, 1.95), ("dad", "dad", 1.95, 3.0), ("lami", "lami", 5.05, 5.66)); VX = 640; RK_ = (640, 655, 780)
    def under(o, t):
        seat(o, t); g = max(win(t, a - .3, a + 7.6, .8, .8) for a in (r1, r2, r3, r4)); g > .01 and I.glow(o, 1440, 740, 170, GOLD, .28 * g * (1 + .1 * math.sin(t * 2))); (T6 + DV < t < T8 or T10 + DV < t < TQ2) and L.probe("reciter", box=(1250, 500, 1600, 870))
        if t < T8 + DV:
            k = win(t, n0["s06"] + 3.6, T8, .6, .9)
            if k > .01:
                top_view(o, "none", 640, 640, 560, k); a = max(win(t, s7(.2), s7(1.9), .3, .5), win(t, RA(5.58), RA(5.95), .1, .5)); b = max(win(t, s7(2.36), s7(4.4), .3, .5), win(t, RA(6.10), RA(6.75), .1, .5)); top_view(o, "wasat", 640, 640, 560, a); top_view(o, "back", 640, 640, 560, b)
                ink(o, "l_shin", 565, 868, k * ez((t - s7(.1)) / .3), GOLD, .8 + .12 * a); ink(o, "l_qaf", 830, 868, k * ez((t - s7(2.36)) / .3), GOLD, .8 + .12 * b)
        else:
            x, y, w = RK_; rock(o, x, y, w)
            for g, L_ in GROUP.items():
                if g not in SPR: continue
                u, v = on_rock(g, x, y, w); basin12(o, u, v, 104, 1)
                for l, h, a, b in MET:
                    if h == g: on = max(ez((t - RD(q, a)) / .15) * (1 - ez((t - r4 + .5) / .4) * (t < r4)) for q in (r3, r4)); hot = max(win(t, RD(q, a), RD(q, b), .12, .7) for q in (r3, r4)); on > .01 and basin12(o, u, v, 104, 2, on); I.glow(o, u, v, 130, GOLD, .7 * hot); ink(o, "l_" + l, u, v, on, DEEP, .42 + .04 * hot)
    # ---- 7. the ground: questions, and the viewer's turn
    Q = {k: L.steps[k] for k in ("q1", "q2")}; TW = 520; TH = TW * 229 / 853; AN = {st: [(960 + (1 - i) * 560, 795, TW / 2, TH / 2) for i in range(3)] for st in ("q1", "q2")}; EN = dict(q1=T10 + .1, q2=T11 + .1); L.QUIZ_IN = (.07, .13, .07, .13)
    for st in AN: [lab(st + o["id"], SAW(o["text"]), 120) for o in Q[st]["options"]]
    def answers(o, t):
        for st in AN:
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); tablet(o, x, y + dy, TW, 0, k); hot > .004 and tablet(o, x, y + dy, TW, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 300, GOLD, .12 * hot * k)
                m = st + "abc"[i]; s = min([1.] + [74 / ink_(st + c)[2] for c in "abc"] + [380 / ink_(st + c)[3] for c in "abc"]); ink(o, m, x, y + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
    a11 = lambda x: s11(x); TRY = [("qaf", "a_qaf", ("r_qaf", "r_lahmi"), a11(4.65), a11(8.62), a11(9.05), a11(11.4)), ("wasat", "a_shin", ("r_wasat", "r_nafas"), a11(11.6), a11(14.6), a11(15.03), a11(17.5)), ("press", "a_dad", ("r_edge", "r_adras"), a11(17.8), a11(21.26), a11(21.71), T14 + 9)]
    def soil(o, t):
        ground(o); answers(o, t); x0 = n0["q1x"]; k = win(t, n0["q1"] + 1.1, T10 + 9, .5); (k > .01 and t < T10 + DV) and (ink(o, "shaj", 960, 520, k, CREAM), ink(o, "shaj1", 960, 520, ez((t - x0 + .1) / .4), GOLD, like="shaj"))
        k = win(t, n0["q2"] + .3, EN["q2"], .5, .45)
        if k > .01: x1 = n0["q2x"]; top_view(o, "none", 960, 530, 440, k); top_view(o, "back", 960, 530, 440, k * win(t, x1 + 1.2, x1 + 2.9, .3, .4)); top_view(o, "edge", 960, 530, 440, k * ez((t - x1 - 3.1) / .3))
        ink(o, "dawr", 960, 480, win(t, s11(.2), s11(4.5), .4, .4), GOLD)
        for g, l, (l1, l2), a, z0, z1, e in TRY:
            k = win(t, a, e, .5, .35)
            if k < .01: continue
            w = 560 if g != "press" else 480; top_view(o, "arch" if g == "press" else "none", 520, 550, w, k); top_view(o, g, 520, 550, w, k * ez((t - a - .5) / .5)); ink(o, l1, 1290, 235, k * ez((t - a - .2) / .4), CREAM); ink(o, l2, 1290, 415, k * ez((t - a - 1.4) / .4), CREAM)
            u = ez((t - z1) / .35); basin12(o, 1290, 760, 300, 1, k); u > .01 and basin12(o, 1290, 760, 300, 2, k * u); ink(o, "qm", 1290, 760, k * (1 - u), CREAM, .9); s_ = win(t, Z[l][0] - .4, 1e9, .2); ink(o, "l_" + l[2:], 1290, 760, k * u * (1 - s_), DEEP, .95); ink(o, "s_" + l[2:], 1290, 760, k * s_, DEEP, .68)
            if g == "wasat":   # the breath that spreads
                for j in range(5): v = (j - 2) / 2; xx = np.linspace(500, 500 - 330 * ez((t - a - 1.5) / 1.2), 60); I.line_(o, np.stack([xx, 550 + v * (500 - xx) * .32 + 5 * np.sin(xx / 24 + t * 6 + j)], 1), F((.95, .92, .80)), 5, .8 * k * ez((t - a - 1.5) / .3))
    def land(o, t):
        arrive12(o, (1., 960, 540)); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); u < 60 and doves(o, t, T0, T0 + 3.4); k = win(t, s1(10.5), T2 + 9, 1.); k > .01 and t < T14 and I.glow(o, 940, 890, 230, GOLD, .30 * k)
        k = ez((t - s14(3.0)) / 2.5)   # the lesson is told again in a quiet light of one colour
        if k > 0: o += (o.mean(2, keepdims=True) * F((.50, .60, .12)) - o) * (.82 * k * (1 - .45 * ez((t - w14("بَارَكَ") + 2.) / 2.)))
    IN = dict(land=(land, 3.2, 940, 880), above=(above, 1.9, 960, 562), back=(above, 5., 1345, 562), hqaf=(side, 3., *px_(AT12["qaf"][:2])), hwas=(side, 3.4, *px_(AT12["wasat"][:2])), win=(windows, 2.1, 960, WY), tree=(under, 4., 330, 990), tr2=(under, 3., 960, 1000), hd=(side, 2.4, *px_(AT12["dad"][:2])), soil=(soil, 2.4, 960, 560), stone=(soil, 4., 960, 1000))
    TRIP = [(T2, "land", "above", land), (T3, "back", "hqaf", above), (T5, "hwas", "win", side), (T6, "win", "tree", windows), (T8, "tr2", "hd", under), (TQ1, "hd", "soil", side), (T10, "stone", "tree", soil), (TQ2, "tr2", "soil", under), (T14, "stone", "land", soil)]
    def scene(o, t):
        if t < D - .7: return   # the entrance hands over in the last .5 s: the place must already be there
        for T, a, b, f in TRIP:
            if t < T: return f(o, t)
            if t < T + DV: A, B = IN[a], IN[b]; return dive(o, t, T, (now(A[0], t), *A[1:]), (now(B[0], t), *B[1:]))
        land(o, t)
    V.scene = scene; L.pose_ = pose; L.posew_ = posew; L.D = D; L.G_ = dict(RA=RA(0), RD=RD(r3, 0), RD2=RD(r4, 0)); L.Z_ = Z; L.HEAD_ = [(T3, T5 + DV), (T8, TQ1 + DV)]; L.WIN_ = (T5, T6 + DV); L.HV_ = HV; L.VW_ = VOICE; L.TRIP_ = [(T, DV) for T, *_ in TRIP]
    # ---- 8. the titles, the verses and the questions
    UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None, lh=1.5): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col, lh=lh), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, None)); BORN(s1(5.7), "مَخَارِجُ اللِّسَانِ", 150, 960, 300, 1.3, s1(13.7))
    BORN(TQ1 + 2.4, SAW(Q["q1"]["question"]), 88, 960, 215, 1.2, T10 + .1); BORN(T6 + DV - .7, "سُورَةُ الْاِنْشِقَاقِ".replace("الْاِ", "الِا"), 68, VX, 190, 1.2, T8 + .1); BORN(T10 + DV - .7, "سُورَةُ الضُّحَى", 68, VX, 190, 1.2, TQ2 + .1); BORN(TQ2 + 2.4, SAW(Q["q2"]["question"]), 82, 960, 215, 1.2, T11 + .1); BORN(T14 + DV - .9, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, 1.3)
    AY = {q: " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", q], capture_output=True, text=True).stdout.strip().splitlines()).split() for q in ("84:1", "93:7")}; assert [len(v) for v in AY.values()] == [3, 3], AY
    def foc(ws, i, j): c = clusters(ws[i]); return " ".join(f"<w>{''.join(x if q == j % len(c) else f'<i>{x}</i>' for q, x in enumerate(c))}</w>" if m == i else f"<w><i>{w}</i></w>" for m, w in enumerate(ws))
    a1, d1 = AY["84:1"], AY["93:7"]; G1 = [(.62, 1.20), (1.22, 4.48), (4.50, 7.35)]; G2 = [(.20, 1.90), (1.92, 6.65), (6.67, 8.0)]; VY = 350
    va = L.verse(a1, 118, VX, VY, r1, .45, G1, (), until=s7(-.3)); vb = L.verse(a1, 118, VX, VY, r2, .45, G1, [(foc(a1, 2, 2), 5.60, 5.82), (foc(a1, 2, 3), 6.10, 6.75)], until=T8 + .1)
    D_ = [(foc(d1, 0, 2), .80, 1.1), (foc(d1, 0, 4), 1.52, 1.75), (foc(d1, 1, 0), 1.95, 2.3), (foc(d1, 1, 2), 5.05, 5.62)]; vc = L.verse(d1, 112, VX, VY, r3, .10, G2, D_, until=r4 - .7); vd = L.verse(d1, 112, VX, VY, r4, .10, G2, D_, until=TQ2 + .1)
    L.B += [(T6 + DV - .2, 1.2, pl(va), SEED(VX, VY)), (r2 - .7, .4, pl(vb), None), (T8 + .1, .8, None, SEED(VX, VY)), (T10 + DV - .2, 1.2, pl(vc), SEED(VX, VY)), (r4 - .7, .4, pl(vd), None), (TQ2 + .1, .8, None, SEED(VX, VY))]
    # ---- 9. the words beside
    sk_ = lambda l: "أَ<y>ىْ</y>" if l == "yal" else f"أَ{AR[l]}ْ"
    for l in ("qaf", "kaf", "jim", "shin", "yal", "dad", "lami"): lab("l_" + l, "<y>ى</y>" if l == "yal" else AR[l], 200); lab("s_" + l, sk_(l), 215)
    for k, h, s in [("two", "ق ك", 200), ("gum", "اللِّثَةُ", 130), ("p_qaf", "أَقْصَى اللِّسَانِ", 92), ("p_wasat", "وَسَطُ اللِّسَانِ", 92), ("p_edge", "حَافَةُ اللِّسَانِ", 92), ("z_aqsa", "أَقْصَى", 120), ("z_wasat", "وَسَط", 120), ("z_hafa", "حَافَة", 110), ("z_taraf", "طَرَف", 120), ("ask1", SAW("أَيُّ جُزْءٍ؟"), 110), ("ask2", SAW("وَمَاذَا يُقَابِلُهُ؟"), 110), ("hanak", "الْحَنَكُ:<br>سَقْفُ الْفَمِ", 96), ("lahmi", "اللَّحْمِيُّ", 100), ("layyin", "لَيِّنٌ", 64), ("azmi", "الْعَظْمِيُّ", 100), ("sulb", "صُلْبٌ", 64), ("adras", "الْأَضْرَاسُ الْعُلْيَا", 92), ("grind", "نَطْحَنُ بِهَا الطَّعَامَ", 66), ("press", "ضَغْطٌ", 92), ("light", "لَمْسٌ<br>بِلَا ضَغْطٍ", 80), ("one", "ثَلَاثَةُ حُرُوفٍ مِنْ مَكَانٍ وَاحِدٍ", 100), ("shut", "مُغْلَقٌ", 84), ("narrow", "مَمَرٌّ ضَيِّقٌ", 84), ("wider", "مَمَرٌّ أَوْسَعُ", 84), ("bayt", "بَيْتٌ", 150), ("bayt1", "<i>بَ</i>يْ<i>تٌ</i>", 150),
        ("shaj", "شَجَرَةٌ", 170), ("shaj1", "شَجَ<i>رَةٌ</i>", 170), ("dawr", "دَوْرُكَ", 190), ("qm", "<q>؟</q>", 200), ("r_qaf", "أَقْصَى اللِّسَانِ", 104), ("r_lahmi", "مَعَ الْحَنَكِ اللَّحْمِيِّ وَحْدَهُ", 92), ("r_wasat", "وَسَطُ اللِّسَانِ", 104), ("r_nafas", "وَالنَّفَسُ يَنْتَشِرُ", 92), ("r_edge", "حَافَةُ اللِّسَانِ", 104), ("r_adras", "عَلَى الْأَضْرَاسِ الْعُلْيَا", 92), ("juz", "الْجُزْءُ الْأَوَّلُ", 92), ("n11", "أَحَدَ عَشَرَ", 120)]: lab(k, h, s)
    def thread(fg, x, y, w, k): L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    def over(fg, t):
        ink(fg, "juz", 960, 480, win(t, s1(7.6), s1(13.6), .5, .4), CREAM)
        for g, l, _, a, z0, z1, e in TRY: k = win(t, z0 + .2, z1 - .1, .3, .2); w = 190 * (1 - cl((t - z0 - .3) / (z1 - z0 - .5))); k > .01 and w > 2 and thread(fg, 1290, 560, w, k)
        for st in AN: a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a))); k > .01 and w > 2 and thread(fg, 960, 345, w, k)
        k = win(t, w14("أَيُّ") - .1, w14("أَوَّلًا") - .75, .4, .4); ink(fg, "ask1", 1290, 640, k, CREAM); ink(fg, "ask2", 640, 640, k * ez((t - w14("وَمَاذَا")) / .4), CREAM)
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 10. the sounds of things, softly; every place its own surroundings
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); sf(T0, "wings", .35); sf(T0 + 3.0, "wings", .2)
    [sf(q + .3, "air", .32) for q, *_ in TRIP]; [sf(s2(.75) + .17 * i, "drop", .16) for i in range(0, 10, 2)]; sf(TURN + .2, "air", .22); [sf(RD(r4, a), "drop", .10) for *_, a, b in MET]; sf(B0, "air", .16); sf(B1, "air", .14); [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in AN for i in range(3)]; sf(T6 + 2.4, "leaves", .30); sf(T10 + 2.4, "leaves", .22); [sf(z1, "drop", .26) for *_, z1, e in TRY]
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.
    PL_ = [(T2, "water", .8, 4.), (T3, "wind", .85, 6.), (T5, "birds", .45, 8.), (T6, "wind", .8, 20.), (T8, "birds", .45, 20.), (TQ1, "water", .8, 24.), (T10, "birds", .5, 3.), (TQ2, "water", .8, 2.), (T14, "birds", .45, 12.), (L.t - .3, "", 0, 0)]   # two neighbours never the same
    bed("birds", .45, D - .3, T2 + 1.9, 3.); bed("wind", .35, D - .3, T2 + 1.9, 10.); [bed(f, v, a + 1.6, b[0] + 2. if b[1] else b[0], fr) for (a, f, v, fr), b in zip(PL_, PL_[1:])]
    # ---- 11. the closing
    OQ = [w14(x) for x in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def show(kd, w, LL):
        def fn(c, d, t, u):
            x = MX + 150; top_view(c, kd, x, 745 + d, w); [ink(c, m, x - w / 2 - 120 - 170 * j - (75 if m == "n11" else 0), 745 + d, 1., GOLD, .8) for j, m in enumerate(LL)]
        def g(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return g
    dots = lambda s: SAW(s).replace(" ي", " <y>ى</y>")
    closing(L, "s14", [(dots(q), x) for q, x in zip(L.steps["s14"]["points"], OQ)], [show("back", 460, ("l_qaf", "l_kaf")), show("wasat", 460, ("l_jim", "l_shin", "l_yal")), show("dad", 300, ("l_dad", "l_lami")), show("tip", 460, ("n11",))], w14("بَارَكَ") - 3., w14("أَحْسَنْتَ") + .4, YS=(186, 284, 382, 480), size=62, logo=310); return _quieter(L)
def _quieter(L, q=.4):
    """everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays"""
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S['s14']) < 5 else .45 if t > L.S['s14'] else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
