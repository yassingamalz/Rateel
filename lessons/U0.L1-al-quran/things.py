"""The things of U0.L1, flat, drawn in code: oil lamps, sheets, pens, Mushafs, roads of light. There is never writing on them: only lines."""
import cv2, math, numpy as np, world as WD
from kit import ez, cl, ribbon, CORAL, MINT
F = np.float32; W, H = WD.W, WD.H; hx = WD.hx; GOLD, CREAM = WD.GOLD, WD.CREAM
PAPER, SH, INK, COVER, COVER2, WOOD = map(hx, ("#F1E4BF", "#D9C793", "#7C5A25", "#14563F", "#1F7355", "#8A5A2B"))
def poly(out, p, col, k=1.):
    p = np.asarray(p, F)
    if k < .01 or not len(p): return
    x0, y0 = np.maximum(np.floor(p.min(0)) - 2, 0).astype(int); x1, y1 = np.minimum(np.ceil(p.max(0)) + 3, (W, H)).astype(int)
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), F); cv2.fillPoly(m, [((p - (x0, y0)) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); m = (m * k)[..., None]; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - m) + F(col) * m
def path(out, pts, col, w, k=1.):
    if k < .01 or len(pts) < 2: return
    p = np.asarray(pts, F); e = int(w) + 3; x0, y0 = np.maximum(np.floor(p.min(0)) - e, 0).astype(int); x1, y1 = np.minimum(np.ceil(p.max(0)) + e, (W, H)).astype(int)   # only the part of the picture where the line is: many times faster
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), F); cv2.polylines(m, [(p * 8).astype(np.int32) - np.int32((x0 * 8, y0 * 8))], False, 1., int(w), cv2.LINE_AA, 3); m = (m * k)[..., None]; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - m) + F(col) * m
def glow(out, x, y, r, k):
    if k < .01: return
    x0, x1, y0, y1 = int(max(0, x - 2.6 * r)), int(min(W, x + 2.6 * r)), int(max(0, y - 2.6 * r)), int(min(H, y + 2.6 * r))
    if x1 > x0 and y1 > y0: o = out[y0:y1, x0:x1].copy(); WD.lit_(o, k * np.exp(-((WD.X[None, x0:x1] - x) ** 2 + (WD.Y[y0:y1] - y) ** 2) / r ** 2)); out[y0:y1, x0:x1] = o
def curve(a, b, up, n=120, u1=1.):
    u = np.linspace(0, 1, n)[:max(2, int(n * u1))]; return np.stack([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - up * np.sin(np.pi * u)], 1)
def light(out, p, k=1., w=5, col=None, head=True):
    """a road of light; its head shines"""
    if k < .01 or len(p) < 2: return
    c = GOLD if col is None else col; path(out, p, WD.AMB if col is None else col, w * 3.4, .16 * k); path(out, p, c, w, .95 * k)
    if head: glow(out, *p[-1], 34 + 6 * w, .8 * k); poly(out, circ(*p[-1], w * 1.5), CREAM, k)
def voice(p, t, amp=20, wl=58):
    """the same road, but heard: it moves like a wave"""
    p = np.asarray(p, F); d = np.gradient(p, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-6); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); e = np.clip(s / 90, 0, 1) * np.clip((s[-1] - s) / 60, 0, 1); return p + n * (amp * e * np.sin(s / wl * 2 - t * 5) * (.62 + .38 * np.sin(s / 150 + 1.3)))[:, None]
