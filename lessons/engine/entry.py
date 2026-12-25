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
def entry(L, E, island, lesson, objects, arrive, moon=(960, 330), t0=.35, fall=1.0, near=None):
    """near(o, t, v) = things that pass very near while we go down, v 0..1"""
    ids = {k: L.job(h, 300) for k, h in LETTERS.items()}; C, box = {}, []; hit = t0 + fall; tm = hit + 1.5; ts = tm + .9; step = .95; tg = ts + step * (lesson + 1) + .5; dn = 2.6; d = tg + dn   # tm = the mist opens, ts = the light goes on, tg = down
    n = len(objects); K = .62 if n <= 3 else .5
    def T(k, h=None):
        if (k, h) not in C:
            a = E.tp(ids[k])[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0] if h else .5; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); C[k, h] = np.dstack([a[..., None] * E.CREAM, a]).astype(F)
        return C[k, h]
    def start():
        import islands as I, unit as UN; from painted import Painted
        M = Painted(E, T); U = UN.Unit.__new__(UN.Unit); U.M, U.T, U.E, U.n, U.k = M, T, E, n, K; ix, iy, k = I.POS[island]
        A = np.linspace(0, 1, n) if n > 1 else [0.]; U.pos = [(ix + 520 - 1040 * a, iy + 715 + 95 * math.sin(math.pi * a)) for a in A]; U.base = [[U.islet(j, q) for q in (0, 1)] for j in range(n)]
        def way(a, b, bend, ra, rb): a, b = F(a), F(b); v = b - a; e = lambda q: 1 / math.hypot(q[0] / (UN.rx * K), q[1] / (UN.ry * K)); v = v / np.hypot(*v); p = a + v * ((e(v) if ra else 0) + 26) + (0, 16); q = b - v * (e(v) + 26) + (0, 16); l = np.hypot(*(q - p)); m = max(2, int(l / 62)); u = ((np.arange(m) + .5) / m)[:, None]; return p + (q - p) * u + F(bend) * np.sin(np.pi * u)
        front = (ix + 250 * k, iy + (I.RY * .82 + I.DEEP) * k); U.roads = [way(front, U.pos[0], (34, 0), 0, 1)] + [way(U.pos[j], U.pos[j + 1], (0, 30), 1, 1) for j in range(n - 1)]; box.append((I, UN, M, U)); return box[0]
    def cam(t, I, U):
        x, y, _ = I.POS[island]; px, py = U.pos[lesson]; my = y + 385; a = (2550 + (x - 2550) * .03, 1410 + (y - 1410) * .03, .352)
        def go(a, b, e): z = math.exp(math.log(a[2]) * (1 - e) + math.log(b[2]) * e); w = e if abs(math.log(b[2] / a[2])) < .05 else (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2]); return a[0] * (1 - w) + b[0] * w, a[1] * (1 - w) + b[1] * w, z
        c = go(a, (x, my, .78), ez((t - hit + .25) / 2.5)); c = go(c, (px, py - 70, 2.1), ez((t - ts - .25) / (tg + .7 - ts))); return c   # it never stands still: the second way begins before the first is felt to stop
    def islets(o, c, t, I, UN, M, U):
        X = lambda x: W / 2 + (x - c[0]) * c[2]; Y = lambda y: H / 2 + (y - c[1]) * c[2]; z = c[2]; g = (t - ts) / step   # how far the light has gone: 0 = leaves the island, j+1 = has reached the small island j
        show = ez((t - tm + .5) / .7); st = [cv2.resize(a, None, fx=52 * z / 64, fy=52 * z / 64, interpolation=cv2.INTER_AREA) for a in M.st]
        if show < .01: return
        lay = np.zeros((H, W, 4), F); light = None
        for j, r in enumerate(U.roads):
            k_ = cl((g - j) / .86) * len(r) * (j <= lesson)
            for i, (x, y) in enumerate(r):
                x_, y_ = X(x), Y(y + 3 * math.sin(t * 1.3 + i)); 
                if not (-80 < x_ < W + 80 and -80 < y_ < H + 80): continue
                on = ez((k_ - i) / .5); u = (t * .3 + i * .37) % 1; rr = 25 * z; I.ring(o, x_, y_ + 8 * z, rr * (1.1 + .6 * u), rr * (1.1 + .6 * u) * I.Q, I.FOAM, .3 * (1 - u) * show, max(1, int(3 * z))); a = (st[0] * (1 - on) + cv2.resize(st[1], st[0].shape[1::-1]) * on).astype(F) * show; WD.put(o, a, x_ - a.shape[1] / 2, y_ - a.shape[0] * .38); on > .02 and I.glow(o, x_, y_, 70 * z, WD.GOLD, .32 * on)
            if 0 < k_ < len(r): q = np.array([[X(x), Y(y)] for x, y in r]); v = max(0., k_ - .5); i = min(int(v), len(r) - 1); b = min(i + 1, len(r) - 1); f = v - i; light = q[i] * (1 - f) + q[b] * f - (0, 34 * z * math.sin(math.pi * (f % 1)) + 10 * z)
        for j in np.argsort([p[1] for p in U.pos]):
            x, y = U.pos[j]; y += 4 * math.sin(t * .8 + j); q = K * z; on = ez((g - j - .86) / .3) if j <= lesson else 0.; X_, Y_ = X(x), Y(y); N = UN.N
            if not (-N * q < X_ < W + N * q and -N * q < Y_ < H + N * q): continue
            for r_ in range(2): v_ = (t * .18 + r_ / 2 + j * .2) % 1; I.ring(o, X_, Y_ + UN.dp * q, (UN.rx + 8 + 46 * v_) * q, (UN.ry + 6 + 30 * v_) * q, I.FOAM, .3 * (1 - v_) * show, max(1, int(3 * z)))
            on > .01 and I.glow(o, X_, Y_ - 70 * q, 430 * q, WD.GOLD, .34 * on); key = (j, on > .99)
            if key not in C or 0 < on < 1:   # the picture of the small island: grey-green in the mist, full of colour with the light
                nm, bx, w = objects[j]; ob = np.zeros((N, N, 4), F); UN.shade(ob, 0, 40, 190, 34); a = UN.pic(E, nm, bx, w); UN.at(ob, a, UN.CX - w / 2, UN.CY + 72 - a.shape[0]); g_ = ob[..., :3] @ F((.2, .6, .2)); f = np.stack([g_ * .50, g_ * .60, g_ * .42], 2) + F((.13, .16, .05)) * ob[..., 3:]; ob = np.dstack([ob[..., :3] * on + f * (1 - on), ob[..., 3]]); im = U.base[j][0] * (1 - on) + U.base[j][1] * on; C[key] = (im * (1 - ob[..., 3:]) + ob).astype(F)
            im = C[key]; hop = 1 + .045 * math.sin(math.pi * cl((g - j - .86) / .5)) * (j <= lesson); im = cv2.resize(im, None, fx=q, fy=q * hop, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC) * show; WD.put(o, im.astype(F), X_ - UN.CX * q, Y_ - UN.CY * q * hop)
            m = t - tm - .22 * j
            for c_, dx, dy, sc in ((0, -110, 26, .72), (1, 120, -50, .66)):
                e = cl((m - .2 * c_) / 1.6); e = e * e * (3 - 2 * e); a = .84 * show * (1 - ez((e - .3) / .7))
                if a > .01: g__ = M.cl[(c_ + j) % 3]; h = sc * q * (1 + .2 * e); g__ = cv2.resize(g__, None, fx=h, fy=h, interpolation=cv2.INTER_AREA) * a; WD.put(o, g__.astype(F), X_ + (dx + (-300, 310)[c_] * e) * q - g__.shape[1] / 2, Y_ + (dy + (20, -70)[c_] * e) * q - g__.shape[0] / 2)
        return light
    def draw(o, t):
        I, UN, M, U = box[0] if box else start(); c = cam(min(t, tg + 1.6), I, U); X = lambda x: W / 2 + (x - c[0]) * c[2]; Y = lambda y: H / 2 + (y - c[1]) * c[2]; ix, iy, k = I.POS[island]; v = cl((t - tg) / dn); s = ez((v - .10) / .72)   # s = the head rises from the water to the horizon
        if s < 1:
            a = o if s <= 0 else np.zeros_like(o); p = -.3 + .30 * ez((t - hit + .1) / .6) if island == 0 else island - 1 + .14 + .72 * cl((t - t0) / fall) + .14 * ez((t - hit) / .5); M.open = {island: t - hit}; M.draw(a, c, t + 3, p); q = islets(a, c, t, I, UN, M, U)
            g = (t - ts) / step; h0 = (X(ix), Y(iy - 300 * k)); h1 = (X(U.roads[0][0][0]), Y(U.roads[0][0][1])); px, py = U.pos[lesson]; end = (X(px), Y(py) - 250 * K * c[2])
            x, y = q if q is not None else h1 if g <= 0 else end
            if g < .25: e = ez((g + .75) / 1.); x, y = h0[0] * (1 - e) + x * e, h0[1] * (1 - e) + y * e - 60 * c[2] * math.sin(math.pi * e)
            if g > lesson + .7: e = ez((g - lesson - .7) / .5); w_ = U.roads[lesson][-1]; x, y = X(w_[0]) * (1 - e) + end[0] * e, Y(w_[1]) * (1 - e) + end[1] * e
            u = (t - hit) / 1.1
            if 0 < u < 1: I.glow(a, X(ix), Y(iy - 100 * k), 700 * c[2], WD.GOLD, .55 * math.sin(math.pi * u ** .6)); I.ring(a, X(ix), Y(iy + 20), 420 * k * c[2] * (.5 + 1.1 * u), 236 * k * c[2] * (.5 + 1.1 * u), WD.GOLD, .7 * (1 - u), 3)
            if s > 0:   # what was under us goes out below and grows as it passes
                z = 1 + .55 * s; a = cv2.warpAffine(a, F([[z, 0, 960 * (1 - z)], [0, z, 1000 * s + 560 * s ** 3 + 540 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = np.zeros_like(o); arrive(b, t, v); dy = -1080 * (1 - s); b = cv2.warpAffine(b, F([[1, 0, 0], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
                m = np.clip((H + dy - np.arange(H, dtype=F)) / max(1., 330 * min(1., (1 - s) * 3)), 0, 1); m = (m * m * (3 - 2 * m))[:, None, None]; o[:] = a * (1 - m) + b * m if s < .999 else b
        else: arrive(o, t, v); x, y = moon
        if s > 0:
            if s < 1: e = ez(v / .9); x, y = x * (1 - e) + moon[0] * e, y * (1 - e) + moon[1] * e
            near and near(o, t, v)
        al = ez((t - hit + .1) / .2) if island else 1.; r = 9 + 13 * ez((t - hit) / .5) + 34 * ez(v / .9); e = ez((t - hit) / .8)
        if al > .01: I.glow(o, x, y, 90 + 9 * r, WD.GOLD, .55 * al); I.put_e(o, x, y, r, r, WD.CREAM * (1 - e) + WD.GOLD * e, al)
    front = L.world.front
    def over(out, t):
        k = 1 - ez((t - d + .5) / .5); k < .997 and front(out, t)
        if k > .003: o = np.zeros((H, W, 3), F); draw(o, t); out[..., :3] = out[..., :3] * (1 - k) + o * k
    back = L.world.background; L.world.background = lambda t: np.zeros((H, W, 3), F) if t < d - .6 else back(t); L.world.front = over
    L.AU += [(0., "audio/water.wav", "1.0", (0, d + .5)), (hit + .1, "audio/bird.wav", "0.8", None)]; L.sound(hit, "chime", "0.30"); L.AU += [(t0 + fall * k / 4, f"audio/sfx/step{k + 1}.wav", "0.35", None) for k in range(4) if island] + [(ts + step * k / 4, f"audio/sfx/step{k % 4 + 1}.wav", "0.30", None) for k in range(4 * (lesson + 1))]
    L.AU += [(hit, "audio/sfx/air.wav", "0.40", None), (hit + .15, "audio/sfx/leaves.wav", "0.22", None), (tm, "audio/sfx/air.wav", "0.30", None), (tg + .2, "audio/sfx/air.wav", "0.45", None), (tg + .9, "audio/sfx/leaves.wav", "0.35", None)]; return d
