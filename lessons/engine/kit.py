"""Stage: everything a lesson needs, so that lesson.py holds only its own story. Guide: README.md in this folder."""
import cv2, difflib, json, math, os, re, numpy as np
import world as WD, focus as FO, places as PL
F = np.float32; MINT = F((.74, 1., .62)); SOFT = F((.42, .74, .90)); CORAL = F((.42, .47, .96)); INK = F((.105, .19, .05)); W, H = WD.W, WD.H
ez, cl = WD.ez, WD.clamp
BARE = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")
def bare(w): return re.sub("[^\u0621-\u064a]", "", re.sub("[أإآٱ]", "ا", BARE.sub("", w)))
def ribbon(xy, wd):
    """polygon of a line with changing width"""
    x, y = xy; dx, dy = np.gradient(x), np.gradient(y); n = np.hypot(dx, dy) + 1e-6; nx, ny = -dy / n * wd, dx / n * wd; return (np.vstack([np.stack([x + nx, y + ny], 1), np.stack([x - nx, y - ny], 1)[::-1]]) * 8).astype(np.int32)

class Verse:
    """One line of Qur'an read aloud. Waiting words are quiet; the word being read rises, fills with gold from right to left and glows;
    read words stay soft gold. Focus letters shine in mint while their rule is heard; an arc joins them while the rule sounds."""
    rel = 1
    def __init__(s, L, words, size, x, y, t0, off, seg, focus, link):
        s.L, s.E, s.n = L, L.E, len(words); s.id = L.job(" ".join(f"<w>{w}</w>" for w in words), size, 1.6); s.x, s.y, s.seg = x, y, [(t0 + a - off, t0 + b - off) for a, b in seg]
        s.fc = [(L.job(h, size, 1.6), t0 + a - off, t0 + b - off) for h, a, b in focus]; s.link = link and tuple(t0 + v - off for v in link); s.end = s.seg[-1][1]
    def parts(s):
        A, m = s.E.tp(s.id); bx = m["words"]; cut = [A.shape[1]] + [int((bx[i][0] + bx[i + 1][0] + bx[i + 1][2])) for i in range(s.n - 1)] + [0]; return A, m, [(cut[i + 1], cut[i]) for i in range(s.n)]
    def draw(s, cv, t):
        A, m, P = s.parts(); L0 = s.x - m["w"] / 2; T0 = s.y - m["h"] / 2
        for i, (xa, xb) in enumerate(P):
            a0, a1 = s.seg[i]; w = xb - xa; on = ez((t - a0 + .12) / .3) * (1 - ez((t - a1) / .35)); k = .5 * (1 + .085 * on); al = A[:, xa:xb]; done = ez((t - a1) / .5); e = w - cl((t - a0) / max(.1, (a1 - a0) * .93)) * (w + 90) if t > a0 else w + 200
            g = np.clip((np.arange(w, dtype=F) - e) / 70, 0, 1)[None, :, None]; col = (s.E.CREAM * (.62 + .38 * on)) * (1 - g) + (s.E.GOLD * (1 - done) + SOFT * done) * g; c = np.broadcast_to(col, al.shape + (3,)).copy()
            for id, f0, f1 in s.fc:
                fa = s.E.tp(id)[0][:, xa:xb]; fa = fa[:al.shape[0], :al.shape[1]]; q = ez((t - f0) / .25)
                if fa.max() > .2 and q > 0: q *= (.80 + .20 * math.cos((t - f0) * 9)) if t < f1 else .9; M = (np.pad(fa, ((0, al.shape[0] - fa.shape[0]), (0, al.shape[1] - fa.shape[1]))) * q)[..., None]; c = c * (1 - M) + MINT * M
            spr = np.dstack([c * al[..., None], al]); h2, w2 = int(al.shape[0] * k) + 2, int(w * k) + 2; spr = cv2.warpAffine(cv2.GaussianBlur(spr, (0, 0), .8), F([[k, 0, 0], [0, k, 0]]), (w2, h2)); s.E.put(cv, spr, L0 + (xa + xb) / 4 - w2 / 2, T0 + m["h"] / 2 - h2 / 2 - 12 * on)
    def light(s, out, t):
        A, m, P = s.parts(); L0 = s.x - m["w"] / 2; T0_ = s.y - m["h"] / 2
        for i, (xa, xb) in enumerate(P):
            a0, a1 = s.seg[i]; on = ez((t - a0 + .15) / .35) * (1 - ez((t - a1) / .45))
            if on > .01: sp = np.zeros((H, W, 3), F); al = cv2.resize(A[:, xa:xb], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); WD.put(sp, np.dstack([al] * 4), L0 + xa / 2, T0_ - 12 * on); q = sp[::4, ::4, 0].copy(); q = cv2.GaussianBlur(q, (0, 0), 7) + cv2.GaussianBlur(q, (0, 0), 2.2) * .35; WD.lit_(out, cv2.resize(q, (W, H)) * on * .8)
    def ink(s): A, m = s.E.tp(s.id); i = np.where((A > .3).any(1))[0]; return int(s.y - m["h"] / 2 + i.max() / 2)   # the lowest stroke
    def under(s, fg, t):
        A, m, P = s.parts(); L0 = s.x - m["w"] / 2; yb = s.ink() + 24; ends = [(L0 + xb / 2 - 14, L0 + xa / 2 + 14) for xa, xb in P]; hd = ends[0][0]
        for (x1, x0), (a0, a1) in zip(ends, s.seg):
            if t > a0: hd = x1 + (x0 - x1) * cl((t - a0) / (a1 - a0))
        o = ez((t - s.seg[0][0]) / .3) * (1 - ez((t - s.end - .3) / .6)); x1 = ends[0][0]
        if o > .01 and x1 - hd > 6:
            xx = np.linspace(x1, hd, 160); u = (x1 - xx); yy = yb + 6 + 4 * np.sin(u / 62 - t * 1.6); wd = 5.5 * np.clip(u / 160, .12, 1); c = tuple(float(v) * o for v in s.E.GOLD) + (o,); g_ = tuple(float(v) * o * .28 for v in WD.AMB) + (o * .28,)
            for k_, cc in ((2.2, g_), (1., c)): p = np.vstack([np.stack([xx, yy - wd * k_], 1), np.stack([xx, yy + wd * k_], 1)[::-1]]); cv2.fillPoly(fg, [(p * 8).astype(np.int32)], cc, cv2.LINE_AA, 3)
            cv2.circle(fg, (int(hd), int(yy[-1])), 11, c, -1, cv2.LINE_AA)
        if s.link and s.link[0] < t < s.end + .5:
            a = []
            for id, *_ in s.fc[:2]: al = s.E.tp(id)[0]; xs = np.where(al.max(0) > .4)[0]; a.append(L0 + (xs.min() + xs.max()) / 4)
            u = ez((t - s.link[0]) / (s.link[1] - s.link[0])); o = 1 - ez((t - s.end) / .45); y0 = yb + 30; xx = np.linspace(a[0], a[0] + (a[1] - a[0]) * u, 60); p = (xx - a[0]) / (a[1] - a[0] - 1e-6); yy = y0 + 58 * np.sin(p * math.pi) ** .8; col = tuple(float(c) * o for c in MINT) + (o,)
            cv2.polylines(fg, [(np.stack([xx, yy], 1) * 8).astype(np.int32)], False, col, 7, cv2.LINE_AA, 3); cv2.circle(fg, (int(xx[-1]), int(yy[-1])), int(10 + 3 * math.sin(t * 14)), col, -1, cv2.LINE_AA)

