"""The places of the lessons (city, garden, lake, sea, hall) as one world under one camera, for any route.
Land places lie side by side on the x axis; the sea is under a lake; the hall is above everything.
What stands in a place is in DRESS: a lesson can change it (route option dress=) without touching this file."""
import cv2, math, numpy as np, world as WD, focus as FO
F = np.float32; ez = WD.ez; W, H = WD.W, WD.H; SEA_Y, HALL_H = 1050., 1500.
# (sheet, element, x on the screen when the camera is in the middle of the place, height[, "f" = mirrored]); gap = halfway to the next land place
# front items: (sheet, element, x, height, y of the foot[, "f"])
DRESS = {
 "city": dict(far=[("city0", 1, 1240, 230), ("city0", 2, 540, 300), ("city0", 3, 260, 170), ("city0", 3, 1650, 180), ("trees0", 0, 1010, 170), ("trees0", 0, 900, 130), ("trees0", 5, 480, 170)],
              mid=[("city0", 0, 330, 380), ("city0", 4, 1620, 300), ("city0", 3, 1190, 220), ("trees", 2, 760, 260), ("trees", 1, 1400, 220)],
              near=[("trees", 2, 90, 400), ("trees0", 4, 520, 130), ("trees0", 4, 1330, 110), ("trees0", 0, 1790, 400)],
              front=[("trees", 2, -40, 1150, 1230), ("trees", 4, 2350, 500, 1190)], gap=[("trees", 4, 1500, 480, 1160)]),
 "garden": dict(far=[("city", 5, 1500, 190), ("trees", 0, 1250, 190), ("trees", 1, 1100, 160)],
                mid=[("trees", 3, 260, 400), ("trees", 0, 560, 380), ("city", 5, 1450, 330), ("trees", 0, 1240, 330), ("trees", 1, 1800, 360)],
                near=[("trees", 1, 60, 560), ("trees", 4, 480, 170), ("trees", 3, 1700, 470), ("trees", 4, 1330, 150), ("lake", 4, 1050, 80), ("garden", 0, 1290, 300), ("garden", 2, 620, 190), ("garden", 4, 330, 330), ("garden", 2, 1560, 170), ("garden", 3, 860, 130)],
                front=[("trees", 1, 2080, 900, 1330)], gap=[("trees", 4, 900, 520, 1180, "f")]),
 "lake": dict(far=[("trees", 0, 1050, 170), ("trees", 0, 1120, 220), ("trees", 5, 1290, 190), ("trees", 1, 1880, 180)],
              mid=[("city", 5, 1590, 360), ("trees", 5, 1820, 320), ("trees", 4, 1330, 120)], near=[],
              front=[("lake", 1, 60, 640, 1190), ("lake", 1, 1880, 520, 1180, "f")], gap=[]),
 "sea": dict(far=[("sea", 3, 420, 120), ("sea", 3, 1500, 150), ("sea", 0, 300, 260), ("sea", 2, 700, 330), ("sea", 0, 1010, 200), ("sea", 2, 1700, 380)],
             mid=[("sea", 1, 120, 330), ("sea", 0, 1690, 390), ("sea", 3, 620, 170), ("sea", 3, 1180, 150)],
             near=[("sea", 3, 1800, 150), ("sea", 0, 250, 330), ("sea", 4, 640, 150), ("sea", 2, 1850, 520), ("sea", 3, 1450, 170)],
             front=[("sea", 2, 60, 760, 1200), ("sea", 0, 1960, 520, 1270, "f"), ("sea", 2, 1760, 420, 1200)]),
 "hall": dict(lanterns=[(170, 250, .62), (1700, 230, .62), (1180, 150, .5)])}
# the hour of the night: sky = brightness of the sky, glow = light behind the hills, moon = where that light is highest, stars, clouds
HOURS = {"night": dict(sky=1., glow=1., stars=1., clouds=1.), "deep": dict(sky=.80, glow=.45, stars=1.35, clouds=.8), "dusk": dict(sky=1.10, glow=1.55, stars=.55, clouds=1.), "dawn": dict(sky=1.22, glow=1.9, stars=.25, clouds=1.1)}
LAND = ("city", "garden", "lake")

class Cam(WD.World):
    """at(t) -> x, y, h: sideways, down into the water, up into the hall. After `rest` the slow drift nearly stops"""
    rest, slow = 60., 1.5
    def at(s, t): x, y, h = super().at(t); return x - (s.v - s.slow) * max(0, t - s.rest), y, h

