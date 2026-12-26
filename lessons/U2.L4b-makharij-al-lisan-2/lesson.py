"""U2.L4 «مَخَارِجُ اللِّسَانِ», part 2: the tip of the tongue. Story in NOTES.md. One way, no cut: the light waits at the tip of the rock (where part 1 ended) -> the water comes down four steps, the ثنايا are shown -> the mouth: ن, ر -> second step, ط د ت -> third, ظ ذ ث -> fourth, ص س ز -> al-Husary by the pool, 1:6, every letter lights its step -> the key 3 x 3: why three letters from one place -> first question -> al-Husary, 99:1: how many times ز -> second question -> the mirror -> the valley, the light goes to the gate of lesson 13.
Seconds: c("s03")(x) = second x of the piece AS IT CAME from the voice (whole/pieces), carried by voce.json. The letters are those of the approved test (moto.py of part 1)."""
import json, importlib.util as _u, math, os, subprocess, types, cv2, numpy as np
from kit import Stage, ez, CORAL
from scenes import *
from scenes import F, _bk, _p1
from recap import closing, CX as MX
import moto as M12
_s = _u.spec_from_file_location("lesson12a", os.path.join(_p1, "lesson.py")); A12 = _u.module_from_spec(_s); _s.loader.exec_module(A12)   # what does not change comes from part 1
Way, dive, Ride, clusters, DV, SLOW, QUICK, HOLD, win, cl = (getattr(A12, k) for k in "Way dive Ride clusters DV SLOW QUICK HOLD win cl".split())
DEEP = F((.13, .22, .06)); BREATH = ("taa", "sad", "seen", "tha"); LX, LY = 350, 225; TIP = (505, 935)
BASIN = [(1530, 520), (1200, 607), (855, 695), (490, 787)]; FALL = [((1690, 428), (1605, 525)), ((1300, 530), (1245, 605)), ((962, 612), (905, 695)), ((620, 702), (565, 785)), ((250, 800), (165, 930))]
FAM = [("noon", "ra"), ("tah", "daal", "taa"), ("zah", "thal", "tha"), ("sad", "seen", "zay")]; NAME = [("n0", 1600, 700), ("n1", 1295, 800), ("n2", 960, 905), ("n3", 500, 985)]; ROW = ("tah daal taa".split(), "zah thal tha".split(), "sad zay seen".split())
def _quieter(L, q=.4):
    """everything that is not voice well under it (../tools/under.py measures it); the bell of the right answer stays"""
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * ((.42 if abs(t - L.S['s20']) < 5 else .45 if t > L.S['s20'] else .6) if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
def setup(E):
    L = Stage(E, drift=0.); tx, pl, S, M, lab, n0, say = L.tx, L.pl, L.S, L.M, L.label, L.n0, L.say; V = L.world = Way(E, L); SAW = lambda s: s.replace("،", "<q>،</q>").replace("؟", "<q>؟</q>")
    VO = {k.split("-")[0]: v for k, v in json.load(open("voce.json")).items()}
    def old(st, x):
        m_ = VO[st]["map"]
        for a, b, m in m_:
            if x <= b: return m + max(0., x - a)
        return m + x - a
    c = lambda st: (lambda x: n0[st] + old(st, x)) if st in VO else (lambda x: n0[st] + x)
    # ---- 1. the clock
    T0 = 2.45   # the light has left the rock: the doves
    L.nar("s01", 3.1, .7); L.nar("s02", 3.3, .9); L.nar("s03", 3.4, .9); L.nar("s04", .5, 1.0)
    L.nar("s05", 1.7, .5); L.nar("s06", 3.3, .8); L.nar("s07", 1.7, .5); L.nar("s08", 3.3, 1.7); L.nar("s09", 1.7, .5); L.nar("s10", 3.3, .8)
    L.nar("s11", 3.3, 1.); r1 = L.recite("s11", "001006", .10, 5.15, 1.1); r2 = L.recite("s11", "001006", .10, 5.15, 1.3); L.nar("s12", 3.4, .9); L.quiz("q1", 3.3)
    L.nar("s13", 3.3, .9); r3 = L.recite("s13", "099001", .30, 7.70, 1.2); L.nar("s15", .2, .8); r4 = L.recite("s15", "099001", .30, 7.70, 1.3); L.quiz("q2", 3.3); L.nar("s16", 3.4, 1.2); L.nar("s20", 3.5, 3.6)
    s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s12, s13, s15, s16 = map(c, "s01 s02 s03 s04 s05 s06 s07 s08 s09 s10 s12 s13 s15 s16".split()); w20 = lambda w, nth=1: L.at("s20", w, nth=nth)
    T2, T3, T5, T6, T7, T8, T9, T10, T11, T12, TQ1, T13, TQ2, T16, T20 = [S[k] - .1 for k in "s02 s03 s05 s06 s07 s08 s09 s10 s11 s12 q1 s13 q2 s16 s20".split()]
    for q, m in zip((T2, T3, T5, T6, T7, T8, T9, T10, T11, T12, TQ1, T13, TQ2, T16, T20), "steps head steps head steps head steps head pool key ground pool ground mirror valley".split()): V.move(q, DV, m)
    L.PLACES = [("valley", 1.), ("steps", T2 + 1.5), ("head, gum", T3 + 1.5), ("steps 2", T5 + 1.5), ("head, roots", T6 + 1.5), ("steps 3", T7 + 1.5), ("head, edges", T8 + 1.5), ("steps 4", T9 + 1.5), ("head, behind", T10 + 1.5), ("pool", T11 + 1.5), ("key", T12 + 1.5), ("first quiz", TQ1 + 1.5), ("pool 2", T13 + 1.5), ("second quiz", TQ2 + 1.5), ("mirror", T16 + 1.5), ("valley again", T20 + 1.5)]
    # ---- 2. the mouth. Z[letter] = sound, end of the vowel, opening of the closed place, end
    Z = {}
    for k, pre in (("s03", ""), ("s04", ""), ("s06", ""), ("s08", ""), ("s10", ""), ("s12", "k_"), ("s16", "a_")): Z.update({pre + q: tuple(v and n0[k] + v for v in x) for q, x in VO[k]["letters"].items()})
    HEAD = tuple(l for f in FAM for l in f); q_ = lambda l: {k: v for k, v in QUICK.items() if k != "vel" or l != "noon"}
    says = lambda l: [(Z[l][0] - .10, "fatha", .75), (Z[l][1] + .02, l, .27, q_(l))]
    KH = [(0, "rest", 1), (s3(2.0), "noon", 1.6, SLOW)] + says("noon") + [(S["s04"] - .4, "ra", 1.2, SLOW)] + says("ra") + [(T5 + 1.8, "rest", 1.), (s6(.45), "daal", 1.4, SLOW)] + sum(map(says, FAM[1]), []) + [(T7 + 1.8, "rest", 1.), (s8(.1), "thal", 1.4, SLOW)] + sum(map(says, FAM[2]), []) + [(T9 + 1.8, "rest", 1.), (s10(.5), "seen", 1.8, SLOW)] + sum(map(says, FAM[3]), []); KH.sort(key=lambda k: k[0])
    SHOW = [("noon", s3(14.15), s3(17.2)), ("ra", s4(7.3), s4(8.8)), ("zay", s10(15.6), s10(21.9))]   # the way of the sound shown while the voice tells it
    VOICED = lambda l: [(Z[l][0], Z[l][1])] if l in BREATH else [(Z[l][0], Z[l][1]), (Z[l][2], Z[l][3])] if l == "tah" else [(Z[l][0], Z[l][3])]
    HV = sorted([q for l in HEAD for q in VOICED(l)] + [(a, b) for _, a, b in SHOW]); FOLDS = [(Z[l][1], Z[l][3] + HOLD, .15, 0.) for l in BREATH]
    def pose(t):
        p = O.folds_at(O.act(KH, t, HV), t, FOLDS)
        for l in FAM[1]:   # a closed letter: the place opens a little, the jaw does not move (book pp. 185, 187)
            _, _, r, e = Z[l]; nxt = min([Z[k][0] - .15 for k in FAM[1] if Z[k][0] > e] + [1e9]); u = .30 * ez((t - r + .03) / .07) * (1 - ez((t - min(e + HOLD, nxt) + .25) / .3))
            if u > .005: p = O.mix(p, O.pose("fatha"), dict(tongue=u, all=0.))
        return p
    def flow(o, p, t):
        W_ = P.way(p); mouth = W_[1][0]; f = O.at_folds(mouth, P.FOLD); ln = lambda l: W_[0][0] if l == "noon" else mouth
        for l in HEAD:
            z, v1, r, e = Z[l]; g = OF[l]; ct = M12.frac(mouth, g) + .015; br = l in BREATH; side = .6 if l == "ra" else 1.; wd = .75 if not br else 1.
            if z - .4 < t < e + .6:
                on = ez((t - v1 + .06) / .08); shut = on * (1 - ez((t - r) / .06)) if r else 0.; off = 1 - ez((t - e + (0 if br else .02)) / (.35 if br else .18)); far = 1.06 * (1 - shut) + ct * shut; gr = f * ez((t - z + .4) / .36) + (far - f) * ez((t - z + .02) / .1); kn = W_[0][1] if l == "noon" else 0.
                O.stream(o, mouth, HX, HY, HS, t, grow=gr, voice=((1 - on) if br else 1.) * ez((t - z + .05) / .08), k=off * (1 - kn) * (1 - on * (1 - side)), fold=P.FOLD, amp=.5, wide=.7 * (1 - on) + wd * on)
                kn > .02 and O.stream(o, W_[0][0], HX, HY, HS, t, grow=1.06, voice=1., k=off * kn, fold=P.FOLD, amp=.5, wide=.7)
            for q, a, b in SHOW:
                if q == l and a - .4 < t < b + .5: O.stream(o, ln(l), HX, HY, HS, t, grow=f * ez((t - a + .4) / .36) + (1.06 - f) * ez((t - a + .02) / .5), voice=1., k=side * (1 - ez((t - b) / .4)), fold=P.FOLD, amp=.5, wide=.75)
    def ink_(key):
        k_ = ("ink", key)
        if k_ not in _bk: A = E.tp(L.LAB[key])[0]; ys, xs = np.where(A > .3); _bk[k_] = (xs.min() + xs.max() - A.shape[1]) / 4, (ys.min() + ys.max() - A.shape[0]) / 4, (ys.max() - ys.min()) / 2, (xs.max() - xs.min()) / 2
        return _bk[k_]
    def ink(o, key, x, y, k, c=GOLD, sc=1., like=None):
        """centred on its strokes; like = the whole word of which this is a part"""
        if k > .01: a, b, _, _ = ink_(like or key); say(o, key, x - a * sc, y - b * sc, k, c, sc)
    now = lambda f, t: (lambda c: f(c, t)); mix3 = lambda a, b, u: F(a) * (1 - u) + F(b) * u
    # ---- 3. the four steps
    def water(o, t):
        """the falls of the painting move: thin bright drops along each"""
        for i, ((x0, y0), (x1, y1)) in enumerate(FALL):
            for j in range(7):
                u = (t * 1.05 + j / 7 + i * .31) % 1; dx = (j * 37 % 7 - 3) * 5.; e = lambda v: (x0 + (x1 - x0) * v ** .62 + dx * (.4 + .6 * v), y0 + (y1 - y0) * v ** 1.5); q = np.array([e(max(0, u - .16)), e(max(0, u - .08)), e(u)]); I.line_(o, q, F((.93, .98, .90)), 4, .42 * math.sin(math.pi * u))
            u = (t * .5 + i * .2) % 1; I.ring(o, x1, y1 + 3, 22 + 60 * u, (22 + 60 * u) * (.16 if i < 4 else .24), F((.93, .98, .90)), .30 * (1 - u), 2)
    TN = [s2(18.9), s2(24.75), s2(30.7), s2(33.7)]; MF = (470, 300, 640)
    def teeth(o, k_up, k_lo, k):
        x, y, w = MF; q = w / 800
        for (a0, b0, a1, b1), kk in (((-150, -76, -3, -12), k_up), ((3, -76, 150, -12), k_up), ((-146, -5, -3, 28), k_lo), ((3, -5, 146, 28), k_lo)):
            if kk * k < .01: continue
            m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (int(x + a0 * q), int(y + b0 * q)), (int(x + a1 * q), int(y + b1 * q)), 255, -1); m = cv2.GaussianBlur(m, (0, 0), 5).astype(F)[..., None] / 255 * kk * k; o += (F((.42, .86, 1.)) - o) * m * .72
    VIS = [(T5, s5(1.0), 1), (T7, s7(.9), 2), (T9, s9(1.0), 3)]
    def stairs(o, t):
        steps(o); water(o, t); first = t < T5
        k = win(t, s2(9.9), s2(18.5), .6, .6)
        if k > .01:
            face(o, "asal", *MF, k); up, lo = ez((t - s2(14.95)) / .4), ez((t - s2(16.5)) / .4); teeth(o, max(up, .8 * win(t, s2(11.9), s2(14.6), .4, .4)), max(lo, .8 * win(t, s2(11.9), s2(14.6), .4, .4)), k); ink(o, "thanaya", 1130, 250, k * ez((t - s2(10.2)) / .4)); ink(o, "four", 1130, 385, k * ez((t - s2(12.4)) / .4), CREAM)
        for i, (x, y) in enumerate(BASIN):
            if first: on = ez((t - TN[i]) / .5); hot = on * (1 - ez((t - (TN[i + 1] - .3 if i < 3 else T3 + 9)) / .5)); nm = on * (.62 + .38 * hot); lt = 0.
            else: j = max(n for a, _, n in VIS if t >= a); b = [q for _, q, n in VIS if n == j][0]; hot = ez((t - b - 1.0) / .5) if i == j else 0.; on = 1. if i < j else hot; nm = .45 + .55 * hot; lt = float(i < j)
            I.glow(o, x, y, 190, GOLD, .55 * on * (.5 + .5 * hot)); hot > .01 and I.glow(o, x, y, 90, F(CREAM), .40 * hot * (1 + .1 * math.sin(t * 3)))
            n, nx, ny = NAME[i]; ink(o, n, nx, ny, nm, mix3(CREAM, GOLD, hot))
            for m, l in enumerate(FAM[i]): lt and ink(o, "l_" + l, x - 20 + (len(FAM[i]) - 1) * 52 - 104 * m, y - 118, lt, GOLD, .58)
        if first: k = win(t, s2(21.9), s2(24.6), .4, .4); [k > .01 and lamp(o, BASIN[0][0] + d, BASIN[0][1], 46, k) for d in (75, -75)]
        for a, b, j in VIS:   # the light goes down with the water
            u = (t - b) / 1.25
            if 0 < u < 1 and a <= t: p0, p1, (f0, f1) = BASIN[j - 1], BASIN[j], FALL[j]; q = O.curve(np.array([p0, f0, f1, p1], float), n=16); v = ez(u) * (len(q) - 1); i = int(min(v, len(q) - 2)); x, y = q[i] + (q[i + 1] - q[i]) * (v - i); lamp(o, x, y, 62, min(1, 6 * u, 6 * (1 - u)))
    # ---- 4. the head, and beside it the same place from above or from the front
    PIC = [("noon", s3(2.0), S["s04"] + .2), ("ra", S["s04"] + .5, T5), ("nit", s6(.3), T7), ("lith", s8(.1), T9), ("asal", s10(.4), T11)]
    NM = [("n0", s3(.3), T5), ("n1", T6 + 2.6, T7), ("n2", T8 + 2.6, T9), ("n3", T10 + 2.6, T11)]; ALL = [("all1", s6(10.3), T7), ("all2", Z["tha"][3] + 1.0, T9), ("all3", s10(12.4), T11)]; GL = []
    for f, e in zip(FAM, (S["s04"] - .1, ALL[0][1], ALL[1][1], ALL[2][1])):
        for i, l in enumerate(f):
            nx_ = (Z[f[i + 1]][0] - (1.35 if l != "noon" else 0) if i + 1 < len(f) else e) if l != "noon" else e; nx_ = T5 if l == "ra" else nx_; GL += [("l_" + l, Z[l][0] - (1.25 if l not in ("noon", "ra") else 1.0), Z[l][0] - .45), ("s_" + l, Z[l][0] - .40, nx_)]
    TT = [(OF[l], Z[l][0] - .3 if i else Z[l][0] - 2.4, Z[l][3] + HOLD) for f in FAM for i, l in enumerate(f)] + [("noon", s3(9.3), s3(13.2)), ("nit", s6(10.3), T7), ("asal", s10(12.4), s10(15.4))]
    B0, B1 = s4(3.6), s4(16.9); SHUT, BAD = s4(9.7), s4(12.9)   # ر from the front, large; what happens without the gap
    def ra_gap(o, x, y, q, k, op, t, snd):
        """the little opening between the tip and the gum, always seen; the sound comes out of it towards us"""
        y += 8 * q
        if op * k > .02: m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(x * 16), int(y * 16)), (int(38 * q * 16), max(1, int(12 * q * op * 16))), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 1.6 * q + .5).astype(F)[..., None] / 255 * k; o += (F((.03, .03, .16)) - o) * m
        for j in range(3): u = (t * .9 + j / 3) % 1; snd > .01 and I.ring(o, x, y, 40 + 150 * u, 16 + 95 * u, GOLD, snd * (1 - u) * min(1, 5 * u), 4)
    def side(o, t):
        A = ez((t - B0) / 1.1) * (1 - ez((t - B1) / 1.1)); hollow10(o); p = pose(t)
        if A < 1:
            a = o if A == 0 else o.copy(); P.head(a, HX, HY, HS, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"])); flow(a, p, t); hot = {}
            for g, u, v in TT: hot[g] = max(hot.get(g, 0), win(t, u, v, .3, .4))
            [touch(a, g, .8 * k, t) for g, k in hot.items()]
            k = win(t, s10(17.6), s10(22.0), .4, .4); k > .01 and lamp(a, *px_((800, 462)), 34 * (1 + .12 * math.sin(t * 9)), k)   # the narrow way between the upper and the lower teeth
            if A > 0: o += (a - o) * (1 - A)
        x_, y_ = LX + (960 - LX) * A, 585 + (520 - 585) * A
        for g, u, v in PIC:
            k = win(t, u, v, .45, .4)
            if k < .01: continue
            if g == "ra":
                w = round(285 + 275 * A); bad = win(t, SHUT + .3, B1 - .2, .5, .5); face(o, "ra", x_, y_, w, k, 1 - bad); gx, gy = x_ + (548 - 245 - 303.5) * w / 607, y_ + (300 - 149 - 394) * w / 607
                ra_gap(o, gx, gy, w / 607, k, 1 - ez((t - SHUT) / .5) * (t < B1 - .2), t, win(t, s4(6.9), SHUT, .4, .3)); see = win(t, s4(5.0), SHUT, .4, .4) * A; see > .01 and I.ring(o, gx, gy + 6, 62, 34, GOLD, see, 5)
                bad > .01 and I.ring(o, gx, gy + 6, 62, 34, F((.62, .80, 1.)), bad, 6)
            elif g in FACE: face(o, g, LX, 585, 430, k)
            else: top_view(o, "arch", LX, 570, 400, k); top_view(o, g, LX, 570, 400, k * ez((t - u - .9) / .6))
        for n, u, v in NM: ink(o, n, LX, 922 if n in ("n1", "n2") else 895, win(t, u, v, .4, .4) * (1 - A), CREAM, .92)
        for n, u, v in GL: ink(o, n, LX, LY - 25 * (n[:2] == "s_"), win(t, u, v, .2, .22) * (1 - A), GOLD)
        for n, u, v in ALL: ink(o, n, LX - 20, LY, win(t, u, v, .3, .4), GOLD)
        ink(o, "qm", 610, LY, win(t, s6(13.5), T7, .3, .4), CREAM, .62)
        ink(o, "sharp", LX, 395, win(t, s10(13.9), T11, .4, .4), CREAM)
        ink(o, "gap", 1530, 330, win(t, s4(5.5), SHUT, .4, .4) * A, CREAM); k = win(t, BAD, B1, .3, .4) * A
        for i in range(4): ink(o, "l_ra", 1690 - 120 * i, 330, k * ez((t - BAD - .25 - .42 * i) / .2), CORAL, .75)
        ink(o, "wrong", 1460, 600, win(t, s4(16.2), B1, .3, .4) * A, CORAL)
    # ---- 5. by the pool: al-Husary, and the four steps small in front of him
    RA = lambda q, x: q + x - .10; RD = lambda q, x: q + x - .30; VX, VY = 640, 335; SB = [(1090, 600), (850, 668), (610, 736), (370, 804)]
    HA = [("daal", .53, .75), ("noon", .76, .90), ("sad", .92, 1.30), ("ra", 1.33, 1.60), ("tah", 1.71, 1.95), ("seen", 2.33, 2.50), ("taa", 2.52, 2.75)]; HZ = [("thal", .82, 1.05), ("zay", 1.53, 1.80), ("zay", 2.13, 2.40), ("taa", 2.86, 3.20), ("ra", 3.90, 4.20), ("zay", 4.58, 4.85), ("zay", 5.23, 5.50)]
    def pool(o, t):
        seat2(o, t); g = max(win(t, a - .3, a + d, .8, .8) for a, d in ((r1, 5.), (r2, 5.), (r3, 7.4), (r4, 7.4))); g > .01 and I.glow(o, 1600, 640, 170, GOLD, .28 * g * (1 + .1 * math.sin(t * 2))); (T11 + DV < t < T12 or T13 + DV < t < TQ2) and L.probe("reciter", box=(1420, 420, 1800, 780))
        two = t > T13; ev, q0, R_, passes = (HZ, r4, RD, (r4,)) if two else (HA, r2, RA, (r1, r2))
        for i in range(4):
            if i < 3: (x0, y0), (x1, y1) = SB[i], SB[i + 1]; q = O.curve(np.array([(x0 - 58, y0 + 6), (x0 - 92, y0 + 16), (x1 + 78, y1 - 22), (x1 + 50, y1 - 4)], float), n=10); I.line_(o, q, F((.93, .98, .90)), 9, .35); u = (t * .8 + i * .3) % 1; j = int(u * (len(q) - 4)); I.line_(o, q[j:j + 4], F((.93, .98, .90)), 6, .5 * math.sin(math.pi * u))
        cnt = 0
        for i, (x, y) in enumerate(SB): basin12(o, x, y, 128, 1)
        for i, (x, y) in enumerate(SB):
            hot = max([win(t, R_(q, a), R_(q, b), .10, .6) for q in passes for l, a, b in ev if l in FAM[i]] + [0.]); hot > .01 and (basin12(o, x, y, 128, 2, hot), I.glow(o, x, y, 150, GOLD, .55 * hot))
            mine = [(l, max(ez((t - R_(q, a)) / .15) * (1 - (len(passes) > 1 and q == passes[0]) * ez((t - passes[-1] + .8) / .4)) for q in passes), max(win(t, R_(q, a), R_(q, b), .10, .6) for q in passes)) for l, a, b in ev if l in FAM[i]]
            for m, (l, on, h_) in enumerate(mine): ink(o, "l_" + l, x + (len(mine) - 1) * 41 - 82 * m, y - 108, on, mix3(CREAM, GOLD, h_), .40 + .05 * h_)
        if two: ink(o, "how", 690, 930, win(t, s13(3.0), r4 - .2, .4, .4), CREAM); ink(o, "arb", 690, 930, win(t, RD(r4, 5.6), TQ2, .4, .4), GOLD)
    # ---- 6. the key: three places, three things that change
    KX = dict(taa=1330, daal=870, tah=410); COL = [("taa", "tha", "seen"), ("daal", "thal", "zay"), ("tah", "zah", "sad")]; CX_ = (1330, 870, 410); KY = (500, 680, 860); TC = [s12(9.25), s12(16.85), s12(23.9)]; TH = [s12(11.6), s12(19.5), s12(26.5)]
    SAYL = dict(taa=9.3, tha=9.78, seen=10.44, daal=16.98, thal=17.46, zay=18.20, tah=24.02, zah=24.56, sad=25.24)
    def key(o, t):
        hollow10(o); end = s12(30.8); trem = max(win(t, TH[1] + .5, TC[2] - .3, .4, .4), win(t, s12(37.7), T20, .4, .4)); zz = win(t, Z["k_zay"][0], Z["k_zay"][3], .1, .3)
        for i, n in enumerate(("w1", "w2", "w3")): ink(o, n, 1715, KY[i], .85 * win(t, s12(1.4) + .25 * i, T12 + 999, .4), CREAM)
        for i in range(3):
            x = CX_[i]; nxt = TC[i + 1] - .2 if i < 2 else end; act = win(t, TC[i], nxt, .4, .4); k = ez((t - TH[i]) / .5)
            again = (win(t, s12(33.2), T20, .4), win(t, s12(36.2), T20, .4), win(t, end, T20, .4))[i]; hot = max(act, again)
            k > .01 and I.glow(o, x, 200, 200, GOLD, .28 * hot * k)
            if i < 2 and k > .01: P.folds_top(o, x, 200, 95, folds_at_rest((.15, 1.)[i], t, (0., 1.)[i] * (.4 + .6 * trem)), t, k); I.ring(o, x, 200, 97, 97, GOLD, .9 * k, 4)
            if i == 2: top_view(o, "none", x, 200, 300, k); top_view(o, "back", x, 200, 300, k * (.45 + .55 * hot))
            ink(o, ("h1", "h2", "h3")[i], x, 352, k, CREAM)
            for j, l in enumerate(COL[i]):
                b = ez((t - s12(3.5) - .12 * (i + 3 * j)) / .4); g = max(ez((t - s12(SAYL[l])) / .2) * act, .0); done = ez((t - s12(SAYL[l])) / .2); sp = 0.
                if t > end: sp = win(t, s12(33.0), s12(35.9), .3, .4) if l == "sad" else win(t, s12(36.0) + .5 * (l == "zah"), T20, .3, .4) if l in ("tah", "zah") else 0.
                if l in ("seen", "zay"): z = Z["k_" + l]; sp = max(sp, win(t, z[0] - .15, z[3] + .1, .15, .3))
                u = max(g, sp); (u > .01) and I.glow(o, x, KY[j], 120, GOLD, .30 * u); ink(o, "l_" + l, x, KY[j], b * (.45 + .55 * max(done * .75, u)), mix3(CREAM, GOLD, done), .80 + .10 * u)
        # one letter, two signs: a small copy of the second one comes down beside it and stays
        for l, a, i in (("sad", s12(33.9), 0), ("tah", s12(37.7), 1), ("zah", s12(37.9), 1)):
            u = ez((t - a) / 1.1); j = {"sad": 2, "tah": 0, "zah": 1}[l]
            if u > .005: x = CX_[i] + (CX_[2] + 165 - CX_[i]) * u; y = 200 + (KY[j] - 200) * u; q = 95 + (50 - 95) * u; e = min(1., 5 * u); P.folds_top(o, x, y, q, folds_at_rest((.15, 1.)[i], t, (0., 1.)[i] * (.4 + .6 * trem)), t, e); I.ring(o, x, y, q + 2, q + 2, GOLD, .9 * e, 4)
    # ---- 7. the ground: two questions
    Q = {k: L.steps[k] for k in ("q1", "q2")}; TW = 520; TH_ = TW * 229 / 853; AN = {st: [(960 + (1 - i) * 560, 795, TW / 2, TH_ / 2) for i in range(3)] for st in ("q1", "q2")}; EN = dict(q1=T13 + .1, q2=T16 + .1); L.QUIZ_IN = (.07, .13, .07, .13)
    for st in AN: [lab(st + o["id"], SAW(o["text"]), 120) for o in Q[st]["options"]]
    def soil(o, t):
        ground(o)
        for st in AN:
            b = L.quizzes[st][1]; ri = "abc".index(Q[st]["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .1 + .2 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); tablet(o, x, y + dy, TW, 0, k); hot > .004 and tablet(o, x, y + dy, TW, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 300, GOLD, .12 * hot * k)
                s = min([1.] + [70 / ink_(st + c)[2] for c in "abc"] + [400 / ink_(st + c)[3] for c in "abc"]); ink(o, st + "abc"[i], x, y + dy, k * (1 - .5 * hot * (i != ri)), CREAM, s)
        x0 = n0["q1x"]; k = win(t, n0["q1"] + .6, EN["q1"], .5); k > .01 and (ink(o, "zayt", 960, 520, k, CREAM), ink(o, "zayt1", 960, 520, k * ez((t - x0 + .1) / .4), GOLD, like="zayt"))
        k = win(t, n0["q2"] + .3, EN["q2"], .5, .45)
        if k > .01: x1 = n0["q2x"]; u = ez((t - x1 + .1) / .5); top_view(o, "none", 960, 530, 400, k * (1 - u)); face(o, "lith", 960, 530, 380, k * u)
    # ---- 8. the mirror
    MR = [("lith", "a_tha", "s_tha", "see", 1290, s16(1.85), s16(7.05)), ("asal", "a_seen", "s_seen", "nosee", 440, s16(8.3), s16(10.95))]
    def glass(o, t):
        hollow10(o); ink(o, "dawr", 960, 480, win(t, s16(.2), s16(1.6), .4, .3), GOLD)
        for g, l, s_, w_, x, a, b in MR:
            k = win(t, a, T20, .5, .4)
            if k < .01: continue
            X_, Y_ = mirror12(o, x, 590, 470, k); u = ez((t - b) / .5); ink(o, "qm", X_, Y_, k * (1 - u), CREAM, .95); face(o, g, X_, Y_ + 4, 310, k * u); u > .01 and g == "lith" and I.glow(o, X_, Y_ - 2, 46, GOLD, .55 * u * k); ink(o, s_, x + 340, 350, k * ez((t - Z[l][0] + .35) / .3), GOLD, .85); ink(o, w_, x + 345, 560, k * u, CREAM)
    # ---- 9. the valley: the beginning and the end
    GATE = (262, 742, 330); DUSK = F((.86, .97, 1.12))
    def land(o, t):
        kept(o, "land", lambda c: (arrive12(c, (1., 960, 540)), np.multiply(c, DUSK, out=c)))
        if t < T3:
            up = ez((t - .9) / 1.6); x, y = TIP[0] + (HEART[0] - TIP[0]) * up, TIP[1] + (HEART[1] - TIP[1]) * up; k = min(1., t / .5) * (1 - ez((t - T0 - .1) / .3)); k > .01 and (lamp(o, x, y, 70 - 20 * up, k), I.glow(o, x, y, 190, GOLD, .5 * k)); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); doves(o, t, T0, T0 + 3.4); k = ez((t - s1(5.9)) / 1.); k > .01 and lamp(o, *TIP, 74 * (1 + .06 * math.sin(t * 2.4)), .8 * k)
        else:
            b_ = w20("بَارَكَ"); k = ez((t - s20t - .2) / 2.5); k > 0 and np.add(o, (o.mean(2, keepdims=True) * F((.50, .60, .12)) - o) * (.82 * k * (1 - .75 * ez((t - b_ + 2.) / 2.))), out=o)
            a = w20("وَنَلْتَقِي") - .5; z = w20("الْبَوَّابَةْ") + .35; e = ez((t - a) / (z - a)); q = O.curve(np.array([TIP, (430, 925), (330, 885), (268, 838)], float), n=20); v = e * (len(q) - 1); i = int(min(v, len(q) - 2)); x, y = q[i] + (q[i + 1] - q[i]) * (v - i); k = ez((t - b_ + 1.4) / .8)
            gk = ez((t - b_ - .3) / 1.6); gk > .01 and stamp(o, piece("l9gate", UNIT[4][1], GATE[2]) * F((.56, .68, .70, 1)), GATE[0], GATE[1], gk)
            if k > .01: n = i + 2; e > .01 and I.line_(o, q[:n], GOLD, 7, .35 * k); lamp(o, x, y, 66 * (1 + .06 * math.sin(t * 2.4)), k); g = ez((t - z + .3) / .6); I.glow(o, GATE[0], GATE[1] + 20, 230, GOLD, .55 * g)
    s20t = n0["s20"] + 3.4
    bz = lambda i: BASIN[i]
    IN = dict(land=(land, 4., *TIP), st1=(stairs, 2.8, 1530, 520), side0=(side, 3., *px_(AT12["noon"][:2])), stone=(soil, 4., 960, 1000), soil=(soil, 2.4, 960, 560), pool=(pool, 3., 300, 960), key=(key, 2.4, 870, 560), glass=(glass, 2.4, 960, 560), last=(stairs, 3., 200, 930))
    for i in range(1, 4): IN[f"st{i + 1}"] = (stairs, 2.8, *BASIN[i])
    for i in range(4): IN[f"b{i + 1}"] = (stairs, 3.4, *BASIN[i]); IN[f"m{i + 1}"] = (side, 3., *px_(AT12[("noon", "nit", "lith", "asal")[i]][:2]))
    TRIP = [(T2, "land", "st1", land), (T3, "b1", "m1", stairs), (T5, "m1", "st2", side), (T6, "b2", "m2", stairs), (T7, "m2", "st3", side), (T8, "b3", "m3", stairs), (T9, "m3", "st4", side), (T10, "b4", "m4", stairs), (T11, "m4", "pool", side), (T12, "pool", "key", pool), (TQ1, "key", "soil", key), (T13, "stone", "pool", soil), (TQ2, "pool", "soil", pool), (T16, "stone", "glass", soil), (T20, "glass", "land", glass)]
    def scene(o, t):
        for T, a, b, f in TRIP:
            if t < T: return f(o, t)
            if t < T + DV: A, B = IN[a], IN[b]; return dive(o, t, T, (now(A[0], t), *A[1:]), (now(B[0], t), *B[1:]))
        land(o, t)
    V.scene = scene; L.pose_ = pose; L.D = 0.; L.G_ = dict(RA=RA(r2, 0), RD=RD(r4, 0)); L.Z_ = Z; L.HEAD_ = [(T3, T5 + DV), (T6, T7 + DV), (T8, T9 + DV), (T10, T11 + DV)]; L.HV_ = HV; L.TRIP_ = [(T, DV) for T, *_ in TRIP]; L.EV_ = (HA, HZ)
    # ---- 10. the titles, the verses and the questions
    UP = lambda t, z, d=.5: 1 - ez((t - z + .15) / d)
    def SEED(x, y): p = pl(L.stars([(x + i * 110, y, 8) for i in (1, 0, -1)])); return types.SimpleNamespace(snap=lambda t: p.draw(t), rel=lambda t: p.rel)
    def BORN(t, html, size, x, y, d=1.2, gone=1e9, col=None, lh=1.5): M.append((t, d, pl(Ride(tx(html, size, x, y, GOLD if col is None else col, lh=lh), lambda t: UP(t, gone))), SEED(x, y)))
    M.append((0, 0, None)); BORN(s1(7.4), "طَرَفُ اللِّسَانِ", 160, 960, 300, 1.2, T2 + .1)
    BORN(T11 + DV - .7, "سُورَةُ الْفَاتِحَةِ", 68, VX, 175, 1.2, T12 + .1); BORN(TQ1 + 2.4, SAW(Q["q1"]["question"]), 86, 960, 215, 1.2, T13 + .1); BORN(T13 + DV - .7, "سُورَةُ الزَّلْزَلَةِ", 68, VX, 175, 1.2, TQ2 + .1); BORN(TQ2 + 2.4, SAW(Q["q2"]["question"]), 82, 960, 215, 1.2, T16 + .1); BORN(T20 + DV - 1.1, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, 1.1)
    AY = {q: " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", q], capture_output=True, text=True).stdout.strip().splitlines()).split() for q in ("1:6", "99:1")}; assert [len(v) for v in AY.values()] == [3, 4], AY
    def foc(ws, i, j): c = clusters(ws[i]); return " ".join(f"<w>{''.join(x if q == j % len(c) else f'<i>{x}</i>' for q, x in enumerate(c))}</w>" if m == i else f"<w><i>{w}</i></w>" for m, w in enumerate(ws))
    a1, z1 = AY["1:6"], AY["99:1"]; G1 = [(.28, .90), (.91, 1.95), (1.96, 4.55)]; G2 = [(.58, 1.49), (1.50, 3.21), (3.22, 4.55), (4.56, 6.95)]
    FA = [(foc(a1, i, j), a, b) for (i, j), (_, a, b) in zip(((0, 2), (0, 3), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4)), HA)]; FZ = [(foc(z1, i, j), a, b) for (i, j), (_, a, b) in zip(((0, 1), (1, 0), (1, 2), (1, 4), (2, 3), (3, 0), (3, 2)), HZ)]
    va = L.verse(a1, 112, VX, VY, r1, .10, G1, FA, until=r2 - .7); vb = L.verse(a1, 112, VX, VY, r2, .10, G1, FA, until=T12 + .1); vc = L.verse(z1, 96, VX + 10, VY, r3, .30, G2, (), until=r4 - .7); vd = L.verse(z1, 96, VX + 10, VY, r4, .30, G2, FZ, until=TQ2 + .1)
    L.B += [(T11 + DV - .2, 1.2, pl(va), SEED(VX, VY)), (r2 - .7, .4, pl(vb), None), (T12 + .1, .8, None, SEED(VX, VY)), (T13 + DV - .2, 1.2, pl(vc), SEED(VX, VY)), (r4 - .7, .4, pl(vd), None), (TQ2 + .1, .8, None, SEED(VX, VY))]
    # ---- 11. the words beside
    for l in HEAD: lab("l_" + l, AR[l], 200); lab("s_" + l, f"أَ{AR[l]}ْ", 215)
    for k, h, s in [("thanaya", "الثَّنَايَا", 150), ("four", "أَرْبَعُ أَسْنَانٍ فِي الْمُقَدَّمِ", 76), ("n0", "اللِّثَةُ", 92), ("n1", "أُصُولُ<br>الثَّنَايَا الْعُلْيَا", 84), ("n2", "أَطْرَافُ<br>الثَّنَايَا الْعُلْيَا", 84), ("n3", "خَلْفَ الثَّنَايَا السُّفْلَى", 84), ("all1", "ط د ت", 170), ("all2", "ظ ذ ث", 170), ("all3", "ص س ز", 170), ("sharp", "صَوْتٌ حَادٌّ", 76), ("gap", "فَتْحَةٌ صَغِيرَةٌ", 92), ("wrong", "خَطَأٌ", 120), ("how", SAW("كَمْ مَرَّةً؟"), 92), ("arb", "أَرْبَعُ مَرَّاتٍ", 92),
        ("w1", "أُصُولُ الْعُلْيَا", 58), ("w2", "أَطْرَافُ الْعُلْيَا", 58), ("w3", "خَلْفَ السُّفْلَى", 58), ("h1", "النَّفَسُ يَجْرِي", 64), ("h2", "الْوَتَرَانِ يَهْتَزَّانِ", 64), ("h3", "أَقْصَى اللِّسَانِ يَرْتَفِعُ", 64), ("zayt", "زَيْتُونٌ", 170), ("zayt1", "زَ<i>يْتُونٌ</i>", 170), ("dawr", "دَوْرُكَ", 190), ("qm", "<q>؟</q>", 200), ("see", "يَظْهَرُ", 96), ("nosee", "لَا يَظْهَرُ", 96), ("five", "خَمْسَةُ مَخَارِجَ", 92), ("eleven", "أَحَدَ عَشَرَ حَرْفًا", 92)]: lab(k, h, s)
    def thread(fg, x, y, w, k): L.probe("time thread", box=(x - w - 9, y - 9, x + w + 9, y + 9)); c = tuple(float(v) * k for v in GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); [cv2.circle(fg, (int(x + d * w), y), 9, c, -1, cv2.LINE_AA) for d in (-1, 1)]
    def over(fg, t):
        ink(fg, "five", 1240, 500, win(t, s1(9.3), T2 + .1, .5, .4), CREAM); ink(fg, "eleven", 680, 500, win(t, s1(10.85), T2 + .1, .5, .4), CREAM)
        for g, l, s_, w_, x, a, b in MR: a_ = Z[l][3] + .4; k = win(t, a_, b - .1, .3, .2); w = 110 * (1 - cl((t - a_ - .1) / (b - a_ - .3))); k > .01 and w > 2 and thread(fg, x + 345, 560, w, k)
        for st in AN: a, b = L.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a))); k > .01 and w > 2 and thread(fg, 960, 345, w, k)
    L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 12. the sounds of things, softly; every place its own surroundings
    AU = L.AU; sf = lambda q, f, v, tr=None: AU.append((q, f"audio/sfx/{f}.wav", str(v), tr)); sf(T0, "wings", .35); sf(T0 + 3.0, "wings", .2); [sf(q + .3, "air", .30) for q, *_ in TRIP]; [sf(q, "drop", .16) for q in TN]; [sf(b + .9, "drop", .22) for _, b, _ in VIS]; [sf(RA(r2, a), "drop", .08) for _, a, b in HA]; [sf(RD(r4, a), "drop", .10) for l, a, b in HZ if l == "zay"]; sf(B0, "air", .16); sf(B1, "air", .14); [sf(n0[st] - .05 + .2 * i, "stone", .08) for st in AN for i in range(3)]; [sf(a, "stone", .10) for *_, a, b in MR]; [sf(b, "drop", .24) for *_, a, b in MR]; sf(w20("الْبَوَّابَةْ") + .1, "drop", .16)
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    E.DUCK = 4.
    PL_ = [(T2, "water", .85, 6.), (T3, "wind", .85, 4.), (T5, "water", .8, 20.), (T6, "birds", .45, 10.), (T7, "water", .8, 26.), (T8, "wind", .85, 16.), (T9, "water", .8, 14.), (T10, "birds", .45, 22.), (T11, "water", .7, 2.), (T12, "wind", .8, 9.), (TQ1, "birds", .45, 5.), (T13, "water", .7, 9.), (TQ2, "wind", .8, 22.), (T16, "birds", .45, 14.), (T20, "wind", .7, 2.), (L.t - .3, "", 0, 0)]   # two neighbours never the same
    bed("birds", .45, 0., T2 + 1.9, 3.); bed("water", .5, 0., T2 + 1.9, 1.); [bed(f, v, a + 1.6, b[0] + 2. if b[1] else b[0], fr) for (a, f, v, fr), b in zip(PL_, PL_[1:])]
    # ---- 13. the closing
    OQ = [w20(x) for x in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def show(g, w, LL):
        def fn(c, d, t, u):
            x = MX + 150; face(c, g, x, 745 + d, w) if g in FACE else top_view(c, g, x, 745 + d, w); [ink(c, "l_" + m, x - w / 2 - 120 - 150 * j, 745 + d, 1., GOLD, .8) for j, m in enumerate(LL)]
        def h(out, t, k, u): fade(out, k, lambda c, d: fn(c, d, t, u), 24.)
        return h
    closing(L, "s20", [(SAW(q), x) for q, x in zip(L.steps["s20"]["points"], OQ)], [show("noon", 300, FAM[0]), show("nit", 300, FAM[1]), show("lith", 400, FAM[2]), show("asal", 400, FAM[3])], w20("بَارَكَ") - 3., w20("أَحْسَنْتَ") + .4, YS=(186, 284, 382, 480), size=62, logo=310); return _quieter(L)
