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

    nar("s01", 1.6); nar("s02", .7, .7); nar("s03", .6); nar("s04", .5, 1.1); nar("s05", .6)
    off, end = 5.39, 9.335; r["s05"] = t; AU.append((t, "audio/husary-027008.mp3", "voice", (off - .03, end))); TOTAL = t + end - off + 2.6
    M, B, C, R = [], [], [], []; TR = {k: Track.__new__(Track) for k in "MBCR"}; MM, BB, CC, RR = (TR[k] for k in "MBCR"); pl = lambda *i: Plate(*i)
    # A: the moon becomes the noon, the noon its name
    M += [(0, 0, pl(Sh(E.moon(960, 330, 135), GOLD))), (at("s01", 4) - .5, 1.7, pl(tx("ن", 440, 960, 400, GOLD))), (at("s01", 14) - .2, 1.2, pl(tx("نۡ", 440, 960, 400, GOLD))), (at("s01", 17) - .7, 1.5, pl(tx("الإِقْلَابُ", 320, 960, 400, GOLD)))]
    # down into the garden (B): the name closes into a chrysalis, the chrysalis opens into a butterfly
    c1 = S["s02"] - .15; M += [(c1, 2.0, pl(Im("chrys", 930, 415, 900, sway=2.2)))]
    f0 = at("s02", 2) - .1; c2 = at("s02", 6) - .5; fx = lambda t: 960 + 190 * math.sin(max(0, t - f0 - 1.3) * .9) * ez((t - f0 - 1.3) / .8); fy = lambda t: 430 - 60 * math.sin(max(0, t - f0 - 1.3) * 1.5)
    M += [(f0, 1.5, pl(Im("butterfly", fx, fy, 900, flap=f0 + 1.4)))]
    # to the right, to the lake (C)
    M += [(c2 + .1, 2.0, pl(tx("نۡ", 420, 1220, 400, GOLD)))]; B += [(at("s02", 12) - .6, 1.1, pl(tx("ب", 420, 700, 400)), MM)]; M += [(at("s02", 14) - .6, 1.3, pl(tx("م", 420, 1220, 400, GOLD)))]
    # under the water (D)
    c3 = S["s03"] - .1; M += [(c3, 1.9, pl(tx("ب", 520, 960, 400, GOLD)))]; B += [(c3, 1.9, None, MM)]
    one, two = at("s03", 10) - .55, at("s03", 12) - .6
    M += [(one, 1.2, pl(tx("أَنۢبِئۡهُم", 230, 960, 430, GOLD))), (two, 1.3, pl(tx("أَنۢ", 230, 1290, 430, GOLD), tx("بُورِكَ", 230, 640, 430)))]
    M += [(S["s04"] - .1, 1.1, pl(tx("نۡ", 420, 1240, 400, GOLD)))]; B += [(S["s04"] - .1, 1.1, pl(tx("ب", 420, 680, 400)), MM)]
    m4 = at("s04", 2) - .3; h4 = at("s04", 4) - .25; k4 = at("s04", 6) - .1; e4 = at("s04", 8) - .3
    M += [(m4, 1.2, pl(tx("م", 420, 1240, 400, GOLD))), (h4, 1.15, pl(Im("shell", 1240, 470, 640))), (k4, .75, pl(Im("shellc", 1240, 470, 640))), (e4, 1.25, pl(tx("م", 420, 1100, 400, GOLD)))]; B += [(e4, 1.25, pl(tx("ب", 420, 800, 400)))]
    # up again, into the hall (E)
    c5 = S["s05"] - .1; R += [(c5, 2.1, pl(Im("reciter", 1490, 752, 780, breathe=.004)), BB)]; B += [(c5, 2.1, None, RR)]
    a_ = lambda x: x
    V = Verse(["نُودِيَ", "أَنۢ", "بُورِكَ"], 205, 625, 385, r["s05"], off, [(5.39, 6.85), (6.86, 7.94), (7.95, 9.33)], [("<w><i>نُودِيَ</i></w> <w><i>أَ</i>نۢ</w> <w><i>بُورِكَ</i></w>", 7.15, 7.95), ("<w><i>نُودِيَ</i></w> <w><i>أَنۢ</i></w> <w>بُ<i>ورِكَ</i></w>", 7.93, 8.6)], (7.2, 7.95))
    M += [(at("s05", 6) - .7, 1.5, pl(V))]
    for k, L in zip("MBCR", (M, B, C, R)): Track.__init__(TR[k], k, *L)
    TRS = [TR["R"], TR["M"], TR["B"]]
    CAM = [(0, 0, "A", (0, 0)), (c1, 2.1, "B", (0, 1)), (c2, 2.2, "C", (1, 0)), (c3, 2.1, "D", (0, 1)), (c5, 2.3, "E", (0, -1))]
    def bubble(out, cx, cy, a, b, k):
        x, y = E._g[1][::2, ::2], E._g[0][::2, ::2]; u, v = (x - cx) / a, (y - cy) / b; r2 = np.sqrt(u * u + v * v); e = np.clip((1 - r2) * min(a, b) / 3, 0, 1); rim = e * np.clip(r2, 0, 1) ** 7; hi = np.exp(-(((u + .48) * .8 + (v + .55) * .6) / .10) ** 2 - (((u + .48) * -.6 + (v + .55) * .8) / .26) ** 2) * e; lo = np.exp(-((u - .45) / .22) ** 2 - ((v - .62) / .12) ** 2) * e; g = rim * (.75 + .25 * np.sin(u * 3 + v * 4)) + .05 * e
        o = g[..., None] * F((.46, .62, .42)) + (hi * .55)[..., None] * F((.9, 1., .92)) + (lo * .35)[..., None] * F((.45, .8, .9)); out += cv2.resize(o, (E.W, E.H)) * k
    def light(out, fg, t):
        t3 = S["s04"] - .1   # one word inside one bubble; two words: the bubble divides
        if one - .2 < t < t3 + 1.6:
            g = ez((t - one + .2) / 1.3); q = ez((t - two) / 1.2); up = ez((t - t3) / 1.6) * 1100; w = 10 * math.sin(t * 1.9)
            for sg, cx, a, b in ((1, 1290, 250, 235), (-1, 640, 345, 255)):
                if sg == -1 and q <= 0: continue
                X = 960 + (cx - 960) * q; A_, B_ = (430 + (a - 430) * q + w) * g, (270 + (b - 270) * q - w) * g; bubble(out, X, 425 + (1 - g) * 620 - up * (1 + .15 * sg) + 5 * math.sin(t + sg), max(A_, 5), max(B_, 5), 1.)
        if r["s05"] - .3 < t: V.light(out, t)
        g = ez((t - k4 - .4) / .5) * (1 - ez((t - e4) / .5))   # ghunna: the hidden meem sounds from inside the shell
        if g > .01:
            for j in range(3): p = ((t - k4) * .8 + j / 3) % 1; x, y = E._g[1][::4, ::4], E._g[0][::4, ::4]; d = np.hypot(x - 1240, y - 490); out += cv2.resize(np.exp(-((d - 130 - 420 * p) / 26) ** 2), (E.W, E.H))[..., None] * F((.10, .30, .40)) * g * (1 - p)
    def under(fg, t):
        if r["s05"] < t: V.under(fg, t)
    AU.append((0, "audio/night.wav", "0.8", (0, c3 + .6))); AU.append((c3 + .3, "audio/water.wav", "0.7", (0, c5 + 1 - c3))); 
    for k in M:
        if k[1] > 0: AU.append((k[0], "audio/swish.wav", "0.5", None))
    for t0, *_ in CAM[1:]: AU.append((t0 + .1, "audio/swish.wav", "0.9", None))
    return TRS, [light], [under], CAM, TOTAL, AU, J
