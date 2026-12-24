"""The map of the islands at the beginning of EVERY lesson (owner, 2026-12-24): a short return to the sea of the introduction, not its copy.
The whole sea from high up; a light goes to the island of the unit (from the island before it, along the stones; for the first island it falls from the sky), the island wakes up,
the camera goes down to it, the light leaves the island, rises and becomes the moon with which every lesson begins.
    from opening import opening
    D = opening(L, E, 0)              # 0..12 = the island of the unit; BEFORE L.finish(); if the lesson has a world of its own, AFTER `L.world = ...` (U5.L4). Nothing else to do. D = when the lesson is alone on the screen
    L.nar("s01", D + .5, .9)          # the voice starts after it
Needs islands.py, here beside it. The first letters' track of the lesson must be the moon at second 0 (L.moon() with its usual place), as always."""
import cv2, math, os, sys, numpy as np, world as WD

F = np.float32; W, H = WD.W, WD.H; ez = WD.ez; cl = lambda x: min(1., max(0., x))
LETTERS = dict(i1="ض", i5="ن", i6="آ", i7a="بَ", i7b="بُ", i7c="بِ", i10="أ", s1="ع", s2="ق", q="<q>؟</q>")   # the letters that stand on the islands
LIFT = {1: 520, 2: 640, 5: 640, 12: 640}   # where a letter stands on the island the light stays high above it: beside the dot of the noon it looked like a second dot
def opening(L, E, island=0, t0=.35, fall=1.0, d=3.7, moon=(960, 330)):
    """t0 = the light starts, fall = seconds until it is on the island, d = end of the map, moon = where the moon of the lesson is at that moment (screen)"""
    ids = {k: L.job(h, 300) for k, h in LETTERS.items()}; C, box = {}, []; hit = t0 + fall
    def T(k, h=None):
        if (k, h) not in C:
            a = E.tp(ids[k])[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0] if h else .5; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); C[k, h] = np.dstack([a[..., None] * E.CREAM, a]).astype(F)
        return C[k, h]
    def start():   # made only when a frame of the map is asked for
        import islands as I; from painted import Painted
        box.append((I, Painted(E, T))); return box[0]
    def cam(t, I):
        x, y, _ = I.POS[island]; a = (2550 + (x - 2550) * .03, 1410 + (y - 1410) * .03, .352); b = (x, y - (235 + .5 * (LIFT.get(island, 385) - 385)), 1.22); e = ez((t - hit + .25) / (d - hit + .35)); z = math.exp(math.log(a[2]) * (1 - e) + math.log(b[2]) * e); w = (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2])
        return a[0] * (1 - w) + b[0] * w, a[1] * (1 - w) + b[1] * w, z * (1 + .012 * t)
    def draw(o, t):
        I, M = box[0] if box else start(); c = cam(t, I); X = lambda x: W / 2 + (x - c[0]) * c[2]; Y = lambda y: H / 2 + (y - c[1]) * c[2]; ix, iy, k = I.POS[island]
        p = -.3 + .30 * ez((t - hit + .1) / .6) if island == 0 else island - 1 + .14 + .72 * cl((t - t0) / fall) + .14 * ez((t - hit) / .5)
        M.open = {island: t - hit}; M.draw(o, c, t + 3, p); px, py = X(ix), Y(iy - LIFT.get(island, 385) * k)   # just over the roofs of the island
        up = ez((t - hit - .75) / (d - hit - .95)); r = 9 + 15 * ez((t - hit) / .5)
        if island == 0 and t < hit: u = cl((t - t0) / fall); u = u * u * (3 - 2 * u); q = [(px + 520 * (1 - v) ** 1.4, py - (py + 60) * (1 - v)) for v in np.linspace(max(0, u - .35), u, 24)]; x, y = q[-1]; u > 0 and [I.put_e(o, *w_, 1 + 7 * j / 24, 1 + 7 * j / 24, WD.GOLD, .5 * j / 24) for j, w_ in enumerate(q)]; a = ez((t - t0) / .15)
        else: x, y, a = px * (1 - up) + moon[0] * up, py * (1 - up) + moon[1] * up - 40 * math.sin(math.pi * up), ez((t - hit + .1) / .2)
        a_ = ez((t - hit) / .8)
        if a > .01: r *= 1 + 2.6 * up; I.glow(o, x, y, 90 + 9 * r, WD.GOLD, .55 * a); I.put_e(o, x, y, r, r, WD.CREAM * (1 - a_) + WD.GOLD * a_, a)
        u = (t - hit) / 1.1
        if 0 < u < 1: I.glow(o, px, Y(iy - 100 * k), 700 * c[2], WD.GOLD, .55 * math.sin(math.pi * u ** .6)); I.ring(o, X(ix), Y(iy + 20), 420 * k * c[2] * (.5 + 1.1 * u), 236 * k * c[2] * (.5 + 1.1 * u), WD.GOLD, .7 * (1 - u), 3)
    front = L.world.front
    def over(out, t):
        k = 1 - ez((t - d + .6) / .6); k < .997 and front(out, t)
        if k > .003: o = np.zeros((H, W, 3), F); draw(o, t); out[..., :3] = out[..., :3] * (1 - k) + o * k
    back = L.world.background; L.world.background = lambda t: np.zeros((H, W, 3), F) if t < d - .7 else back(t)   # under the map nothing is drawn
    L.world.front = over; L.AU += [(0., "audio/water.wav", "1.0", (0, d + .5)), (hit + .1, "audio/bird.wav", "0.8", None)]; L.sound(hit, "chime", "0.30"); L.AU += [(t0 + fall * k / 4, f"audio/sfx/step{k + 1}.wav", "0.35", None) for k in range(4) if island]; L.AU += [(hit, "audio/sfx/air.wav", "0.40", None), (hit + .15, "audio/sfx/leaves.wav", "0.22", None)]; return d