class Places:
    def __init__(s, E, stage, drift=10., rest=60.): s.E, s.L, s.way, s.stops, s.drift, s.rest = E, stage, [], [], drift, rest; s.hours = []; s._new()
    def _new(s): s.cam = Cam(s.E, s.way, s.drift); s.cam.rest = s.rest
    def route(s, items):
        """items: (name, t0, options). The first one is where the lesson opens (t0 = 0).
        options: kind (default: the name without a final number), d (seconds of the move, 2.4), dx (how far, 2500 between two land places, 0 up/down),
        anchor (seconds after t0 when the camera is in the middle, 3.3), arc (dx, dy: which way the letters bend while travelling), dress (changes to DRESS), hour,
        off (coming back: how far from the first visit), goal (exact camera x)"""
        s.way, s.stops, s.hours = [], [], []; s._new(); first, cy, h, s.first, s.moves = True, 0., 0., {}, []; prev = None   # calling route() again starts afresh
        for name, t0, *o in items:
            o = dict(o[0]) if o else {}; kind = o.get("kind", name.rstrip("0123456789")); ny, nh = (SEA_Y if kind == "sea" else cy if kind == "hall" else 0.), (HALL_H if kind == "hall" else 0.); d = o.get("d", 2.4)
            back = name in s.first
            if kind == "sea" and not back: assert any(q["kind"] == "lake" for q in s.stops), "the sea is under a lake: visit a lake before it"
            if first: dx = 0.
            elif back or "goal" in o: dx = o.get("goal", s.first.get(name, {}).get("x", 0) + o.get("off", 0.)) - s.cam.at(t0 + 4)[0]
            elif kind == "sea": lk = [q for q in s.stops if q["kind"] == "lake"][-1]; dx = o.get("dx", lk["x"] - s.cam.at(t0 + 3)[0] if prev != "lake" else 0.)
            else: dx = o.get("dx", 300. if kind == "hall" else 2500.)
            if not first: s.way.append((t0, d, dx, ny - cy, nh - h)); s._new(); arc = o.get("arc", (0, 1) if ny > cy or nh < h else (0, -1) if ny < cy or nh > h else (1 if dx > 0 else -1, 0)); s.moves.append((t0, o.get("cd", d), name, arc))
            else: s.moves.append((0, 0, name, (0, 0)))
            st = dict(name=name, kind=kind, t0=t0, d=0 if first else d, x=s.cam.at(t0 + o.get("anchor", 3.3))[0], back=back, dress={**DRESS[kind], **o.get("dress", {})}); s.stops.append(st)
            if not back: s.first[name] = st
            if "hour" in o or first: s.hours.append((t0, d, HOURS[o.get("hour", "night")] if isinstance(o.get("hour", "night"), str) else {**HOURS["night"], **o["hour"]}))
            cy, h, first, prev = ny, nh, False, kind
        V = [q for q in s.stops if not q["back"]]; land = sorted([q for q in V if q["kind"] in LAND], key=lambda q: q["x"]); sea = [q for q in V if q["kind"] == "sea"]
        ar = lambda sp, Q, k: [(n, i, q["x"] * sp + x, hh, *f) for q in Q for n, i, x, hh, *f in q["dress"].get(k, [])]
        s.FARL, s.MIDL, s.NEARL = ar(.22, land, "far"), ar(.5, land, "mid"), ar(.85, land, "near"); s.SF, s.SM, s.SN = ar(.35, sea, "far"), ar(.6, sea, "mid"), ar(.85, sea, "near")
        s.FL = [(n, i, q["x"] * 1.9 + x, hh, yb, *f) for q in land for n, i, x, hh, yb, *f in q["dress"].get("front", [])] + [(n, i, (a["x"] + b["x"]) / 2 * 1.9 + x, hh, yb, *f) for a, b in zip(land, land[1:]) for n, i, x, hh, yb, *f in a["dress"].get("gap", [])]
        s.SFL = [(n, i, q["x"] * 1.9 + x, hh, SEA_Y * 1.5 + yb, *f) for q in sea for n, i, x, hh, yb, *f in q["dress"].get("front", [])]
        s.lakes = [q for q in land if q["kind"] == "lake"]; assert len(s.lakes) < 2, "one lake for each lesson (it reaches to the right for ever): put it last among the land places"
        assert not s.lakes or land[-1] is s.lakes[0], "the lake must be the last land place: its water goes on to the right"
        s.xsea = sea[0]["x"] if sea else 0.; hl = [q for q in V if q["kind"] == "hall"]; s.xhall = hl[0]["x"] if hl else 0.; s.lanterns = hl[0]["dress"]["lanterns"] if hl else []
        s.dives = [(q["t0"], q["d"] , 1 if q["kind"] == "sea" else -1) for p, q in zip(s.stops, s.stops[1:]) if (p["kind"] == "sea") != (q["kind"] == "sea")]
        return s
    def hour(s, t):
        v = dict(s.hours[0][2])
        for t0, d, q in s.hours[1:]:
            k = ez((t - t0) / d)
            for j in v: v[j] += (q[j] - v[j]) * k
        return v
    def visible(s, name, t):
        """the stop on the screen now, or moving in or out"""
        return any(q["name"] == name and q["t0"] - .1 < t < (n["t0"] + n["d"] if n else 1e9) for q, n in zip(s.stops, s.stops[1:] + [None]))
    def spot(s, name, x, y, sp=.85):
        """a point fixed in a place: t -> its x, y on the screen. sp .85 = with the nearest hill (things that lie there), .5 middle, .22 far"""
        q = s.first[name]; k = q["kind"]
        def f(t):
            cx, cy, h = s.cam.at(t)
            if k == "hall": return x, y - (HALL_H - h)
            return x + (q["x"] - cx) * (.6 if k == "sea" and sp == .5 else sp), y + (SEA_Y if k == "sea" else 0.) - cy + h if k == "sea" else y + (h - cy) * sp
        return f

    # ------------------------------------------------------------ pictures
    def lantern(s, out, x, y, k, t):
        an = .05 * math.sin(t * 1.3 + x * .01); X_ = x + 260 * k * an
        WD.lit_(out, np.exp(-((WD.X[None] - X_) ** 2 + (WD.Y - y) ** 2) / (150 * k) ** 2) * .5 * (.94 + .06 * math.sin(t * 3 + x)))
        s_ = WD.tint(s.E, "hall", 2, int(520 * k), WD.COL, .0); WD.put(out, s_, X_ - s_.shape[1] / 2, y + 95 * k - s_.shape[0])
    def hall(s, out, cx, t):
        out[:] = WD.WALL * (1.06 - .30 * WD.Y[..., None] / H); xx = WD.X
        def arches(sp, w, top, base, per, off=0.):
            u = (xx + (cx - s.xhall) * sp + off) % per - per / 2; d = np.abs(u) / w; y = np.where(d < 1, top + (base - top) * .46 * (1 - np.sqrt(np.clip(1 - d ** 1.7, 0, 1))) - 34 * np.clip(1 - d * 4, 0, 1) ** 1.5, 5000.); m = np.clip(WD.Y - y[None] + .5, 0, 1) * (WD.Y < base); rim = np.clip(1.6 - np.abs(WD.Y - y[None] - 3) / 3.2, 0, 1) * (WD.Y < base); return m[..., None], rim[..., None], u
        m, rim, u = arches(.25, 105, 330, 800, 330); g = np.exp(-((WD.Y - 800) / 260) ** 2)[..., None]; out[:] = out * (1 - m) + (WD.OPEN + g * F((.02, .11, .22))) * m; out += rim * F((.10, .34, .50))
        m, rim, u = arches(.55, 420, 90, 860, 980, 60.); frame = 1 - m; k = (WD.Y < 860)[..., None] * frame; light = np.clip(1.4 - np.abs(np.abs(u) - 440) / 7, 0, 1)[None, :, None]; out[:] = out * (1 - k) + WD.COL * (1.25 - .35 * WD.Y[..., None] / H + .5 * light) * k; out += rim * F((.12, .44, .66))
        fl = np.clip(WD.Y - 858, 0, 1)[..., None]; f = np.maximum(WD.Y - 858, 0) / 222; stripe = np.clip(1.5 - np.abs(((f * 5.) ** .75) % 1 - .5) * 60 * np.maximum(f, .08), 0, 1); out[:] = out * (1 - fl) + (WD.FLOOR * (1.35 - .5 * np.clip(f, 0, 1))[..., None] + stripe[..., None] * F((.05, .14, .17))) * fl
        for x, y, k in s.lanterns: s.lantern(out, (x - (cx - s.xhall) * .55), y, k, t)
    def clouds(s, out, cx, cy, t, amount):
        for i, (x, y, w) in enumerate(((180, 250, 1.), (760, 150, .7), (1420, 300, 1.2), (2050, 190, .8), (2600, 270, 1.))):   # small flat clouds
            X_ = (x - cx * .10 - t * 5) % 2900 - 400; vis = s.L.calm(t, X_ - 40 * w, y - 34 * w - cy * .12, X_ + 200 * w, y + 32 * w - cy * .12) * min(1., amount)
            if vis < .01: continue
            if s.L.PROBE is not None and vis > .15: s.L.PROBE.append(("box", "cloud", (X_ - 40 * w, y - 32 * w - cy * .12, X_ + 200 * w, y + 30 * w - cy * .12)))
            sky = out.copy() if vis < 1 else None
            for dx, dy, L_ in ((0, 0, 190), (46, -22, 110), (-30, 20, 120)): cv2.line(out, (int((X_ + dx * w) * 8), int((y + dy * w - cy * .12) * 8)), (int((X_ + (dx + L_) * w) * 8), int((y + dy * w - cy * .12) * 8)), tuple(float(v) for v in WD.HALO[2] * (1.12 if dy < 0 else .98)), int(20 * w), cv2.LINE_AA, 3)
            if sky is not None: out[:] = sky * (1 - vis) + out * vis
    def background(s, t):
        L = s.L; WL = s.cam; cx, cy, h = WL.at(t); RB = L.focus.far(t); hr = s.hour(t); out = np.empty((H, W, 3), F); g = WD.Y / H; out[:] = (WD.SKY * (.62 + .62 * g)[..., None]) * hr["sky"]
        ly = cy - h   # going up into the hall the land goes down
        if cy < 1000 and h < 1300:
            mx = 960 - cx * .03
            WD.lit_(out, (.36 * np.exp(-((WD.X[None] - mx) / 760) ** 2 - ((WD.Y - 770 + ly * .22) / 250) ** 2) + .42 * np.exp(-((WD.X[None] - mx) / 300) ** 2 - ((WD.Y - 770 + ly * .22) / 110) ** 2)) * hr["glow"])   # the glow behind the hills
            for x, y, z, ph, q in WL.st: a = (.35 + .65 * (.5 + .5 * math.sin(t * (1 + q) + ph * 6.3))) * hr["stars"]; WD.disc(out, (x * 2100 - cx * .04) % 2000 - 40, y * 700 - ly * .1, 1.2 + 1.8 * z * z, WD.CREAM, min(a, 1.))
            s.clouds(out, cx, ly, t, hr["clouds"])
            WL.layer(out, cx, ly, .22, 765, 40, 1., WD.FAR, s.FARL, .55, t); y_ = 800 - ly * .22; g = np.exp(-((WD.Y - y_ - 40) / 70) ** 2)[..., None] * .22; out[:] = out * (1 - g) + (WD.HALO[2] * .7 + WD.AMB * .3) * g; out[:] = FO.lens(out, 0)
            WL.layer(out, cx, ly, .5, 860, 36, 2.6, WD.MID, s.MIDL, .22, t)
            WL.layer(out, cx, ly, .85, 965, 30, 4.2, WD.NEAR, s.NEARL, .05, t)
        if s.lakes: s.water(out, t, cx, cy, h, RB)
        if h > 0:
            yb = min(742 - cy, -308) + h; n = int(max(0, min(H, yb)))
            if n > 0: A = np.empty((H, W, 3), F); s.hall(A, cx, t); sft = int(HALL_H - h); q = np.clip(np.arange(H) + sft, 0, H - 1); Bh = A[q]; Bh[np.arange(H) + sft >= H] = WD.FLOOR * .8; m = np.clip(yb - WD.Y, 0, 1)[..., None]; out = out * (1 - m) + Bh * m
        FO.lights(out, cx, cy - h, t, RB, WD.GOLD, .7, slice(0, 26), 1., .25 + .75 * ez(RB / 6)); return out
    def water(s, out, t, cx, cy, h, RB):
        crest = 2700 - 1.4 * (cx - s.lakes[0]["x"] + 2564); sea = ez((1500 - crest) / 1900); yw = 742 - cy; WL = s.cam   # the lake comes in from the right with the camera
        if crest >= W + 760 or h >= HALL_H: return
        u = WD.X + cx * .85; y = yw + 7 * np.sin(u / 95 + t * 1.6) + 5 * np.sin(u / 41 - t * 2.1) + 3000 * (WD.X < crest) + h
        for j, c_ in enumerate(WD.SEA): WD.fill(out, y + j * (150 + cy * .16) + (14 * np.sin(u / 160 + j * 2 + t * .7) if j else 0), c_, 0. if j else 1.)
        cv2.polylines(out, [(np.stack([WD.X, y + 5], 1) * 8).astype(np.int32)], False, tuple(float(v) for v in WD.FOAM), 7, cv2.LINE_AA, 3)
        if crest > -760:   # the bank: the meadow rises gently, then goes down into the water
            d = WD.X - crest; bk = np.where(d < 0, 1015 - 318 * (.5 + .5 * np.cos(np.pi * np.clip(d / 800, -1, 0))) ** 1.15, 697 + 420 * (.5 - .5 * np.cos(np.pi * np.clip(d / 760, 0, 1)))) + 5 * np.sin((WD.X + cx * 1.4) / 90) - cy + h
            for n_, i_, dx_, h_ in (("garden", 3, -330, 120), ("lake", 1, 250, 250), ("garden", 2, -120, 120), ("lake", 1, 60, 170)): q_ = WD.tint(s.E, n_, i_, h_, WD.NEAR, .05); k_ = float(np.interp(crest + dx_, WD.X, bk)); WD.put(out, q_, crest + dx_ - q_.shape[1] / 2, k_ - q_.shape[0] + 12)
            WD.fill(out, bk, WD.NEAR)
        if cy < 700:   # light of the moon on the water
            for j in range(9):
                w_ = (150 - j * 12) * (1 + .15 * math.sin(t * 2 + j)); y_ = int(yw + 34 + j * 26 + h); q = 960 + 30 * math.sin(t * .9 + j * 1.7); o = (1 - ez(cy / 700)) * sea * .30
                if 0 < y_ < H - 6: out[y_:y_ + 5, int(q - w_):int(q + w_)] = out[y_:y_ + 5, int(q - w_):int(q + w_)] * (1 - o) + WD.GOLD * o
        if cy <= 5: return
        for j in range(5):   # shafts of light
            a = .10 * ez((cy - 500) / 500) * (.7 + .3 * math.sin(t * .8 + j * 2)); x = 200 + j * 420 - (cx - s.xsea) * .1; p = np.array([[x, yw + h], [x + 130, yw + h], [x - 60, 1100], [x - 330, 1100]]); L_ = np.zeros((H // 4, W // 4), F); cv2.fillPoly(L_, [(p / 4 * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); L_ *= np.clip(1 - np.arange(H // 4, dtype=F) / 215, 0, 1)[:, None]; out += cv2.resize(L_, (W, H))[..., None] * a * F((.35, .75, .90))
        dy = SEA_Y - cy
        for sp, b, a, sd, col, items, air in ((.35, 800, 40, 1.5, WD.SEAF, s.SF, .45), (.6, 890, 34, 3.1, WD.SEAM, s.SM, .15), (.85, 985, 26, 5.3, WD.SAND, s.SN, .0)): WL.layer(out, cx, -(dy + h), sp, b + (dy + h) * (1 - sp), a, sd, col, items, air, t); out[:] = FO.lens(out, RB if sp < .5 else 0)
        t_in = s.dives[0][0] if s.dives else 0.; fl = s.L.fish_flee; up = s.L.fish_high_after
        for j, (i, x, y_, v, h_) in enumerate(((5, 200, 78, 60, 58), (6, 900, 735, -46, 66), (5, 1500, 112, 52, 46), (5, 60, 122, 60, 44))): q = WD.tint(s.E, "sea", i, h_, WD.SEAF, .1, 0, v < 0); WD.put(out, q, (x + v * (t - t_in) + (1 if v > 0 else -1) * 190 * ez((t - fl) / .9)) % 2300 - 200, y_ - 80 * (t > up and y_ < 200) + 12 * math.sin(t * 1.4 + j) + dy + h)
    def front(s, out, t):
        cx, cy, h = s.cam.at(t); ly = np.zeros((H, W, 4), F); c_, d_ = s.cam.at(t - .02), s.cam.at(t + .02)
        if cy < 900: s.cam.front(ly, cx, cy - h if cy < 1 else cy, s.FL, t)
        if cy > 200 and h < 900: s.cam.front(ly, cx, cy - h, s.SFL, t)
        ly = FO.smear(ly, (d_[0] - c_[0]) * 1.9 * .75, ((d_[1] - d_[2]) - (c_[1] - c_[2])) * 1.5 * .75); out *= 1 - ly[..., 3:]; out += ly[..., :3]   # near things: always soft, streaked while the camera moves
        if h < 1200: FO.drift(out, s.cam.at, t, cy > 560, s.L.calm)
        for t0, d, down in s.dives:   # a rush of bubbles through the surface
            if t0 < t < t0 + d:
                p = ez((t - t0) / d); G = 4 * p * (1 - p)
                for x, y, z, ph, q in s.cam.st[:64]: R_ = 6 + 50 * q ** 3 * (1 + z); X_ = x * W + 26 * math.sin(t * 6 + ph * 6); Y_ = (y * 1.9 + .9 - 2.3 * p) * H if down > 0 else (y * 1.9 - .9 + 1.8 * p) * H; s.L.bubble(out, X_, Y_, R_, R_, G * .8)