class Stage:
    MINT, SOFT, CORAL, INK = MINT, SOFT, CORAL, INK; THINK = 6.; YS = (110, 216, 322, 428)
    def __init__(s, E, script="script.json", align="align.json", voice="orus", drift=10., rest=60.):
        s.E, s.GOLD, s.CREAM, s.voice = E, E.GOLD, E.CREAM, voice; s.script = json.load(open(script)); s.steps = {q["id"].split("-")[0]: q for q in s.script["steps"]}; s.AL = json.load(open(align))
        s.J, s._seen, s.AU, s.S, s.n0, s.r, s.t = [], {}, [], {}, {}, {}, 0.; s.M, s.B, s.C, s.X, s.spins = [], [], [], [], {}; s.MM, s.BB, s.CC, s.XX = [E.Track.__new__(E.Track) for _ in range(4)]
        s.verses, s.shaykhs, s.behind, s.over, s.quizzes, s.rects, s.heroes, s.boxes, s.LAB, s._lc = [], [], [], [], {}, {}, [], [], {}, {}; s.PROBE = None; s._T = None; s.fish_flee = s.fish_high_after = 1e6; s.world = PL.Places(E, s, drift, rest); s.end = 0.
        import types; s.cam = types.SimpleNamespace(at=lambda t: s.world.cam.at(t))
    # ---------------------------------------------------------------- texts
    def job(s, html, size, lh=1.5):
        assert "!" not in re.sub("<[^>]*>", "", html), "no «!» in Arabic"
        assert not re.search("[\u064b-\u064d][\u06e2\u06ed]", html), ("the font would draw a small meem (the sign of the iqlab): take the word from curriculum/tools/quran.py screen", html)
        k = (html, size)
        if k not in s._seen: s._seen[k] = f"j{len(s.J)}"; s.J.append(dict(id=s._seen[k], html=html, size=size, lh=lh))
        return s._seen[k]
    def tx(s, html, size, x, y, col=None, **k): return s.E.Tx(s.job(html, size, k.pop("lh", 1.5)), x, y, s.CREAM if col is None else col, **k)
    def pl(s, *i): return s.E.Plate(*i)
    def label(s, key, html, size): s.LAB[key] = s.job(html, size, 1.15 if "<br>" in html else 1.5)
    def label_size(s, key): return s.E.tp(s.LAB[key])[1]["w"], s.E.tp(s.LAB[key])[1]["h"]
    def say(s, cv, key, x, y, a=1., col=None, sc=1., wipe=1.):
        """draws a label centred on x, y; wipe 0..1 uncovers it from right to left"""
        if a < .01 or wipe <= 0: return
        col = s.CREAM if col is None else col; A, m = s.E.tp(s.LAB[key]); q = round(sc * 40) / 80
        if (key, q) not in s._lc: s._lc[key, q] = cv2.resize(A, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
        al = s._lc[key, q]; h, w = al.shape; al = al * a
        if wipe < 1: al = al * np.clip((np.arange(w, dtype=F) - (w + 60) * (1 - wipe) + 60) / 60, 0, 1)[None]
        if s.PROBE is not None and a > .4: s.PROBE.append(("text", key, (al, x - w / 2, y - h / 2)))
        s.E.put(cv, np.dstack([al[..., None] * col, al]), x - w / 2, y - h / 2)
    # ---------------------------------------------------------------- time
    def _al(s, st, k="n"): return s.AL[f"{s.voice}-{s.steps[st]['id']}-{k}"]
    def dur(s, st, k="n"): return s._al(st, k)["dur"]
    def at(s, st, w, k="n", nth=1):
        """second when a word of step st is heard. w = the word (vowels do not matter; nth = which one, if it comes back) or its number. k "x" = explanation of a quiz"""
        A = s._al(st, k)["words"]; z = s.n0[st if k == "n" else st + k]
        if isinstance(w, int): return z + A[w][1]
        b = [bare(q[0]) for q in A]; q = bare(w); hit = [i for i, v in enumerate(b) if v == q]
        if len(hit) < nth: m = difflib.get_close_matches(q, b, 1, .6); assert m and nth == 1, (st, k, w, "not heard in", " ".join(v[0] for v in A)); hit = [b.index(m[0])]
        return z + A[hit[nth - 1]][1]
    def nar(s, st, lead=.45, tail=.6): s.S[st] = s.t; s.n0[st] = s.t + lead; s.AU.append((s.n0[st], f"audio/{s.voice}-{s.steps[st]['id']}-n.wav", "voice", None)); s.t = s.n0[st] + s.dur(st) + tail
    def wait(s, dt): s.t += dt; return s.t
    def recite(s, st, file, a, b, tail=.7):
        """the reciter's own voice (never synthetic): audio/husary-<file>.mp3 from second a to b, to the end of the phrase"""
        s.r[st] = s.t; s.AU.append((s.t, f"audio/husary-{file}.mp3", "voice", (a - .03, b))); s.t += b - a + tail; return s.r[st]
    def quiz(s, st, lead=1.5): s.nar(st, lead, .5); a = s.t; s.t += s.THINK; b = s.t; s.t += 1.5; s.n0[st + "x"] = s.t; s.AU += [(s.t, f"audio/{s.voice}-{s.steps[st]['id']}-x.wav", "voice", None), (b + .05, "audio/chime.wav", "0.7", None)]; s.t += s.dur(st, "x") + .8; s.quizzes[st] = (a, b); return a, b
    def sound(s, t, name, vol="0.5"): s.AU.append((t, f"audio/{name}.wav", vol, None))
    # ---------------------------------------------------------------- places and people
    def route(s, *items): s.world.route(items); return s.world
    def spot(s, *a, **k): return s.world.spot(*a, **k)
    def shaykh(s, place, x=1480, y=690, w=600, flip=False, img="reciter", t0=-1e6, t1=1e6, page=None):
        """the reciter sits in a place (always there while the place is on the screen). page = (from, to): the open Mushaf shines. returns the point where the Mushaf is"""
        im = s.E.Im(img, x, y, w, breathe=.004); dx = -108 * (w / 600) * (-1 if flip else 1); s.shaykhs.append(dict(place=place, im=im, x=x, y=y, w=w, flip=flip, t0=t0, t1=t1, page=page, book=(dx, -50 * w / 600), pos=None, ly=lambda q, t: s._shaykh_layer(q, t))); return x + dx, y - 50 * w / 600
    def _shaykh_layer(s, q, t):
        if not (q["t0"] < t < q["t1"] and s.world.visible(q["place"], t)): return None
        if q["pos"] is None: q["pos"] = s.spot(q["place"], q["x"], q["y"])
        x, y = q["pos"](t)
        if s.world.first[q["place"]]["kind"] == "hall" and y < q["y"] - 1200: return None
        ly = np.zeros((H, W, 4), F)
        if q["flip"]: q["im"].x, q["im"].y = W - 1 - x, y; q["im"].draw(ly, t); ly = ly[:, ::-1].copy()
        else: q["im"].x, q["im"].y = x, y; q["im"].draw(ly, t)
        return ly, x, y
    def quiet(s, t0, t1, x, y, rx=560, ry=250, k=.5, d0=1.4, d1=.6):
        """the place grows dark and calm behind a text"""
        def f(out, fg, t):
            q = ez((t - t0) / d0) * (1 - ez((t - t1) / d1))
            if q > 0: out *= 1 - k * q * np.exp(-(((WD.X[None] - x) / rx) ** 4 + ((WD.Y - y) / ry) ** 4))[..., None]
        s.behind.append(f)
    def verse(s, words, size, x, y, t0, off, seg, focus=(), link=None, until=None):
        """words exactly as quran.com gives them. t0 = when the reciter starts on the clock, off = the same moment inside the file; seg = (from, to) of every word, focus = [(html, from, to)], link = (from, to): seconds of the file.
        In the html the letters that do NOT shine are inside <i>..</i>. The first two focus are the ones joined by the arc"""
        v = Verse(s, words, size, x, y, t0, off, seg, focus, link); s.verses.append((v, t0, v.end + 1.2 if until is None else until)); return v
    @staticmethod
    def even(words, a, b):
        """segments in proportion to the letters: only for stills, before the real times are taken from the recording"""
        n = np.cumsum([0] + [len(bare(w)) + 1 for w in words]); return [(a + (b - a) * float(p) / n[-1], a + (b - a) * float(q) / n[-1] - .01) for p, q in zip(n, n[1:])]
    # ---------------------------------------------------------------- shapes for the letters' tracks (Plate items)
    def sh(s, f, col=None): return s.E.Sh(f, s.GOLD if col is None else col)
    def moon(s, x=960, y=330, R=135): return s.sh(s.E.moon(x, y, R))
    def droplet(s, x=960, y=330, R=95): return s.sh(s.E.droplet(x, y, R))
    def poly(s, fn, col=None):
        """a flat shape: fn(t) -> list of polygons (n, 2) in screen pixels"""
        def f(t):
            L = np.zeros((H, W), F)
            for p in fn(t): cv2.fillPoly(L, [(np.asarray(p) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
            return L, (0, 0)
        return s.sh(f, col)
    def stars(s, pts, col=None):
        a = np.arange(16) * math.pi / 8; k = np.where(np.arange(16) % 2, .62, 1); return s.poly(lambda t: [np.stack([x + k * R * np.sin(a), y - k * R * np.cos(a)], 1) for x, y, R in pts], col)
    def lips(s, gap, x=960, y=350):
        """two flat lips; gap(t) = how far they are open, in pixels (0 closed)"""
        def f(t):
            q = gap(t); u = np.linspace(-1, 1, 90); w = 300 - .25 * q; up = -(74 * (1 - np.abs(u) ** 2.2) * (1 - .24 * np.exp(-(u / .16) ** 2))); inner = q / 2 * (1 - u * u) ** .7; low = 92 * (1 - np.abs(u) ** 2.4)
            return [np.vstack([np.stack([x + u * w, y + a], 1), np.stack([x + u * w, y + b], 1)[::-1]]) for a, b in ((up - inner, -inner - 2.5 * (1 - u ** 8) + 4 * np.sin(u * math.pi * 1.5) * .8), (inner + 2.5 * (1 - u ** 8) + 4 * np.sin(u * math.pi * 1.5) * .8, inner + low))]
        return s.poly(f)
    def level(s, i, right=1330):
        """thread i of the four degrees of ghunna: 0 most complete (longest) .. 3"""
        LN, LY = (900, 740, 470, 250), (125, 243, 361, 479)
        def f(t):
            u = np.linspace(0, 1, 160); x = right - LN[i] * u; o = []
            for j in range(3): y = LY[i] + (j - 1) * 13 + 11 * np.sin(u * LN[i] / 62 - t * 3.2 + j * .9); w = (6.4 - 1. * abs(j - 1)) * np.sin(np.pi * np.clip(u, .02, 1)) ** .6 + .3; o.append(np.vstack([np.stack([x, y - w], 1), np.stack([x, y + w], 1)[::-1]]))
            return o
        return s.poly(f)
    # ---------------------------------------------------------------- signs drawn on the picture (use them in behind / over)
    def paint(s, out, mask, col, k=1.): m = (mask * k)[..., None]; out[..., :3] = out[..., :3] * (1 - m) + col * m; (out.shape[2] == 4) and out.__setitem__((..., 3), out[..., 3] * (1 - m[..., 0]) + m[..., 0])
    def glow(s, out, x, y, rx, ry, k): WD.lit_(out, k * np.exp(-((WD.X[None] - x) / rx) ** 2 - ((WD.Y - y) / ry) ** 2))
    def ghunna(s, out, t, a, b, k=1., grow=1., wide=30, thick=3.4, wave=15, col=None):
        """THE sign of the ghunna: three threads of golden light that flow from a to b (x, y). grow 0..1 = how far they have arrived"""
        if k < .01 or grow <= .01: return
        u = np.linspace(0, 1, 90) * cl(grow); dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) + 1e-6; nx, ny = -dy / n, dx / n; f = 7 * max(1, n / 300); ph = np.sin(np.pi * u / max(grow, .01))
        for j in range(3):
            q = ((j - 1) * wide + wave * np.sin(u * f - t * 3.4 + j * .9)) * (np.sin(np.pi * u) ** .5); wd = (thick - .5 * abs(j - 1)) * np.clip(ph, 0, 1) ** .7 + .2; L = np.zeros((H, W), F); cv2.fillPoly(L, [ribbon((a[0] + dx * u + nx * q, a[1] + dy * u + ny * q), wd)], 1., cv2.LINE_AA, 3); s.paint(out, L, s.GOLD if col is None else col, k * (.85 - .25 * abs(j - 1)))
    def bubble(s, out, x, y, a, b, k):
        x0, y0, x1, y1 = int(max(0, x - a - 4)), int(max(0, y - b - 4)), int(min(W, x + a + 4)), int(min(H, y + b + 4))
        if x1 <= x0 or y1 <= y0 or k <= .01: return
        if s.PROBE is not None and a > 90: s.PROBE.append(("ring", "bubble", (x, y, a, b)))
        u, v = (WD.X[None, x0:x1] - x) / a, (WD.Y[y0:y1] - y) / b; r_ = np.sqrt(u * u + v * v); m_ = min(a, b); px = lambda e: np.clip(e * m_ + .5, 0, 1); ins = px(1 - r_); ring = ins * px(r_ - (1 - max(3.5, m_ * .025) / m_)); cres = ins * px(np.hypot(u + .10, v + .12) - .93) * .5; hi = px(.80 - r_) * px(r_ - .72) * ((np.arctan2(v, u) < -1.9) & (np.arctan2(v, u) > -2.75))
        o = out[y0:y1, x0:x1]; m = ((.07 * ins + .5 * ring + .16 * cres + .75 * hi) * k)[..., None]; o[:] = o * (1 - m) + F((.86, .98, .84)) * m
    def frame(s, out, poly_in, poly_rim, k=1., hot=0., dim=0., name="answer"):
        """an answer: dark ground inside a golden outline; hot 0..1 = it is the right one (mint, light), dim = it is a wrong one. poly_rim = the same shape about 6 px larger"""
        L_, R = np.zeros((H, W), F), np.zeros((H, W), F); cv2.fillPoly(L_, [(np.asarray(poly_in) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); cv2.fillPoly(R, [(np.asarray(poly_rim) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); rim = np.clip(R - L_, 0, 1); a = k * (1 - .75 * dim)
        if s.PROBE is not None and k > .4: s.PROBE.append(("mask", name, rim))
        if hot > 0: WD.lit_(out, cv2.resize(cv2.GaussianBlur(R[::4, ::4], (0, 0), 16), (W, H)) * .55 * hot * k)
        s.paint(out, L_, INK + F((.02, .10, .10)) * hot, .74 * a); s.paint(out, rim, s.GOLD * (1 - hot) + MINT * hot, a)
    def niche(s, out, x, y, w, h, k=1., hot=0., dim=0.):
        """an answer as a niche with the arch of the hall (used in U5.L6: other lessons find their own shape, with frame())"""
        u = np.linspace(-1, 1, 60); top = y - h / 2; d = np.abs(u); arch = top + h * .30 * (1 - np.sqrt(np.clip(1 - d ** 1.7, 0, 1))) - 26 * np.clip(1 - d * 4, 0, 1) ** 1.5; P = lambda e: np.vstack([np.stack([x + u * (w / 2 + e), arch - e], 1), [[x + w / 2 + e, y + h / 2 + e], [x - w / 2 - e, y + h / 2 + e]]]); s.frame(out, P(0), P(6), k, hot, dim)
    def think(s, fg, st, y, t, x=960):
        """time to think: a thread of light that grows shorter (in `over`)"""
        a, b = s.quizzes[st]; k = ez((t - a + .5) / .5) * (1 - ez((t - b) / .3)); w = 430 * (1 - cl((t - a) / (b - a)))
        if k <= .01 or w <= 2: return
        if s.PROBE is not None and k > .4: s.PROBE.append(("box", "time thread", (x - w - 9, y - 9, x + w + 9, y + 9)))
        c = tuple(float(v) * k for v in s.GOLD) + (k,); cv2.line(fg, (int((x - w) * 8), y * 8), (int((x + w) * 8), y * 8), c, 6, cv2.LINE_AA, 3); cv2.circle(fg, (int(x - w), y), 9, c, -1, cv2.LINE_AA); cv2.circle(fg, (int(x + w), y), 9, c, -1, cv2.LINE_AA)
    def answers(s, st, rects): """places of the three answers for the app: [(x, y, rx, ry)] in the order a, b, c"""; s.rects[st] = [dict(id=i, x=x, y=y, rx=rx, ry=ry) for i, (x, y, rx, ry) in zip("abc", rects)]
    def probe(s, name, mask=None, box=None, ring=None):
        """tells check_gaps.py about a shape the lesson draws by itself (box = x0, y0, x1, y1; ring = x, y, rx, ry)"""
        if s.PROBE is not None: s.PROBE.append(("mask", name, mask) if mask is not None else ("box", name, box) if box else ("ring", name, ring))
    # ---------------------------------------------------------------- the end of every lesson
    def closing(s, st, lines, moon_at, praise=None, size=74, blessing="بَارَكَ اللَّهُ فِيكَ"):
        """stars of the things learned, that become again the moon of the beginning. lines = [(text, second)] (3 or 4); praise = second of «أَحْسَنْتَ»; moon_at = second when the moon comes back"""
        n = len(lines); YS = s.YS[:n]; t0 = lines[0][1]; s.label("bk", blessing, 150)
        if praise is not None: s.M.append((praise - .3, 1.3, s.pl(s.tx("أَحْسَنْتَ", 300, 960, 380, s.GOLD))))
        s.M += [(t0 + .15 - .5, 1.2, s.pl(s.stars([(1590, y, 30) for y in YS]))), (moon_at, 1.9, s.pl(s.moon()))]; s.end = moon_at
        for i, (h, tt) in enumerate(lines): s.label(f"p{i}", h, size); s.sound(tt - .05, "chime", "0.28"); s.boxes.append(lambda i=i, tt=tt: (tt, moon_at + .8, 1540 - s.label_size(f"p{i}")[0], YS[i] - 45, 1540, YS[i] + 45))
        s.boxes.append(lambda: (moon_at + .5, 1e6, 960 - s.label_size("bk")[0] / 2, 525, 960 + s.label_size("bk")[0] / 2, 615))
        def back(out, fg, t):
            k = ez((t - moon_at - .8) / 1.2)
            if k > 0: out *= 1 - .42 * k * np.exp(-((WD.X[None] - 960) / 420) ** 4 - ((WD.Y - 575) / 95) ** 2)[..., None]
            k = ez((t - t0 + .15) / 1.) * (1 - ez((t - moon_at) / .8))
            if k > 0: out *= 1 - .45 * k * np.exp(-(((WD.X[None] - 1000) / 760) ** 4 + ((WD.Y - 350) / 330) ** 4))[..., None]
        def text(fg, t):
            o = 1 - ez((t - moon_at) / .6)
            for i, (h, tt) in enumerate(lines):
                if t > tt + .1: s.say(fg, f"p{i}", 1540 - s.label_size(f"p{i}")[0] / 2 + size * .45, YS[i] - 2, o, wipe=cl((t - tt - .1) / max(2., len(bare(h)) * .075)))
            s.say(fg, "bk", 960, 570, 1., wipe=cl((t - moon_at - .5) / 1.4))
        s.behind.append(back); s.over.append(text)
    # ---------------------------------------------------------------- nothing passes behind the words
    def _inkbox(s, i): A, m = s.E.tp(i.id); q = getattr(i, "sc", 1.) / 2; a = A > .3; ys, xs = np.where(a.any(1))[0], np.where(a.any(0))[0]; return i.x + (xs[0] - A.shape[1] / 2) * q, i.y + (ys[0] - A.shape[0] / 2) * q, i.x + (xs[-1] - A.shape[1] / 2) * q, i.y + (ys[-1] - A.shape[0] / 2) * q
    def calm(s, t, x0, y0, x1, y1):
        """0..1 how much of a cloud may be seen here (rule: nothing touches the text)"""
        if s._T is None: s._T = [(k[0], (L[j + 1][0] if j + 1 < len(L) else 1e6) + .4, *s._inkbox(i)) for L in (s.M, s.B, s.C, s.X) for L in [sorted(L, key=lambda q: q[0])] for j, k in enumerate(L) if k[2] is not None for i in k[2].it if hasattr(i, "id")] + [b() if callable(b) else b for b in s.boxes]
        v = 1.
        for a, b, tx0, ty0, tx1, ty1 in s._T:
            if a - .3 < t < b + .8: gap = max(tx0 - x1, x0 - tx1, ty0 - y1, y0 - ty1); v = min(v, 1 - ez((t - a + .3) / .8) * (1 - ez((t - b) / .8)) * (1 - ez((gap - 14) / 60)))
        return v
    # ---------------------------------------------------------------- to the engine
    def spin(s, t0, turns=1): s.spins[round(t0, 3)] = turns   # the letter turns over during the change that starts at t0: only for "noon becomes meem"
    def _behind(s, out, fg, t):
        for q in s.shaykhs:
            z = s._shaykh_layer(q, t)
            if z: ly, x, y = z; sh = cv2.resize(cv2.GaussianBlur(ly[::4, ::4, 3], (0, 0), 12), (W, H)); out *= 1 - np.clip(sh * .5, 0, .4)[..., None]; out *= 1 - ly[..., 3:]; out += ly[..., :3]
            if z and q["page"]: a, b = q["page"]; g = ez((t - a) / 1.) * (1 - ez((t - b) / .6)); g > .01 and WD.lit_(out, (.30 + .05 * math.sin(t * 2)) * g * np.exp(-((WD.X[None] - x - q["book"][0]) / 190) ** 2 - ((WD.Y - y - q["book"][1]) / 120) ** 2))
        for f in s.behind: f(out, fg, t)
        for v, a, b in s.verses:
            if a - .3 < t < b: v.light(out, t)
    def _over(s, fg, t):
        for v, a, b in s.verses:
            if a < t < b: v.under(fg, t)
        for f in s.over: f(fg, t)
    def finish(s, sounds=True):
        TRS = []
        for tr, n, L in ((s.CC, "C", s.C), (s.MM, "M", s.M), (s.BB, "B", s.B), (s.XX, "X", s.X)): s.E.Track.__init__(tr, n, *L); tr.spins.update(s.spins if n == "M" else {}); TRS.append(tr)
        W_ = s.world; s.focus = FO.Focus([(a, b) for a, b, *_ in W_.moves[1:]], s.heroes)
        if sounds:
            def bed(f, v, a, b):
                while a < b - 1: d = min(40, b - a); s.AU.append((a, f"audio/{f}.wav", v, (0, min(d + .12, b - a)))); a += d
            for q, n in zip(W_.stops, W_.stops[1:] + [None]): bed("water" if q["kind"] == "sea" else "night", "1.0" if q["kind"] == "sea" else "1.6", q["t0"] + .3 * (q["t0"] > 0), n["t0"] + .6 if n else s.t - .2); q["kind"] != "sea" and bed("birds", "0.45", q["t0"] + .3 * (q["t0"] > 0), n["t0"] + .6 if n else s.t - .2)   # real birds, soft (owner, 2026-12-24)
            for k in s.M: k[1] > 0 and s.sound(k[0], "swish", "0.3")
            for t0, *_ in W_.moves[1:]: s.sound(t0 + .1, "swish", "0.5")
        bells, last = [], -99.   # few bells: the right answers of the quiz always, the others not nearer than 45 s to another one (owner, 2026-12-24)
        keep = [t0 for t0, f, v, *_ in s.AU if f.endswith("chime.wav") and float(v) >= .6]
        for c in sorted((c for c in s.AU if c[1].endswith("chime.wav") and float(c[2]) < .6), key=lambda c: c[0]):
            if c[0] - last > 45 and all(abs(c[0] - k) > 20 for k in keep): last = c[0]
            else: bells.append(c)
        s.AU[:] = [c for c in s.AU if c not in bells]
        if s.rects: json.dump(dict(quiz={k: dict(ask=round(a, 2), resume=round(b, 2), answers=s.rects.get(k, [])) for k, (a, b) in s.quizzes.items()}, size=[W, H]), open("quiz.json", "w"), indent=1)
        return TRS, [s._behind], [s._over], W_.moves, s.t, s.AU, s.J, W_.background, W_.front
    def print_times(s):
        for st, t in s.S.items():
            print(f"{t:7.2f} {s.steps[st]['id']}")
            for k in "nx":
                if (st if k == "n" else st + k) in s.n0: z = s.n0[st if k == "n" else st + k]; print("   ", k, " ".join(f"{i}:{w}@{z + a:.2f}" for i, (w, a, b) in enumerate(s._al(st, k)["words"])))
        print(f"{s.t:7.2f} end")
