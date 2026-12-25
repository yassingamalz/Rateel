"""U0.L4 «التَّعَوُّذُ». Story in NOTES.md: outside, in the wind, a flame bends; at «بِاللَّهِ» it stands still; then one goes in to the Mushaf.
One way, no cut: outside the fortress -> through the gate, the court -> past a tower, the pavilion of the recitation -> out of its arch, the garden wall with two gates -> through the gate «أول السورة», the three towers on the sea -> along the sea, dawn."""
import json, math, types, cv2, numpy as np, world as WD
from kit import Stage, ez
from scenes import *
from scenes import F, _c
from opening import opening
from recap import closing, CX as MX, CY as MY
cl = lambda x, a=0., b=1.: max(a, min(b, x))
win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
MINT = F((.74, 1., .62))
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene(); the surroundings are ours (one for every place)"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "gate", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def move(s, t, d, name): s.moves.append((t, d, name, (0, 0)))
    def visible(s, *a): return True
    def background(s, t): o = np.zeros((H, W, 3), F); s.scene(o, t); return o
    def front(s, out, t): pass
def smooth(t, K):
    v = K[0][1]
    for t0, a, d in K[1:]: v = v + (a - v) * ez((t - t0) / d)
    return v
def clear(fn):
    """what fn paints, with its holes: painted once on black and once on white"""
    a, b = np.zeros((H, W, 3), F), np.ones((H, W, 3), F); fn(a); fn(b); return np.dstack([a, np.clip(1 - (b - a).mean(2), 0, 1)]).astype(F)
def line(o, p, col=GOLD, w=9, k=1.):
    k > .01 and len(p) > 1 and I.line_(o, F(p), col, max(1, int(round(w))), k)
