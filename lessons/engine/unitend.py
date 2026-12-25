"""The end of a unit (owner, 2026-12-25, U1.L3): after the blessing the camera goes up from the place of the lesson: its small island is lit, then all the small islands of the unit, then the light goes on over the big stones and wakes the island of the next unit.
    from unitend import leave
    D = leave(L, E, 1, OBJECTS, t0)      # unit, the same objects as in entry(), second when the camera begins to rise; it covers everything from t0 on (words too: they go out with the place). Gives back the second when the next island is awake"""
import cv2, math, numpy as np, world as WD
from opening import LETTERS
F = np.float32; W, H = WD.W, WD.H; ez = WD.ez; cl = lambda x: min(1., max(0., x))
def leave(L, E, island, objects, t0, up=2.6, over=None):
    """over(out, t) = words on the map"""
    ids = {k: L.job(h, 300) for k, h in LETTERS.items()}; C, box, n = {}, [], len(objects); K = .62 if n <= 3 else .5; tg = t0 + up + 1.5; go = 2.6; wake = tg + go
    def T(k, h=None):
        if (k, h) not in C:
            a = E.tp(ids[k])[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0] if h else .5; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); C[k, h] = np.dstack([a[..., None] * E.CREAM, a]).astype(F)
        return C[k, h]
    def start():
        import islands as I, unit as UN; from painted import Painted
        M = Painted(E, T); U = UN.Unit.__new__(UN.Unit); U.M, U.T, U.E, U.n, U.k = M, T, E, n, K; ix, iy, k = I.POS[island]
        U.pos = [(ix + 520 - 1040 * a, iy + 715 + 95 * math.sin(math.pi * a)) for a in np.linspace(0, 1, n)]; ims = []   # as in entry.py
        def way(a, b, bend, ra): a, b = F(a), F(b); v = b - a; e = lambda q: 1 / math.hypot(q[0] / (UN.rx * K), q[1] / (UN.ry * K)); v = v / np.hypot(*v); p = a + v * ((e(v) if ra else 0) + 26) + (0, 16); q = b - v * (e(v) + 26) + (0, 16); l = np.hypot(*(q - p)); m = max(2, int(l / 62)); u = ((np.arange(m) + .5) / m)[:, None]; return p + (q - p) * u + F(bend) * np.sin(np.pi * u)
        U.roads = [way((ix + 250 * k, iy + (I.RY * .82 + I.DEEP) * k), U.pos[0], (34, 0), 0)] + [way(U.pos[j], U.pos[j + 1], (0, 30), 1) for j in range(n - 1)]
        for j, (nm, bx, w) in enumerate(objects): ob = np.zeros((UN.N, UN.N, 4), F); UN.shade(ob, 0, 40, 190, 34); a = UN.pic(E, nm, bx, w); UN.at(ob, a, UN.CX - w / 2, UN.CY + 72 - a.shape[0]); im = U.islet(j, 1); ims.append((im * (1 - ob[..., 3:]) + ob).astype(F))
        box.append((I, UN, M, U, ims)); return box[0]
    def cam(t, I, U):
        x, y, _ = I.POS[island]; x2, y2, _ = I.POS[island + 1]; px, py = U.pos[-1]
        def mix(a, b, e): z = math.exp(math.log(a[2]) * (1 - e) + math.log(b[2]) * e); w = (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2]); return a[0] * (1 - w) + b[0] * w, a[1] * (1 - w) + b[1] * w, z
        return mix((px, py - 70, 2.1), ((x + x2) / 2 + 20, max(y, y2) + 130, .53 - .004 * max(0., t - tg)), ez((t - t0 - .5) / (up + .7)))
    def islets(o, c, t, I, UN, M, U, ims):
        X = lambda x: W / 2 + (x - c[0]) * c[2]; Y = lambda y: H / 2 + (y - c[1]) * c[2]; z = c[2]; st = cv2.resize(M.st[1], (max(1, int(M.st[0].shape[1] * 52 * z / 64)), max(1, int(M.st[0].shape[0] * 52 * z / 64))), interpolation=cv2.INTER_AREA).astype(F)
        for r in U.roads:
            for i, (x, y) in enumerate(r):
                x_, y_ = X(x), Y(y + 3 * math.sin(t * 1.3 + i))
                if -80 < x_ < W + 80 and -80 < y_ < H + 80: u = (t * .3 + i * .37) % 1; rr = 25 * z; I.ring(o, x_, y_ + 8 * z, rr * (1.1 + .6 * u), rr * (1.1 + .6 * u) * I.Q, I.FOAM, .3 * (1 - u), max(1, int(3 * z))); WD.put(o, st, x_ - st.shape[1] / 2, y_ - st.shape[0] * .38); I.glow(o, x_, y_, 70 * z, WD.GOLD, .32)
        for j in np.argsort([p[1] for p in U.pos]):
            x, y = U.pos[j]; y += 4 * math.sin(t * .8 + j); q = K * z; X_, Y_ = X(x), Y(y); N = UN.N
            if not (-N * q < X_ < W + N * q and -N * q < Y_ < H + N * q): continue
            for r_ in range(2): v_ = (t * .18 + r_ / 2 + j * .2) % 1; I.ring(o, X_, Y_ + UN.dp * q, (UN.rx + 8 + 46 * v_) * q, (UN.ry + 6 + 30 * v_) * q, I.FOAM, .3 * (1 - v_), max(1, int(3 * z)))
            u = cl((t - t0 - up - .1 - .32 * j) / .7); I.glow(o, X_, Y_ - 70 * q, 430 * q, WD.GOLD, .34 + .30 * math.sin(math.pi * u)); im = cv2.resize(ims[j], None, fx=q, fy=q * (1 + .05 * math.sin(math.pi * u)), interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC); WD.put(o, im.astype(F), X_ - UN.CX * q, Y_ - UN.CY * q * (1 + .05 * math.sin(math.pi * u)))
    def draw(out, t):
        I, UN, M, U, ims = box[0] if box else start(); s = 1 - ez((t - t0) / up); a = np.zeros((H, W, 3), F); c = cam(t, I, U); M.open = {island + 1: t - wake} if t > wake else {}; M.act = {island + 1: t - wake} if t > wake else {}
        M.draw(a, c, t + 3, island + .14 + .72 * cl((t - tg) / go) + .14 * ez((t - wake) / .5)); islets(a, c, t, I, UN, M, U, ims)
        x, y, k = I.POS[island + 1]; X, Y = W / 2 + (x - c[0]) * c[2], H / 2 + (y - c[1]) * c[2]; u = (t - wake) / 1.1
        if 0 < u < 1: I.glow(a, X, Y - 100 * k * c[2], 700 * c[2], WD.GOLD, .5 * math.sin(math.pi * u ** .6)); I.ring(a, X, Y + 20 * c[2], 420 * k * c[2] * (.5 + 1.1 * u), 236 * k * c[2] * (.5 + 1.1 * u), WD.GOLD, .7 * (1 - u), 3)
        if s > 0:   # entry.py the other way round: the place goes out above us, the sea comes from below, nearer at first
            z = 1 + .55 * s; a = cv2.warpAffine(a, F([[z, 0, 960 * (1 - z)], [0, z, 1000 * s + 560 * s ** 3 + 540 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); dy = -1080 * (1 - s); b = cv2.warpAffine(out[..., :3], F([[1, 0, 0], [0, 1, dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            m = np.clip((H + dy - np.arange(H, dtype=F)) / max(1., 330 * min(1., (1 - s) * 3)), 0, 1); m = (m * m * (3 - 2 * m))[:, None, None]; a = a * (1 - m) + b * m if s < .999 else b
        out[..., :3] = a; over and over(out, t)
    front = L.world.front; L.world.front = lambda out, t: draw(out, t) if t > t0 else front(out, t)
    S = lambda t, f, g: L.AU.append((t, f"audio/sfx/{f}.wav", g, None)); S(t0 + .2, "air", "0.5"); S(t0 + 1.2, "wings", "0.3"); S(wake + .1, "leaves", "0.3"); [S(tg + go * k / 5, f"step{k % 4 + 1}", "0.28") for k in range(5)]; L.sound(wake, "chime", "0.30"); return wake
