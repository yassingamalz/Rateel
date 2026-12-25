"""the letters on the painted cover scenes (they are painted empty): cover-letters.py <scene d> <scene e> <scene f> -> cover-scene-a/b/c.jpg. Real letters of the Hafs font, dots in gold as in the video"""
import cv2, json, os, subprocess, sys, tempfile, numpy as np
F = np.float32; d = tempfile.mkdtemp(); K = dict(a="أ", b="ب", t="ت")
json.dump([dict(id=k, html=h, size=400, lh=1.8, color="#ffffff") for k, h in K.items()], open(d + "/j.json", "w")); subprocess.run(["node", "../tools/text6.js", d + "/j.json", d, "../fonts/hafs.woff2"], check=True)
INK, DOT = F((52, 74, 14)) / 255, F((24, 128, 205)) / 255   # BGR
def ink(k): a = cv2.dilate(cv2.imread(f"{d}/{k}.png", -1)[..., 3].astype(F) / 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); ys, xs = np.where(a > .2); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def put(o, k, x, y, h=None, w=None):
    a = ink(k); n, m, s, _ = cv2.connectedComponentsWithStats((a > .15).astype(np.uint8)); j = 1 + s[1:, 4].argmax(); q = min((h or 1e9) / a.shape[0], (w or 1e9) / a.shape[1])
    for b, c in ((a * (m == j), INK), (a * (m != j), INK if k == "a" else DOT)): b = cv2.resize(b, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)[..., None]; X, Y = int(x - b.shape[1] / 2), int(y - b.shape[0] / 2); r = o[Y:Y + b.shape[0], X:X + b.shape[1]]; r[:] = r * (1 - b) + c * b
def scene(f, z, ax, ay):
    """16:9 at 1920x1080, enlarged z times; the point ax, ay of the picture (0..1) stays where it is"""
    a = cv2.imread(f).astype(F) / 255; h, w = a.shape[:2]; k = 1920 / w * z; return cv2.warpAffine(a, F([[k, 0, ax * 1920 * (1 - z)], [0, k, ay * 1080 * (1 - z)]]), (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), lambda x, y: (x * 1920 * z + ax * 1920 * (1 - z), y * 1080 * z + ay * 1080 * (1 - z), z * 1920)
def save(o, n): cv2.imwrite(f"cover-scene-{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 95])
D, E_, G = sys.argv[1:4]
o, f = scene(D, 1.17, .92, .60)
for k, x, y, h, w in (("a", .868, .435, .19, .06), ("b", .786, .425, .2, .066), ("t", .703, .435, .2, .058)): X, Y, s = f(x, y); put(o, k, X, Y, h * s * .5625, w * s)
save(o, "a")
o, f = scene(E_, 1.0, 1., .5)
for k, y, h in (("a", .19, .17), ("b", .375, .2), ("t", .535, .2)): X, Y, s = f(.8265, y); put(o, k, X, Y, h * s * .5625, .100 * s)
save(o, "b")
o, f = scene(G, 1.24, 1.0, .62)
for k, x, h in (("a", .882, .13), ("b", .838, .2), ("t", .778, .2)): X, Y, s = f(x, .425 if k != "b" else .44); put(o, k, X, Y, h * s * .5625, .054 * s)
save(o, "c")
