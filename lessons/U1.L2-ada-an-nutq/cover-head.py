"""the painted head of the lesson, with the golden thread of the voice, inside the empty glass (or page) of a painted cover scene: cover-head.py <a|b|c>"""
import sys; sys.path[:0] = ["../engine"]
import cv2, math, numpy as np, organs as O, headpaint as P
F = np.float32; k = sys.argv[1]; a = cv2.imread(f"cover-src/{k}.jpg").astype(F); s = 1920 / a.shape[1]; a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); h, w = a.shape[:2]
m = np.uint8((np.abs(a - F({"a": (190, 225, 243), "b": (192, 230, 252), "c": (205, 230, 250)}[k])).max(2) < 34) * 255); m[:, :1240] = 0
n, l, st, c = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7)))); i = 1 + st[1:, 4].argmax(); x, y, ww, hh, ar = st[i]; print("glass", x, y, ww, hh); m = np.uint8(l == i) * 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25)))
p = dict(O.pose("alif"), voice=1., folds=1.); S = {"a": .0058, "b": .0058, "c": .0058}[k] * hh; q = 3; W2, H2 = int(ww * q), int(hh * q)
S *= q; px, py = W2 * float(sys.argv[2] if len(sys.argv) > 2 else .27), H2 * float(sys.argv[3] if len(sys.argv) > 3 else .40); lay = []
for v in (0., 1.):   # on black and on white: the difference is what is not covered
    o = np.full((max(H2, 1080), max(W2, 1920), 3), v, F); P.head(o, px, py, S, p, 1.); lay.append(o[:H2, :W2].copy())
al = 1 - (lay[1] - lay[0]).mean(2, keepdims=True).clip(0, 1); im = lay[0]
sc = S / P.S0; G = F((.40, .80, 1.)); wy = P.Fit(p)(max(P.way(p), key=lambda r: r[1])[0]); pt = np.array([[px + (u - P.TOOTH[0]) * sc, py + (v - P.TOOTH[1]) * sc] for u, v in wy]); print("way", pt[0], pt[-1], len(pt))
d = np.r_[0, np.cumsum(np.hypot(*np.diff(pt, axis=0).T))]; t = np.linspace(0, d[-1], 500); pt = np.stack([np.interp(t, d, pt[:, 0]), np.interp(t, d, pt[:, 1])], 1); g = np.gradient(pt, axis=0); g /= np.hypot(*g.T)[:, None] + 1e-6; pt += np.stack([-g[:, 1], g[:, 0]], 1) * (np.sin(t / (S * 1.2)) * S * .55)[:, None]
r = np.zeros((H2, W2), np.uint8); cv2.polylines(r, [np.int32(pt * 8)], False, 255, int(S * 2.0), cv2.LINE_AA, 3); r = (r / 255.).astype(F)[..., None]; im = im * (1 - r) + G * r; al = np.maximum(al, r)
im, al = [cv2.resize(z, (ww, hh), interpolation=cv2.INTER_AREA) for z in (im, al)]; mm = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5))), (0, 0), 1.2)[y:y + hh, x:x + ww, None] / 255.
al = al[..., None] * mm; b = a[y:y + hh, x:x + ww]; b[:] = b * (1 - al) + im * 255 * mm; cv2.imwrite(f"out/{k}-head.png", a.clip(0, 255))
