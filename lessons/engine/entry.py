"""The entrance of a lesson (owner, 2026-12-25): one really goes in, it is not a picture that is zoomed. One flight without a cut:
the sea from high up, the light comes to the island of the unit -> its small islands come out of the mist in front of it, one for each lesson, with the object of the lesson
-> the light goes on the stones to the small island of this lesson -> down to the water: what is behind goes out under us, the horizon and the first place of the lesson come from above, near plants pass at the sides.
    from entry import entry
    D = entry(L, E, 1, 0, [("u1pen", box, 330), ...], arrive)      # unit, lesson (0 = the first), the objects of all its lessons (picture of engine/img, box in it, width)
    arrive(o, t, u) draws the first place of the lesson; u 0..1 = how near we are (1 = exactly as the lesson shows it at that second; 0 = the near things are still closer to the middle)
The rest is as in opening.py (light, moon, sounds)."""
import cv2, math, numpy as np, world as WD
F = np.float32; W, H = WD.W, WD.H; ez = WD.ez; cl = lambda x: min(1., max(0., x))
from opening import LETTERS
def entry(L, E, island, lesson, objects, arrive, moon=(960, 330), t0=.35, fall=1.0, near=None, style="stones", heart=56, spaced=False):
    """near(o, t, v) = things that pass very near while we go down, v 0..1; heart = radius of the light at the end: as large as the heart of the shape it becomes, or two shapes are seen one over the other (owner, 2026-12-25)"""
    if style == "map": t0, fall = .95, 1.1   # all the big islands are seen first (owner, 2026-12-25): the light goes from the island before to the island of the unit
    ids = {k: L.job(h, 300) for k, h in LETTERS.items()}; C, box = {}, []; step = .95; dn = 2.6
    hit = dict(stones=t0 + fall, map=t0 + fall, boat=1.5, clouds=2.0, moon=2.3, ink=1.9)[style]; tm = hit + dict(stones=1.5, map=1.35, boat=.3, clouds=1.0, moon=1.0, ink=.8)[style]; ts = tm + (1.5 if style in ("ink", "map") else .9); tg = ts + step * (lesson + 1) + .5; tb = 4.3 + .8 * lesson   # hit = the island wakes, tm = the mist opens, ts = the light goes on, tg = down, tb = the boat arrives
    if style == "boat": tg = tb + .35
    to = hit + 1.7   # the little clouds open
    cont = style == "map" and lesson > 0; tc = ts   # a unit already begun (owner, 2026-12-25): its island and the small islands already seen are lit from the first second; the light waits on the last of them and goes on the stones to the next. Same length for every lesson
    if cont: ts, step = tm + 1.5 + .6, 1.3; tg = ts + step + .5
    d = tg + dn
    n = len(objects); K = .62 if n <= 3 else .40 if spaced else .5; SP = 1760. if spaced else 1040.   # spaced (owner, 2026-12-26): smaller islands, farther apart, so that the stones between them are SEEN; with six in 1040 they touch and hide the stones, while the steps are heard
    def T(k, h=None):
        if (k, h) not in C:
            a = E.tp(ids[k])[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0] if h else .5; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); C[k, h] = np.dstack([a[..., None] * E.CREAM, a]).astype(F)
        return C[k, h]
    def start():
        import islands as I, unit as UN; from painted import Painted
        M = Painted(E, T); U = UN.Unit.__new__(UN.Unit); U.M, U.T, U.E, U.n, U.k = M, T, E, n, K; ix, iy, k = I.POS[island]
        A = np.linspace(0, 1, n) if n > 1 else [0.]; U.pos = [(ix + 520 + (SP - 1040) * .1 - SP * a, iy + 715 + 95 * math.sin(math.pi * a)) for a in A]; U.base = [[U.islet(j, q) for q in (0, 1)] for j in range(n)]
        def way(a, b, bend, ra, rb): a, b = F(a), F(b); v = b - a; e = lambda q: 1 / math.hypot(q[0] / (UN.rx * K), q[1] / (UN.ry * K)); v = v / np.hypot(*v); p = a + v * ((e(v) if ra else 0) + 26) + (0, 16); q = b - v * (e(v) + 26) + (0, 16); l = np.hypot(*(q - p)); m = max(2, int(l / 62)); u = ((np.arange(m) + .5) / m)[:, None]; return p + (q - p) * u + F(bend) * np.sin(np.pi * u)
        front = (ix + 250 * k, iy + (I.RY * .82 + I.DEEP) * k); U.roads = [way(front, U.pos[0], (34, 0), 0, 1)] + [way(U.pos[j], U.pos[j + 1], (0, 30), 1, 1) for j in range(n - 1)]; box.append((I, UN, M, U)); return box[0]
    def boat(t, I, U):
        px, py = U.pos[lesson]; e = cl(t / tb); e = e + .16 * math.sin(math.pi * e) * e; e = min(1., e) if t < tb else 1.; x0, y0 = I.POS[island][0] + 1330, I.POS[island][1] + 640; x1, y1 = px + 285, py + 84; return x0 + (x1 - x0) * e, y0 + (y1 - y0) * e + 26 * math.sin(math.pi * e) + 4 * math.sin(t * 1.4)
    SPOT = (300, 575)   # moon: where it is reflected, from the middle of the island
    def cam(t, I, U):
        x, y, _ = I.POS[island]; px, py = U.pos[lesson]; my = y + 385; a = (2550 + (x - 2550) * .03, 1410 + (y - 1410) * .03, .352)
        def go(a, b, e): z = math.exp(math.log(a[2]) * (1 - e) + math.log(b[2]) * e); w = e if abs(math.log(b[2] / a[2])) < .05 else (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2]); return a[0] * (1 - w) + b[0] * w, a[1] * (1 - w) + b[1] * w, z
        last = (px, py - 70, 2.1)
        if style == "boat": bx, by = boat(t, I, U); return go((bx - 230, by - 215, .92 + .03 * t), last, ez((t - tb + 1.7) / 2.6))
        if style == "clouds": c = go((x + 90, my - 190, .46), (x, my, .78), 1 - (1 - cl(t / 3.3)) ** 2.2)
        elif style == "moon": c = go((x + SPOT[0], y + SPOT[1], 3.1 + .05 * t), (x, my, .78), ez((t - 1.0) / 2.5))
        elif style == "map": c = go((2550 + (x - 2550) * .03 * t / 2, 1410, .352 + .006 * min(t, 3.)), (x, y + 262, .655 + .008 * max(0., t - hit - 1.6)), ez((t - hit + .1) / 2.2))
        elif style == "ink": c = go((x + SPOT[0], y + SPOT[1], 3.1 + .05 * t), (x, y + 262, .655 + .008 * max(0., t - 2.4)), ez((t - .95) / 2.05))   # from the water up: the whole island of the unit with all its small islands
        else: c = go(a, (x, my, .78), ez((t - hit + .25) / 2.5))
        c = go(c, last, ez((t - tc - .25) / (tg + .7 - tc))); return c   # it never stands still: the second way begins before the first is felt to stop
    def islets(o, c, t, I, UN, M, U):
        X = lambda x: W / 2 + (x - c[0]) * c[2]; Y = lambda y: H / 2 + (y - c[1]) * c[2]; z = c[2]; g = (t - ts) / step if style != "boat" else lesson + .7 + (t - tb + .25) / .5 if t > tb - .25 else 0.   # how far the light has gone: 0 = leaves the island, j+1 = has reached the small island j
        if cont: g = lesson + max(0., t - ts) / step
        show = 1. if cont else ez((t - tm + .5) / .7); st = [cv2.resize(a, None, fx=52 * z / 64, fy=52 * z / 64, interpolation=cv2.INTER_AREA) for a in M.st]
        if show < .01: return
        lay = np.zeros((H, W, 4), F); light = None
        for j, r in enumerate(U.roads):
            k_ = len(r) + 1. if cont and j < lesson else cl((g - j) / .86) * len(r) * (j <= lesson and style != "boat")
            for i, (x, y) in enumerate(r):
                x_, y_ = X(x), Y(y + 3 * math.sin(t * 1.3 + i)); 
                if not (-80 < x_ < W + 80 and -80 < y_ < H + 80): continue
                on = ez((k_ - i) / .5); u = (t * .3 + i * .37) % 1; rr = 25 * z; I.ring(o, x_, y_ + 8 * z, rr * (1.1 + .6 * u), rr * (1.1 + .6 * u) * I.Q, I.FOAM, .3 * (1 - u) * show, max(1, int(3 * z))); a = (st[0] * (1 - on) + cv2.resize(st[1], st[0].shape[1::-1]) * on).astype(F) * show; WD.put(o, a, x_ - a.shape[1] / 2, y_ - a.shape[0] * .38); on > .02 and I.glow(o, x_, y_, 70 * z, WD.GOLD, .32 * on)
            if 0 < k_ < len(r): q = np.array([[X(x), Y(y)] for x, y in r]); v = max(0., k_ - .5); i = min(int(v), len(r) - 1); b = min(i + 1, len(r) - 1); f = v - i; light = q[i] * (1 - f) + q[b] * f - (0, 34 * z * math.sin(math.pi * (f % 1)) + 10 * z)
        for j in np.argsort([p[1] for p in U.pos]):
            x, y = U.pos[j]; y += 4 * math.sin(t * .8 + j); q = K * z; on = 1. if cont and j < lesson else ez((g - j - .86) / .3) if j <= lesson else 0.; X_, Y_ = X(x), Y(y); N = UN.N
            if not (-N * q < X_ < W + N * q and -N * q < Y_ < H + N * q): continue
            for r_ in range(2): v_ = (t * .18 + r_ / 2 + j * .2) % 1; I.ring(o, X_, Y_ + UN.dp * q, (UN.rx + 8 + 46 * v_) * q, (UN.ry + 6 + 30 * v_) * q, I.FOAM, .3 * (1 - v_) * show, max(1, int(3 * z)))
            on > .01 and I.glow(o, X_, Y_ - 70 * q, 430 * q, WD.GOLD, .34 * on); key = (j, on > .99)
            if key not in C or 0 < on < 1:   # the picture of the small island: grey-green in the mist, full of colour with the light
                nm, bx, w = objects[j]; ob = np.zeros((N, N, 4), F); UN.shade(ob, 0, 40, 190, 34); a = UN.pic(E, nm, bx, w); UN.at(ob, a, UN.CX - w / 2, UN.CY + 72 - a.shape[0]); g_ = ob[..., :3] @ F((.2, .6, .2)); f = np.stack([g_ * .50, g_ * .60, g_ * .42], 2) + F((.13, .16, .05)) * ob[..., 3:]; ob = np.dstack([ob[..., :3] * on + f * (1 - on), ob[..., 3]]); im = U.base[j][0] * (1 - on) + U.base[j][1] * on; C[key] = (im * (1 - ob[..., 3:]) + ob).astype(F)
            im = C[key]; hop = 1 + .045 * math.sin(math.pi * cl((g - j - .86) / .5)) * ((lesson if cont else 0) <= j <= lesson); im = cv2.resize(im, None, fx=q, fy=q * hop, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC) * show; WD.put(o, im.astype(F), X_ - UN.CX * q, Y_ - UN.CY * q * hop)
            if cont: continue   # clouds only in the first lesson of a unit (owner, 2026-12-26)
            # the first lesson of a unit (owner, 2026-12-26: a rule): little clouds hide every small island, wait until the camera has arrived, then go apart one island after the other
            m = t - to - .15 * j if spaced else t - tm - .22 * j
            for c_, dx, dy, sc in ((0, -92, 30, .98), (1, 104, -34, .94), (0, 8, 74, .84), (1, -30, -88, .74)) if spaced else ((0, -110, 26, .72), (1, 120, -50, .66)):
                e = cl((m - .2 * c_) / 1.6); e = e * e * (3 - 2 * e); a = (.97 if spaced else .84) * show * (1 - ez((e - .3) / .7))
                if a > .01: g__ = M.cl[(c_ + j) % 3]; h = sc * q * (1 + .2 * e); g__ = cv2.resize(g__, None, fx=h, fy=h, interpolation=cv2.INTER_AREA) * a; WD.put(o, g__.astype(F), X_ + (dx + (-300, 310)[c_] * e) * q - g__.shape[1] / 2, Y_ + (dy + (20, -70)[c_] * e) * q - g__.shape[0] / 2)
        return light
    def draw(o, t):
        I, UN, M, U = box[0] if box else start(); c = cam(min(t, tg + 1.6), I, U); X = lambda x: W / 2 + (x - c[0]) * c[2]; Y = lambda y: H / 2 + (y - c[1]) * c[2]; ix, iy, k = I.POS[island]; v = cl((t - tg) / dn); s = ez((v - .10) / .72)   # s = the head rises from the water to the horizon
        if s < 1:
            a = o if s <= 0 else np.zeros_like(o); p = -.3 + .30 * ez((t - hit + .1) / .6) if island == 0 else island - 1 + .14 + .72 * (cl((t - t0) / fall) if style in ("stones", "map") else ez((t - hit + .7) / .8)) + .14 * ez((t - hit) / .5); M.open = {} if cont else {island: t - hit}; M.draw(a, c, t + 3, island + .0 if cont else p); q = islets(a, c, t, I, UN, M, U)
            style == "boat" and sail(a, t, c, I, M, U)
            g = (t - ts) / step; h0 = (X(ix), Y(iy - 300 * k)); h1 = (X(U.roads[0][0][0]), Y(U.roads[0][0][1])); px, py = U.pos[lesson]; end = (X(px), Y(py) - 250 * K * c[2])
            x, y = q if q is not None else h1 if g <= 0 else end
            if cont:
                g = lesson + (t - ts) / step; a_, b_ = U.pos[lesson - 1]; rd = U.roads[lesson]; x, y = q if q is not None else (X(rd[0][0]), Y(rd[0][1])) if t <= ts + .1 else (X(rd[-1][0]), Y(rd[-1][1])); e = ez((t - ts + .45) / .75); x, y = X(a_) * (1 - e) + x * e, (Y(b_) - 250 * K * c[2]) * (1 - e) + y * e - 30 * c[2] * math.sin(math.pi * e)
            elif g < .25: e = ez((g + .75) / 1.); x, y = h0[0] * (1 - e) + x * e, h0[1] * (1 - e) + y * e - 60 * c[2] * math.sin(math.pi * e)
            if g > lesson + .7: e = ez((g - lesson - .7) / .5); w_ = U.roads[lesson][-1]; x, y = q if q is not None else (X(w_[0]), Y(w_[1])); x, y = x * (1 - e) + end[0] * e, y * (1 - e) + end[1] * e
            if style == "boat": bx, by = boat(t, I, U); e = ez((t - tb + .1) / .7); x, y = X(bx + 122 * .82) * (1 - e) + end[0] * e, Y(by - 122 * .82) * (1 - e) + end[1] * e - 50 * math.sin(math.pi * e)
            if style == "clouds" and t < ts - .7: e = cl((t - .7) / (hit - .7)); e = 1 - (1 - e) ** 2; x, y = h0[0] + 420 * (1 - e) ** 1.5, h0[1] - (h0[1] + 120) * (1 - e)
            if style in ("moon", "ink"):
                e = ez((t - hit + .75) / 1.); X0, Y0 = X(ix + SPOT[0]), Y(iy + SPOT[1])
                if g < -.75: x, y = X0 * (1 - e) + h0[0] * e, Y0 * (1 - e) + h0[1] * e - 120 * math.sin(math.pi * e)
                mirror(a, t, X0, Y0, c[2], I)
            u = (t - hit) / 1.1
            if 0 < u < 1: I.glow(a, X(ix), Y(iy - 100 * k), 700 * c[2], WD.GOLD, .55 * math.sin(math.pi * u ** .6)); I.ring(a, X(ix), Y(iy + 20), 420 * k * c[2] * (.5 + 1.1 * u), 236 * k * c[2] * (.5 + 1.1 * u), WD.GOLD, .7 * (1 - u), 3)
            if s > 0:   # what was under us goes out below and grows as it passes
                z = 1 + .55 * s; a = cv2.warpAffine(a, F([[z, 0, 960 * (1 - z)], [0, z, 1000 * s + 560 * s ** 3 + 540 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); e_ = int(np.clip(1000 * s + 560 * s ** 3 + 540 * (1 - z), 0, H)); f_ = 170 * min(1., e_ / 170); q_ = np.clip((e_ + f_ - np.arange(H, dtype=F)) / max(1., .6 * f_), 0, 1)[:, None, None]; a = a * (1 - q_) + np.median(a[min(int(e_ + f_), H - 1)], 0).astype(F) * q_; b = np.zeros_like(o)   # above the edge of the map: plain sea, never its stretched border
                arrive(b, t, v); dy = -1080 * (1 - s); b = cv2.warpAffine(b, F([[1, 0, 0], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
                m = np.clip((H + dy - np.arange(H, dtype=F)) / max(1., 330 * min(1., (1 - s) * 3)), 0, 1); m = (m * m * (3 - 2 * m))[:, None, None]; o[:] = a * (1 - m) + b * m if s < .999 else b
        else: arrive(o, t, v); x, y = moon
        if s > 0:
            if s < 1: e = ez(v / .9); x, y = x * (1 - e) + moon[0] * e, y * (1 - e) + moon[1] * e
            near and near(o, t, v)
        style == "clouds" and sky(o, t, M)
        al = {"boat": .85, "clouds": ez((t - .7) / .3), "moon": ez((t - hit + .85) / .35), "ink": ez((t - hit + .95) / .35)}.get(style, ez((t - hit + .1) / .2) if island else 1.); r = 9 + 13 * ez((t - hit) / .5) + 34 * ez(v / .9); r += (heart - 56) * ez((t - d + 1.15) / .65); e = ez((t - hit) / .8)
        if al > .01: I.glow(o, x, y, 90 + 9 * r, WD.GOLD, .55 * al); I.put_e(o, x, y, r, r, WD.CREAM * (1 - e) + WD.GOLD * e, al)
    def sail(o, t, c, I, M, U):
        """the boat with its lantern, its wake, the light it leaves on the water"""
        z = c[2] * .82; bx, by = boat(t, I, U); x, y = W / 2 + (bx - c[0]) * c[2], H / 2 + (by - c[1]) * c[2]; run = 1 - ez((t - tb + .9) / 1.); k = 1.
        for q in (0, 1, 2): run > .02 and I.line_(o, np.array([(x + 70 * z, y - 6 * z), (x + (190 + 90 * q) * z, y + (q - 1) * 30 * z)]), I.FOAM, max(1, int(4 * z)), .45 * run)
        for q in range(3): u = (t * .5 + q / 3) % 1; I.ring(o, x, y - 4 * z, (100 + 120 * u) * z, (24 + 40 * u) * z, I.FOAM, .35 * (1 - u), max(1, int(3 * z)))
        b = M.boat; th = .035 * math.sin(t * 1.9); f = z; h, w = b.shape[:2]; n = int(max(h, w) * f * 1.3) + 4; m = cv2.warpAffine(b, F([[f * math.cos(th), -f * math.sin(th), n / 2 - f * math.cos(th) * w / 2 + f * math.sin(th) * h], [f * math.sin(th), f * math.cos(th), n - 4 - f * math.sin(th) * w / 2 - f * math.cos(th) * h]]), (n, n), flags=cv2.INTER_LINEAR if f > .8 else cv2.INTER_AREA); I.put_e(o, x, y - 4 * z, 108 * z, 21 * z, I.SEA1, .5); WD.put(o, m.astype(F), x - n / 2, y - n + 4)
    def mirror(o, t, X0, Y0, z, I):
        """the moon in the still water: a drop falls on it, the rings break it, it comes together again and becomes the light"""
        k = 1 - ez((t - hit + .95) / .5); td = .75 if style == "moon" else .76; R0 = 30 * z
        if style == "ink":   # no moon: a great drop of golden ink falls on the sea
            k = 0.; v = cl((t + .12) / (td + .12))   # already in the air when the film begins
            if t < td + .06: m, _ = L.E.droplet(0, 0, 62)(0); m = m[..., None] * (1 - cl((t - td) / .06)); Y_ = Y0 - 60 - 620 * (1 - v * v); I.glow(o, X0, Y_ + 30, 230, WD.GOLD, .4); WD.put(o, np.dstack([m * WD.GOLD, m]).astype(F), X0 - m.shape[1] / 2, Y_ - m.shape[0] / 2)
            u = (t - td) / .7
            if 0 < u < 1:
                I.glow(o, X0, Y0, 420, WD.GOLD, .6 * (1 - u))
                for a_, h_, r_ in ((-150, 230, 13), (-70, 330, 10), (60, 350, 14), (140, 250, 9), (215, 160, 8)): I.put_e(o, X0 + a_ * (.25 + u), Y0 - 4 * h_ * u * (1 - u), r_ * (1 - .5 * u), r_ * (1 - .5 * u), WD.GOLD, 1 - u ** 3)
        elif t < td: v = cl((t - .15) / (td - .15)); t > .15 and I.put_e(o, X0, Y0 - 560 * (1 - v * v), 7, 11, WD.GOLD, 1.)
        if k > .01:
            n = int(R0 * 2.6); yy, xx = np.mgrid[-n:n + 1, -n:n + 1].astype(F); hitk = math.exp(-1.7 * max(0., t - td)) * (t > td); wob = (1.2 + 15 * hitk) * z / 3 * np.sin(yy / (5.2 * z / 3) + t * 5) + 4 * z / 3 * np.sin(yy / (15 * z / 3) - t * 1.8); u = xx + wob; v = yy / .82   # it lies on the water: a little flat, cut in stripes
            m = np.clip(R0 - np.hypot(u, v) + .5, 0, 1) * np.clip(np.hypot(u - R0 * .38, v + R0 * .12) - R0 * .80 + .5, 0, 1); m *= .80 + .20 * np.sin(yy / (4. * z / 3) + t * 2.4); I.glow(o, X0, Y0, R0 * 4.2, WD.GOLD, .34 * k); m = (m * k)[..., None]; WD.put(o, np.dstack([m * WD.GOLD, m]).astype(F), X0 - n, Y0 - n)
        for q in range(4):
            w = (t - td - .26 * q) / 2.1
            if 0 < w < 1: r = (30 + 620 * w ** .8) * z / 3; I.ring(o, X0, Y0, r, r * .56, WD.GOLD if q % 2 == 0 else I.FOAM, .75 * (1 - w), max(2, int(4 * z / 3)))
    def sky(o, t, M):
        """down through the clouds: the near ones grow and go out faster"""
        haze = .80 * (1 - ez((t - .15) / 1.3))
        if haze > .01: o[:] = o * (1 - haze) + np.asarray(WD.hx("#1F5A50"), F) * haze
        for q, (a, dx, dy, z0, f0, sp) in enumerate(((0, -420, 160, 2.2, -.55, 1.5), (1, 480, -120, 2.4, -.45, 1.5), (2, 60, 330, 2.0, -.3, 1.6), (0, -640, -260, 1.7, -.1, 1.7), (1, 620, 280, 1.8, .05, 1.7), (2, -260, -330, 1.4, .25, 1.8), (0, 360, 360, 1.3, .45, 1.8), (1, -560, 300, 1.2, .7, 1.9))):
            u = (t - f0) / sp
            if not 0 < u < 1: continue
            g = 2.6 ** (1.35 * u ** 1.4); h = z0 * g; k = ez(u / .3) * (1 - ez((u - .62) / .38)) * .92; b = M.cl[a]; bw, bh = b.shape[1] * h, b.shape[0] * h; X, Y = 960 + dx * g ** 1.25 - bw / 2, 540 + dy * g ** 1.25 - bh / 2; m = cv2.warpAffine(b, F([[h, 0, X], [0, h, Y]]), (W, H), flags=cv2.INTER_LINEAR); m = cv2.GaussianBlur(m, (0, 0), 1 + 5 * u) * k; o *= 1 - m[..., 3:]; o += m[..., :3]
    front = L.world.front
    def over(out, t):
        k = 1 - ez((t - d + .5) / .5); k < .997 and front(out, t)
        if k > .003: o = np.zeros((H, W, 3), F); draw(o, t); out[..., :3] = out[..., :3] * (1 - k) + o * k
    back = L.world.background; L.world.background = lambda t: np.zeros((H, W, 3), F) if t < d - .6 else back(t); L.world.front = over
    L.AU += [(0., "audio/water.wav", "1.0" if style != "clouds" else "0.6", (0, d + .5)), (hit + .1, "audio/bird.wav", "0.8", None)]; L.sound(hit, "chime", "0.30"); S_ = lambda t, n, g: L.AU.append((max(0., t), f"audio/sfx/{n}.wav", g, None))
    if style in ("stones", "map"): [S_(t0 + fall * k / 4, f"step{k + 1}", "0.35") for k in range(4) if island and not cont]
    if style != "boat": [S_(ts + step * k / 4, f"step{k % 4 + 1}", "0.30") for k in range(4 if cont else 4 * (lesson + 1))]
    if style == "clouds": S_(0., "wind", "0.35"); S_(.5, "air", "0.40"); S_(1.2, "wings", "0.30")
    if style in ("moon", "ink"): S_(.70 if style == "moon" else .52, "drop", "0.60")
    if style == "boat": S_(tb - .1, "stone", "0.25")
    L.AU += [(hit, "audio/sfx/air.wav", "0.40", None), (hit + .15, "audio/sfx/leaves.wav", "0.22", None), (to if spaced and not cont else tm, "audio/sfx/air.wav", "0.30", None), (tg + .2, "audio/sfx/air.wav", "0.45", None), (tg + .9, "audio/sfx/leaves.wav", "0.35", None)]; return d
