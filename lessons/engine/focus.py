"""camera focus for the drawn world: lens blur with disc bokeh, rack focus on the camera moves, a hunting autofocus on arrival"""
import cv2, numpy as np, math
F = np.float32; cl = lambda x: max(0., min(1., x)); ez = lambda x: (lambda v: v * v * v * (v * (6 * v - 15) + 10))(cl(x))
_k = {}
def disc(r):
    r = round(r * 4) / 4
    if r not in _k: n = int(math.ceil(r)) + 1; y, x = np.mgrid[-n:n + 1, -n:n + 1].astype(F); k = np.clip(r + .5 - np.hypot(x, y), 0, 1); _k[r] = (k / k.sum()).astype(F)
    return _k[r]
def lens(im, r, hot=9.):
    """r = radius of the blur disc in pixels; bright lights weigh more, so windows and lanterns open into discs"""
    if r < .8: return im
    q = 1 if r < 3 else 2 if r < 9 else 4; h, w = im.shape[:2]; s = cv2.resize(im, (w // q, h // q), interpolation=cv2.INTER_AREA) if q > 1 else im; k = disc(max(.75, r / q))
    if im.shape[2] == 3: wt = 1 + hot * np.clip(s[..., 2] - .62, 0, 1) ** 1.3; o = cv2.filter2D(s * wt[..., None], -1, k, borderType=cv2.BORDER_REPLICATE) / cv2.filter2D(wt, -1, k, borderType=cv2.BORDER_REPLICATE)[..., None]
    else: o = cv2.filter2D(s, -1, k, borderType=cv2.BORDER_CONSTANT)
    o = cv2.resize(o, (w, h), interpolation=cv2.INTER_CUBIC) if q > 1 else o
    return np.clip(o, 0, 1.2) if r > 1.6 else im * (1 - (r - .8) / .8) + o * ((r - .8) / .8)
class Focus:
    def __init__(s, moves, heroes): s.m, s.h = moves, heroes   # moves [(t0,d)]; heroes [(t0,t1,radius)]: moments when the thing in front is the subject
    # owner 2026-12-23: never everything out of focus. The near leaves are soft, the subject and what is behind stay sharp (as in the moon scene)
    def far(s, t): return max([q * ez((t - t0) / .7) * (1 - ez((t - t1) / .8)) for t0, t1, q in s.h] + [0.])   # only the farthest plane, only while one object is the subject
def smear(im, dx, dy):
    """motion blur of a layer along the movement of the camera (pixels)"""
    L = math.hypot(dx, dy)
    if L < 4: return im
    q = 4; n = int(L / q) | 1; k = np.zeros((n + 2, n + 2), F); c = (n + 1) / 2; cv2.line(k, (int(round(c - dx / q / 2)), int(round(c - dy / q / 2))), (int(round(c + dx / q / 2)), int(round(c + dy / q / 2))), 1., 1, cv2.LINE_AA); k /= k.sum()
    s = cv2.resize(im, None, fx=1 / q, fy=1 / q, interpolation=cv2.INTER_AREA); return cv2.resize(cv2.filter2D(s, -1, k, borderType=cv2.BORDER_REPLICATE), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)
_q = np.random.default_rng(77).random((44, 9))
LEAF = [F((.30, .46, .22)), F((.72, .92, .97)), F((.62, .66, .95)), F((.36, .78, 1.))]   # leaf, white petal, rose petal, gold spark
def drift(out, at, t, water, calm=None):
    """small things carried by the air (petals, leaves, sparks) or by the water (bubbles): they pass near the lens and leave a trail when the camera moves"""
    H, W = out.shape[:2]; c0, c1 = at(t - .02), at(t + .02); vx, vy = [(q1 - q0) * .85 for q0, q1 in ((c0[0], c1[0]), (c0[1] - c0[2], c1[1] - c1[2]))]; mv = min(1., math.hypot(vx, vy) / 26.); cx, cy, h = at(t); cy -= h; L = np.zeros((H // 2, W // 2, 4), F)
    for a, b, c, d, e, f, g, u, v in _q:
        if u > .16 + .84 * mv: continue
        z = 1.15 + 1.5 * c; size = 5 + 11 * c * c + 3 * d; x = (a * 2700 - cx * z + 40 * math.sin(t * (.5 + d) + f * 6) - 22 * t) % 2700 - 390; y = (b * 1500 - cy * z + (30 if cy < 600 else -46) * t * (.6 + d) + 24 * math.sin(t * .9 + e * 6)) % 1500 - 200
        fade = min(1., (.16 + .84 * mv - u) / .12); al = (.55 + .4 * d) * fade; tr = math.hypot(vx, vy) * z   # length of the trail in this frame
        if calm and tr < 14: al *= calm(t, x - 2 * size, y - 2 * size, x + 2 * size, y + 2 * size) * (1 - tr / 14.) + tr / 14.   # at rest nothing small passes over the words: it would look like a vowel sign
        if al < .01: continue
        if water and tr < 5: cv2.circle(L, (int(x * 4), int(y * 4)), int(size * .8 * 4), (.80 * al, .97 * al, .88 * al, al), max(1, int(size * .14)), cv2.LINE_AA, 3); continue
        k = int(v * 4); col = F((.80, .97, .88)) if water else LEAF[k]; r1 = size * (1. if k < 3 else .4); r2 = r1 * (.42 if k < 3 else .8) * (.45 + .55 * abs(math.sin(t * 1.7 + e * 9))); q = min(1., tr / 14.); th = t * (1.2 + 2 * e) + g * 6; th = th * (1 - q) + math.atan2(vy, vx) * q if q < 1 else math.atan2(vy, vx)
        r1, r2 = r1 + tr * .62, r2 * (1 - q) + size * .26 * q + .8; al *= 1 - .38 * q; st = 5 if q > .3 else 1; p = np.linspace(0, 2 * math.pi, 26)
        for j in range(st):   # soft ends and edges: thinner, shorter, denser towards the heart of the trail
            w = 1 - j / st * .8; px = np.cos(p) * r1 * w; py = np.sin(p) * r2 * (w ** .6); P_ = np.stack([x + px * math.cos(th) - py * math.sin(th), y + px * math.sin(th) + py * math.cos(th)], 1); one = 1 - (1 - al) ** (1 / st); M = tuple(float(m) * one for m in col) + (one,)
            if st == 1: cv2.fillPoly(L, [(P_ * 4).astype(np.int32)], M, cv2.LINE_AA, 3); continue
            x0, y0 = np.floor(P_.min(0) / 2 - 2).astype(int); x1, y1 = np.ceil(P_.max(0) / 2 + 2).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W // 2, x1), min(H // 2, y1)
            if x1 <= x0 or y1 <= y0: break
            m = np.zeros((y1 - y0, x1 - x0), F); cv2.fillPoly(m, [((P_ / 2 - [x0, y0]) * 8).astype(np.int32)], one, cv2.LINE_AA, 3); o = L[y0:y1, x0:x1]; o *= 1 - m[..., None]; o += m[..., None] * np.append(col, 1.).astype(F)
    L = cv2.resize(L, (W, H), interpolation=cv2.INTER_LINEAR); out *= 1 - L[..., 3:]; out += L[..., :3]
_r = np.random.default_rng(21); PT = _r.random((46, 7))
def lights(out, cx, cy, t, r, col, sp, sel, big=1., k=1.):
    """points of light: tiny sparkles in focus, soft discs when out of focus (one plain soft disc each, no rings)"""
    H, W = out.shape[:2]
    for a, b, c, d, e, f, g in PT[sel]:
        R = (1.2 + 1.3 * c) + r * (1.0 + 1.6 * c * c) * big; al = (.75 if r < 1 else min(.75, 9. / R + .05)) * (.65 + .35 * math.sin(t * (.8 + d) + e * 6.3)) * k
        x = (a * 2600 - cx * sp * (.8 + .4 * c) + 26 * math.sin(t * .4 + f * 6)) % 2600 - 340; y = (b * 1300 - cy * sp * (.8 + .4 * c) - t * 9 * d) % 1300 - 110
        x0, y0, x1, y1 = int(max(0, x - R - 3)), int(max(0, y - R - 3)), int(min(W, x + R + 4)), int(min(H, y + R + 4))
        if x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); s = max(.8, R * .10); m = (np.clip((R - np.hypot(xx - x, yy - y)) / s + .5, 0, 1) * al)[..., None]; o = out[y0:y1, x0:x1]; o[:] = o * (1 - m) + (o * .45 + col * .75) * m
