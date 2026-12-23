"""U5.L6 al-iqlab v2: a journey through one world. Sample = steps s01-s05."""
import json, math, numpy as np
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
                g = np.clip((np.arange(w, dtype=F) - e) / 70, 0, 1)[None, :, None]; col = (CREAM * (.86 + .14 * on)) * (1 - g) + (GOLD * (1 - done) + SOFT * done) * g; c = np.broadcast_to(col, al.shape + (3,)).copy()
                for id, f0, f1 in s.fc:
                    fa = E.tp(id)[0][:, xa:xb]; fa = fa[:al.shape[0], :al.shape[1]]; q = ez((t - f0) / .25)
                    if fa.max() > .2 and q > 0: q *= (.80 + .20 * math.cos((t - f0) * 9)) if t < f1 else .9; M = (np.pad(fa, ((0, al.shape[0] - fa.shape[0]), (0, al.shape[1] - fa.shape[1]))) * q)[..., None]; c = c * (1 - M) + MINT * M
                spr = np.dstack([c * al[..., None], al]); h2, w2 = int(al.shape[0] * k) + 2, int(w * k) + 2; spr = cv2.warpAffine(cv2.GaussianBlur(spr, (0, 0), .8), F([[k, 0, 0], [0, k, 0]]), (w2, h2)); E.put(cv, spr, L0 + (xa + xb) / 4 - w2 / 2, T0 + m["h"] / 2 - h2 / 2 - 12 * on)
        def light(s, out, t):
            A, m, P = s.parts(); L0 = s.x - m["w"] / 2
            for i, (xa, xb) in enumerate(P):
                a0, a1 = s.seg[i]; on = ez((t - a0 + .15) / .35) * (1 - ez((t - a1) / .45))
                if on > .01:
                    cx, w = L0 + (xa + xb) / 4, (xb - xa) / 2; x = E._g[1][::8, ::8]; y = E._g[0][::8, ::8]; g = np.exp(-(((x - cx) / (w * .62 + 40)) ** 2 + ((y - s.y) / 105) ** 2)) * on * (.9 + .1 * math.sin(t * 7)); out += cv2.resize(g, (E.W, E.H), interpolation=cv2.INTER_LINEAR)[..., None] * F((.05, .20, .27))
        def under(s, fg, t):
            """a bead of light runs under the word; during the ghunna an arc of light joins the noon to its ba"""
            A, m, P = s.parts(); L0 = s.x - m["w"] / 2; yb = int(s.y + m["h"] * .30)
            for i, (xa, xb) in enumerate(P):
                a0, a1 = s.seg[i]
                if a0 < t < a1 + .4:
                    u = cl((t - a0) / (a1 - a0)); o = 1 - ez((t - a1) / .4); xs_ = np.where(A[:, xa:xb].max(0) > .4)[0]; x1 = L0 + (xa + xs_.max()) / 2; x0 = L0 + (xa + xs_.min()) / 2; X = x1 - (x1 - x0) * u; col = tuple(float(c) * o for c in GOLD) + (o,)
                    cv2.line(fg, (int(X), yb), (int(x1), yb), tuple(.8 * c for c in col), 6, cv2.LINE_AA); cv2.circle(fg, (int(X), yb), 9, col, -1, cv2.LINE_AA)
            if s.link and s.link[0] < t < s.end + .5:
                a = []
                for id, *_ in s.fc: al = E.tp(id)[0]; xs = np.where(al.max(0) > .4)[0]; a.append(L0 + (xs.min() + xs.max()) / 4)
                u = ez((t - s.link[0]) / (s.link[1] - s.link[0])); o = 1 - ez((t - s.end) / .45); y0 = yb + 26; xx = np.linspace(a[0], a[0] + (a[1] - a[0]) * u, 60); p = (xx - a[0]) / (a[1] - a[0] - 1e-6); yy = y0 + 58 * np.sin(p * math.pi) ** .8; col = tuple(float(c) * o for c in MINT) + (o,)
                cv2.polylines(fg, [(np.stack([xx, yy], 1) * 8).astype(np.int32)], False, col, 7, cv2.LINE_AA, 3); cv2.circle(fg, (int(xx[-1]), int(yy[-1])), int(10 + 3 * math.sin(t * 14)), col, -1, cv2.LINE_AA)

    nar("s01", 1.6); nar("s02", .7, .9); nar("s03", .6); nar("s04", .5, 1.1); nar("s05", .6)
    off, end = 5.39, 12.42; r["s05"] = t; AU.append((t, "audio/husary-027008.mp3", "voice", (off - .03, end))); TOTAL = t + end - off + 2.6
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
    c1 = S["s02"] - .15; M += [(c1, 2.0, pl(Im("chrys", 930, 415, 900, sway=2.2)))]; SP += [(c1, -1)]
    f0 = at("s02", 2) - .1; c2 = at("s02", 6) - .5; fx = lambda t: 960 + 190 * math.sin(max(0, t - f0 - 1.3) * .9) * ez((t - f0 - 1.3) / .8); fy = lambda t: 430 - 60 * math.sin(max(0, t - f0 - 1.3) * 1.5)
    M += [(f0, 1.5, pl(Im("butterfly", fx, fy, 900, flap=f0 + 1.4)))]
    # the lake: the butterfly rests as the noon; the ba arrives, it is a boat with one lantern: one bowl, one dot
    M += [(c2 + .1, 2.0, pl(tx("نۡ", 420, 1230, 400, GOLD)))]; bt = at("s02", 8) - .2; ba = at("s02", 11) - .1
    bx = lambda t: -420 + 1120 * ez((t - bt) / (ba - bt)); B += [(bt, 0, pl(Im("boat", bx, lambda t: 655 + 7 * math.sin(t * 2.2), 560))), (ba, 1.1, pl(tx("ب", 420, 700, 400)))]
    # above the water it is written as noon; it goes through the surface and turns over: under the water it is heard as meem
    c3 = at("s02", 14) - .85; M += [(c3 + .25, 1.8, pl(tx("م", 420, 1230, 400, GOLD)))]; SP += [(c3 + .25, 1)]
    hz = at("s02", 15)
    # one letter only, with one dot
    s3 = S["s03"] + .1; M += [(s3, 1.5, pl(tx("ب", 520, 960, 400, GOLD)))]; B += [(s3, 1.5, None, MM)]
    one, two = at("s03", 10) - .55, at("s03", 12) - .6
    M += [(one, 1.2, pl(tx("أَنۢبِئۡهُم", 230, 960, 430, GOLD))), (two, 1.3, pl(tx("أَنۢ", 230, 1290, 430, GOLD), tx("بُورِكَ", 230, 640, 430)))]
    M += [(S["s04"] - .1, 1.1, pl(tx("نۡ", 420, 1240, 400, GOLD)))]; B += [(S["s04"] - .1, 1.1, pl(tx("ب", 420, 680, 400)), MM)]
    m4 = at("s04", 1) - .1; h4 = at("s04", 4) - .25; k4 = at("s04", 6) - .1; e4 = at("s04", 8) - .3
    # noon turns into meem, the meem is hidden like a pearl, the ghunna sounds from inside, then it meets the ba
    M += [(m4, 1.3, pl(tx("م", 420, 1240, 400, GOLD))), (h4, 1.15, pl(Im("shell", 1240, 470, 640))), (k4, .75, pl(Im("shellc", 1240, 470, 640))), (e4, 1.25, pl(tx("م", 420, 1100, 400, GOLD)))]; B += [(e4, 1.25, pl(tx("ب", 420, 800, 400)))]; SP += [(m4, 1)]
    # up again, into the hall (E)
    c5 = S["s05"] - .1; R += [(c5, 2.1, pl(Im("reciter", 1490, 752, 780, breathe=.004)), BB)]; B += [(c5, 2.1, None, RR)]
    a_ = lambda x: x
    V = Verse(["نُودِيَ", "أَنۢ", "بُورِكَ"], 205, 700, 400, r["s05"], off, [(5.39, 6.85), (6.86, 7.94), (7.95, 9.33)], [("<w><i>نُودِيَ</i></w> <w><i>أَ</i>نۢ</w> <w><i>بُورِكَ</i></w>", 7.15, 7.95), ("<w><i>نُودِيَ</i></w> <w><i>أَنۢ</i></w> <w>بُ<i>ورِكَ</i></w>", 7.93, 8.6)], (7.2, 7.95))
    # the voice goes on to the end of the phrase (end), the screen keeps only the words of the rule
    M += [(c5 + .5, 1.8, pl(stars([(1262, 792, 30)]))), (at("s05", 6) - .7, 1.6, pl(V))]
    for k, L in zip("MBCR", (M, B, C, R)): Track.__init__(TR[k], k, *L)
    for t0, sp in SP: TR["M"].spins[round(t0, 3)] = sp
    TRS = [TR["R"], TR["M"], TR["B"]]
    CAM = [(0, 0, "A", (0, 0)), (c1, 2.1, "B", (0, 1)), (c2, 2.2, "C", (1, 0)), (c3, 2.1, "D", (0, 1)), (c5, 2.3, "E", (0, -1))]
    def bubble(out, cx, cy, a, b, k):
        x, y = E._g[1][::2, ::2], E._g[0][::2, ::2]; u, v = (x - cx) / a, (y - cy) / b; r2 = np.sqrt(u * u + v * v); e = np.clip((1 - r2) * min(a, b) / 3, 0, 1); rim = e * np.clip(r2, 0, 1) ** 7; hi = np.exp(-(((u + .48) * .8 + (v + .55) * .6) / .10) ** 2 - (((u + .48) * -.6 + (v + .55) * .8) / .26) ** 2) * e; lo = np.exp(-((u - .45) / .22) ** 2 - ((v - .62) / .12) ** 2) * e; g = rim * (.75 + .25 * np.sin(u * 3 + v * 4)) + .05 * e
        o = g[..., None] * F((.46, .62, .42)) + (hi * .55)[..., None] * F((.9, 1., .92)) + (lo * .35)[..., None] * F((.45, .8, .9)); out += cv2.resize(o, (E.W, E.H)) * k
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
                X = 960 + (cx - 960) * q; A_, B_ = (430 + (a - 430) * q + w) * g, (270 + (b - 270) * q - w) * g; bubble(out, X, 425 + (1 - g) * 620 - up * (1 + .15 * sg) + 5 * math.sin(t + sg), max(A_, 5), max(B_, 5), 1.)
        q = ez((t - at("s05", 6) + .5) / 1.4)   # the hall grows quiet behind the verse
        if q > 0: out *= 1 - .5 * q * np.exp(-(((E._g[1] - 700) / 560) ** 4 + ((E._g[0] - 410) / 250) ** 4))[..., None]
        if r["s05"] - .3 < t: V.light(out, t)
        gg = ez((t - hz) / .5) * (1 - ez((t - s3) / .5))   # "hidden, with ghunna": soft rings leave the meem
        if gg > .01:
            for j in range(3): p = ((t - hz) * .7 + j / 3) % 1; d = np.hypot(E._g[1] - 1230, E._g[0] - 420); out += np.clip(3.2 - np.abs(d - 150 - 330 * p), 0, 1)[..., None] * F((.30, .55, .62)) * gg * (1 - p) * .8
        g = ez((t - k4 - .4) / .5) * (1 - ez((t - e4) / .5))   # ghunna: the hidden meem sounds from inside the shell
        if g > .01:
            for j in range(3): p = ((t - k4) * .8 + j / 3) % 1; d = np.hypot(E._g[1] - 1240, E._g[0] - 490); out += np.clip(3.2 - np.abs(d - 150 - 400 * p), 0, 1)[..., None] * F((.30, .55, .62)) * g * .8 * (1 - p)
    def under(fg, t):
        if r["s05"] < t: V.under(fg, t)
    AU.append((0, "audio/night.wav", "0.8", (0, c3 + .6))); AU += [(c3 + .3 + i * 20, "audio/water.wav", "0.7", (0, min(20, c5 + 1 - c3 - .3 - i * 20))) for i in range(3) if c5 + 1 - c3 - .3 - i * 20 > 1]; 
    for k in M:
        if k[1] > 0: AU.append((k[0], "audio/swish.wav", "0.5", None))
    for t0, *_ in CAM[1:]: AU.append((t0 + .1, "audio/swish.wav", "0.9", None))
    return TRS, [light], [under], CAM, TOTAL, AU, J