circ = lambda x, y, r, ry=None, n=48: np.stack([x + r * np.cos(np.linspace(0, 2 * np.pi, n)), y + (ry or r) * np.sin(np.linspace(0, 2 * np.pi, n))], 1)
def lamp(out, x, y, s, lit, k, t, bad=0.):
    """an oil lamp of glass on its foot, x, y = the flame; s = size in pixels of its width"""
    if k < .01: return
    g = CORAL if bad > .5 else GOLD; f = lit * (1 + .05 * math.sin(t * 7 + x)); glow(out, x, y, s * 1.5, .62 * lit * k * (1 - bad)); u = np.linspace(-1, 1, 30)
    bowl = np.vstack([np.stack([x + u * s * .5, np.full(30, y + s * .30)], 1), np.stack([x - u * s * .5, y + s * .30 + s * .42 * np.sqrt(np.clip(1 - u * u, 0, 1))], 1)]); poly(out, bowl, hx("#2B6E55"), k); poly(out, np.vstack([np.stack([x + u * s * .47, np.full(30, y + s * .40)], 1), np.stack([x - u * s * .47, y + s * .40 + s * .28 * np.sqrt(np.clip(1 - u * u, 0, 1))], 1)]), GOLD * (.45 + .4 * lit), .75 * k)
    poly(out, [[x - s * .56, y + s * .25], [x + s * .56, y + s * .25], [x + s * .52, y + s * .33], [x - s * .52, y + s * .33]], hx("#C99A3F"), k); poly(out, [[x - s * .07, y + s * .70], [x + s * .07, y + s * .70], [x + s * .28, y + s * .92], [x - s * .28, y + s * .92]], hx("#C99A3F"), k)
    if f > .02:
        th = np.linspace(0, 2 * np.pi, 50); fl = lambda r, h: np.stack([x + r * np.sin(th) * (1 - np.cos(th / 2) ** 4 * .0) * np.where(np.cos(th) > 0, 1 - np.cos(th) * .85, 1) + .06 * s * math.sin(t * 5 + x) * np.clip(np.cos(th), 0, 1), y + s * .12 - h * np.where(np.cos(th) > 0, np.cos(th), np.cos(th) * .4)], 1)
        poly(out, fl(s * .17 * f, s * .52 * f), g, k); poly(out, fl(s * .09 * f, s * .28 * f), CREAM, k * (1 - bad))
def sheet(out, x, y, w, h, k=1., rows=5, upto=1., ang=0., col=INK, seed=0, gap=None, fix=0.):
    """a sheet of parchment; its lines are written from the right, upto 0..1; gap = (row, from, to) = something missing, fix 0..1 = put right"""
    if k < .01: return None
    c, s_ = math.cos(ang), math.sin(ang); R = lambda p: np.stack([x + (p[:, 0] * c - p[:, 1] * s_), y + (p[:, 0] * s_ + p[:, 1] * c)], 1); r = np.random.default_rng(seed + 3); u = np.linspace(0, 1, 24); j = lambda a: a + h * .012 * np.interp(u, np.linspace(0, 1, 9), r.normal(0, 1, 9))
    b = np.vstack([np.stack([(u - .5) * w, j(-h / 2)], 1), np.stack([j(w / 2), (u - .5) * h], 1), np.stack([(.5 - u) * w, j(h / 2)], 1), np.stack([j(-w / 2), (.5 - u) * h], 1)]); poly(out, R(b + F((w * .015, h * .03))), SH * .8, k); poly(out, R(b), PAPER, k); pen = None
    for i in range(rows):
        q = cl(upto * rows - i); yy = -h / 2 + h * (i + 1.) / (rows + 1); L = w * (.80 if i < rows - 1 else .5)
        if q <= 0: continue
        v = np.linspace(0, q, max(3, int(70 * q))); xx = w * .40 - L * v; z = yy + h * .16 / rows * np.sin(v * L / (h * .55 / rows) + i) * (.6 + .4 * np.sin(v * 9 + i)); p = np.stack([xx, z], 1); wd = max(2, h * .055 / rows * 2)
        if gap and gap[0] == i:
            a, e = gap[1], gap[2]; path(out, R(p[v <= a]), col, wd, k); path(out, R(p[v >= e]), col, wd, k)
            if fix > 0: m = (v >= a) & (v <= a + (e - a) * fix); path(out, R(p[m]), hx("#D08A1E"), wd * 1.25, k)
            pen = R(np.array([[w * .40 - L * (a + (e - a) * fix), yy]]))[0] if fix > 0 or upto >= 1 else R(p[-1:])[0]
        else:
            path(out, R(p), col, wd, k)
            if not gap or upto < 1: pen = R(p[-1:])[0]
    return pen
