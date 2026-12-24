"""U5.L7 al-ikhfa al-haqiqi. The noon goes behind a carved wooden window: its body is not seen, its light comes out in the shape of the next letter.
Story and reasons: NOTES.md. The object is drawn in mash.py."""
import math, cv2, numpy as np
import places as PL, world as WD, focus as FO, mash as MA
from kit import Stage, ez, cl, ribbon
from opening import opening
F = np.float32; W, H = WD.W, WD.H
PL.Cam.slow = 1.5
# Qur'an words: always from `curriculum/tools/quran.py screen <sura:aya>` (17:33, 92:3, 2:44, 2:25, 2:20, 88:12, 17:11, 84:19, 82:11)
Q = {k: v.split() for k, v in {"84:19": "لَتَرۡكَبُنَّ طَبَقًا عَن طَبَقٖ", "92:3": "وَمَا خَلَقَ ٱلذَّكَرَ وَٱلۡأُنثَىٰٓ", "88:12": "فِيهَا عَيۡنٞ جَارِيَةٞ", "17:33": "إِنَّهُۥ كَانَ مَنصُورٗا", "82:11": "كِرَامٗا كَٰتِبِينَ"}.items()}
BAYT = ("صِفْ ذَا ثَنَا كَمْ جَادَ شَخْصٌ قَدْ سَمَا", "دُمْ طَيِّبًا زِدْ فِي تُقًى ضَعْ ظَالِمَا"); L15 = "ص ذ ث ك ج ش ق س د ط ز ف ت ض ظ".split()
def win(t, a, b, d0=.6, d1=.6): return ez((t - a) / d0) * (1 - ez((t - b) / d1))
def setup(E):
    L = Stage(E, drift=1.5); at, tx, pl, S, M, B, C, X = L.at, L.tx, L.pl, L.S, L.M, L.B, L.C, L.X; GOLD, CREAM, MINT, CORAL = L.GOLD, L.CREAM, L.MINT, L.CORAL
    # ------------------------------------------------------------ 1. the clock
    D = opening(L, E, 5, moon=(960, 420))   # the map of the islands: the light of the island becomes our moon
    L.nar("s01", D + .5, .9); L.nar("s02", .9, 1.2); L.nar("s03", .5, 1.); L.nar("s03b", .5, .5); r3 = L.recite("s03b", "017033", 31.2, 37.9, 1.); L.nar("s04", .9, .6); L.nar("s05", .3, 1.4); L.nar("s06", .9, 1.6); L.nar("s12", .5, .5); r12 = L.recite("s12", "088012", .45, 6.4, 1.1); L.nar("s07", .7, 1.6); L.nar("s07b", .4, .5); r7 = L.recite("s07b", "082011", .32, 5.35, 1.); L.nar("s08", .9, 1.6)
    L.nar("s09", 1., .4); r9 = L.recite("s09", "084019", .35, 7.0, .8); L.nar("s10", .5, .4); r10 = L.recite("s10", "092003", .30, 6.6, .9); a11, b11 = L.quiz("s11"); L.nar("s13", 1., 1.6); L.nar("s14", .6, 1.6); a15, b15 = L.quiz("s15"); L.nar("s16", 1.1, 4.4)
    c = {k: S[k] - .1 for k in S}
    # ------------------------------------------------------------ 2. the way
    bare = dict(front=[], gap=[]); town = dict(front=[], gap=[], far=[("city0", 3, 150, 120), ("trees0", 5, 420, 90)], near=[("trees0", 4, 70, 120), ("trees", 4, 420, 110)], mid=[("city0", 4, 250, 170), ("city0", 1, 600, 170), ("trees", 1, 440, 130)])
    L.route(("city", 0, dict(hour="deep", dress=dict(front=[], gap=[], mid=[("city0", 0, 330, 330), ("trees", 2, 800, 170), ("trees", 1, 1080, 130)], near=[("trees", 2, 70, 330), ("trees0", 4, 620, 110), ("city", 3, 1580, 390), ("trees", 1, 1880, 340)]))), ("city2", c["s02"], dict(dress=town, hour="night")), ("city3", c["s04"], dict(dress=bare)), ("city2", c["s06"], dict(off=1.5 * (c["s06"] - c["s02"] + .7))), ("city4", c["s08"], dict(goal=7500., dress=bare)), ("hall", c["s09"], dict(hour="night")),
            ("city5", c["s11"], dict(goal=10500., dress=bare)), ("garden", c["s13"], dict(goal=13500., hour="dusk", dress=dict(front=[], gap=[], mid=[("trees", 3, 260, 300), ("trees", 0, 620, 210), ("city", 5, 1450, 330), ("trees", 1, 900, 200)], near=[("trees", 1, 60, 400), ("trees", 4, 430, 150), ("garden", 2, 640, 180), ("garden", 3, 330, 120)]))), ("city5", c["s15"], dict(hour="night", off=1.5 * (c["s15"] - c["s11"] + .7))), ("city", c["s16"], dict(d=3., hour="dusk")))
    WL = L.world; still = lambda t: WL.cam.at(t)[0] - 1.5 * t; ax = {k: q["x"] - 1.5 * (q["t0"] + 3.3) for k, q in WL.first.items()}
    def off(p, t): cx, cy, h = WL.cam.at(t); return ax[p] - still(t), h    # the houses close up: fixed on the screen while we stay, they go by faster than the hills
    _w = {}
    def get(k, f):
        if k not in _w: _w[k] = f()
        return _w[k]
    # ------------------------------------------------------------ 3. texts cut in the wood
    cut = {k: L.job(k, 300) for k in L15}; QF = "قۡ"
    [L.job(q, z) for q, z in (("نۡ", 420), ("صّ", 430))]
    def mark(html, size, x, y):
        """the highest piece of a letter (its sukoon, its shadda) at the place it has in that letter"""
        def f():
            A, m = E.tp(L.job(html, size)); a = cv2.resize(A, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); n, l, st, _ = cv2.connectedComponentsWithStats((a > .3).astype(np.uint8)); i = min(range(1, n), key=lambda i: st[i][1]); x0, y0, w, h = st[i][:4]; return a[y0 - 1:y0 + h + 1, x0 - 1:x0 + w + 1] * (cv2.dilate((l == i).astype(np.uint8), np.ones((3, 3), np.uint8)))[y0 - 1:y0 + h + 1, x0 - 1:x0 + w + 1], x0 - a.shape[1] / 2, y0 - a.shape[0] / 2
        a, dx, dy = get(("mark", html), f); return a, x + dx, y + dy
    # ------------------------------------------------------------ 4. windows
    main = lambda: get("main", lambda: MA.Window(520, (340, 320)))
    bay = lambda: get("bay", lambda: MA.Bay(E, [cut[k] for k in L15], .85))
    def plq(w, h, key, k=1.15): return get(("p", w, h, key, k), lambda: MA.plaque(E, cut.get(key), w, h, k, key == "*"))
    AX, AY = 800, 40     # where the main window stands
    main_ = lambda: (AX, AY)
    def opxy(): m = main(); return AX + m.op[0], AY + m.op[1]
    def fanxy(): m = main(); return AX + m.fan[0], AY + m.fan[1]
    # what the plaque of the main window shows: (second, letter); "|" = the shutter is closed
    P2 = [(0, "*"), (at("s02", "الإِظْهَارِ") + .1, "ص"), (at("s06", "وَالنُّونُ") - .4, "*"), (at("s06", "حُكْمُهُمَا"), "ق"), (at("s12", "الْجِيمِ") - .4, "ج"), (at("s07", "وَعِنْدَ") - .3, "*"), (at("s07", "هَيِّئْ") + .2, "ت"), (at("s07", "إِلَّا") - .2, "ق"), (at("s07", "الْقَافِ") + .5, "|")]
    LT = [(at("s02", "بَقَاءِ") - .3, 1.), (at("s03", "فِي") - .2, 0.), (at("s03", "وَتَبْقَى") - 1.9, 1.), (c["s03b"] + .2, 0.), (r3 + 3.8, 1.), (c["s04"] + 2, 0.), (at("s06", "حُكْمُهُمَا") - .2, 1.), (c["s12"] + .2, 0.), (r12 + 2.85, 1.), (at("s07", "وَعِنْدَ") - .3, .0), (at("s07", "غُنَّةٍ") - .3, 1.), (c["s07b"] + .2, 0.), (r7 + 1.23, 1.)]
    def level(LT, t):
        v = 0.
        for q, k in LT: v += (k - v) * ez((t - q) / .8)
        return v
    def draw_window(out, wn, ox, oy, t, seq, k, kf=None, shade=None, over=False):
        """window with its light k (fan kf) and the plaque sliding in its frame"""
        if ox > W or ox + wn.w < 0 or oy > H or oy + wn.h < 0: return
        x0, y0, x1, y1 = wn.in_; pw, ph = wn.plaque; px, py = ox + wn.op[0], oy + wn.op[1]
        if not over: MA.light(out, ox + x0, oy + y0, ox + x1, oy + y1, 0.); MA.light(out, ox + x0, oy + py - oy - ph / 2 - 30, ox + x1, oy + y1, k * .85, px, py, 330)
        if not over and hasattr(wn, "fan"): MA.light(out, ox + wn.fan[0] - wn.R, oy + y0, ox + wn.fan[0] + wn.R, oy + wn.fan[1] + wn.R * .62, k if kf is None else kf, ox + wn.fan[0], oy + wn.fan[1] + 60, 210)
        lay = np.zeros((ph, pw, 4), F); hole = np.zeros((ph, pw), F); i = max(j for j, q in enumerate(seq) if t >= q[0]); u = ez((t - seq[i][0]) / .8) if i else 1.
        for key, dy in ((seq[i - 1][1] if i else None, u * ph), (seq[i][1], (u - 1) * ph)):
            if key is None or abs(dy) >= ph - 1: continue
            if key == "|":   # the shutter comes down on the letter that was there
                a, m = plq(pw, ph, seq[i - 1][1]); lay[:], hole[:] = a, m; s = MA.Cv(pw, ph); [MA.beam(s, 0, j * ph / 6, pw, (j + 1) * ph / 6) for j in range(6)]; s = s.out(); n = int(ph * u); lay[:n] = s[ph - n:]; hole[:n] = 0; break
            a, m = plq(pw, ph, key); d = int(round(dy)); q0, q1 = max(0, d), min(ph, ph + d); lay[q0:q1] = a[q0 - d:q1 - d]; hole[q0:q1] = m[q0 - d:q1 - d]
            if key != "|" and i and seq[i - 1][1] == "|" and dy > 0: lay[:] = lay
        if not over:
            hx0, hy0 = int(round(px - pw / 2)), int(round(py - ph / 2)); hm = np.zeros((H, W), F); E.put(hm3 := np.zeros((H, W, 3), F), np.dstack([hole] * 4), hx0, hy0); hm = hm3[..., 0]
            col = MA.NIGHT * (1 - k) + (GOLD * .97) * k; out[:] = out * (1 - hm[..., None]) + col * hm[..., None]
            if k > .02: halo.append((hm, k))
        blit(out, lay, px - pw / 2, py - ph / 2); blit(out, wn.spr, ox, oy)
    halo = []
    def blit(out, s, x, y): E.put(out, s, x, y)
    def shed(out):
        """the light of the openings on the wood around"""
        while halo:
            hm, k = halo.pop(); q = cv2.resize(cv2.GaussianBlur(cv2.resize(hm, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 13), (W, H)); WD.lit_(out, q * .55 * k * (1 - .8 * hm))
    def shadow(out, x0, y0, x1, y1):
        m = np.zeros((H // 4, W // 4), F); cv2.rectangle(m, (int(x0 / 4) + 5, int(y0 / 4) + 6), (int(x1 / 4) + 9, int(y1 / 4) + 4), 1., -1); out *= 1 - .5 * cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None]
    def pot(out, x, y, h, i=1):
        s = WD.tint(E, "garden", i, h, WD.NEAR, .08); WD.put(out, s, x - s.shape[1] / 2, y - s.shape[0])
    # ------------------------------------------------------------ 5. the houses close up, behind everything
    bayk = [at("s05", i) for i in range(1, 9)] + [at("s05", i) for i in range(9, 16)]; t15 = at("s04", "حَرْفًا")
    PAIR = [(1240, 30, "ص", 1.), (1330, 560, "س", 1.)]
    wide = lambda: get("wide", lambda: MA.Window(520, (400, 260), False)); thin = lambda: get("thin", lambda: MA.Window(340, (190, 260), False)); small = lambda n: get(("small", n), lambda: MA.Window(540, (410, 250), False, band=66))
    XS = (1560, 960, 360); YQ = 520
    base_bg, base_front = WL.background, WL.front
    def houses(out, t):
        dx, h = off("city2", t)
        if abs(dx) < W + 300 and h < 1450:
            MA.wall(out, 725 + dx, 2700 + dx, -330 + h); m = main(); x, y = AX + dx, AY + h; shadow(out, x + 20, y + 40, x + m.w - 20, y + m.h - 20); k = level(LT, t); shut = ez((t - P2[-1][0]) / .8); draw_window(out, m, x, y, t, P2, k * (1 - .8 * shut if t < c["s08"] + 2 else 1), k); shed(out); pot(out, 1850 + dx, 1010 + h, 130); WD_floor(out, 725 + dx, 1000 + h)
            if L.PROBE is not None and abs(dx) < 1: L.probe("window", box=(x + 16, y + 8, x + m.w - 16, y + m.h - 10)); L.probe("wall edge", box=(725, 0, 731, 1000))
        if t > c["s16"]:
            dx = (WL.first["city"]["x"] - WL.cam.at(t)[0]) * .85
            if abs(dx) < W: last(out, t, dx)
        dx, h = off("city3", t)
        if abs(dx) < W + 300 and h < 1450:
            MA.wall(out, -200 + dx, 2300 + dx, -330 + h); b = bay(); x, y = 960 - b.w / 2 + dx, -6 + h; shadow(out, x + 20, y + 40, x + b.w - 20, y + b.h - 20); MA.light(out, x + 34, y + 70, x + b.w - 34, y + b.h - 105, 0.)
            for i, (cx, cy) in enumerate(b.c):
                sweep = ez((t - t15 + 1.5 - i * .1) / .3); k = sweep * (1 - .84 * ez((t - at("s05", 0) + .1) / .6)) if t < bayk[i] - .1 else .16 + .84 * ez((t - bayk[i] + .1) / .3); k *= 1 - .12 * ez((t - bayk[-1] - 1) / .8)
                MA.light(out, x + cx - b.cw / 2, y + cy - b.ch / 2, x + cx + b.cw / 2, y + cy + b.ch / 2, k, x + cx, y + cy, 170)
            blit(out, b.spr, x, y)
            if L.PROBE is not None and abs(dx) < 1: L.probe("window", box=(x + 16, y + 8, x + b.w - 16, y + b.h - 10))
        dx, h = off("city4", t)
        if abs(dx) < W + 300 and h < 1450:
            MA.wall(out, -200 + dx, 2300 + dx, -330 + h); ka, kb = ez((t - at("s08", "مُفَخَّمًا") + .3) / .7), ez((t - at("s08", "وَمُرَقَّقًا") + .3) / .7)
            for w_, (x, y, l_, _), k in ((wide(), PAIR[0], ka), (thin(), PAIR[1], kb)): shadow(out, x + dx + 20, y + h + 40, x + dx + w_.w - 20, y + h + w_.h - 20); draw_window(out, w_, x + dx, y + h, t, [(0, l_)], k)
            shed(out)
            if L.PROBE is not None and abs(dx) < 1: [L.probe("window", box=(x + 16, y + 8, x + w_.w - 16, y + w_.h - 10)) for w_, (x, y, *_) in ((wide(), PAIR[0]), (thin(), PAIR[1]))]
        dx, h = off("city5", t)
        if abs(dx) < W + 300 and h < 1450: MA.wall(out, -200 + dx, 2300 + dx, -330 + h); lane(out, t, dx, h)
        dx, h = off("garden", t)
        if abs(dx) < W + 300 and h < 1450: MA.wall(out, 1420 + dx, 3000 + dx, -330 + h); kiosk(out, t, dx, h); pot(out, 1530 + dx, 1000 + h, 150); WD_floor(out, 1420 + dx, 1000 + h)
    def last(out, t, dx):
        """our house again, whole, at home: the picture to remember"""
        def f():   # drawn twice as large: a whole house, with cornice, battlements, door and foot; it goes on beyond the left edge of the screen
            o = np.zeros((H, W, 3), F); MA.wall(o, 0, 1130, 60, rimL=False); m = main(); draw_window(o, m, 740 - m.w / 2, 170, 1e3, [(0, "ص")], 1.); shed(o); a = np.zeros((H, W, 4), F); a[..., :3] = o; a[60:, :1130, 3] = 1; c4 = lambda v, k=1.: tuple(float(q) * k for q in v) + (1.,)
            for i_ in range(11): x = i_ * 103 + 8; cv2.fillPoly(a, [np.int32([(x, 62), (x, 26), (x + 43, 0), (x + 86, 26), (x + 86, 62)])], c4(MA.STONE, 1.15), cv2.LINE_AA)
            cv2.rectangle(a, (0, 60), (1150, 78), c4(WD.GOLD, .75), -1); cv2.rectangle(a, (0, 78), (1142, 112), c4(MA.STONE2, .9), -1); cv2.rectangle(a, (0, 112), (1130, 116), c4(WD.GOLD, .5), -1); [cv2.fillPoly(a, [np.int32([(x, 84), (x + 11, 95), (x, 106), (x - 11, 95)])], c4(WD.GOLD, .55), cv2.LINE_AA) for x in range(30, 1130, 50)]; cv2.rectangle(a, (1124, 116), (1130, H), c4(WD.GOLD, .55), -1)
            for w_, col in ((118, WD.CREAM * .72), (92, WD.NEAR * .55)): q = np.linspace(0, np.pi, 40); p = np.vstack([[(250 + w_, H)], np.stack([250 + w_ * np.cos(q), 700 - w_ * 1.25 * np.sin(q) ** .9], 1), [(250 - w_, H)]]); cv2.fillPoly(a, [np.int32(p)], c4(col), cv2.LINE_AA)
            return cv2.resize(a[:, :1156], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
        s = get("last", f); blit(out, s, -70 + dx, 1000 - s.shape[0])
        u = np.clip((WD.X - dx) / 1050, 0, 1); WD.fill(out, 988 + 110 * u * u * (3 - 2 * u), WD.NEAR * .92)   # its foot stands on a rise of the meadow
        for n_, i_, x, hh, yb in (("trees", 4, 500, 130, 1012), ("trees", 4, 215, 90, 1010), ("garden", 2, 385, 110, 1020), ("garden", 3, 610, 90, 1016)): q = WD.tint(E, n_, i_, hh, WD.NEAR, .05); WD.put(out, q, x + dx - q.shape[1] / 2, yb - q.shape[0])
        k = ez((t - at("s16", "أَوَّلًا") + .3) / 1.) * (1 - ez((t - at("s16", "بَارَكَ") + .3) / .6)); L.ghunna(out, t, (300 + dx, 600), (585, 545), k, 1., wide=18, thick=3)
    L.label("sad", "ص", 200)
    def WD_floor(out, x0, y0):
        a, b = int(max(0, x0 - 12)), int(max(0, min(H, y0)))
        if a < W and b < H: out[b:, a:] = WD.NEAR * .8; out[b:min(H, b + 4), a:] = WD.GOLD * .5
    # the lane: three small windows carry the answers
    q11, q15 = L.n0["s11"] - .2, L.n0["s15"] - .2; ANS = {"s11": ["وَٱلۡأُنثَىٰٓ", "مَنصُورٗا", "أَنفُسَكُمۡ"], "s15": ["عَلَى مَخْرَجِ<br>الْحَرْفِ الآتِي", "عَلَى هَيْئَةٍ<br>وَاحِدَةٍ دَائِمًا", "عَلَى مَخْرَجِ<br>النُّونِ"]}
    for s, z in (("s11", 118), ("s15", 84)): [L.label(s + str(i), h_, z) for i, h_ in enumerate(ANS[s])]
    L.answers("s11", [(x, YQ, 205, 125) for x in XS]); L.answers("s15", [(x, YQ, 205, 125) for x in XS])
    def lane(out, t, dx, h):
        s, q, b, good = ("s11", q11, b11, 1) if t < c["s13"] + 2.6 else ("s15", q15, b15, 0); m = small(1)
        for i, x in enumerate(XS):
            k = ez((t - q - .7 - .25 * i) / .8); hot = ez((t - b) / .5) * (i == good); dim = ez((t - b) / .5) * (i != good); ox, oy = x - m.w / 2 + dx, YQ - m.op[1] + h; shadow(out, ox + 20, oy + 40, ox + m.w - 20, oy + m.h - 20); MA.light(out, ox + m.in_[0], oy + m.in_[1], ox + m.in_[2], oy + m.in_[3], (.55 * k * (1 - dim) + .45 * hot), x + dx, YQ + h, 330); pw, ph = m.plaque
            oct_ = lambda e: (MA.octa(x + dx, YQ + h, pw / 2 + e, ph / 2 + e, 44) * 8).astype(np.int32); g = np.zeros((H, W), F); cv2.fillPoly(g, [oct_(0)], 1., cv2.LINE_AA, 3); L.paint(out, g, MA.NIGHT * .9 + F((.02, .10, .10)) * hot); L.say(out, s + str(i), x + dx, YQ + h, k * (1 - .6 * dim), GOLD if hot > .5 else CREAM); blit(out, np.dstack([m.spr[..., :3] * (1 - .45 * dim), m.spr[..., 3]]), ox, oy)
            if hot > 0: r_ = np.zeros((H, W), F); cv2.polylines(r_, [oct_(3)], True, 1., 8, cv2.LINE_AA, 3); L.paint(out, r_, MINT, hot); WD.lit_(out, cv2.resize(cv2.GaussianBlur(cv2.resize(r_, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 14), (W, H)) * 1.2 * hot)
            if L.PROBE is not None and abs(dx) < 1 and h < 1: L.probe("window frame", box=(ox + 16, oy + 8, ox + m.w - 16, oy + 60)); L.probe("window side", box=(x - pw / 2 - 14, YQ - ph / 2, x - pw / 2 - 6, YQ + ph / 2)); L.probe("window side", box=(x + pw / 2 + 6, YQ - ph / 2, x + pw / 2 + 14, YQ + ph / 2))
    # the garden wall: four openings one above the other (four degrees of ghunna)
    KY = (125, 243, 361, 479); t14 = at("s14", "وَالْغُنَّةُ")
    def tall():
        c_ = MA.Cv(300, 720); c_.rect(30, 68, 270, 580, MA.WOOD); [(c_.rect(62, y + 40 - 46, 238, y + 40 + 46, MA.EDGE), c_.rect(66, y + 40 - 42, 234, y + 40 + 42, None), MA.spindles(c_, 66, y + 40 - 42, 234, y + 40 + 42, 28, 8, 4)) for y in KY]; c_.rect(30, 68, 36, 580, MA.EDGE); MA.crown(c_, 30, 270, 34, 4); MA.feet(c_, 30, 270, 580, 2, 70); return c_.out()
    def kiosk(out, t, dx, h):
        s = get("tall", tall); x, y = 1500 + dx, -40 + h; shadow(out, x + 40, y + 60, x + 260, y + 640)
        for i, yy in enumerate(KY): k = .35 * win(t, c["s13"], c["s14"], 1.) + ez((t - t14 + .3) / .8) * (.35 + .65 * (i == 1) * ez((t - at("s14", "الثَّانِيَةِ") + .3) / .5)); MA.light(out, x + 60, y + yy + 40 - 48, x + 240, y + yy + 40 + 48, min(k, 1), x + 150, y + yy + 40, 130)
        blit(out, s, x, y)
        if L.PROBE is not None and abs(dx) < 1: L.probe("window", box=(x + 16, y + 8, x + 284, y + 700)); L.probe("wall edge", box=(1420, 0, 1426, 1000))
    WL.background = lambda t: (lambda o: (houses(o, t), o)[1])(base_bg(t))
    # ------------------------------------------------------------ 6. the room of the shaykh, upstairs
    room_w = lambda: get("room", lambda: MA.Window(330, (180, 160)))
    heavy = lambda t: 1 - ez((t - at("s10", "وَهٰذِهِ") + .2) / 1.2) + 0. if t < c["s11"] + 2.6 else 0.
    def room(out, cx, t):
        yy = WD.Y; out[:] = WD.WALL * (1.02 - .34 * yy[..., None] / H); fl = 800.
        band = (np.abs(yy - 612) < 26)[..., None] * 1.; out[:] = out * (1 - .55 * band) + MA.STONE2 * .55 * band
        for y_ in (584, 640): out[y_:y_ + 3] = WD.GOLD * .45
        u = (WD.X % 92) - 46; m = np.clip(20 - (np.abs(u)[None] + np.abs(yy - 612)) + .5, 0, 1); out += (m * .16)[..., None] * WD.GOLD
        g = np.clip(yy - fl, 0, 1)[..., None]; out[:] = out * (1 - g) + (WD.FLOOR * (1.45 - .6 * np.clip((yy - fl) / 280, 0, 1))[..., None]) * g; out[int(fl):int(fl) + 4] = WD.GOLD * .4
        w_ = room_w(); x0, y0 = 20, -10; MA.light(out, x0 + w_.in_[0], y0 + w_.in_[1], x0 + w_.in_[2], y0 + w_.in_[3], .85, x0 + w_.w / 2, y0 + 250, 330); hv = heavy(t)
        # the light of the window lies on the floor: wide bars = heavy, thin bars = light, always as long
        q = np.zeros((H, W), F)
        for j in range(5):
            wd = 13 + 34 * hv; xa = 1000 + j * 175
            cv2.fillPoly(q, [(F([[xa - wd, 838], [xa + wd, 838], [xa + 150 + wd * 1.25, 1010], [xa + 150 - wd * 1.25, 1010]]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
        for y_ in (892, 950): q[y_ - 4:y_ + 4] = 0
        WD.lit_(out, q * .62 + cv2.resize(cv2.GaussianBlur(cv2.resize(q, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 6), (W, H)) * .25)
        a_, m_ = plq(180, 160, "*"); blit(out, a_, x0 + w_.op[0] - 90, y0 + w_.op[1] - 80); blit(out, w_.spr, x0, y0); WL.lantern(out, 1770 - (cx - WL.xhall) * .3, 130, .55, t)
    WL.hall = room
    bx, by = L.shaykh("hall", 590, 760, w=580, flip=True, page=(c["s09"] + 1.6, c["s11"]))
    # ------------------------------------------------------------ 7. the letters
    class Slide(E.Tx):
        """a letter that goes, whole, behind the wood (front() draws the wood over it) and comes back: seg = (second, seconds, 1 behind | 0 in front). It never turns into another letter: behind the wood its body is no more seen, a light is"""
        def __init__(s, id, x, y, bx, by, seg): super().__init__(id, x, y, GOLD); s.p = (x, y, bx, by); s.seg = seg
        def draw(s, cv, t):
            u = v = 0.
            for a, d, k in s.seg: u += (k - u) * ez((t - a) / d); v += (k - v) * (ez((t - a - d * .72) / .55) if k else ez((t - a) / .4))
            if v > .99: return
            x, y, bx, by = s.p; s.x, s.y = x + (bx - x) * u, y + (by - y) * u
            if v < .01: return super().draw(cv, t)
            q = np.zeros((H, W, 4), F); super().draw(q, t); cv += q * (1 - v)
    slide = lambda html, size, x, y, bx, by, *seg: pl(Slide(L.job(html, size), x, y, bx, by, seg))
    sx, sy = 350, 425; hide2, back3, hide3 = at("s02", "بَيْنَ") - .1, at("s03", "فِي") - .5, at("s03", "فَيُعْدَمُ") - .2
    M += [(0, 0, pl(L.moon(960, 420, 135))), (at("s01", "الإِخْفَاءُ") - .7, 1.5, pl(tx("الإِخْفَاءُ", 330, 900, 380, GOLD)))]
    M += [(c["s02"] + .35, 1.9, pl(tx("الإِخْفَاءُ", 210, 365, 230, GOLD))), (at("s02", "نُطْقٌ") - .3, 1.3, slide("نۡ", 400, 1650, 430, 1110, 400, (hide2, 1.6, 1), (back3, 1.3, 0), (hide3, 1.6, 1)))]
    dot = lambda n, x, y: E.Track(n, (0, 0, pl(L.stars([(x, y, 22)]))))   # where a text is born when the letter before it stays behind the wood
    B += [(max(at("s02", "السَّتْرُ") - .5, c["s02"] + 2.3), 1.1, pl(tx("السَّتْرُ", 220, 365, 500)), L.MM), (at("s02", "بِصِفَةٍ") - .3, 1.3, pl(tx("ص", 430, sx, sy)))]
    # s04-05: the light goes behind the great window; the verse of al-Jamzuri below
    ba = [L.job(" ".join(f"<w>{w}</w>" for w in h_.split()), 100) for h_ in BAYT]; tb = at("s05", "وَهُوَ"); wt = lambda i, n: [(at("s05", i + j), at("s05", i + j) + .55) for j in range(n)]
    B += [(c["s04"] + .1, 1.6, None, dot("q4", 960, 1050))]; M += [(c["s04"] + 1.75, 1.2, pl(tx("خَمْسَةَ عَشَرَ حَرْفًا", 130, 960, 880, GOLD)), dot("o4", 960, 1050))]
    M += [(tb - .6, 1.2, pl(E.Tx(ba[0], 960, 836, CREAM, words=wt(1, 8)), E.Tx(ba[1], 960, 966, CREAM, words=wt(9, 7))))]
    # s06: noon and tanween go behind the same window; the same light goes to one example of each
    n6, t6, h6 = at("s06", "وَالنُّونُ"), at("s06", "وَالتَّنْوِينُ"), at("s06", "حُكْمُهُمَا")
    M += [(c["s06"] + .5, 1.2, slide("نۡ", 340, 1650, 250, 1110, 390, (h6 - .1, 1.5, 1)))]; B += [(max(t6 - .4, c["s06"] + 1.75), 1.1, slide("ـٗ ـٖ ـٞ", 250, 1620, 690, 1110, 420, (h6 - .1, 1.5, 1)), L.MM)]
    ex = [("مِن قَبۡلُ", "<i>مِ</i>ن <i>قَبۡلُ</i>", 250), ("شَيۡءٖ قَدِيرٞ", "<i>شَيۡ</i>ءٖ <i>قَدِيرٞ</i>", 600), ("عَيۡنٞ جَارِيَةٞ", "<i>عَيۡ</i>نٞ <i>جَارِيَةٞ</i>", 600)]
    M += [(h6 + 1.4, 1.4, pl(tx(ex[0][0], 158, 350, 250), tx(ex[0][1], 158, 350, 250, MINT)), dot("o6", 640, 240))]; B += [(h6 + 1.4, 1.4, pl(tx(ex[1][0], 158, 350, 500), tx(ex[1][1], 158, 350, 500, MINT)), dot("p6", 680, 480))]
    # s12, the example of the tanween, on the same window: the jim outside, the jim in the wood; the light when al-Husary holds the ghunna
    j12 = at("s12", "الْجِيمِ") - .5; M += [(j12, 1.3, pl(tx("ج", 430, 330, 400)))]; B += [(j12, 1.3, None, L.MM)]
    # s07: the next letter first; the mouth is already there
    n7 = at("s07", "وَعِنْدَ"); q7 = at("s07", "إِلَّا") - .1
    M += [(n7 - .2, 1.4, pl(tx("ت", 430, 330, 420))), (q7, 1.2, pl(tx("ق", 430, 330, 400))), (c["s07b"] + .5, 1.2, pl(tx("ك", 430, 330, 420)))]
    L.label("nose", "غُنَّةٌ مِنَ الْخَيْشُومِ", 84); L.label("mouth", "صُوَيْتٌ مِنَ الْفَمِ", 84)
    # s08: two windows, two words
    M += [(c["s08"] + .4, 1.7, pl(tx("مَنصُورٗا", 210, 420, 260), tx("<i>مَ</i>نصُ<i>ورٗا</i>", 210, 420, 260, MINT)))]; B += [(at("s08", "وَمُرَقَّقًا") - .4, 1.3, pl(tx("ٱلۡإِنسَٰنُ", 210, 420, 770), tx("<i>ٱلۡإِ</i>نسَ<i>ٰنُ</i>", 210, 420, 770, MINT)), L.MM)]
    L.label("heavy", "مُفَخَّمَةٌ", 100); L.label("light", "مُرَقَّقَةٌ", 100)
    # s09, s10, s12: the shaykh
    def fo(ws, marks, *tt): return [("<w>" + "</w> <w>".join(marks) + "</w>", *tt)]
    i_ = lambda w: f"<i>{w}</i>"; w9, w10, w12 = Q["84:19"], Q["92:3"], Q["88:12"]; VX = 1360
    # seconds of the recording, read on its energy: the hidden noon sounds 4.78-5.62, 4.86-5.56, 3.45-4.22
    s9 = [(.45, 2.92), (2.93, 4.20), (4.21, 5.66), (5.67, 6.55)]; s10 = [(.40, 1.26), (1.27, 2.30), (2.31, 3.62), (3.63, 6.25)]; s12 = [(.56, 1.92), (1.93, 4.22), (4.23, 5.85)]
    V9 = L.verse(w9, 146, VX, 330, r9, .35, s9, fo(w9, [i_(w9[0]), i_(w9[1]), "<i>عَ</i>ن", i_(w9[3])], 4.78, 5.66) + fo(w9, [i_(w9[0]), i_(w9[1]), i_(w9[2]), "طَ<i>بَقٖ</i>"], 5.62, 6.5), (4.78, 5.62), until=c["s09"] + 1e3); V9_end = at("s10", "وَهٰذِهِ") - .3
    V10 = L.verse(w10, 136, VX, 330, r10, .30, s10, fo(w10, [i_(w10[0]), i_(w10[1]), i_(w10[2]), "<i>وَٱلۡأُ</i>ن<i>ثَىٰٓ</i>"], 4.86, 5.56) + fo(w10, [i_(w10[0]), i_(w10[1]), i_(w10[2]), "<i>وَٱلۡأُن</i>ثَ<i>ىٰٓ</i>"], 5.56, 6.3))
    # the examples right after their rule, on the wall beside the window (owner, 2026-12-24). Seconds of the recordings: 17:33 from a real pause (silence 29.36-31.30), noon 35.17-35.98; 82:11 tanween 1.73-2.46; 88:12 tanween 3.45-4.22
    w3, w7 = Q["17:33"], Q["82:11"]; EX = 1641
    V3 = L.verse(w3, 92, EX, 400, r3, 31.2, [(31.33, 33.20), (33.66, 34.72), (34.74, 37.45)], fo(w3, [i_(w3[0]), i_(w3[1]), "<i>مَ</i>ن<i>صُورٗا</i>"], 35.17, 35.98) + fo(w3, [i_(w3[0]), i_(w3[1]), "<i>مَن</i>صُ<i>ورٗا</i>"], 35.98, 36.9))
    V12 = L.verse(w12, 99, EX, 400, r12, .45, s12, fo(w12, [i_(w12[0]), "<i>عَيۡ</i>نٞ", i_(w12[2])], 3.45, 4.22) + fo(w12, [i_(w12[0]), i_(w12[1]), "جَ<i>ارِيَةٞ</i>"], 4.22, 5.0), (3.45, 4.22))
    V7 = L.verse(w7, 110, EX, 400, r7, .32, [(.42, 2.48), (2.60, 5.12)], fo(w7, ["<i>كِرَا</i>مٗا", i_(w7[1])], 1.73, 2.46) + fo(w7, [i_(w7[0]), "كَٰ<i>تِبِينَ</i>"], 2.60, 3.4), (1.73, 2.46))
    for n_, v_, a_, b_ in (("v3", V3, at("s03b", "سُورَةِ") - .4, c["s04"] - .1), ("v12", V12, at("s12", "مِنْ") - .3, c["s07"] - .1), ("v7", V7, at("s07b", "سُورَةِ") - .4, c["s08"] - .1)): d_ = dot(n_, EX, 400); C += [(a_, 1.3, pl(v_), d_), (b_, .9, None, d_)]
    L.verses[0] = (V9, r9, V9.end + 1.2)
    B += [(c["s09"] + .1, 1.6, None, dot("q9", 694, 700))]; M += [(c["s09"] + .4, 2., pl(L.stars([(694, 700, 30)]))), (at("s09", "سُورَةِ") - .5, 1.5, pl(V9)), (V9_end, 1.5, pl(V10)), (c["s11"] + .5, 1.8, pl(tx("فِي أَيِّ كَلِمَةٍ تُفَخَّمُ الْغُنَّةُ<q>؟</q>", 104, 960, 112)))]
    # s13: the sukoon falls; the two signs of the tanween move one after the other
    t1, t2, t3 = at("s13", "تَجْرِيدُ"), at("s13", "تَتَابُعُ"), at("s13", "عَدَمِ")
    M += [(c["s13"] + .5, 1.9, pl(tx("ن", 420, 1120, 300, GOLD)))]
    C += [(t2 - 1.1, 1.0, pl(tx("ـً ـٍ ـٌ", 270, 480, 300, GOLD)), L.MM), (t2 + .1, 1.1, pl(tx("ـٗ ـٖ ـٞ", 270, 480, 300, GOLD)))]
    M += [(t3 - .5, 1.4, pl(tx("مِن قَبۡلُ", 170, 1080, 260), tx(ex[0][1], 170, 1080, 260, MINT)))]; C += [(t3 - .5, 1.4, pl(tx(ex[2][0], 170, 430, 260), tx(ex[2][1], 170, 430, 260, MINT)))]
    L.label("nosh", "الْحَرْفُ التَّالِي بِلَا شَدَّةٍ", 92)
    # s14: four threads out of four openings
    dg = ("أَكْمَلُ", "كَامِلَةٌ", "نَاقِصَةٌ", "أَنْقَصُ"); LN = (900, 740, 470, 250)
    M += [(t14 - .6, 1.5, pl(*[E.Sh(L.level(i, 1560).fn, GOLD if i == 1 else CREAM * .72) for i in range(4)]))]; C += [(t14 - .6, 1.2, None, dot("q14", 1500, 238))]
    for i, h_ in enumerate(dg): L.label(f"d{i}", h_, 84)
    # s15: the question on the mouth
    M += [(c["s15"] + .5, 1.8, pl(tx("كَيْفَ يَكُونُ الْفَمُ عِنْدَ النُّونِ الْمُخْفَاةِ<q>؟</q>", 102, 960, 110)))]
    lines = [("الإِخْفَاءُ بَيْنَ الإِظْهَارِ وَالإِدْغَامِ مَعَ بَقَاءِ الْغُنَّةِ", at("s16", "أَوَّلًا")), ("أَحْرُفُهُ خَمْسَةَ عَشَرَ حَرْفًا", at("s16", "ثَانِيًا")), ("الْغُنَّةُ تُفَخَّمُ أَوْ تُرَقَّقُ بِحَسَبِ الْحَرْفِ الآتِي", at("s16", "ثَالِثًا")), ("الْغُنَّةُ فِيهِ كَامِلَةٌ", at("s16", "رَابِعًا"))]
    M += [(c["s16"] + .2, 1.3, pl(L.stars([(960, 380, 30)])))]   # the question does not travel over the windows
    L.closing("s16", lines, at("s16", "بَارَكَ") - .3, praise=at("s16", "أَحْسَنْتَ"))
    # the sounds of the wood: the plaque that slides and stops, the shutter that closes, the letter that goes behind, the light that comes on
    for q, k in P2[1:]:
        L.sound(q, "sfx/slide", "0.32" if k == "|" else "0.24")
        if k == "|": L.sound(q + .62, "sfx/latch", "0.40")
    for q in (hide2, back3, hide3, h6 - .1): L.sound(q, "sfx/air", "0.30")
    L.sound(at("s01", "مَوْضُوعُنَا") - .2, "sfx/latch", "0.45"); L.sound(t1 + .68, "shut", "0.12")   # the lattice opens; the sukoon reaches the ground
    # ------------------------------------------------------------ 8. light, threads, labels
    def threads(out, t, a, b, k, g=1., wide=30, thick=3.4, **kw): L.ghunna(out, t, a, b, k, g, wide=wide, thick=thick, **kw)
    def breath(out, t, a, b, k, g):
        """the thin breath from the mouth: one pale thread, dotted"""
        if k < .01 or g < .02: return
        u = np.linspace(0, 1, 40) * g; X_ = a[0] + (b[0] - a[0]) * u; Y_ = a[1] + (b[1] - a[1]) * u + 12 * np.sin(u * 9 - t * 3) * np.sin(np.pi * u); q = np.zeros((H, W), F)
        for j in range(0, len(u) - 1, 2): cv2.line(q, (int(X_[j] * 8), int(Y_[j] * 8)), (int(X_[j + 1] * 8), int(Y_[j + 1] * 8)), 1., 7, cv2.LINE_AA, 3)
        L.paint(out, q, CREAM, k)
    g2, g3 = at("s02", "بَقَاءِ"), at("s03", "وَتَبْقَى")
    def behind(out, fg, t):
        if c["s02"] < t <= c["s08"] + 2.5:
            fx, fy = fanxy(); A = (fx - 60, fy + 30)
            threads(out, t, A, (sx + 190, sy - 90), win(t, g2 - .2, at("s03", "فِي") - .6, .4, .4), ez((t - g2 + .2) / 1.4), thick=5); threads(out, t, A, (sx + 190, sy - 90), win(t, g3 - 1.2, c["s03b"] - .1, .4, .3), ez((t - g3 + 1.2) / 1.4), thick=5)
            for ra, rb in ((r3 + 3.97, r3 + 4.78), (r12 + 3.0, r12 + 3.77), (r7 + 1.41, r7 + 2.14)): threads(out, t, A, (540, 330), win(t, ra, rb + .5, .3, .5), ez((t - ra) / .8), thick=5)   # the ghunna, just as long as he holds it
            threads(out, t, (1790, 178), (1500, 178), win(t, at("s03", "وَالْغُنَّةُ") - .5, at("s03", "فَيُعْدَمُ") - .5, .4, .4), ez((t - at("s03", "وَالْغُنَّةُ") + .5) / 1.))
            k6 = win(t, h6 + .9, c["s12"] - .1, .4, .4); threads(out, t, A, (620, 230), k6, ez((t - h6 - .9) / 1.)); threads(out, t, (A[0] + 10, A[1] + 90), (665, 470), k6, ez((t - h6 - .9) / 1.2), wide=26)
            tn, tm = at("s07", "غُنَّةٍ"), at("s07", "وَصُوَيْتٍ"); threads(out, t, A, (540, 330), win(t, tn - .3, c["s07b"] - .1, .4, .3), ez((t - tn + .3) / 1.4)); mx, my = opxy(); breath(out, t, (mx - 190, my + 40), (570, 510), win(t, tm - .2, at("s07", "إِلَّا") - .1, .4, .3), ez((t - tm + .2) / 1.1))
        if c["s08"] < t < c["s09"] + 2:
            ka, kb = at("s08", "مُفَخَّمًا"), at("s08", "وَمُرَقَّقًا"); threads(out, t, (1270, 330), (770, 330), win(t, ka - .1, c["s09"] - .1, .4, .3), ez((t - ka + .1) / 1.4), wide=62, thick=11, wave=13); threads(out, t, (1360 - 30, 830), (830, 830), win(t, kb - .1, c["s09"] - .1, .4, .3), ez((t - kb + .1) / 1.4), wide=17, thick=2.6, wave=9)
        if c["s16"] < t:   # the picture to remember comes back, small, on our house
            k = ez((t - lines[0][1]) / 1.) 
    L.behind.append(lambda out, fg, t: behind(out, fg, t) if t > c["s08"] + 2.5 else None)
    def over(fg, t):
        L.think(fg, "s11", 880, t); L.think(fg, "s15", 880, t)
        k = win(t, at("s03", "الْجُزْءُ") - .1, c["s03b"] - .3, .5, .3); gone = ez((t - at("s03", "فَيُعْدَمُ")) / .6)
        L.say(fg, "body", 1650, 720, k * (1 - .5 * gone), CREAM); L.say(fg, "ghn", 1650, 92, win(t, at("s03", "وَالْغُنَّةُ") - .1, at("s03", "فَيُعْدَمُ") - .3), GOLD); L.say(fg, "stay", 360, 130, win(t, g3 - .1, c["s03b"] - .3, .5, .3), GOLD); L.say(fg, "gone", 1650, 830, win(t, at("s03", "فَيُعْدَمُ") + .3, c["s03b"] - .3, .5, .3), CORAL)
        L.say(fg, "nosh2", 360, 130, win(t, at("s02", "عَارٍ") - .1, at("s03", "فِي") - .5), CREAM)
        e = at("s07", "الْقَافِ") + .6; L.say(fg, "nose", 1650, 230, win(t, at("s07", "غُنَّةٍ"), c["s07b"] - .3, .5, .3), GOLD); L.say(fg, "mouth", 1650, 540, win(t, at("s07", "وَصُوَيْتٍ"), at("s07", "إِلَّا") - .1, .5, .3), CREAM); L.say(fg, "noqk", 1650, 540, win(t, e, c["s07b"] - .3, .5, .3), CREAM)
        L.say(fg, "heavy", 1010, 170, win(t, at("s08", "مُفَخَّمًا"), c["s09"] - .3, .5, .3), GOLD); L.say(fg, "light", 1090, 690, win(t, at("s08", "وَمُرَقَّقًا"), c["s09"] - .3, .5, .3), GOLD)
        L.say(fg, "sad", 690, 555, win(t, at("s16", "أَوَّلًا"), at("s16", "بَارَكَ") - .3)); L.say(fg, "nosh", 760, 500, win(t, t3 + .2, c["s14"] - .2, .5, .3), CREAM)
        t_ = at("s14", "تَطْوِيلُ"); ext = 220 * ez((t - t_) / 1.1) * (1 - ez((t - t_ - 1.9) / .8))
        if ext > 4 and t < c["s15"]:
            u = np.linspace(0, 1, 60)
            for j in range(3): xx = 850 - ext * u; yy = KY[1] + (j - 1) * 13 * (1 - .3 * u) + 7 * np.sin(u * 5 - t * 3.2 + j * .9); cv2.fillPoly(fg, [ribbon((xx, yy), 5.5 * np.sin(np.pi * np.clip(u, .03, .97)) ** .5 + .3)], tuple(float(v) for v in CORAL) + (1.,), cv2.LINE_AA, 3)
        # the mark of the sukoon falls off the noon; the shadda comes near the next letter and does not stay
        if c["s13"] + 2.2 < t < t3 - .4: a_, x_, y_ = mark("نۡ", 420, 1120, 300); u = cl((t - t1 + .1) / .8); y_ += (930 - y_) * u * u; k_ = win(t, c["s13"] + 2.2, t3 - .9, .4, .5); q_ = ez((t - t1) / .5); E.put(fg, np.dstack([a_[..., None] * (GOLD * (1 - q_) + CREAM * q_) * k_, a_ * k_]), x_ - 150 * u, y_)
        # 92:3, 17:33: the noon and the next letter are one body, the arc of the engine (centre to centre, 34 px) becomes a "V": here from the edge of one to the edge of the other, less deep
        for V in (V10, V3):
            (ia, q0, q1), (ib, *_) = V.fc[:2]
            if not q0 < t < V.end + .5: continue
            m = V.parts()[1]; L0 = V.x - m["w"] / 2; x0, x1 = (L0 + np.where(E.tp(i)[0].max(0) > .4)[0][k] / 2 for i, k in ((ia, -1), (ib, 0))); o = 1 - ez((t - V.end) / .45); p = np.linspace(0, ez((t - q0) / (q1 - q0)), 60); xx = x0 + 6 + (x1 - x0 - 12) * p; yy = V.ink() + 54 + 34 * np.sin(p * np.pi) ** .8; col = tuple(float(v) * o for v in MINT) + (o,)
            cv2.polylines(fg, [(np.stack([xx, yy], 1) * 8).astype(np.int32)], False, col, 7, cv2.LINE_AA, 3); cv2.circle(fg, (int(xx[-1]), int(yy[-1])), int(10 + 3 * np.sin(t * 14)), col, -1, cv2.LINE_AA)
        ts = at("s02", "عَارٍ")
        if ts - .5 < t < ts + 2.2: a_, x_, y_ = mark("صّ", 430, sx, sy); k_ = win(t, ts - .4, ts + 1.1, .5, .7) * .9; E.put(fg, np.dstack([a_[..., None] * CORAL * k_, a_ * k_]), x_, y_ - 50 * (1 - ez((t - ts + .4) / .6)))
        for i in range(4): L.say(fg, f"d{i}", 1560 - LN[i] - 130 - (ext if i == 1 else 0), KY[i] - 6, win(t, t14 + .3 + .2 * i, c["s15"] - .3, .5, .3), GOLD if i == 1 else CREAM * .8)
    L.over.append(over)
    for k_, h_, z in (("body", "الْجُزْءُ اللِّسَانِيُّ", 86), ("ghn", "الْغُنَّةُ", 92), ("stay", "الْغُنَّةُ بَاقِيَةٌ", 92), ("gone", "مَعْدُومٌ", 92), ("nosh2", "بِلَا تَشْدِيدٍ", 92), ("noqk", "لَا صُوَيْتَ عِنْدَ<br>الْقَافِ وَالْكَافِ", 80)): L.label(k_, h_, z)
    L.boxes += [(c["s02"], c["s08"], 60, 60, 720, 640), (t14, c["s15"] - .3, 260, 60, 1560, 540), (c["s07"], c["s08"], 1400, 100, 1900, 680)]
    # ------------------------------------------------------------ 9. in front of the letters: the wood hides what goes behind it; the dark room of the beginning
    go = at("s01", "مَوْضُوعُنَا") - .2
    def lattice():
        c_ = MA.Cv(1920, 1080); R = 300; ok = lambda x, y: math.hypot(x - 960, y - 420) > R + 6; MA.spindles(c_, -30, -30, 1950, 1140, 90, 23, 12, ok); t = np.linspace(0, 2 * np.pi, 90); ring = lambda r: np.stack([960 + r * np.cos(t), 420 + r * np.sin(t)], 1); c_.poly(ring(R + 34), MA.EDGE); c_.poly(ring(R + 30), MA.WOOD); c_.poly(ring(R + 6), MA.DARK); c_.poly(MA.star(960, 420, R + 2, .80, 8), None); a = c_.out(); a[..., :3] *= F((.42, .42, .40)); return a
    def front(out, t):
        base_front(out, t)
        if D - .6 < t < go + 2.2:   # the lattice comes with the night of the lesson, after the map
            a = get("lattice", lattice); z = 1 + 5.5 * ez((t - go) / 2.) ** 1.5; q = cv2.warpAffine(a, F([[z, 0, 960 * (1 - z)], [0, z, 420 * (1 - z)]]), (W, H)); q = cv2.GaussianBlur(q, (0, 0), .01 + (z - 1) * 2) if z > 1.05 else q; k = (1 - ez((t - go - 1.4) / .7)) * ez((t - D + .6) / .6); out[:] = out * (1 - q[..., 3:] * k) + q[..., :3] * k
        if c["s02"] + 2.5 < t <= c["s08"] + 2.5:   # the wood again, over what goes behind it; then the light that comes out of it
            dx, h = off("city2", t)
            if abs(dx) < W + 300: draw_window(out, main(), AX + dx, AY + h, t, P2, 0, over=True)
            behind(out, None, t)
    WL.front = front
    # ------------------------------------------------------------ 10. calm ground behind the words
    L.quiet(at("s09", "سُورَةِ") - .3, c["s11"], VX, 330, 640, 230, .35)
    return L