def setup(E):
    L = Stage(E, drift=0.); at_, tx, pl, S, M, lab, n0 = L.at, L.tx, L.pl, L.S, L.M, L.label, L.n0; V = L.world = Way(E, L); QM, CM = "<q>؟</q>", "<q>،</q>"; SAW = lambda s: s.replace("،", CM).replace("؟", QM)
    # ---- 1. the clock (the cuts of al-Husary are read on the spectrogram: cuts.py)
    AUD, BSM, HMD, NHL = ("audhubillah", .10, 5.00), ("001001", .08, 4.95), ("001002", .67, 5.75), ("016098", .93, 13.8)
    D = opening(L, E, 0, moon=(956, 190)); L.nar("s01", D + .5, .9); L.nar("s02", .6, 1.5); r0 = L.recite("s02", *AUD, 1.1)
    L.nar("s03", 3.3, 3.5); r1 = L.recite("s03", *NHL, 1.3); L.nar("s04", 3.8, 1.7); L.quiz("s05", 1.7); L.nar("s06", 4.1, .9); L.nar("w0", .5, 1.1)
    L.nar("w1", .5, 1.2); ra = L.recite("w1", *AUD, .9); rb = L.recite("w1", *BSM, .9); rc = L.recite("w1", *HMD, 1.2); L.nar("w2", .7, 3.4); L.nar("w3", .7, 3.4); L.nar("w4", .7, 3.6)
    L.quiz("s10", 2.6); L.nar("s11", 1.9, 1.7); L.quiz("s12", 1.8); L.nar("s13", 3.6, 4.2)
    T1, T3, T4, T6, TU, T13 = S["s03"] - .1, r1 - 3.3, S["s04"] - .3, S["s06"] - .2, S["s10"] - .1, S["s13"] - .2; D1, D3, D4, D6, DU, D13 = 3.3, 2.9, 3.7, 3.9, 2.3, 3.8
    for q in ((T1, D1, "court"), (T3, D3, "iwan"), (T4, D4, "wall"), (T6, D6, "sea"), (TU, DU, "sky"), (T13, D13, "dawn")): V.move(*q)
    L.PLACES = [("outside", D), ("court", T1 + 1.5), ("pavilion", T3 + 1.5), ("wall", T4 + 2.), ("sea", T6 + 2.), ("dawn", T13 + 2.)]
    # ---- 2. the words
    HD = lambda t, html, size, x, y, col=None, d=1.3: M.append((t, d, pl(tx(html, size, x, y, GOLD if col is None else col))))
    Q5, Q10, Q12 = L.steps["s05"], L.steps["s10"], L.steps["s12"]
    IST = ["أَعُوذُ", "بِاللَّهِ", "مِنَ", "الشَّيْطَانِ", "الرَّجِيمِ"]; SI = [(.10, .62), (.62, 1.28), (1.28, 1.66), (1.66, 2.62), (2.62, 4.60)]
    M.append((0, 0, pl(L.moon(956, 190, 100)))); HD(at_("s01", "التَّعَوُّذ") - .3, "التَّعَوُّذُ", 190, 956, 180)
    v0 = L.verse(IST, 112, 800, 131, r0, AUD[1], SI, until=T1 + .4); M.append((r0 - 1.4, 1.2, pl(v0)))
    HD(T1 + .5, "امْتِثَالًا لِأَمْرِ اللَّهِ تَعَالَى", 130, 960, 330, GOLD, 2.9); HD(T3 + .5, "سُورَةُ النَّحْلِ", 110, 1290, 190, GOLD, 1.5)
    SN = [(.93, 2.1), (2.1, 3.38), (3.4, 5.12), (5.15, 6.88), (6.9, 8.12), (8.12, 9.1), (9.1, 10.95), (10.95, 13.45)]; N1, N2 = "فَإِذَا قَرَأۡتَ ٱلۡقُرۡءَانَ فَٱسۡتَعِذۡ".split(), "بِٱللَّهِ مِنَ ٱلشَّيۡطَٰنِ ٱلرَّجِيمِ".split()
    va = L.verse(N1, 124, 1290, 380, r1, NHL[1], SN[:4], until=T4 + .3); vb = L.verse(N2, 124, 1290, 625, r1, NHL[1], SN[4:], until=T4 + .3); L.B.append((r1 - 1.1, 1.0, pl(va, vb), L.MM)); L.B.append((T4 + .3, .9, None, L.MM))
    HD(T4 + 1.2, "التَّعَوُّذُ قَبْلَ الْقِرَاءَةِ", 92, 385, 330, GOLD, 2.1); HD(at_("s04", "لَا") - .4, "لَا بُدَّ مِنْهُ فِي الْحَالَيْنِ", 100, 385, 330, CREAM, 1.); HD(S["s05"] + .3, SAW(Q5["question"]), 84, 960, 215, GOLD, 1.4)
    HD(T6 + .6, "أَوْجُهُ التَّعَوُّذِ مَعَ الْبَسْمَلَةِ", 98, 960, 112, GOLD, 3.); NW = ("قَطْعُ الْجَمِيعِ", "قَطْعٌ ثُمَّ وَصْلٌ", "وَصْلٌ ثُمَّ قَطْعٌ", "وَصْلُ الْجَمِيعِ")
    for i, h in enumerate(NW): HD(S[f"w{i + 1}"] + .5, h, 104, 960, 112, GOLD, 1.1)
    HD(TU + .4, SAW(Q10["question"]), 92, 960, 125, GOLD, 1.9); HD(S["s11"] + .4, "عِنْدَ الْوَصْلِ رَاعِ الإِعْرَابَ", 110, 960, 115); HD(S["s12"] + .3, SAW(Q12["question"]), 76, 985, 125, GOLD, 1.5)
    HD(T13 + .3, "مُرَاجَعَةُ الدَّرْسِ", 130, 960, 250, GOLD, 2.4)
    BA, BB_, BC = "بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ".split(), "ٱلۡحَمۡدُ لِلَّهِ رَبِّ ٱلۡعَٰلَمِينَ".split(), None
    w1 = [L.verse(ws, 102, 960, 966, r, f[1], sg, until=u) for ws, r, f, sg, u in ((IST, ra, AUD, SI, rb - .85), (BA, rb, BSM, [(.08, .52), (.52, 1.16), (1.16, 2.42), (2.42, 4.55)], rc - .85), (BB_, rc, HMD, [(.67, 1.36), (1.36, 2.2), (2.2, 2.75), (2.75, 5.3)], S["w2"] - .1))]
    sp = pl(L.stars([(x, 966, 9) for x in (1240, 1100, 960, 820, 680)])); SPARK = types.SimpleNamespace(snap=lambda t: sp.draw(t), rel=lambda t: sp.rel)   # the line is born from five sparks on the water: it never flies over the towers
    L.B += [(ra - 1.05, .95, pl(w1[0]), SPARK), (rb - .82, .75, pl(w1[1])), (rc - .82, .75, pl(w1[2])), (S["w2"] - .1, .9, None, SPARK)]
    for k, h, s in (("aw", "أَوَّلُ السُّورَةِ", 80), ("wa", "وَسَطُ السُّورَةِ", 80), ("t0", "التَّعَوُّذُ", 84), ("t1", "الْبَسْمَلَةُ", 84), ("t2", "أَوَّلُ التِّلَاوَةِ", 74), ("w", "وَصْلٌ", 92), ("k", "قَطْعٌ", 92),
        ("r0", "الرَّجِيمْ", 230), ("r1", "الرَّجِيمِ", 230), ("rk", "<i>الرَّجِي</i>مِ", 230), ("b", "بِسۡمِ", 230), ("h1", "ٱلرَّحِيمِ", 230), ("hk", "<i>ٱلرَّحِي</i>مِ", 230), ("hm", "ٱلۡحَمۡدُ", 230), ("iq", "ٱقۡرَأۡ", 230), ("iq0", "<i>ٱ</i>قۡرَأۡ", 230), ("al", "سُورَةُ الْعَلَقِ", 92), ("km", "كَسْرُ الْمِيمِ", 96), ("hz", "تَسْقُطُ هَمْزَةُ الْوَصْلِ", 92)): lab(k, h, s)
    for st, q, z in (("s05", Q5, 70), ("s10", Q10, 84), ("s12", Q12, 84)): [lab(st + o["id"], SAW(o["text"]), z) for o in q["options"]]
    say = L.say
    # ---- 3. outside: the wind, the flame, the gate
    calm = r0 + .60
    def outside(o, t, u):
        """u 0..1 = the way through the gate"""
        z = math.exp(math.log(7.5) * u); q = .34 + .66 * (1 - (1 - u) ** 2.8); gate(o, t, z, 1., q, 868 + (945 - 868) * u, 0., 4 * u); f = at(z, 956, 640); u > .9 and None
        g = win(t, at_("s02", "كِتَاب") - .2, r0 - .3, .6, .8); g > .01 and u < .05 and I.glow(o, *f(956, 835), 190 * z, GOLD, .55 * g)
        k = ez((t - D + 1.) / 1.2); wk = k * (1 - .45 * ez((t - calm) / 1.2)) * (1 - ez(u / .5)); wind(o, t, wk); b = (.85 + .20 * math.sin(t * 3.1) + .12 * math.sin(t * 7.3)) * (1 - ez((t - calm) / .8)); st = ez((t - calm) / .8)
        lx, ly = f(1690, 640)[0], 640 + (150 - 640) * z; u < .6 and lantern(o, lx, ly, 150 * z, b, .10 * math.sin(t * 1.3) * (1 - .8 * st) + .05 * (1 - st)); st > .01 and u < .6 and I.glow(o, lx, ly + 290 * z, 300 * z, GOLD, .30 * st * (.94 + .06 * math.sin(t * 2)))
        v = win(t, r0 - 1., T1 + .3, .8, .8); v > .01 and dark(o, 800, 126, 700, 110, .35 * v)
    # ---- 4. court, tower, pavilion
    def inside(o, t):
        e = ez((t - T3) / D3); X = 2680 * e
        if X < 1900: c = np.zeros((H, W, 3), F) if X else o; court(c, 1., 960, 700, 0, 0, t); g = win(t, T1 + D1, T3 + 1., 1., .6); I.glow(c, 960, 850, 300, GOLD, .22 * g * (1 + .1 * math.sin(t * 2)))
        if not X: return
        n = int(math.ceil(W - X)); r = None
        if X > 760: r = np.zeros((H, W, 3), F); pavilion(r, t, 0.)
        shift = lambda a, d: cv2.warpAffine(a, F([[1, 0, d], [0, 1, 0]]), (W, H), flags=cv2.INTER_LINEAR)
        if X < 1900: o += shift(c, -X)
        if r is not None: x = 2680 - X; (o.__setitem__(slice(None), r) if x < .01 else o.__iadd__(shift(r, x)))
        pillar(o, 2300 - X)
    def pavilion(o, t, u, back=True):
        """u = the way out of the arch"""
        z = math.exp(math.log(6.5) * u); px, py = 360, 440; iwan(o, t, z, px, py, (960 - px) * u, (540 - py) * u, back)
        g = win(t, r1 - .5, r1 + 13., 1., .8); g > .01 and u < .05 and I.glow(o, 330, 700, 240, GOLD, .30 * g * (1 + .1 * math.sin(t * 2))); u < .01 and L.probe("reciter", box=(125, 560, 645, 1000))
    def leave(o, t):
        v = t - T4; e = ez(v / 2.3); g = ez((v - 1.1) / 2.6); lay(o, "l2b_sky"); stars(o, t); crescent(o, 470 + 700 * e, 330 - 520 * e, 30 + 22 * e); lay(o, "l2b_city", .5 + .75 * e, 360, 760, 0, 700 * e * e)
        if g > .001: garden(o, t, 1000 * (1 - g), back=False)
        if e < 1: c = clear(lambda c: pavilion(c, t, e, False)); o *= 1 - c[..., 3:]; o += c[..., :3]
    # ---- 5. the wall with two gates: a lamp = an ayah
    LX = [1488.5 - 229 * i for i in range(7)]; b1 = at_("s04", "بِدَايَةِ") - .5; b2 = at_("s04", "وَسَطِهَا") - .25; off = at_("s04", "أَوْ") - .1; lamp = at_("s04", "فَالتَّعَوُّذ") - .1; RUN = 1.35
    PATH = {}
    for i, x in enumerate(GX): a = np.linspace(0, math.pi / 2, 30); p = np.concatenate([np.stack([np.full(20, x), np.linspace(777, 890, 20)], 1), np.stack([x - 100 + 100 * np.cos(a), 890 + 100 * np.sin(a)], 1), np.stack([np.linspace(x - 104, -20, 160), np.full(160, 990)], 1)]); PATH[i] = p
    def hang(o, x, w, k, on, f=lambda x, y: (x, y), z=1.):
        """a small lantern under the arch"""
        if k < .01: return
        q = w * z / LAMP[2]; X, Y = f(x, 452); line(o, [f(x, 404), (X, Y)], GOLD * .75, 3, k); spr(o, mip("l4lamp", LAMP, .9, .95), LAMP[2] / 2, 6, X, Y, q, 0., k); on > .01 and flame(o, X, Y + LAMP[3] * q * .765, w * z * .62, 0., on * k)
    def garden(o, t, dy=0., u=0., back=True):
        """u = the way into the first gate"""
        z = math.exp(math.log(10.) * u); px, py = GX[0], 620; dx, dy_ = (960 - px) * u, (540 - py) * u + dy; f = at(z, px, py, dx, dy_); on = ez((t - lamp) / .8); g1 = max(win(t, b1 - .1, off, .5, .5), on); g2 = max(win(t, b2 - .1, 1e9, .5, .5) if t > b2 - .2 else 0., on); fl = 1 - ez((u - .02) / .30)
        wall(o, t, z, px, py, dx, dy_, (g1, g2), back, (fl, 1.)); near = u < .5
        if near:
            for i, (a, z0, z1) in enumerate(((b1, off, .5), (b2, 1e9, .5))):
                p = cl((t - a) / RUN); k = 1 - ez((t - z0) / z1)
                if p > 0 and k > .01: P = PATH[i]; n = max(2, int(p * len(P))); q = np.array([f(*c) for c in P[:n]]); line(o, q, GOLD, 7 * z, .85 * k); p < 1 and I.glow(o, *q[-1], 70 * z, CREAM, .7 * k)
            for i, x in enumerate(LX):
                h = lambda a, x0: a + RUN * (.27 + .73 * (x0 - x) / (x0 + 20)); l1 = ez((t - h(b1, 1603)) / .3) * (1 - ez((t - off) / .5)); l2 = ez((t - h(b2, 916)) / .3) if i >= 3 else 0.; X, Y = f(x, 955); small(o, X, Y, 150 * z, max(l1, l2))
        for x in GX: hang(o, x, 78, 1 if x == GX[1] else fl, on, f, z)
        if near and dy == 0 and u == 0: L.probe("gate1", box=(1450, 337, 1756, 770)); L.probe("gate2", box=(763, 337, 1069, 770)); L.probe("lamps", box=(0, 805, 1560, 955))
    # ---- 6. the three towers: bridge up = stop, bridge down = the same light goes on
    x_ = lambda w: at_("s10", w[0], "x", w[1]) - .3; tq, tw = at_("s06", "تَقِف") - .3, at_("s06", "تَصِل") - .3; s1 = at_("s11", "وَصَلْت", nth=2) - .2; s2 = at_("s11", "وَصَلْت", nth=3) - .2; e1, e2 = S["s11"] + .1, S["s12"] + .1; X10 = [x_(("قَطْع", 1)), x_(("وَقَطْع", 1)), x_(("وَوَصْل", 1)), x_(("وَوَصْل", 2))]; A10, E10 = (0, 0, 1, 1), (0, 1, 0, 1); w2b, w3a, w3b, w4a = at_("w2", "وَوَصْل") - .1, at_("w3", "وَصْل") - .1, at_("w3", "وَقَطْع") - .1, at_("w4", "وَصْل") - .1
    KA = [(0, 0., 1), (tw, 1., .9), (S["w1"] + .2, 0., .9), (w3a, 1., .9), (S["w4"] + .1, 0., .8), (w4a, 1., .9)] + [(q, float(v), .7) for q, v in zip(X10, A10)] + [(e1, 0., .9), (s1, 1., .9)]
    KB = [(0, 0., 1), (tw, 1., .9), (S["w1"] + .2, 0., .9), (w2b, 1., .9), (S["w3"] + .1, 0., .9), (w4a, 1., .9)] + [(q, float(v), .7) for q, v in zip(X10, E10)] + [(e1, 0., .9), (s2, 1., .9)]
    end = lambda st: n0[st] + L.dur(st)
    nm = [at_("s06", "التَّعَوُّذ") - .2, at_("s06", "الْبَسْمَلَة") - .2, at_("s06", "أَوَّل", nth=2) - .2]; R = {k: end(k) + .1 for k in ("w2", "w3", "w4")}
    EP = [(nm[0], nm[1], nm[2], tw + 1., tw + 1., S["w1"] + .1), (ra, rb, rc, None, None, S["w2"] + .1), (R["w2"], R["w2"] + 1.1, R["w2"] + 2.2, None, 0, S["w3"]), (R["w3"], R["w3"] + 1.1, R["w3"] + 2.2, 0, None, S["w4"]), (R["w4"], R["w4"] + 1., R["w4"] + 2., 0, 0, X10[0])]
    for i, q in enumerate(X10): EP.append((q, q, q, q + .6 if A10[i] else None, q + .6 if E10[i] else None, X10[i + 1] if i < 3 else e1))
    EP += [(at_("s11", "إِذَا", nth=2), s1 + 1.7, s2 - .6, s1 + .9, s2 + .9, T13 + .4)]   # when each light is born; when the line of light passes (0 = it brings the next light)
    def lights(o, t, X, Y):
        for t1, t2, t3, a, b, z in EP:
            if not t1 - .1 < t < z + .5: continue
            k = 1 - ez((t - z) / .4); born = [t1, t2, t3]
            for j, (c, n) in enumerate(((a, t2), (b, t3))):
                if c is None: continue
                c0 = n - .75 if c == 0 else c; p = ez((t - c0) / .75); xa, xb = X[j], X[j + 1]
                if p > .01: line(o, [(xa, Y), (xa + (xb - xa) * p, Y)], GOLD, 9, k); I.glow(o, (xa + xb) / 2, Y, 180, GOLD, .28 * p * k); 0 < p < 1 and orb(o, xa + (xb - xa) * p, Y, k)
                if c == 0: born[j + 1] = c0 + .7
            for x, q in zip(X, born): g = ez((t - q) / .4) * k; g > .01 and orb(o, x, Y, g)
        for x, a, b in ((X[0], ra, ra + 4.6), (X[1], rb, rb + 4.6), (X[2], rc, rc + 4.8)): g = win(t, a, b, .5, .8); g > .01 and I.glow(o, x, Y, 210, GOLD, .35 * g * (1 + .15 * math.sin(t * 3)))
    def tilt(t): return 330 * ez((t - TU) / DU)
    def sea(o, t):
        e = ez((t - T13) / D13); dy = tilt(t) * (1 - e) + 60 * e; dx = 1900 * e; a, b = smooth(t, KA), smooth(t, KB); lay(o, "l4b_sea", 1.04, 960, 540, 30 * e, dy, 1 + .16 * e)
        if e > .01: I.glow(o, 960, 755 + dy, 900, F((.45, .72, .92)), .20 * e)
        r = np.random.default_rng(4).random((14, 3))
        for x, y, p in r: q = .5 + .5 * math.sin(t * (.5 + p) + p * 20); u_ = np.linspace(-1, 1, 30); xx = (x * 2100 + t * 9 * (.4 + p)) % 2100 - 90 + 30 * e; yy = 760 + 290 * y + dy; yy < H and line(o, np.stack([xx + u_ * (34 + 50 * y), yy + 3 * np.cos(u_ * 3)], 1), CREAM * .7, 3, .22 * q)
        if e >= .999: return
        X, Y, yn = group(o, a, b, dx, dy); lights(o, t, X, Y); hid = 1 - ez((t - T13) / .8)
        for i, x in enumerate(X): k = ez((t - nm[i]) / .5); u = cl((t - nm[i]) / .7); hot = win(t, nm[i], nm[i] + 1.3, .3, .6); k > .01 and yn < H - 20 and (say(o, f"t{i}", x, yn + 4, k, CREAM * (1 - hot) + GOLD * hot, .80 if i < 2 else .86, u))
        if dy < 1: [L.probe(f"tower{i}", box=(x - 166, TT, x + 166, 868)) for i, x in enumerate(X)]
        for i, (d, j) in enumerate(((a, 0), (b, 1))):
            x = (X[j] + X[j + 1]) / 2; k = max(win(t, tq, TU, .4, .4), win(t, X10[0], e1 - .2, .4, .3)) * hid
            if k > .01: d2 = ez((d - .75) / .25); d0 = ez((.35 - d) / .35); d2 > .01 and say(o, "w", x, TT - 62 + dy, k * d2, GOLD, .9); d0 > .01 and say(o, "k", x, TT + 235 + dy, k * d0, CREAM, .9)
        c = win(t, at_("w0", "أَرْبَعَة") - .2, TU, .4, .4)
        if c > .01:   # four little lights: how many ways have been told
            for i in range(4): g = ez((t - S[f"w{i + 1}"] - .5) / .5); x = 960 + (1.5 - i) * 50; WO.disc(o, x, 222, 9, CREAM * .55 * (1 - g) + GOLD * g, c * ez((t - at_("w0", "أَرْبَعَة") - .15 * i) / .4)); g > .01 and I.glow(o, x, 222, 40, GOLD, .6 * g * c)
    # ---- 7. everything, along the way
    def scene(o, t):
        if t < T1 + D1: outside(o, t, ez((t - T1) / D1)); return
        if t < T4: inside(o, t); return
        if t < T4 + D4: leave(o, t); return
        if t < T6: garden(o, t); answers(o, t); return
        if t < T6 + D6:
            u = ez((t - T6) / (D6 - .5)); sea(o, t)
            if u < 1: c = clear(lambda c: garden(c, t, 0., u, False)); s = np.zeros((H, W, 3), F); lay(s, "l2b_sky"); top = np.clip((at(math.exp(math.log(10.) * u), 0, 620, 0, (540 - 620) * u)(0, 125)[1] - WO.Y) / 6 + .5, 0, 1)[..., None]; o[:] = o * (1 - top) + s * top; o *= 1 - c[..., 3:]; o += c[..., :3]
            return
        sea(o, t); answers(o, t)
    EN = dict(s05=T6 - .5, s10=S["s11"] - .1, s12=T13 - .3); AN = dict(s05=[(385, y, 285, 64) for y in (412, 556, 700)], s10=[(x, 345, 225, 76) for x in (1450, 960, 470)], s12=[(x, 345, 225, 76) for x in (1450, 960, 470)]); QQ = dict(s05=Q5, s10=Q10, s12=Q12)
    def answers(o, t):
        for st, q in QQ.items():
            a, b = L.quizzes[st]; ri = "abc".index(q["correctId"])
            if not n0[st] - 1. < t < EN[st] + 1: continue
            for i, (x, y, rx, ry) in enumerate(AN[st]):
                k = win(t, n0[st] - .3 + .22 * i, EN[st], .6, .45)
                if k < .01: continue
                hot = ez((t - b) / .5); dy = 30 * (1 - k); plate(o, x, y + dy, 2 * rx, 2 * ry, 0, k); hot > .004 and plate(o, x, y + dy, 2 * rx, 2 * ry, 1 if i == ri else 2, k * hot); hot > 0 and i == ri and I.glow(o, x, y, 420, GOLD, .14 * hot * k)
                say(o, st + "abc"[i], x, y + 14 + dy, k * (1 - .55 * hot * (i != ri)), CREAM)
    V.scene = scene
    # ---- 8. the words above
    kas1, kas2, dr = at_("s11", "كَسَرْت") - .1, at_("s11", "كَسَرْت", nth=2) - .1, at_("s11", "وَتَسْقُط") - .1; alq = at_("s11", "كَمَا") - .5; p1, p2 = at_("s11", "إِذَا", nth=2) - .3, at_("s11", "وَإِذَا") - .3
    def pair(fg, t, a, z, right, left, link, kas, low):
        """the end of one part and the beginning of the next one: the light joins them, the meem takes its kasra"""
        k = win(t, a, z, .5, .4)
        if k < .01: return
        r0_, r1_, rk = right; j = ez((t - kas) / .5); (r0_ != r1_ and j < 1) and say(fg, r0_, 1400, 375, k * (1 - j)); say(fg, r1_, 1400, 375, k * (j if r0_ != r1_ else 1.)); g = win(t, kas, z, .5, .4) * (.88 + .12 * math.cos((t - kas) * 5)); g > .01 and say(fg, rk, 1400, 375, g * k, MINT)
        for n, c in left: say(fg, n, 540, 375, k * c(t))
        u = ez((t - link) / .8); c = lambda v: tuple(float(q) * v for q in GOLD) + (v,)
        if u > .02: cv2.line(fg, (1130 * 8, 380 * 8), (int((1130 - 320 * u) * 8), 380 * 8), c(k), 9, cv2.LINE_AA, 3); cv2.circle(fg, (int((1130 - 320 * u) * 8), 380 * 8), 14 * 8, c(k), -1, cv2.LINE_AA, 3)
        say(fg, "w", 970, 300, k * u, GOLD); say(fg, low[0], low[1], 592, win(t, low[2], z, .4, .4), low[3], wipe=cl((t - low[2]) / 1.))
    def over(fg, t):
        W_ = lambda k, x, y, a, b, c=CREAM, d=1.1, o=.4: say(fg, k, x, y, win(t, a, b, .4, o), c, wipe=cl((t - a) / d))
        W_("aw", 1603, 280, b1 - .1, S["s05"] - .1, GOLD, .8); W_("wa", 916, 280, b2 - .1, S["s05"] - .1, GOLD, .8)
        one = lambda t: 1.; pair(fg, t, p1, p2 - .1, ("r0", "r1", "rk"), [("b", one)], s1, kas1, ("km", 1400, kas1 + .2, MINT)); pair(fg, t, p2 + .3, dr - .1, ("h1", "h1", "hk"), [("hm", one)], s2, kas2, ("km", 1400, kas2 + .2, MINT))
        pair(fg, t, dr + .35, S["s12"], ("h1", "h1", "hk"), [("iq0", one), ("iq", lambda t: 1 - .72 * ez((t - dr - 1.2) / .7))], dr + .5, dr - 9, ("hz", 540, 1e9, GOLD)); W_("hz", 540, 592, dr + .9, alq, GOLD, 1.); W_("al", 540, 592, alq + .4, S["s12"] - .1, CREAM, .9)
        L.think(fg, "s05", 303, t, 960); L.think(fg, "s10", 222, t, 960); L.think(fg, "s12", 222, t, 960)
    L.QUIZ_IN = (.04, .28, .04, .15); L.over.append(over); [L.answers(st, AN[st]) for st in AN]
    # ---- 9. the sounds of things, softly
    sf = lambda q, n, v, tr=None: L.AU.append((q, f"audio/sfx/{n}.wav", str(v), tr))
    [sf(q, "air", v) for q, v in ((T1 + .3, .5), (T3 + .3, .4), (T4 + .3, .5), (T6 + .3, .5), (TU + .2, .3), (T13 + .3, .4))]; [sf(T1 + .5 + .5 * i, f"step{i % 4 + 1}", .22) for i in range(5)]; [sf(T6 + .4 + .5 * i, f"step{i % 4 + 1}", .20) for i in range(4)]
    sf(calm, "flame", .30); [sf(q, "flame", .24) for q in (lamp, nm[0], nm[1], nm[2], ra - .1, R["w2"], R["w2"] + 1.1, R["w3"], R["w3"] + 2.2, R["w4"], kas1, kas2)]
    for K in (KA, [k for k in KB if k[0] not in [q[0] for q in KA]]): [(sf(q + .05, "slide", .11), sf(q + d * .8, "stone", .11)) for q, v, d in K[1:] if not X10[0] <= q <= X10[-1] + .1]
    # the surroundings: every place its own, and neighbouring places never the same (owner, 2026-12-25)
    def bed(f, v, a, b, fr=0., ln=45.):
        while a < b - .5: d = min(ln - fr - 1., b - a); L.AU.append((a, f"audio/{f}.wav", str(v), (fr, min(fr + d + .12, ln)))); a += d
    bed("wind", .55, D - .3, T1 + 1.8); sf(D + 2., "leaves", .22); sf(S["s02"] + 1.4, "leaves", .24)                    # outside: wind and dry grass
    bed("night", 1.3, T1 + 1.2, T3 + 1.8, 5.); sf(T1 + 3.6, "leaves", .16)                                                   # the court: crickets, still air
    bed("wind", .16, T3 + 1.7, T4 + 1.6, 6.)                                                                               # the pavilion: almost silence round the recitation
    bed("birds", .24, T4 + 1.5, T6 + 1.8, 14.); bed("night", .7, T4 + 1.5, T6 + 1.8, 2.)                                    # the garden: far birds
    bed("water", .7, T6 + 1.7, T13 + 1.8); L.sound(R["w4"] + 2.6, "bird", ".30")                                           # the bay: water
    bed("water", .42, T13 + 1.7, L.t - .3, 12.); bed("birds", .32, T13 + 1.7, L.t - .3, 4.); [L.sound(q, "bird", v) for q, v in ((T13 + 2.6, "0.6"), (S["s13"] + 9., "0.4"))]; sf(T13 + 1.6, "wings", .30)   # dawn: water and birds
    L.sound(at_("s04", "لَا"), "chime", "0.22"); L.sound(R["w4"] + 2., "chime", "0.22")
    # ---- 10. the closing: every thing learned comes back as its object and becomes its sentence
    O = [at_("s13", w) for w in ("أَوَّلًا", "ثَانِيًا", "ثَالِثًا", "رَابِعًا")]
    def flame_(out, t, k, u):
        def f(c, d):
            w = 132; q = w / LAMP[2]; b = .8 * (1 - ez((u - 1.1) / .9)) + .10 * math.sin(u * 5) * (1 - ez((u - 1.1) / .9)); y = 452 + d; I.glow(c, MX, y + 290, 260, GOLD, .25 * ez((u - 1.1) / .9)); spr(c, mip("l4lamp", LAMP, .95, 1.), LAMP[2] / 2, 6, MX, y, q); flame(c, MX, y + LAMP[3] * q * .765, 92, b)
        fade(out, k, f, 24.)
    def gates(out, t, k, u):
        def f(c, d):
            for i, x in enumerate((MX + 250, MX - 250)):
                g = ez((u - (.9, 2.4)[i]) / .7); s = .88; X, Y = x, MY - 190 + d; m = lambda a, b: (X + (a - GX[0]) * s, Y + (b - 337) * s); (a0, b0), (a1, b1_) = m(GX[0] - 122, 400), m(GX[0] + 118, 770); q = c[int(b0):int(b1_), int(a0):int(a1)]; q[:] = F((.20, .27, .07)) * (.6 + .5 * g); a = img("l4b_wall")[330:771, 1448:1758]; a = _c.setdefault("gateim", cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)); I.glow(c, *m(GX[0], 660), 150, GOLD, .7 * g); stamp(c, a, *m(1603, 550.5)); hang(c, GX[0], 78, 1., g, m, s)
        fade(out, k, f, 24.)
    def bridges(out, t, k, u):
        SQ = [(0, 0., 1)]; a = smooth(u, SQ + [(2.9, 1., .6), (4.1, 1., .6)]); b = smooth(u, SQ + [(1.6, 1., .6), (2.9, 0., .6), (4.1, 1., .6)])
        def f(c, d):
            X, Y, yn = group(c, a, b, 0., d, .62, MX, 545); [say(c, f"t{i}", x, yn + 2, 1., CREAM, .5) for i, x in enumerate(X)]
            for x in X: orb(c, x, Y)
            for j, v in enumerate((a, b)): v > .6 and line(c, [(X[j], Y), (X[j + 1], Y)], GOLD, 8, (v - .6) / .4)
        fade(out, k, f, 24.)
    def meem(out, t, k, u):
        def f(c, d):
            v = ez((u - .9) / .8); y = MY + 10 + d; say(c, "r1", MX + 330, y, 1., GOLD); say(c, "b", MX - 330, y, 1., GOLD); g = ez((u - 1.8) / .5); g > .01 and say(c, "rk", MX + 330, y, g, MINT)
            v > .02 and (I.glow(c, MX, y, 200, GOLD, .25 * v), line(c, [(MX + 130, y), (MX + 130 - 270 * v, y)], GOLD, 10, .95))
        fade(out, k, f, 24.)
    closing(L, "s13", [(p.replace("،", CM), q) for p, q in zip(L.steps["s13"]["points"], O)], [flame_, gates, bridges, meem], at_("s13", "بَارَكَ") - .3, at_("s13", "أَحْسَنْتَ"), size=62); return _quieter(L)
# everything that is not voice well under it (owner, 2026-12-24 and 25: ../tools/under.py measures it); the bell of the right answer stays
def _quieter(L, q=.4):
    finish = L.finish
    def go(*a, **k):
        out = finish(*a, **k); AU = out[5]; AU[:] = [(t, f, v, tr) if v == "voice" or (f.endswith("chime.wav") and float(v) >= .6) else (t, f, f"{float(v) * q * (.6 if 'swish' in f else 1):.3f}", tr) for t, f, v, tr in AU]; return out
    L.finish = go; return L
