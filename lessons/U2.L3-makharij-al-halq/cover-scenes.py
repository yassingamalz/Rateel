"""the three painted cover scenes (cover-src/) at 1920x1080, and the six letters written with the real font in the empty niches of B (the lowest floor is the deepest place): cover-scenes.py -> cover-scene-a/b/c.jpg"""
import cv2, json, subprocess, tempfile, numpy as np
F = np.float32; d = tempfile.mkdtemp(); LET = dict(hamza="ء", ha="هـ", ayn="ع", hha="ح", ghayn="غ", kha="خ")
json.dump([dict(id=k, html=h, size=400, lh=1.8, color="#ffffff") for k, h in LET.items()], open(d + "/j.json", "w")); subprocess.run(["node", "../tools/text6.js", d + "/j.json", d, "../fonts/hafs.woff2"], check=True)
INK = F((52, 74, 14)); S = dict(a=(1.02, 25, 0), b=(.94, 32, 0), c=(.94, 22, 0))
def scene(n, z, dx, dy):
    a = cv2.imread(f"cover-src/{n}.jpg").astype(F); h, w = a.shape[:2]; k = 1920 / w * z; return cv2.warpAffine(a, F([[k, 0, 1920 * (1 - z) + dx], [0, k, 540 - h * k / 2 + dy]]), (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def put(o, k, x, y, h, w):
    a = cv2.imread(f"{d}/{k}.png", -1)[..., 3].astype(F) / 255; a = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(h / a.shape[0], w / a.shape[1])
    M = F([[q, 0, x - q * a.shape[1] / 2], [0, q, y - q * a.shape[0] / 2]]); m = cv2.warpAffine(cv2.GaussianBlur(np.pad(a, 2), (0, 0), .4 / q), M, (1920, 1080)); o += (INK - o) * m[..., None]
Z, DX, DY = S["b"]; at = lambda x, y: (x * Z + 1920 * (1 - Z) + DX, (y - 540) * Z + 540 + DY)   # middle of a niche, read on the painting at 1920 x 1080
NICHE = [(k, *at(x, y), h, 100) for k, x, y, h in [("ghayn", 1605, 264, 100), ("kha", 1437, 264, 100), ("ayn", 1605, 436, 100), ("hha", 1437, 436, 92), ("hamza", 1605, 616, 66), ("ha", 1437, 616, 74)]]
if __name__ == "__main__":
    for n, v in S.items():
        o = scene(n, *v)
        if n == "b": [put(o, *q) for q in NICHE]
        cv2.imwrite(f"cover-scene-{n}.jpg", o.clip(0, 255), [1, 95])
