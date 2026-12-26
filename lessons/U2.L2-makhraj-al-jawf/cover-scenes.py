"""the three painted cover scenes (cover-src/) at 1920x1080, and the letters written with the real font on the empty tablets of B: cover-scenes.py -> cover-scene-a/b/c.jpg"""
import cv2, json, subprocess, tempfile, numpy as np
F = np.float32; d = tempfile.mkdtemp(); json.dump([dict(id=k, html=h, size=400, lh=1.8, color="#ffffff") for k, h in dict(a="ا", y="<q>ي</q>", w="و").items()], open(d + "/j.json", "w")); subprocess.run(["node", "../tools/text6.js", d + "/j.json", d, "../fonts/hafs.woff2"], check=True)
INK, DOT = F((52, 74, 14)), F((24, 128, 205))
def scene(n, z, dx, dy):
    a = cv2.imread(f"cover-src/{n}.jpg").astype(F); h, w = a.shape[:2]; k = 1920 / w * z; return cv2.warpAffine(a, F([[k, 0, 1920 * (1 - z) + dx], [0, k, 540 - h * k / 2 + dy]]), (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def put(o, k, x, y, h, w, rot):
    a = cv2.imread(f"{d}/{k}.png", -1)[..., 3].astype(F) / 255; a = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(h / a.shape[0], w / a.shape[1])
    M = cv2.getRotationMatrix2D((a.shape[1] / 2, a.shape[0] / 2), rot, q); M[:, 2] += (x - a.shape[1] / 2, y - a.shape[0] / 2); a = np.pad(a, 2); m = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), .4 / q), M, (1920, 1080), flags=cv2.INTER_LINEAR)
    n, l, s, _ = cv2.connectedComponentsWithStats((m > .15).astype(np.uint8)); j = 1 + s[1:, 4].argmax(); big = (cv2.dilate((l == j).astype(np.uint8), np.ones((3, 3))) > 0)[..., None]; o += (np.where(big, INK, DOT) - o) * m[..., None]
S = dict(a=(1., 60, 0), b=(.89, 25, 0), c=(1.05, 60, 10))
Z, DX, DY = S["b"]; at = lambda x, y: ((x + 56) / 1.05 * Z + 1920 * (1 - Z) + DX, (y - 550) / 1.05 * Z + 540 + DY)   # the middle of the tablets, read on the scene at 1.05
TAB = [("a", *at(1748, 466), 190, 60, -4), ("y", *at(1527, 420), 200, 118, 0), ("w", *at(1328, 466), 170, 96, 4)]
if __name__ == "__main__":
    for n, v in S.items():
        o = scene(n, *v)
        if n == "b": [put(o, *q) for q in TAB]
        cv2.imwrite(f"cover-scene-{n}.jpg", o.clip(0, 255), [1, 95])