def pen(out, x, y, s, k=1.):
    """a reed pen whose tip is at x, y"""
    if k < .01: return
    d = np.array([.52, -.85]); n = np.array([.85, .52]); P = lambda a, b: np.array([x, y]) + d * a * s + n * b * s
    poly(out, [P(0, 0), P(.16, -.045), P(1., -.05), P(1.03, 0), P(1., .05), P(.16, .045)], WOOD, k); poly(out, [P(.16, .0), P(1., .0), P(1., .05), P(.16, .045)], WOOD * .72, k); poly(out, [P(0, 0), P(.13, -.036), P(.13, .036)], hx("#2A1B0C"), k); poly(out, [P(.80, -.05), P(.86, -.05), P(.86, .05), P(.80, .05)], GOLD, k)
def closed(out, x, y, w, h, k=1., hot=0., t=0.):
    """a closed Mushaf seen from the front, spine on the right"""
    if k < .01: return
    glow(out, x, y, max(w, h) * .62, .55 * hot * k); r = lambda a, b, c, d: [[x + a, y + b], [x + c, y + b], [x + c, y + d], [x + a, y + d]]
    poly(out, r(-w / 2 - w * .045, -h / 2 + h * .03, w / 2, h / 2 + h * .03), SH, k); poly(out, r(-w / 2, -h / 2, w / 2, h / 2), COVER2 * (1 - .4 * hot) + GOLD * .4 * hot, k); poly(out, r(w / 2 - w * .10, -h / 2, w / 2, h / 2), COVER, k); m = w * .07
    for e, c in ((0, GOLD), (w * .018, COVER2), (w * .045, GOLD), (w * .055, COVER)): poly(out, r(-w / 2 + m + e, -h / 2 + m + e, w / 2 - w * .10 - m - e, h / 2 - m - e), c, k)
    a = np.arange(16) * math.pi / 8; q = np.where(np.arange(16) % 2, .62, 1); cx = x - w * .05
    for R, c in ((w * .22, GOLD), (w * .17, COVER2), (w * .09, GOLD)): poly(out, np.stack([cx + q * R * np.sin(a), y - q * R * np.cos(a)], 1), c, k)
def opened(out, x, y, w, k=1., hot=0., rows=5, grid=0.):
    """an open Mushaf, w = its whole width; x, y = its middle"""
    if k < .01: return
    h = w * .62; v = np.linspace(0, 1, 24); f = lambda a: -h * .10 * np.sin(np.pi * np.minimum(1, v * 1.3)) * (1 - v * .35) + a; glow(out, x, y - h * .1, w * .62, .7 * hot * k)
    for sg in (1, -1):
        S = lambda e, g, wd: np.vstack([np.stack([x + sg * v * wd, f(y - h / 2 + e)], 1), np.stack([x + sg * v * wd, f(y + h / 2 + g)], 1)[::-1]])
        poly(out, S(-h * .02, h * .06, w * .52), COVER2, k); poly(out, S(0, h * .025, w * .502), SH, k); poly(out, S(0, 0, w * .49), PAPER, k)
        for i in range(rows):
            u = np.linspace(.14, .86, 30); yy = y - h / 2 + h * (i + 1.2) / (rows + 1.4) - h * .10 * np.sin(np.pi * np.minimum(1, u * 1.3)) * (1 - u * .35); path(out, np.stack([x + sg * u * w * .49, yy + h * .012 * np.sin(u * 40 + i)], 1), INK, max(2, w * .012), k * .85)
            if grid > 0 and w < 700: path(out, np.stack([x + sg * u * w * .49, yy + h * .05], 1), hx("#C0392B"), 2, k * grid * .8)
    path(out, [[x, y - h * .48], [x, y + h * .5]], hx("#A98F55"), max(2, w * .008), k)
