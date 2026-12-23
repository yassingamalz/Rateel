"""U5.L6 al-iqlab v2: a journey through one world. Sample = steps s01-s05."""
import json, math, os, numpy as np
AL = json.load(open("align.json")); D = {s["id"].split("-")[0]: s["id"] for s in json.load(open("U5.L6.json"))["steps"]}
F = np.float32; MINT = F((.74, 1., .62)); SOFT = F((.42, .74, .90))
def setup(E):
    Tx, Im, Sh, Plate, Track, GOLD, CREAM = E.Tx, E.Im, E.Sh, E.Plate, E.Track, E.GOLD, E.CREAM; cv2 = E.cv2; ez, cl = E.ez, E.cl
    J = []; seen = {}
    def job(html, size, lh=1.5):
        k = (html, size)
        if k not in seen: seen[k] = f"j{len(J)}"; J.append(dict(id=seen[k], html=html, size=size, lh=lh))
        return seen[k]
    tx = lambda h, size, x, y, col=CREAM, **k: Tx(job(h, size, k.pop("lh", 1.5)), x, y, col, **k)
    dur = lambda s, k="n": AL[f"orus-{D[s]}-{k}"]["dur"]; at = lambda s, i, k="n": n0[s] + AL[f"orus-{D[s]}-{k}"]["words"][i][1]
    AU = []; n0 = {}; S = {}; r = {}; t = 0.
    def nar(s, lead=.45, tail=.6):
        nonlocal t
        S[s] = t; n0[s] = t + lead; AU.append((n0[s], f"audio/orus-{D[s]}-n.wav", "voice", None)); t = n0[s] + dur(s) + tail

    class Verse:
        """one line of Qur'an read aloud. Waiting words are quiet; the word being read rises, fills with gold from right to left
        and has a pool of light behind it; read words stay soft gold. Focus letters (f) shine in mint while their rule is heard."""
        rel = 1
        def __init__(s, words, size, x, y, t0, off, seg, focus, link): s.n = len(words); s.id = job(" ".join(f"<w>{w}</w>" for w in words), size, 1.6); s.x, s.y, s.seg = x, y, [(t0 + a - off, t0 + b - off) for a, b in seg]; s.fc = [(job(h, size, 1.6), t0 + a - off, t0 + b - off) for h, a, b in focus]; s.link = link and tuple(t0 + v - off for v in link); s.end = s.seg[-1][1]
        def parts(s):
            A, m = E.tp(s.id); bx = m["words"]; cut = [A.shape[1]] + [int((bx[i][0] + bx[i + 1][0] + bx[i + 1][2])) for i in range(s.n - 1)] + [0]; return A, m, [(cut[i + 1], cut[i]) for i in range(s.n)]
        def draw(s, cv, t):
            A, m, P = s.parts(); L0 = s.x - m["w"] / 2; T0 = s.y - m["h"] / 2
            for i, (xa, xb) in enumerate(P):
                a0, a1 = s.seg[i]; w = xb - xa; on = ez((t - a0 + .12) / .3) * (1 - ez((t - a1) / .35)); k = .5 * (1 + .085 * on); al = A[:, xa:xb]; done = ez((t - a1) / .5); e = w - cl((t - a0) / max(.1, (a1 - a0) * .93)) * (w + 90) if t > a0 else w + 200
                g = np.clip((np.arange(w, dtype=F) - e) / 70, 0, 1)[None, :, None]; col = (CREAM * (.62 + .38 * on)) * (1 - g) + (GOLD * (1 - done) + SOFT * done) * g; c = np.broadcast_to(col, al.shape + (3,)).copy()
                for id, f0, f1 in s.fc:
                    fa = E.tp(id)[0][:, xa:xb]; fa = fa[:al.shape[0], :al.shape[1]]; q = ez((t - f0) / .25)
                    if fa.max() > .2 and q > 0: q *= (.80 + .20 * math.cos((t - f0) * 9)) if t < f1 else .9; M = (np.pad(fa, ((0, al.shape[0] - fa.shape[0]), (0, al.shape[1] - fa.shape[1]))) * q)[..., None]; c = c * (1 - M) + MINT * M
                spr = np.dstack([c * al[..., None], al]); h2, w2 = int(al.shape[0] * k) + 2, int(w * k) + 2; spr = cv2.warpAffine(cv2.GaussianBlur(spr, (0, 0), .8), F([[k, 0, 0], [0, k, 0]]), (w2, h2)); E.put(cv, spr, L0 + (xa + xb) / 4 - w2 / 2, T0 + m["h"] / 2 - h2 / 2 - 12 * on)
        def light(s, out, t):
            A, m, P = s.parts(); L0 = s.x - m["w"] / 2; T0_ = s.y - m["h"] / 2
            for i, (xa, xb) in enumerate(P):
                a0, a1 = s.seg[i]; on = ez((t - a0 + .15) / .35) * (1 - ez((t - a1) / .45))
                if on > .01:
                    sp = np.zeros((E.H, E.W, 3), F); al = cv2.resize(A[:, xa:xb], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); WD.put(sp, np.dstack([al] * 4), L0 + xa / 2, T0_ - 12 * on); q = cv2.resize(sp[::4, ::4, 0].copy(), None, fx=1, fy=1); q = cv2.GaussianBlur(q, (0, 0), 7) * 1.0 + cv2.GaussianBlur(q, (0, 0), 2.2) * .35; WD.lit_(out, cv2.resize(q, (E.W, E.H)) * on * .8)   # the word glows in its own shape
        def under(s, fg, t):
            """a bead of light runs under the word; during the ghunna an arc of light joins the noon to its ba"""
            A, m, P = s.parts(); L0 = s.x - m["w"] / 2; ink = np.where((A > .3).any(1))[0]; yb = int(s.y - m["h"] / 2 + ink.max() / 2) + 24   # always just under the lowest stroke
            ends = [(L0 + xb / 2 - 14, L0 + xa / 2 + 14) for xa, xb in P]; hd = ends[0][0]
            for (x1, x0), (a0, a1) in zip(ends, s.seg):
                if t > a0: hd = x1 + (x0 - x1) * cl((t - a0) / (a1 - a0))
            o = ez((t - s.seg[0][0]) / .3) * (1 - ez((t - s.end - .3) / .6)); x1 = ends[0][0]
            if o > .01 and x1 - hd > 6:
                xx = np.linspace(x1, hd, 160); u = (x1 - xx); yy = yb + 6 + 4 * np.sin(u / 62 - t * 1.6); wd = 5.5 * np.clip(u / 160, .12, 1) * np.clip(1.15 - .5 * (x1 - xx < 0), 0, 1); c = tuple(float(v) * o for v in GOLD) + (o,); g_ = tuple(float(v) * o * .28 for v in WD.AMB) + (o * .28,)
                for k_, cc in ((2.2, g_), (1., c)): p = np.vstack([np.stack([xx, yy - wd * k_], 1), np.stack([xx, yy + wd * k_], 1)[::-1]]); cv2.fillPoly(fg, [(p * 8).astype(np.int32)], cc, cv2.LINE_AA, 3)
                cv2.circle(fg, (int(hd), int(yy[-1])), 11, c, -1, cv2.LINE_AA)
            if s.link and s.link[0] < t < s.end + .5:
                a = []
                for id, *_ in s.fc: al = E.tp(id)[0]; xs = np.where(al.max(0) > .4)[0]; a.append(L0 + (xs.min() + xs.max()) / 4)
                u = ez((t - s.link[0]) / (s.link[1] - s.link[0])); o = 1 - ez((t - s.end) / .45); y0 = yb + 30; xx = np.linspace(a[0], a[0] + (a[1] - a[0]) * u, 60); p = (xx - a[0]) / (a[1] - a[0] - 1e-6); yy = y0 + 58 * np.sin(p * math.pi) ** .8; col = tuple(float(c) * o for c in MINT) + (o,)
                cv2.polylines(fg, [(np.stack([xx, yy], 1) * 8).astype(np.int32)], False, col, 7, cv2.LINE_AA, 3); cv2.circle(fg, (int(xx[-1]), int(yy[-1])), int(10 + 3 * math.sin(t * 14)), col, -1, cv2.LINE_AA)

    nar("s01", 1.6); nar("s02", .7, .9); nar("s03", .6); nar("s04", .5, 1.1); nar("s05", .6)
    off, end = 5.39, 12.42; r["s05"] = t; AU.append((t, "audio/husary-027008.mp3", "voice", (off - .03, end))); t += end - off
    import types, part2 as P2
    def clock(dt=0.):
        nonlocal t
        t += dt; return t
    G = types.SimpleNamespace(E=E, tx=tx, at=at, dur=dur, nar=nar, clock=clock, AU=AU, S=S, r=r, n0=n0, D=D, AL=AL, Q={}, OFFS={}, job=job, Verse=Verse, bubble=lambda *a: bubble(*a)); P2.times(G); TOTAL = t
    M, B, C, R = [], [], [], []; TR = {k: Track.__new__(Track) for k in "MBCR"}; MM, BB, CC, RR = (TR[k] for k in "MBCR"); pl = lambda *i: Plate(*i)
    # every change of a letter tells what the voice is saying
    def stars(pts):
        def f(t):
            L = np.zeros((E.H, E.W), F)
            for x, y, R_ in pts: a = np.arange(16) * math.pi / 8; q = np.stack([x + np.where(np.arange(16) % 2, .62, 1) * R_ * np.sin(a), y - np.where(np.arange(16) % 2, .62, 1) * R_ * np.cos(a)], 1); cv2.fillPoly(L, [(q * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
            return L, (0, 0)
        return Sh(f, GOLD)
    SP = []; M += [(0, 0, pl(Sh(E.moon(960, 330, 135), GOLD)))]
    # "the sixth lesson": the star of the moon becomes six stars; "of the noon and the meem": moon and stars become the two letters
    six = [(960 + 330 * math.cos(math.radians(a)), 330 - 215 * math.sin(math.radians(a)), 27) for a in (200, 145, 90, 35, -20)]
    B += [(at("s01", 5) - .55, 1.1, pl(stars(six)), MM)]
    M += [(at("s01", 8) - .75, 1.25, pl(tx("ن", 440, 1210, 400, GOLD)))]; B += [(at("s01", 9) - .6, 1.2, pl(tx("م", 440, 720, 400, CREAM)))]
    # "the third rule": three stars, the third one is ours
    M += [(at("s01", 12) + .05, 1.15, pl(stars([(1240, 400, 58), (960, 400, 58), (680, 400, 108)])))]; B += [(at("s01", 12) + .05, 1.15, None, MM)]
    # "of the noon with sukoon - and the tanween": both are shown, then both flow into one name
    M += [(at("s01", 14) - .25, 1.1, pl(tx("نۡ", 440, 1230, 400, GOLD)))]; B += [(at("s01", 16) - .35, .95, pl(tx("ـً ـٍ ـٌ", 250, 640, 420, GOLD)), MM)]
    M += [(at("s01", 17) - .5, 1.4, pl(tx("الإِقْلَابُ", 320, 960, 400, GOLD)))]; B += [(at("s01", 17) - .5, 1.4, None, MM)]
    # "turning a thing from its face": the word itself turns over into a chrysalis, and comes out as a butterfly
    c1 = S["s02"] - .15; M += [(c1, 2.0, pl(Im("chrys", 950, 430, 470, sway=2.2)))]; SP += [(c1, -1)]
    f0 = at("s02", 2) - .1; c2 = at("s02", 6) - .5; fx = lambda t: 960 + 190 * math.sin(max(0, t - f0 - 1.3) * .9) * ez((t - f0 - 1.3) / .8); fy = lambda t: 430 - 60 * math.sin(max(0, t - f0 - 1.3) * 1.5)
    M += [(f0, 1.5, pl(Im("butterfly", fx, fy, 760, flap=f0 + 1.4)))]
    # the lake: the butterfly rests as the noon; the ba arrives, it is a boat with one lantern: one bowl, one dot
    M += [(c2 + .1, 2.0, pl(tx("نۡ", 420, 1230, 400, GOLD)))]; bt = at("s02", 8) - .2; ba = at("s02", 12) - .1
    bx = lambda t: -420 + 1120 * ez((t - bt) / (ba - bt)); B += [(bt, 0, pl(Im("boat", bx, lambda t: 655 + 7 * math.sin(t * 2.2), 560))), (ba, 1.1, pl(tx("ب", 420, 700, 400)))]
    # above the water it is written as noon; it goes through the surface and turns over: under the water it is heard as meem
    c3 = at("s02", 14) - .65; M += [(c3 + .25, 1.8, pl(tx("م", 420, 1230, 400, GOLD)))]; SP += [(c3 + .25, 1)]
    hz = at("s02", 15)
    C += [(at("s02", 10) - .15, 1.0, pl(tx("ـً ـٍ ـٌ", 190, 1590, 430, GOLD)), MM), (c3 + .25, 1.8, None, MM)]   # "or the tanween": born from the noon; both become the same meem
    # one letter only, with one dot
    s3 = S["s03"] + .1; M += [(s3, 1.5, pl(tx("ب", 520, 960, 400, GOLD)))]; B += [(s3, 1.5, None, MM)]
    M += [(at("s03", 3) - .1, 1.2, pl(tx("نۡ", 420, 1230, 400, GOLD))), (at("s03", 7) - .05, .95, pl(tx("ـً ـٍ ـٌ", 280, 1230, 420, GOLD)))]; B += [(at("s03", 3) - .1, 1.2, pl(tx("ب", 420, 680, 400)), MM)]
    one, two = at("s03", 10) - .55, at("s03", 12) - .6
    M += [(one, 1.2, pl(tx("أَنۢبِئۡهُم", 230, 960, 430, GOLD))), (two, 1.3, pl(tx("أَنۢ", 230, 1290, 430, GOLD)))]; B += [(one, 1.2, None, MM), (two, 1.3, pl(tx("بُورِكَ", 230, 640, 430)), MM)]
    M += [(S["s04"] - .1, 1.1, pl(tx("نۡ", 420, 1240, 400, GOLD)))]; B += [(S["s04"] - .1, 1.1, pl(tx("ب", 420, 680, 400)))]   # each word gives back its own letter
    m4 = at("s04", 1) - .1; h4 = at("s04", 4) - .25; k4 = at("s04", 6) - .1; e4 = at("s04", 8) - .15
    # noon turns into meem, the meem is hidden like a pearl, the ghunna sounds from inside, then it meets the ba
    import hinge; SW = {}; land = h4 + 1.15; SH_ = hinge.Shell(lambda t: SW["f"](t), 400, hz - .1, one - .35, h4 - .45, land, e4 - .15); hit = SH_.hit; print("shell", round(h4, 2), round(land, 2), round(hit, 2), round(e4, 2))
    # "the meem is hidden": the meem itself becomes the pearl of the shell that was lying there; the ghunna sounds from inside; "before the ba": it comes out again as meem, next to the ba
    M += [(m4, 1.25, pl(tx("م", 420, 1240, 400, GOLD))), (h4, 1.15, pl(hinge.Pearl(SH_, land))), (e4 + .15, 1.25, pl(tx("م", 420, 1100, 360, GOLD)))]; B += [(e4 + .15, 1.25, pl(tx("ب", 420, 800, 360)))]; SP += [(m4, 1)]
    # up again, into the hall (E)
    c5 = S["s05"] - .1; REC = Im("reciter", 1480, 690, 600, breathe=.004); B += [(c5 + .5, 1.8, None, MM)]   # the shaykh is already there; meem and ba become one light that enters the Mushaf, the verse comes out of it
    a_ = lambda x: x
    rel_ = lambda i: at("s05", i) - r["s05"] + off
    V = Verse(["نُودِيَ", "أَنۢ", "بُورِكَ"], 205, 700, 400, r["s05"], off, [(5.39, 6.85), (6.86, 7.94), (7.95, 9.33)], [("<w><i>نُودِيَ</i></w> <w><i>أَ</i>نۢ</w> <w><i>بُورِكَ</i></w>", rel_(7) + .35, rel_(9)), ("<w><i>نُودِيَ</i></w> <w><i>أَنۢ</i></w> <w>بُ<i>ورِكَ</i></w>", rel_(9), rel_(13) + .6), ("<w><i>نُودِيَ</i></w> <w><i>أَ</i>نۢ</w> <w><i>بُورِكَ</i></w>", 7.15, 7.95), ("<w><i>نُودِيَ</i></w> <w><i>أَنۢ</i></w> <w>بُ<i>ورِكَ</i></w>", 7.93, 8.6)], (7.2, 7.95))
    # the voice goes on to the end of the phrase (end), the screen keeps only the words of the rule
    M += [(c5 + .5, 1.8, pl(stars([(1376, 640, 30)]))), (at("s05", 6) - .7, 1.6, pl(V))]
    G.M, G.B, G.C, G.MM, G.stars, G.SW, G.REC2 = M, B, C, MM, stars, SW, Im("reciter", 1480, 690, 600, breathe=.004); P2.keys(G); L2, U2 = P2.draw(G); c6, c7, c8, c9 = G.c6, G.c7, G.c8, G.c9; G.c5_ = c5
    for k, L in zip("MBC", (M, B, C)): Track.__init__(TR[k], k, *L)
    for t0, sp in SP: TR["M"].spins[round(t0, 3)] = sp
    TRS = [TR["C"], TR["M"], TR["B"]]
    CAM = [(0, 0, "A", (0, 0)), (c1, 2.1, "B", (0, 1)), (c2, 2.2, "C", (1, 0)), (c3, 2.1, "D", (0, 1)), (c5, 2.3, "E", (0, -1)), (c6, 2.3, "D", (0, 1)), (c7, 2.4, "C", (0, -1)), (c8, 2.4, "B", (-1, 0)), (c9, 2.4, "A", (0, -1))]
    def bubble(out, *a): flatbub(out, *a)
    def light(out, fg, t):
        if bt < t < ba + .7:   # the boat on the water: dark reflection, light of its lantern
            q = 1 - ez((t - ba) / .7); x, y = bx(t), 800; g0, g1 = E._g[0] - y, E._g[1] - x + 5 * np.sin(E._g[0] / 7 + t * 3); m = np.clip(1.2 - np.abs(g1) / (235 - np.clip(g0, 0, 60) * 1.4), 0, 1) * np.clip((g0 + 14) / 10, 0, 1) * np.exp(-np.maximum(g0, 0) / 42); out *= 1 - (.55 * q * m)[..., None]
            k = np.exp(-(g1 / 34) ** 2) * np.clip(g0 / 12, 0, 1) * np.exp(-np.maximum(g0, 0) / 95) * (.55 + .45 * np.sin(E._g[0] / 5.5 - t * 4)); out += (.5 * q * k)[..., None] * F((.35, .72, .95))
            h = np.exp(-((E._g[1] - x) ** 2 + (E._g[0] - 575) ** 2) / 130. ** 2); out += (.30 * q * h)[..., None] * F((.20, .55, .80))
        t3 = S["s04"] - .1   # one word inside one bubble; two words: the bubble divides
        if one - .2 < t < t3 + 1.6:
            g = ez((t - one + .2) / 1.3); q = ez((t - two) / 1.2); up = ez((t - t3) / 1.6) * 1100; w = 10 * math.sin(t * 1.9)
            for sg, cx, a, b in ((1, 1290, 250, 235), (-1, 640, 345, 255)):
                if sg == -1 and q <= 0: continue
                X = 960 + (cx - 960) * q; A_, B_ = (430 + (a - 430) * q + w) * g, (270 + (b - 270) * q - w) * g; X = X + (SH_.rim(one)[0] - X) * (1 - g) if q <= 0 else X; bubble(out, X, 425 + (1 - g) * (SH_.rim(one)[1] - 425) - up * (1 + .15 * sg) + 5 * math.sin(t + sg), max(A_, 5), max(B_, 5), 1.)
        if c3 < t < c5 + 2.4: SH_.draw(out, t)
        hh_ = WL.at(t)[2]
        if hh_ > 300:
            ly = np.zeros((E.H, E.W, 4), F); REC.y = 690 - (1500 - hh_); REC.draw(ly, t); sh_ = cv2.resize(cv2.GaussianBlur(ly[::4, ::4, 3], (0, 0), 12), (E.W, E.H)); out *= 1 - np.clip(sh_ * .5, 0, .4)[..., None]; out *= 1 - ly[..., 3:]; out += ly[..., :3]
            g = ez((t - c5 - 1.6) / 1.) * (1 - ez((t - c6) / .5)); WD.lit_(out, (.30 + .05 * math.sin(t * 2)) * g * np.exp(-((WD.X[None] - 1372) / 190) ** 2 - ((WD.Y - 640) / 120) ** 2))   # light on the open pages
        q = ez((t - at("s05", 6) + .5) / 1.4) * (1 - ez((t - c6) / .6))   # the hall grows quiet behind the verse
        if q > 0: out *= 1 - .5 * q * np.exp(-(((E._g[1] - 700) / 560) ** 4 + ((E._g[0] - 410) / 250) ** 4))[..., None]
        if r["s05"] - .3 < t < S["s06"] + .6: V.light(out, t)
        gg = ez((t - hz) / .5) * (1 - ez((t - s3) / .5))   # "hidden, with ghunna": soft rings leave the meem
        if gg > .01:
            WD.lit_(out, .34 * gg * (.8 + .2 * math.sin(t * 4)) * np.exp(-((WD.X[None] - 1230) / 210) ** 2 - ((WD.Y - 410) / 190) ** 2))   # the sound glows around the meem
            xx = np.linspace(1110, 860, 90); q_ = (1110 - xx) / 250   # and flows as threads of light towards the ba (no circles)
            for j in range(3):
                yy = 400 + (j - 1) * 30 + 15 * np.sin(q_ * 7 - t * 3.4 + j * .9); L_ = np.zeros((E.H, E.W), F); wd = (3.4 - .5 * abs(j - 1)) * np.sin(np.pi * q_) ** .7 + .2; p = np.vstack([np.stack([xx, yy - wd], 1), np.stack([xx, yy + wd], 1)[::-1]]); cv2.fillPoly(L_, [(p * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); m = (L_ * gg * (.85 - .25 * abs(j - 1)))[..., None]; out[:] = out * (1 - m) + GOLD * m
        g = ez((t - hit - .1) / .4) * (1 - ez((t - e4) / .4))   # the same threads of ghunna, now from the closed shell to the ba
        if g > .01:
            rx, ry = SH_.rim(t); u = np.linspace(0, 1, 90)
            for j in range(3):
                xx = rx - 190 - 130 * u + 15 * u * u + (j - 1) * 24 * np.sin(u * 2.4) + 11 * np.sin(u * 8 - t * 9 + j * .9); yy = ry - 6 - 262 * u; L_ = np.zeros((E.H, E.W), F); wd = (5. - .8 * abs(j - 1)) * np.sin(np.pi * u) ** .7 + .3; p = np.vstack([np.stack([xx - wd, yy], 1), np.stack([xx + wd, yy], 1)[::-1]]); cv2.fillPoly(L_, [(p * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); m = (L_ * g * (.9 - .25 * abs(j - 1)))[..., None]; out[:] = out * (1 - m) + GOLD * m
    def under(fg, t):
        if hit - .3 < t < hit + 2.2: hinge.burst(fg, SH_, t, bubble)
        if r["s05"] < t < S["s06"] + .6: V.under(fg, t)
    import world as WD, focus as FO
    FC = FO.Focus([(a, b) for a, b, *_ in CAM[1:]], [(h4 - .2, e4 + .8, 8.)]); E.FOCUS = FC; WARM = WD.GOLD
    T = 2500; way = [(c2, 2.4, T, 0, 0), (c1, 2.2, T, 0, 0), (c3, 2.2, 0, 1050, 0), (c5, 2.4, 300, 0, 1500)]; T5 = r["s05"] + 14
    class Way(WD.World):   # after the first half the camera nearly rests, so that it stays in the middle of each place
        def at(s, t): x, y, h = super().at(t); return x - 18.5 * max(0, t - T5), y, h
    WL = Way(E, way)
    # the way home: the same places in the opposite order, down to the shell, up to the lake, back to the garden, back to the city
    for t0, goal, dy, dh in ((c6, WL.at(hit)[0], 0, -1500), (c7, WL.at(c2 + 3.2)[0], -1050, 0), (c8, WL.at(c1 + 3.3)[0] - 90, 0, 0), (c9, WL.at(7.)[0] + 165, 0, 0)): way.append((t0, 2.4, goal - WL.at(t0 + 4)[0], dy, dh)); WL = Way(E, way)
    # where the camera is in the middle of each screen; objects are placed around it, layer by layer
    xa, xb, xc, xd, xe = [WL.at(v)[0] for v in (7., c1 + 3.3, c2 + 3.2, c3 + 10, r["s05"] + 1.5)]
    def around(sp, *L): return [(n, i, c * sp + x, h, *o) for c, items in L for n, i, x, h, *o in items]
    FARL = around(.22, (xa, [("city0", 1, 1240, 230), ("city0", 2, 540, 300), ("city0", 3, 260, 170), ("city0", 3, 1650, 180), ("trees0", 0, 1010, 170), ("trees0", 0, 900, 130), ("trees0", 5, 480, 170)]), (xb, [("city", 5, 1500, 190), ("trees", 0, 1250, 190), ("trees", 1, 1100, 160)]), (xc, [("trees", 0, 1050, 170), ("trees", 0, 1120, 220), ("trees", 5, 1290, 190), ("trees", 1, 1880, 180)]))
    MIDL = around(.5, (xa, [("city0", 0, 330, 380), ("city0", 4, 1620, 300), ("city0", 3, 1190, 220), ("trees", 2, 760, 260), ("trees", 1, 1400, 220)]), (xb, [("trees", 3, 260, 400), ("trees", 0, 560, 380), ("city", 5, 1450, 330), ("trees", 0, 1240, 330), ("trees", 1, 1800, 360)]), (xc, [("city", 5, 1590, 360), ("trees", 5, 1820, 320), ("trees", 4, 1330, 120)]))
    NEARL = around(.85, (xa, [("trees", 2, 90, 400), ("trees0", 4, 520, 130), ("trees0", 4, 1330, 110), ("trees0", 0, 1790, 400)]), (xb, [("trees", 1, 60, 560), ("trees", 4, 480, 170), ("trees", 3, 1700, 470), ("trees", 4, 1330, 150), ("lake", 4, 1050, 80)]))
    if WL.has("garden"): NEARL += around(.85, (xb, [("garden", 0, 1290, 300), ("garden", 2, 620, 190), ("garden", 4, 330, 330), ("garden", 2, 1560, 170), ("garden", 3, 860, 130)]))
    SEAFL = around(.35, (xd, [("sea", 3, 420, 120), ("sea", 3, 1500, 150)])); SEAML = []; SEANL = around(.85, (xd, [("sea", 3, 1800, 150)]))
    if WL.has("sea"): SEAFL += around(.35, (xd, [("sea", 0, 300, 260), ("sea", 2, 700, 330), ("sea", 0, 1010, 200), ("sea", 2, 1700, 380)])); SEAML += around(.6, (xd, [("sea", 1, 120, 330), ("sea", 0, 1690, 390), ("sea", 3, 620, 170), ("sea", 3, 1180, 150)])); SEANL += around(.85, (xd, [("sea", 0, 250, 330), ("sea", 4, 640, 150), ("sea", 2, 1850, 520), ("sea", 3, 1450, 170)]))
    FL = [(n, i, c * 1.9 + x, h, yb, *o) for c, it in ((xa, [("trees", 2, -40, 1150, 1230), ("trees", 4, 2350, 500, 1190)]), ((xa + xb) / 2, [("trees", 4, 1500, 480, 1160)]), (xb, [("trees", 1, 2080, 900, 1330)]), ((xb + xc) / 2, [("trees", 4, 900, 520, 1180, "f")]), (xc, [("lake", 1, 60, 640, 1190), ("lake", 1, 1880, 520, 1180, "f")])) for n, i, x, h, yb, *o in it]
    SX = 1070 + WL.at(hit)[0] * .85; SW['f'] = lambda t: (SX - WL.at(t)[0] * .85, 1012 + 1050 - WL.at(t)[1] + WL.at(t)[2])
    SFL = [(n, i, xd * 1.9 + x, h_, 1050 * 1.5 + yb, *o) for n, i, x, h_, yb, *o in ([("sea", 2, 60, 760, 1200), ("sea", 0, 1960, 520, 1270, "f"), ("sea", 2, 1760, 420, 1200)] if WL.has("sea") else [])]
    st = WL.st; xg = WL.at(c8 + 4)[0]; SW['b'] = lambda t: ((xg - WL.at(t)[0]) * .85, 0.)
    def lantern(out, x, y, k, t):
        y0 = y; an = .05 * math.sin(t * 1.3 + x * .01); X_ = x + 260 * k * an
        WD.lit_(out, np.exp(-((WD.X[None] - X_) ** 2 + (WD.Y - y) ** 2) / (150 * k) ** 2) * .5 * (.94 + .06 * math.sin(t * 3 + x)))
        if WL.has("hall"): s_ = WD.tint(E, "hall", 2, int(520 * k), WD.COL, .0); WD.put(out, s_, X_ - s_.shape[1] / 2, y + 95 * k - s_.shape[0])
        else: cv2.line(out, (int(x), 0), (int(X_), int(y - 50 * k)), (.35, .6, .75), 2, cv2.LINE_AA); p = np.array([[-26, -40], [26, -40], [38, 0], [22, 46], [-22, 46], [-38, 0]]) * k + [X_, y]; cv2.fillPoly(out, [p.astype(np.int32)], (.38, .76, .95), cv2.LINE_AA)
    def hall(out, cx, t):
        out[:] = WD.WALL * (1.06 - .30 * WD.Y[..., None] / E.H); xx = WD.X
        def arches(sp, w, top, base, col, inner, per, off=0.):
            u = (xx + (cx - xe) * sp + off) % per - per / 2; d = np.abs(u) / w; y = np.where(d < 1, top + (base - top) * .46 * (1 - np.sqrt(np.clip(1 - d ** 1.7, 0, 1))) - 34 * np.clip(1 - d * 4, 0, 1) ** 1.5, 5000.); m = np.clip(WD.Y - y[None] + .5, 0, 1) * (WD.Y < base); rim = np.clip(1.6 - np.abs(WD.Y - y[None] - 3) / 3.2, 0, 1) * (WD.Y < base); return m[..., None], rim[..., None], u
        m, rim, u = arches(.25, 105, 330, 800, None, None, 330); g = np.exp(-((WD.Y - 800) / 260) ** 2)[..., None]; out[:] = out * (1 - m) + (WD.OPEN + g * F((.02, .11, .22))) * m; out += rim * F((.10, .34, .50))
        m, rim, u = arches(.55, 420, 90, 860, None, None, 980, 60.); frame = 1 - m; k = (WD.Y < 860)[..., None] * frame; light = np.clip(1.4 - np.abs(np.abs(u) - 440) / 7, 0, 1)[None, :, None]; out[:] = out * (1 - k) + WD.COL * (1.25 - .35 * WD.Y[..., None] / E.H + .5 * light) * k; out += rim * F((.12, .44, .66))
        fl = np.clip(WD.Y - 858, 0, 1)[..., None]; f = np.maximum(WD.Y - 858, 0) / 222; stripe = np.clip(1.5 - np.abs(((f * 5.) ** .75) % 1 - .5) * 60 * np.maximum(f, .08), 0, 1); out[:] = out * (1 - fl) + (WD.FLOOR * (1.35 - .5 * np.clip(f, 0, 1))[..., None] + stripe[..., None] * F((.05, .14, .17))) * fl
        for x, y, k in ((170, 250, .62), (1700, 230, .62), (1180, 150, .5)): lantern(out, (x - (cx - xe) * .55), y, k, t)
    def inkbox(i):   # the ink really drawn by a line of text
        A, m = E.tp(i.id); q = getattr(i, "sc", 1.) / 2; a = A > .3; ys, xs = np.where(a.any(1))[0], np.where(a.any(0))[0]; return i.x + (xs[0] - A.shape[1] / 2) * q, i.y + (ys[0] - A.shape[0] / 2) * q, i.x + (xs[-1] - A.shape[1] / 2) * q, i.y + (ys[-1] - A.shape[0] / 2) * q
    TEXTS = []
    def calm(t, x0, y0, x1, y1):
        """0..1 how much of a cloud may be seen: nothing passes behind the words (rule: nothing touches the text)"""
        if not TEXTS:
            for L in (M, B, C):
                for j, k in enumerate(L):
                    if k[2] is not None: e_ = L[j + 1][0] if j + 1 < len(L) else 1e6; TEXTS.extend((k[0], e_ + .4, *inkbox(i)) for i in k[2].it if hasattr(i, "id"))
            TEXTS.extend(G.BOX())
        v = 1.
        for a, b, tx0, ty0, tx1, ty1 in TEXTS:
            if a - .3 < t < b + .8: gap = max(tx0 - x1, x0 - tx1, ty0 - y1, y0 - ty1); v = min(v, 1 - ez((t - a + .3) / .8) * (1 - ez((t - b) / .8)) * (1 - ez((gap - 14) / 60)))
        return v
    def bg(t):
        cx, cy, h = WL.at(t); RB = FC.far(t); out = np.empty((E.H, E.W, 3), F); g = WD.Y / E.H; out[:] = (WD.SKY * (.62 + .62 * g)[..., None])
        if cy < 1000:
            mx, my = 960 - cx * .03, 330 - (cy + 0) * .10
            WD.lit_(out, .36 * np.exp(-((WD.X[None] - mx) / 760) ** 2 - ((WD.Y - 770 + cy * .22) / 250) ** 2) + .42 * np.exp(-((WD.X[None] - mx) / 300) ** 2 - ((WD.Y - 770 + cy * .22) / 110) ** 2))   # no discs: the glow of dawn behind the hills
            for x, y, z, ph, q in st: a = .35 + .65 * (.5 + .5 * math.sin(t * (1 + q) + ph * 6.3)); WD.disc(out, (x * 2100 - cx * .04) % 2000 - 40, y * 700 - cy * .1, 1.2 + 1.8 * z * z, WD.CREAM, a)
            for i, (x, y, w) in enumerate(((180, 250, 1.), (760, 150, .7), (1420, 300, 1.2), (2050, 190, .8), (2600, 270, 1.))):   # small flat clouds
                X_ = (x - cx * .10 - t * 5) % 2900 - 400
                vis = calm(t, X_ - 40 * w, y - 34 * w - cy * .12, X_ + 200 * w, y + 32 * w - cy * .12)
                if vis < .01: continue
                if P2.PROBE is not None and vis > .15: P2.PROBE.append(("box", "cloud", (X_ - 40 * w, y - 32 * w - cy * .12, X_ + 200 * w, y + 30 * w - cy * .12)))
                sky = out.copy() if vis < 1 else None
                for dx, dy, L_ in ((0, 0, 190), (46, -22, 110), (-30, 20, 120)): cv2.line(out, (int((X_ + dx * w) * 8), int((y + dy * w - cy * .12) * 8)), (int((X_ + (dx + L_) * w) * 8), int((y + dy * w - cy * .12) * 8)), tuple(float(v) for v in WD.HALO[2] * (1.12 if dy < 0 else .98)), int(20 * w), cv2.LINE_AA, 3)
                if sky is not None: out[:] = sky * (1 - vis) + out * vis
            WL.layer(out, cx, cy, .22, 765, 40, 1., WD.FAR, FARL, .55, t); mist(out, 800 - cy * .22); out[:] = FO.lens(out, 0)
            WL.layer(out, cx, cy, .5, 860, 36, 2.6, WD.MID, MIDL, .22, t)
            WL.layer(out, cx, cy, .85, 965, 30, 4.2, WD.NEAR, NEARL, .05, t)
        crest = 2700 - 1.4 * (cx - WL.at(c2)[0]); sea = ez((1500 - crest) / 1900)   # the lake comes in from the right with the camera
        yw = 742 - cy
        if t > c2 - .1 and crest < E.W + 760 and h < 1500:
            u = WD.X + cx * .85; y = yw + 7 * np.sin(u / 95 + t * 1.6) + 5 * np.sin(u / 41 - t * 2.1) + 3000 * (WD.X < crest) + h
            for j, c_ in enumerate(WD.SEA): WD.fill(out, y + j * (150 + cy * .16) + (14 * np.sin(u / 160 + j * 2 + t * .7) if j else 0), c_, 0. if j else 1.)
            cv2.polylines(out, [(np.stack([WD.X, y + 5], 1) * 8).astype(np.int32)], False, tuple(float(v) for v in WD.FOAM), 7, cv2.LINE_AA, 3)
            if crest > -760:   # the bank: the meadow rises gently, then goes down into the water
                d = WD.X - crest; bk = np.where(d < 0, 1015 - 318 * (.5 + .5 * np.cos(np.pi * np.clip(d / 800, -1, 0))) ** 1.15, 697 + 420 * (.5 - .5 * np.cos(np.pi * np.clip(d / 760, 0, 1)))) + 5 * np.sin((WD.X + cx * 1.4) / 90) - cy
                for n_, i_, dx_, h_ in (("garden", 3, -330, 120), ("lake", 1, 250, 250), ("garden", 2, -120, 120), ("lake", 1, 60, 170)):
                    if WL.has(n_): q_ = WD.tint(E, n_, i_, h_, WD.NEAR, .05); k_ = float(np.interp(crest + dx_, WD.X, bk)); WD.put(out, q_, crest + dx_ - q_.shape[1] / 2, k_ - q_.shape[0] + 12)
                WD.fill(out, bk, WD.NEAR)
            if cy < 700:   # light of the moon on the water
                for j in range(9): w_ = (150 - j * 12) * (1 + .15 * math.sin(t * 2 + j)); yy_ = yw + 34 + j * 26; q = 960 + 30 * math.sin(t * .9 + j * 1.7); o = (1 - ez(cy / 700)) * sea * .30; x0, x1 = int(q - w_), int(q + w_); y_ = int(yy_); 
                for j in range(9):
                    w_ = (150 - j * 12) * (1 + .15 * math.sin(t * 2 + j)); y_ = int(yw + 34 + j * 26); q = 960 + 30 * math.sin(t * .9 + j * 1.7); o = (1 - ez(cy / 700)) * sea * .30
                    if 0 < y_ < E.H - 6: out[y_:y_ + 5, int(q - w_):int(q + w_)] = out[y_:y_ + 5, int(q - w_):int(q + w_)] * (1 - o) + WD.GOLD * o
            if cy > 5:
                for j in range(5):   # shafts of light
                    a = .10 * ez((cy - 500) / 500) * (.7 + .3 * math.sin(t * .8 + j * 2)); x = 200 + j * 420 - (cx - xd) * .1; p = np.array([[x, yw + h], [x + 130, yw + h], [x - 60, 1100], [x - 330, 1100]]); L = np.zeros((E.H // 4, E.W // 4), F); cv2.fillPoly(L, [(p / 4 * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); L *= np.clip(1 - np.arange(E.H // 4, dtype=F) / 215, 0, 1)[:, None]; out += cv2.resize(L, (E.W, E.H))[..., None] * a * F((.35, .75, .90))
                dy = 1050 - cy
                for sp, b, a, sd, col, items, air in ((.35, 800, 40, 1.5, WD.SEAF, SEAFL, .45), (.6, 890, 34, 3.1, WD.SEAM, SEAML, .15), (.85, 985, 26, 5.3, WD.SAND, SEANL, .0)): WL.layer(out, cx, -(dy + h) , sp, b + (dy + h) * (1 - sp), a, sd, col, items, air, t); out[:] = FO.lens(out, RB if sp < .5 else 0)
                if WL.has("sea"):
                    for j, (i, x, y_, v, h_) in enumerate(((5, 200, 78, 60, 58), (6, 900, 735, -46, 66), (5, 1500, 112, 52, 46), (5, 60, 122, 60, 44))): q = WD.tint(E, "sea", i, h_, WD.SEAF, .1, 0, v < 0); WD.put(out, q, (x + v * (t - c3) + (1 if v > 0 else -1) * 190 * ez((t - hit) / .9)) % 2300 - 200, y_ - 80 * (t > c6 and y_ < 200) + 12 * math.sin(t * 1.4 + j) + dy + h)
        if h > 0:
            yh = -1500 + h; n = int(max(0, min(E.H, yw + h)))
            if n > 0: A = np.empty((E.H, E.W, 3), F); hall(A, cx, t); sft = int(1500 - h) ; q = np.clip(np.arange(E.H) + sft, 0, E.H - 1); Bh = A[q]; Bh[np.arange(E.H) + sft >= E.H] = WD.FLOOR * .8; m = np.clip(yw + h - WD.Y, 0, 1)[..., None]; out = out * (1 - m) + Bh * m
        FO.lights(out, cx, cy - h, t, RB, WARM, .7, slice(0, 26), 1., .25 + .75 * ez(RB / 6)); return out
    def mist(out, y):
        g = np.exp(-((WD.Y - y - 40) / 70) ** 2)[..., None] * .22; out[:] = out * (1 - g) + (WD.HALO[2] * .7 + WD.AMB * .3) * g
    def front(out, t):
        cx, cy, h = WL.at(t)
        ly = np.zeros((E.H, E.W, 4), F); c_, d_ = WL.at(t - .02), WL.at(t + .02)
        if cy < 900: WL.front(ly, cx, cy, FL, t)
        if cy > 200 and h < 900: WL.front(ly, cx, cy - h, SFL, t)
        ly = FO.smear(ly, (d_[0] - c_[0]) * 1.9 * .75, ((d_[1] - d_[2]) - (c_[1] - c_[2])) * 1.5 * .75); out *= 1 - ly[..., 3:]; out += ly[..., :3]   # near things: always soft, streaked while the camera moves
        if h < 1200: FO.drift(out, WL.at, t, cy > 560)
        for t0, d in ((c3, 2.2), (c5, 2.4), (c6, 2.4), (c7, 2.4)):   # a rush of bubbles
            if t0 < t < t0 + d:
                p = ez((t - t0) / d); G = 4 * p * (1 - p)
                for x, y, z, ph, q in st[:64]:
                    R_ = 6 + 50 * q ** 3 * (1 + z); X_ = x * E.W + 26 * math.sin(t * 6 + ph * 6); Y_ = (y * 1.9 + .9 - 2.3 * p) * E.H if t0 in (c3, c6) else (y * 1.9 - .9 + 1.8 * p) * E.H; flatbub(out, X_, Y_, R_, R_, G * .8)
    def flatbub(out, x, y, a, b, k):
        x0, y0, x1, y1 = int(max(0, x - a - 4)), int(max(0, y - b - 4)), int(min(E.W, x + a + 4)), int(min(E.H, y + b + 4))
        if x1 <= x0 or y1 <= y0 or k <= .01: return
        if P2.PROBE is not None and a > 90: P2.PROBE.append(("ring", "bubble", (x, y, a, b)))
        u, v = (WD.X[None, x0:x1] - x) / a, (WD.Y[y0:y1] - y) / b; r_ = np.sqrt(u * u + v * v); m_ = min(a, b); px = lambda e: np.clip(e * m_ + .5, 0, 1); ins = px(1 - r_); ring = ins * px(r_ - (1 - max(3.5, m_ * .025) / m_)); cres = ins * px(np.hypot(u + .10, v + .12) - .93) * .5; hi = px(.80 - r_) * px(r_ - .72) * ((np.arctan2(v, u) < -1.9) & (np.arctan2(v, u) > -2.75))
        o = out[y0:y1, x0:x1]; m = ((.07 * ins + .5 * ring + .16 * cres + .75 * hi) * k)[..., None]; o[:] = o * (1 - m) + F((.86, .98, .84)) * m
    bubble_ = flatbub
    def bed(f, v, a, b):
        while a < b - 1: d = min(40, b - a); AU.append((a, f, v, (0, d))); a += d
    bed("audio/water.wav", "0.7", c6 + .3, c7 + 1); bed("audio/night.wav", "0.8", c7 + .6, TOTAL - .2)
    AU.append((0, "audio/night.wav", "0.8", (0, c3 + .6))); AU += [(c3 + .3 + i * 20, "audio/water.wav", "0.7", (0, min(20, c5 + 1 - c3 - .3 - i * 20))) for i in range(3) if c5 + 1 - c3 - .3 - i * 20 > 1]; 
    for k in M:
        if k[1] > 0: AU.append((k[0], "audio/swish.wav", "0.5", None))
    for t0, *_ in CAM[1:]: AU.append((t0 + .1, "audio/swish.wav", "0.9", None))
    AU.append((hit - .03, "audio/shut.wav", "0.8", None))
    return TRS, [light, L2], [under, U2], CAM, TOTAL, AU, J, bg, front
