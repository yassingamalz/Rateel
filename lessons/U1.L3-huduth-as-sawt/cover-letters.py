"""the letter on the painted cover scene c (painted empty): cover-letters.py <x> <y> <height>, 0..1 of the picture. Real letters of the Hafs font, as in U1.L1/cover-letters.py"""
import cv2, json, subprocess, sys, tempfile, numpy as np
F = np.float32; d = tempfile.mkdtemp(); json.dump([dict(id="m", html="مَ", size=400, lh=1.8, color="#ffffff")], open(d + "/j.json", "w")); subprocess.run(["node", "../tools/text6.js", d + "/j.json", d, "../fonts/hafs.woff2"], check=True)
x, y, h = map(float, sys.argv[1:4]); o = cv2.imread("cover-src/c.jpg").astype(F) / 255; H, W = o.shape[:2]; a = cv2.dilate(cv2.imread(d + "/m.png", -1)[..., 3].astype(F) / 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
n, m, s, c = cv2.connectedComponentsWithStats((a > .15).astype(np.uint8)); j = 1 + s[1:, 4].argmax(); q = h * H / a.shape[0]
for b, col in ((a * (m == j), F((52, 74, 14)) / 255), (a * (m != j), F((24, 128, 205)) / 255)): b = cv2.resize(b, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)[..., None]; X, Y = int(x * W - b.shape[1] / 2), int(y * H - b.shape[0] / 2); r = o[Y:Y + b.shape[0], X:X + b.shape[1]]; r[:] = r * (1 - b) + col * b
cv2.imwrite("cover-scene-c.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 95])
