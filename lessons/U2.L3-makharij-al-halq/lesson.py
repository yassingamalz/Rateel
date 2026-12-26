"""U2.L3 «مَخَارِجُ الْحَلْقِ». Story in NOTES.md. One way, no cut: the valley after sunrise -> into the well, down and up its three floors, down again -> the folds in the arch become the folds beside the head: ء ه -> up one floor, the well becomes the small one beside the head: ع ح -> up again: غ خ -> the whole well: how to find a place alone -> rim, first question -> al-Husary under the tree -> rim -> the bucket goes up and the viewer says أَهْ أَحْ أَخْ -> the valley.
Everything that is read stands between y 130 and 950 (rule of 2026-12-26). Seconds of the voice: align.json; the approved letters: voce.json."""
import json, math, subprocess, types, cv2, numpy as np
from kit import Stage, ez
from scenes import *
from scenes import F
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
DV = 3.6   # seconds between two places (owner, 2026-12-25: slower)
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
def clusters(w):
    """a word in letters, each with its signs"""
    import unicodedata as U; o = []
    for c in w:
        if o and (U.combining(c) or c in "ـٰۡ"): o[-1] += c
        else: o.append(c)
    return o
DOWN = 60   # the camera stands this much lower on every floor: letters above y 130, the name of the floor above y 950
SX, SY, SW = 330, 30, 560; WXX = 760   # the small well beside the head; its middle when it stands alone with the names
FBX, FBY, FBR = 330, 738, 188   # the folds, large, for ء and ه
def setup(E):
    L = Stage(E, drift=0.); tx, pl, S, M, lab, n0, say = L.tx, L.pl, L.S, L.M, L.label, L.n0, L.say; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>")
    VO = {k.split("-")[0]: {n: (a, b, c) for n, a, b, c in v["letters"]} for k, v in json.load(open("voce.json")).items()}
    # ---- 1. the clock
    D = entry(L, E, 2, 2, UNIT, lambda o, t, u: well_top(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=HEART, style="map", heart=20, spaced=True)
    L.nar("s01", D + .5, .9); L.nar("s02", .45, .6); L.nar("s03", 1.4, 1.); L.nar("s04", .5, 1.); L.nar("s05", 2.4, 1.); L.nar("s06", 2.4, 1.2); L.nar("s07", 3., 1.4); L.quiz("q1", 3.4)
    L.nar("s08", 3.4, .9); r1 = L.recite("s08", "087005", .50, 7.30, 2.6); r2 = L.recite("s08", "087005", .50, 7.30, 2.2); L.nar("s09", .3, 1.3); r3 = L.recite("s09", "079029", .20, 7.70, 2.); L.quiz("q2", 3.4); L.nar("s11", 3.4, 1.); L.nar("s14", 3.6, 3.4)
    T0 = V.t0 = D - .45; T2 = n0["s02"] + .4; T5, T6, T7, TQ1, T8, TQ2, T11, T14 = [S[k] - .1 for k in ("s05", "s06", "s07", "q1", "s08", "q2", "s11", "s14")]
    s1, s2, s3, s4, s5, s6, s7, s8, s9, s11, s14 = [(lambda st: lambda x: n0[st] + x)(k) for k in ("s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "s09", "s11", "s14")]
    T3 = s3(5.3); T5H = s5(6.0); T6H = s6(4.5)   # into the head from the well
    for q, m in ((T2, "well"), (T3, "side"), (T5, "well"), (T5H, "side"), (T6, "well"), (T6H, "side"), (T7, "whole"), (TQ1, "rim"), (T8, "shade"), (TQ2, "rim"), (T11, "well"), (T14, "valley")): V.move(q, DV, m)
    L.PLACES = [("valley", D + 4), ("well", T2 + 3), ("head hamza", T3 + 3), ("well up", T5 + 3), ("head wasat", T5H + 3), ("well up 2", T6 + 3), ("head adna", T6H + 3), ("whole well", T7 + 3), ("first quiz", TQ1 + 3), ("tree", T8 + 3), ("second quiz", TQ2 + 3), ("your turn", T11 + 3), ("valley again", T14 + 3)]
    # ---- 2. the mouth: every position ENDS at its second
    Z = {}; [Z.update({q: tuple(f(x) for x in v)}) for f, k in ((s3, "s03"), (s4, "s04"), (s5, "s05"), (s6, "s06")) for q, v in VO[k].items()]; z = lambda q: Z[q][0]; v1 = lambda q: Z[q][1]; end = lambda q: Z[q][2]; HOLD = .75
    KEYS = [(0, "rest", 1), (z("bas") - .1, "ba", .7), (z("bas") + .46, "fatha", .28, QUICK), (s3(18.4), "rest", .8), (z("ham") - .15, "fatha", .8), (s4(1.), "rest", .8), (z("ha") - .15, "fatha", .8), (end("ha") + HOLD + .8, "rest", .8),
        (s5(11.), "ayn", 1.3, SLOW), (s5(14.4), "haa", .9, SLOW), (s5(16.6), "rest", .9), (s5(20.6), "ayn", 1.1, SLOW), (z("ayn") - .15, "fatha", .7), (v1("ayn") + .02, "ayn", .22, QUICK), (s5(26.5), "rest", .8), (s5(27.9), "haa", 1., SLOW), (z("hha") - .15, "fatha", .7), (v1("hha") + .02, "haa", .22, QUICK), (end("hha") + HOLD + .8, "rest", .8),
        (s6(10.), "ghayn", 1.7, SLOW), (s6(19.4), "khaa", .8, SLOW), (s6(20.7), "ghayn", .8, SLOW), (z("ghayn") - .15, "fatha", .6), (v1("ghayn") + .02, "ghayn", .22, QUICK), (s6(25.6), "khaa", .8, SLOW), (z("khaa") - .15, "fatha", .55), (v1("khaa") + .02, "khaa", .22, QUICK), (end("khaa") + HOLD + .8, "rest", .8)]; KEYS.sort(key=lambda k: k[0])
    HEARD = [(z(q), end(q) if q in ("ayn", "ghayn") else v1(q)) for q in ("bas", "ham", "ha", "ayn", "hha", "ghayn", "khaa")]; TELLV = [(s5(20.8), s5(23.9)), (s6(20.9), s6(22.6))]; VOICE = sorted(HEARD + TELLV)   # TELLV = the folds tremble while the voice tells it
    BLOW = [(v1(q), end(q)) for q in ("ha", "hha", "khaa")] + [(s4(5.8), s4(6.9)), (s5(28.4), s5(30.8)), (s6(14.7), s6(16.4)), (s6(25.7), s6(27.0))]
    FOLDS = [(v1("bas"), v1("bas") + 1.3, 1., 0.), (z("ham") - .8, z("ham"), 1., 0.), (z("ham") + .02, z("ham") + .9, .42, 0.), (v1("ha"), end("ha") + HOLD, .62, 0.), (v1("hha"), end("hha") + HOLD, .15, 0.), (v1("khaa"), end("khaa") + HOLD, .15, 0.)]
    CALM = [(s3(10.7), s3(15.2), 1., .7), (s3(19.6), s3(20.75), 1., .5), (s4(1.2), s4(1.8), 1., .5), (s4(2.3), s4(7.0), .62, .7), (s4(10.6), s4(11.2), 1., .35), (s4(11.5), s4(13.), .62, .35), (s5(27.), s5(30.9), .15, .4)]   # shown slowly while the voice explains
    def pose(t):
        p = O.act(KEYS, t, VOICE)
        for a, b, f, d in CALM: k = win(t, a, b, d, d); p["folds"] = p["folds"] * (1 - k) + f * k if k > 0 else p["folds"]
        return O.folds_at(p, t, FOLDS)
    def flow(o, p, t):
        W_ = P.way(p); f = lambda l: O.at_folds(l, P.FOLD)
        for a, b in VOICE:
            if a - .4 < t < b + .3: [O.stream(o, l, HX, HY, HS, t, grow=f(l) * ez((t - a + .4) / .36) + (1.06 - f(l)) * ez((t - a + .02) / .1), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / (.05 if b == v1("bas") else .2))), fold=P.FOLD, amp=.5, wide=.7) for l, q in W_ if q > .02]
        for a, b in BLOW:
            if a - .05 < t < b + .6: [O.stream(o, l, HX, HY, HS, t, grow=1.06, voice=0., k=q * ez((t - a + .04) / .1) * (1 - ez((t - b - .1) / .4)), fold=P.FOLD, wide=1.1) for l, q in W_ if q > .02]
    ON = [("aqsa", s3(9.), s3(10.4)), ("aqsa", v1("bas"), v1("bas") + 1.1), ("aqsa", z("ham") - .6, z("ham") + .7), ("aqsa", v1("ha"), end("ha") + .7), ("aqsa", s4(9.2), s4(10.4)), ("wasat", s5(9.8), s5(15.2)), ("wasat", v1("ayn"), end("ayn") + .7), ("wasat", v1("hha"), end("hha") + .7), ("adna", s6(8.2), s6(16.4)), ("adna", v1("ghayn"), end("ghayn") + .7), ("adna", v1("khaa"), end("khaa") + .7)]
    def inkoff(key): A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); return (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
    def ink(o, key, x, y, k, c=GOLD, sc=1.):
        if k > .01: a, b, _, _ = inkoff(key); say(o, key, x - a * sc, y - b * sc, k, c, sc)
    LET = dict(aqsa=("hz", "hh"), wasat=("ay", "ha"), adna=("gh", "kh")); AT_ = dict(hz=s3(3.6), hh=s3(4.2), ay=s5(12.4), ha=s5(13.7), gh=s6(17.5), kh=s6(18.8)); at = lambda px, py: (SX + (px - 960) * SW / W, SY + py * SW / W)
    def little(o, t, f):
        """the well beside the head: the letters known so far, the floor of now shining; the folds stay seen at the bottom"""
        section(o, SX, SY, SW)
        for q, y in FLOORY.items():
            for m, x in zip(LET[q], NX): k = ez((t - AT_[m]) / .4) * (1. if q == f else .5); ink(o, m, *at(x, y + 680), k, GOLD, .34)
        x, y = at(960, FLOORY["aqsa"] + 640); p = pose(t); P.folds_top(o, x, y, 92, p, t, 1.); I.ring(o, x, y, 94, 94, GOLD, .9, 4)
        for m, w, a, b in SYL[2:]:
            if w == f: ink(o, m, *at(960, FLOORY[f] + 625), win(t, a, b, .2, .25), GOLD, .47)
        for m, a, b in SAID: ink(o, m, SX, 690, win(t, a, b, .3, .3), GOLD if m == "sawt" else CREAM)
    SYL = [("s_ba", 0, z("bas") - .42, z("bas") + 1.6), ("s_a", 0, z("ham") - .42, s4(.1)), ("s_ay", "wasat", z("ayn") - .42, end("ayn") + 1.), ("s_ha", "wasat", z("hha") - .42, T6 + 9), ("s_gh", "adna", z("ghayn") - .42, end("ghayn") + 1.), ("s_kh", "adna", z("khaa") - .42, T7 + 9)]
    SAID = [("sawt", s5(23.5), end("ayn") + .8), ("nafas", s5(30.3), T6 + 9), ("sawt", s6(20.9), end("ghayn") + .5), ("nafas", s6(25.6), T7 + 9)]
    def side(o, t):
        hollow10(o); p = pose(t); f = "aqsa" if t < T5 + DV else "wasat" if t < T6 + DV else "adna"
        P.head(o, HX, HY, HS, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"])); flow(o, p, t)
        for w, a, b in ON: place_light(o, w, .8 * win(t, a, b, .25, .4), t, r=78 if w == "aqsa" else 92)
        if f != "aqsa": return little(o, t, f)
        folds_view(o, p, t, 1., FBX, FBY, FBR); LY, CY_ = 285, 468
        ink(o, "hz", FBX, LY, win(t, s3(8.9), s3(15.6), .4, .3), GOLD, 1.3); ink(o, "s_ba", FBX, LY + 8, win(t, *SYL[0][2:], .2, .3), GOLD, .9); ink(o, "hz", FBX, LY, win(t, s3(18.6), z("ham") - .75, .4, .3), GOLD, 1.3); ink(o, "s_a", FBX, LY, win(t, *SYL[1][2:], .2, .25))
        ink(o, "hh", FBX, LY, win(t, s4(.4), z("ha") - .75, .4, .3), GOLD, 1.1); ink(o, "s_hh", FBX, LY, win(t, z("ha") - .42, s4(8.8), .2, .3)); [ink(o, m, FBX + x, LY, win(t, s4(9.2), T5 + 9, .4), GOLD, .95) for m, x in (("hz", 130), ("hh", -130))]
        for m, a, b in (("shut", s3(10.7), s3(15.5)), ("shut", s3(19.5), s3(20.7)), ("apart", s3(20.95), s3(23.5)), ("little", s4(2.7), z("ha") - .6)): ink(o, m, FBX, CY_, win(t, a, b, .3, .25), CREAM)
    # ---- 3. the well from inside
    B_ = 2 * PITCH; MOV = [(s2(4.1), 6.3, 0, B_), (s2(15.1), 3.6, B_, PITCH), (s2(19.8), 3.6, PITCH, 0), (s2(26.4), 8.6, 0, B_), (T5 + 2.5, 3.6, B_, PITCH), (T6 + 2.5, 3.6, PITCH, 0), (T11 - 1., .01, 0, B_), (s11(14.4), 3.9, B_, PITCH), (s11(24.), 3.9, PITCH, 0)]   # start, seconds, from, to
    def cam_y(t):
        y = 0.
        for q, d, a, b in MOV:
            if t > q: y = a + (b - a) * ez((t - q) / d)
        return y
    NAME = dict(aqsa=s2(12.3), wasat=s2(18.6), adna=s2(23.4)); TRY = [("aqsa", "s_hh", s11(9.9), s11(VO["s11"]["ha"][0]), s11(15.)), ("wasat", "s_ha", s11(18.8), s11(VO["s11"]["hha"][0]), s11(24.6)), ("adna", "s_kh", s11(28.4), s11(VO["s11"]["khaa"][0]), T14 + 9)]
    KNOW = dict(aqsa=s3(1.1), wasat=T5H + DV, adna=T6H + DV)   # when the arches of a floor are filled
    def well(o, t):
        y = cam_y(t) + DOWN; inside_well(o, y); turn = t > T11 - .5
        for f, fy in FLOORY.items():
            d = fy - y
            if abs(d + DOWN) > 1150: continue
            near = 1 - ez((abs(d + DOWN) - 60) / 200); up = win(t, s2(29.8), s2(33.), .5, .8) * (t < s3(0))
            if up > .01: [I.glow(o, x, 660 + d, 230, GOLD, .5 * up) for x in NX]   # two letters on every floor: the empty arches light up while one goes down
            ink(o, f, 960, 932 + d, near * ez((t - NAME[f]) / .7) * (ez((t - s11(5.3)) / .5) if turn else 1.), CREAM, .8)
            for i, (n, x) in enumerate(zip(LET[f], NX)):
                k = ez((t - KNOW[f] - .15 * i) / .5); own = ez((t - (AT_[n] if f == "aqsa" else KNOW[f])) / .5); tr = [q for q in TRY if q[0] == f][0]; h = win(t, tr[2], tr[4], .4, .4) if turn and i == 1 else 0.; hot = win(t, tr[3] - .05, tr[3] + 1.4, .15, .6) if turn and i == 1 else 0.
                if k > .01:
                    if hot > .01: I.glow(o, x, 690 + d, 260, GOLD, .55 * hot)
                    if f == "aqsa": abs(160 + d) < 620 and P.folds_top(o, x, 700 + d, 84, folds_at_rest((1., .62)[i]), t, k)
                    else: oil_lamp(o, x, SILL + d, 176, i, t, k)
                ink(o, n, x, 300 + d, own * (1 - h), GOLD, .95)
                if h > .01: ink(o, tr[1], x, 300 + d, h * (1 - hot), CREAM, .62); ink(o, tr[1], x, 300 + d, h * hot, GOLD, .62)
        bucket(o, 960 + 5 * math.sin(t * 1.3), 580 + 5 * math.sin(t * .9), 230, -20)
    # ---- 4. the other places
    def land(o, t):
        well_top(o, t, (1., 960, 540 - 130 * ez((t - T14 - DV) / 5.))); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); u < 60 and doves(o, t, T0, T0 + 3.4); k = win(t, s1(15.4), T2 + 9, 1.); k > .01 and t < T14 and I.glow(o, 960, 826, 230, GOLD, .5 * k)
        k = ez((t - s14(3.4)) / 2.5)   # the lesson is told again in a quiet light of one colour, or the dark round the words would look dirty on the pink sky
        if k > 0: o += (o.mean(2, keepdims=True) * F((.50, .60, .12)) - o) * (.82 * k * (1 - .45 * ez((t - s14(32.)) / 2.)))
    def whole(o, t):
        hollow10(o); section(o, WXX, SY, SW); wt = lambda px, py: (at(px, py)[0] + WXX - SX, at(px, py)[1]); g = ez((t - s7(16.9)) / .5)
        for f, y in FLOORY.items():
            ink(o, f, 1430, wt(0, y + 640)[1], ez((t - T7 - 2.4) / .8), CREAM, .92); f == "wasat" and ink(o, f, 1430, wt(0, y + 640)[1], g, GOLD, .92); [ink(o, m, *wt(x, y + 680), 1., GOLD, .34) for m, x in zip(LET[f], NX)]
        X_, Y_ = 235, 470; ink(o, "q", X_, Y_, win(t, s7(.5), s7(6.3), .4, .4), CREAM); ink(o, "jaz", X_, Y_, win(t, s7(6.9), s7(10.0), .5, .4), CREAM)
        say(o, "tA", X_, Y_, win(t, s7(11.1), TQ1 + 9, .4), GOLD); say(o, "tB", X_, Y_, win(t, s7(12.9), TQ1 + 9, .4), GOLD)
        a = ez((t - s7(14.8)) / .5)   # the light leaves the letter and goes to the place where it is felt
        if a > .01: e = ez((t - s7(15.3)) / 1.3); q = wt(NX[1], PITCH + 680); lamp(o, 150 + (q[0] - 150) * e, Y_ + (q[1] - Y_) * e - 60 * math.sin(math.pi * e), 78 - 14 * e, .8 * a)
    def water(o, t): rim(o); answers(o, t)
    BX = (560, 300); BY = dict(adna=560, wasat=700, aqsa=840); MET = dict(ay=1.04, hh=1.68, gh=2.62, hz=4.66, ha=5.72)   # al-Husary, seconds of the file (spectrogram)
    RA = lambda x: r2 + x - .47; RC = lambda x: r3 + x - .17
    def under(o, t):
        shade(o, t); g = max(win(t, a - .3, a + 7., .8, .8) for a in (r1, r2, r3)); g > .01 and I.glow(o, 1120, 800, 190, GOLD, .28 * g * (1 + .1 * math.sin(t * 2))); T8 + DV < t < TQ2 and L.probe("reciter", box=(900, 470, 1270, 905))
        k = win(t, s8(5.2), TQ2 + 9, .8)
        if k < .01: return
        for f, y in BY.items():
            c = tuple(float(v) for v in GOLD); b = o.copy(); cv2.line(b, (170, y + 62), (690, y + 62), c, 4, cv2.LINE_AA); o += (b - o) * .6 * k
            for m, x in zip(LET[f], BX):
                lit = ez((t - (RA(MET[m]) if m in MET else s9(.9))) / .25); w = win(t, RC(.56), RC(1.05), .15, .5) if m == "gh" else win(t, RC(4.36), RC(4.66), .15, .6) if m == "kh" else 0.; w = max(w, win(t, RA(MET[m]), RA(MET[m]) + .3, .1, .5) if m in MET else win(t, s9(.9), s9(1.9), .3, .5)); ask = win(t, r2 + 7.2, s9(.8), .5, .3) * (.5 + .5 * math.sin((t - r2) * 4)) if m == "kh" else 0.
                w > .01 and I.glow(o, x, y, 120, GOLD, .6 * w); ink(o, m, x, y, k * (.28 + .72 * lit + .25 * ask), CREAM * (1 - lit) + GOLD * lit, .5 + .08 * w)
    now = lambda f, t: (lambda c: f(c, t)); half = lambda fy: at(960, fy + DOWN + 540)
    IN = dict(land=(land, 7., 960, 826), down=(well, 2.2, 960, 540), arch=(well, 4.5, 1491, 700 - DOWN), big=(side, 2., FBX, FBY), mid=(well, 1.15, 960, 540), s_w=(side, 3.95, *half(PITCH)), s_a=(side, 3.95, *half(0)), small=(side, 2.2, SX, 540), whole=(whole, 2.2, WXX, 540), top=(whole, 5., WXX, 160), rim=(water, 3., 960, 1010), stone=(water, 4., 960, 990), grass=(under, 5., 330, 990), jar=(under, 5., 1500, 960), deep=(well, 3., 960, 640), rope=(well, 3., 960, 120), up=(land, 6., 960, 826))
    TRIP = [(T2, "land", "down", land), (T3, "arch", "big", well), (T5, "big", "arch", side), (T5H, "mid", "s_w", well), (T6, "s_w", "mid", side), (T6H, "mid", "s_a", well), (T7, "small", "whole", side), (TQ1, "top", "rim", whole), (T8, "stone", "grass", water), (TQ2, "jar", "stone", under), (T11, "rim", "deep", water), (T14, "rope", "up", well)]
    def scene(o, t):
        if t < D - .7: return   # the entrance hands over in the last .5 s: the place must already be there
        for T, a, b, f in TRIP:
            if t < T: return f(o, t)
            if t < T + DV: A, B = IN[a], IN[b]; return dive(o, t, T, (now(A[0], t), *A[1:]), (now(B[0], t), *B[1:]))
        land(o, t)
    V.scene = scene; L.pose_ = pose; L.HEARD_ = HEARD; L.D = D; L.G_ = dict({q: v[0] for q, v in Z.items()}, RA=RA(0), RC=RC(0)); L.Z_ = Z; L.HEAD_ = [(T3, T5 + DV), (T5H, T6 + DV), (T6H, T7 + DV)]; L.TRIP_ = [(T, DV) for T, *_ in TRIP]
    # ---- 5. the titles, the verses and the questions
    Q = {k: L.steps[k] for k in ("q1", "q2")}; UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None, lh=1.5): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col, lh=lh), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, None)); BORN(s1(6.5), "مَخَارِجُ الْحَلْقِ", 150, 960, 300, 1.3, s1(11.4))
    BORN(TQ1 + 2.4, SAW(Q["q1"]["question"]), 88, 960, 232, 1.2, T8 + .1); BORN(T8 + DV - .7, "سُورَةُ الْأَعْلَى", 68, 568, 172, 1.2, s9(1.8)); BORN(s9(2.6), "سُورَةُ النَّازِعَاتِ", 68, 568, 172, 1.2, TQ2 + .1); BORN(TQ2 + 2.4, SAW(Q["q2"]["question"]), 88, 960, 232, 1.2, T11 + .1); BORN(T14 + DV - .9, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, 1.3)
    AY = {q: " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", q], capture_output=True, text=True).stdout.strip().splitlines()).split() for q in ("87:5", "79:29")}; assert [len(v) for v in AY.values()] == [3, 4], AY
    def foc(ws, i, j): c = clusters(ws[i]); return " ".join(f"<w>{''.join(x if q == j % len(c) else f'<i>{x}</i>' for q, x in enumerate(c))}</w>" if m == i else f"<w><i>{w}</i></w>" for m, w in enumerate(ws))
    a5, n5 = AY["87:5"], AY["79:29"]; SG1 = [(.52, 2.60), (2.62, 5.34), (5.36, 7.0)]; SG2 = [(.22, 1.88), (1.90, 3.68), (3.70, 5.54), (5.56, 7.4)]; VX, VY = 568, 345
    va = L.verse(a5, 128, VX, VY, r1, .47, SG1, (), until=r2 - .9); vb = L.verse(a5, 128, VX, VY, r2, .47, SG1, [(foc(a5, 0, 2), 1.02, 1.34), (foc(a5, 0, 4), 1.66, 1.95), (foc(a5, 1, 0), 2.60, 2.86), (foc(a5, 1, 3), 4.64, 4.95), (foc(a5, 2, 1), 5.68, 6.0)], until=s9(1.8)); vc = L.verse(n5, 102, VX, VY, r3, .17, SG2, [(foc(n5, 0, 2), .56, 1.1), (foc(n5, 2, 2), 4.36, 4.75)], until=TQ2 + .1)
    L.B += [(T8 + DV - .2, 1.2, pl(va), SEED(VX, VY)), (r2 - .9, .4, pl(vb), None), (s9(1.8), .8, None, SEED(VX, VY)), (s9(3.3), 1.2, pl(vc), SEED(VX, VY)), (TQ2 + .1, .8, None, SEED(VX, VY))]
    TW = 560; TH = TW * 278 / 751; AN = {st: [(960 + (1 - i) * 590, 520, TW / 2, TH / 2) for i in range(3)] for st in ("q1", "q2")}; EN = dict(q1=T8 + .1, q2=T11 + .1); L.QUIZ_IN = (.035, .34, .035, .09); PY = .125 * TH
    for st in AN: [lab(st + o["id"], SAW(o["text"]), 130) for o in Q[st]["options"]]
    def answers(o, t):
        for st in AN:
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); tray11(o, x, y + dy, TW, 0, k); hot > .004 and tray11(o, x, y + dy, TW, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 330, GOLD, .12 * hot * k)
                m = st + "abc"[i]; s = min([1.] + [72 / inkoff(st + c)[2] for c in "abc"] + [440 / inkoff(st + c)[3] for c in "abc"]); ink(o, m, x, y + PY + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
    # ---- 6. the words beside
    for k, h, s in [("hz", "ء", 200), ("hh", "هـ", 200), ("ay", "ع", 200), ("ha", "ح", 200), ("gh", "غ", 200), ("kh", "خ", 200), ("aqsa", "أَقْصَى الْحَلْقِ", 130), ("wasat", "وَسَطُ الْحَلْقِ", 130), ("adna", "أَدْنَى الْحَلْقِ", 130), ("s_ba", "بَ<w>أْ</w>", 230), ("s_a", "أَ", 230), ("s_hh", "أَهْ", 230), ("s_ay", "أَعْ", 230), ("s_ha", "أَحْ", 230), ("s_gh", "أَغْ", 230), ("s_kh", "أَخْ", 230), ("sawt", "صَوْتٌ", 84), ("nafas", "نَفَسٌ", 84), ("shut", "يَنْطَبِقَانِ", 86), ("apart", "يَتَبَاعَدَانِ", 86), ("little", "انْفِتَاحٌ جُزْئِيٌّ", 86), ("q", "<q>؟</q>", 230), ("jaz", "ابْنُ<br>الْجَزَرِيِّ", 92), ("tA", "أَ<i>حْ</i>", 230), ("tB", "<i>أَ</i>حْ", 230), ("nahr", "نَهْرٌ", 165), ("nahr1", "<i>نَ</i>هْ<i>رٌ</i>", 165), ("ahl", "أَهْلٌ", 150), ("ahl1", "أَهْ<i>لٌ</i>", 150), ("dawr", "دَوْرُكَ", 140)]: lab(k, h, s)
    def over(fg, t):
        ink(fg, "q", 960, 300, win(t, s1(15.5), T2 + .2, .4, .4), CREAM)
        for w, x, a, b, e in (("nahr", "nahr1", n0["q1"] + 1.3, n0["q1x"] - .1, T8), ("ahl", "ahl1", n0["q2x"] - .1, n0["q2x"] + 1.2, T11)): u, v, _, _ = inkoff(w); [say(fg, m, 960 - u, 775 - v, win(t, q, e - .05, .4, .3), c) for m, q, c in ((w, a, CREAM), (x, b, GOLD))]
        ink(fg, "dawr", 960, 873, win(t, s11(.3), s11(4.9), .4, .3), GOLD)
        for f, m, a, b, e in TRY: k = win(t, a + .3, b - .15, .3, .2); w = 190 * (1 - cl((t - a - .4) / (b - a - .6))); k > .01 and w > 2 and thread(fg, 422, 850, w, k)
        for st in AN: a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a))); k > .01 and w > 2 and thread(fg, 960, 372, w, k)
    def thread(fg, x, y, w, k): L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 7. the sounds of things, softly; every place its own surroundings
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); sf(T0, "wings", .35); sf(T0 + 3.0, "wings", .2)
    [sf(q + .3, "air", .32) for q, *_ in TRIP]; [sf(q + .1, "cord", .16) for q, d, *_ in MOV if d > 1]; [sf(q + d - .1, "stone", .10) for q, d, *_ in MOV if d > 1]; [sf(s2(x), "drop", .24) for x in (11.6, 33.8)]; sf(s11(11.), "drop", .2); [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in AN for i in range(3)]; sf(T8 + 2.4, "leaves", .30)
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.
    PL_ = [(T2, "water", 1.0, 4.), (T3, "wind", .85, 6.), (T5, "water", 1., 20.), (T5H, "birds", .45, 8.), (T6, "water", 1., 30.), (T6H, "wind", .85, 2.), (T7, "birds", .45, 20.), (TQ1, "water", .8, 24.), (T8, "birds", .5, 3.), (TQ2, "wind", .8, 10.), (T11, "water", 1., 2.), (T14, "birds", .45, 12.), (L.t - .3, "", 0, 0)]   # two neighbours never the same
    bed("birds", .45, D - .3, T2 + 1.9, 3.); bed("wind", .35, D - .3, T2 + 1.9, 10.); [bed(f, v, a + 1.6, b[0] + 2. if b[1] else b[0], fr) for (a, f, v, fr), b in zip(PL_, PL_[1:])]
    # ---- 8. the closing
    OQ = [s14(x) for x in (6.95, 12.50, 17.75, 23.52)]
    def show(q):
        def fn(c, d, t, u):
            if q == "aqsa":
                for x, v, m in ((185, 1., "hz"), (-185, .62, "hh")): P.folds_top(c, MX + x, 745 + d, 118, folds_at_rest(v), t, 1.); I.ring(c, MX + x, 745 + d, 120, 120, GOLD, .9, 5); ink(c, m, MX + x * 2.4, 745 + d, 1., GOLD, .8)
            elif q == "how": say(c, "tA", MX, 740 + d, 1., GOLD); say(c, "tB", MX, 740 + d, ez((u - 1.8) / .5), GOLD)
            else: [(oil_lamp(c, MX + x, 850 + d, 230, i, t), ink(c, m, MX + x * 2.4, 745 + d, 1., GOLD, .8)) for i, (x, m) in enumerate(zip((185, -185), LET[q]))]
        def g(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return g
    closing(L, "s14", [(SAW(q), x) for q, x in zip(L.steps["s14"]["points"], OQ)], [show(q) for q in ("aqsa", "wasat", "adna", "how")], s14(31.3), s14(1.38), YS=(186, 284, 382, 480), size=62, logo=310); return _quieter(L)
def _quieter(L, q=.4):
    """everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays"""
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S["s14"]) < 5 else .45 if t > L.S["s14"] else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
