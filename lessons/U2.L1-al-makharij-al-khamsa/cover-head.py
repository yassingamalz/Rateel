"""the painted head of the lesson with its five places lit, on the empty parchment of the painted cover scene b: cover-head.py. Same way as U1.L2-ada-an-nutq/cover-head.py; places from scenes.py"""
import sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np, organs as O, headpaint as P, scenes as S_
F = np.float32; a = cv2.imread("cover-src/b.jpg").astype(F); s = 1920 / a.shape[1]; a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); h, w = a.shape[:2]
c = a[int(h * .35), int(w * .92) - 100]; m = np.uint8((np.abs(a - c).max(2) < 20) * 255); m[:, :1240] = 0
n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7)))); i = 1 + st[1:, 4].argmax(); x, y, ww, hh, _ = st[i]; print("sheet", x, y, ww, hh)
q = 3; W, H = ww * q, hh * q; p = dict(O.pose("alif")); S = .0062 * W; px, py = W * .255, H * .46; lay = []
for v in (0., 1.):
    o = np.full((max(H, 1080), max(W, 1920), 3), v, F); P.head(o, px, py, S, p, 1.); lay.append(o[:H, :W].copy())
al = 1 - (lay[1] - lay[0]).mean(2, keepdims=True).clip(0, 1); im = lay[0]; sc = S / P.S0; G = F((.25, .74, 1.)); K = F((.82, .97, 1.)); yy, xx = np.mgrid[:H, :W].astype(F)
at = lambda u, v: (px + (u - P.TOOTH[0]) * sc, py + (v - P.TOOTH[1]) * sc)
r = np.zeros((H, W), np.uint8); cv2.polylines(r, [np.int32(O.curve(np.array(S_.hollow_pts(p, px, py, S), float), n=12) * 8)], False, 255, int(W * .030), cv2.LINE_AA, 3)      # the hollow: a golden way
for k, f, col in ((W * .012, .9, G), (0, 1, F((.42, .84, 1.)))): g = ((cv2.GaussianBlur(r, (0, 0), k) if k else r) / F(255) * f)[..., None]; im = im * (1 - g) + col * g; al = np.maximum(al, g)
for u, v in {**S_.PLACE, 'shafatan': (775, 500)}.values():      # and four lights
    X, Y = at(u, v); d = np.hypot(xx - X, yy - Y) / (W * .001)
    for r0, col, f in ((62, G, .8), (25, F((.10, .52, .86)), 1), (20, K, 1)): g = (np.exp(-(d / r0 * 1.5) ** 2) * f if f < 1 else np.clip((r0 - d) * W * .001 + .5, 0, 1))[..., None]; im = im * (1 - g) + col * g; al = np.maximum(al, g)
im, al = [cv2.resize(z, (ww, hh), interpolation=cv2.INTER_AREA) for z in (im, al)]; e = np.ones((hh, ww), F); e[:4] = e[-4:] = 0; e[:, :4] = e[:, -4:] = 0; al = al[..., None] * cv2.GaussianBlur(e, (0, 0), 1.2)[..., None]; b = a[y:y + hh, x:x + ww]; b[:] = b * (1 - al) + im * 255 * al
cv2.imwrite("cover-src/b-head.png", np.uint8(a.clip(0, 255))); cv2.imwrite("out/g1.jpg", a[max(0, y - 60):y + hh + 60, x - 60:x + ww + 60].clip(0, 255))
