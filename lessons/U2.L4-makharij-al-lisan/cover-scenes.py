"""the three painted cover scenes (cover-src/) at 1920x1080 with what is added by code: A the five letters of the springs, each in its own place (ق at the back, ل near the tip), B the letters of one place, C the checked tongue and teeth of the film: cover-scenes.py -> cover-scene-a/b/c.jpg"""
import cv2, json, subprocess, sys, tempfile, numpy as np; sys.path[:0] = [".", "../engine"]
from scenes import top_view
F = np.float32; d = tempfile.mkdtemp(); LET = dict(qaf="ق", kaf="ك", jim="ج", shin="ش", ya="<y>ى</y>", dad="ض", lam="ل")
json.dump([dict(id=k, html=h, size=400, lh=1.8, color="#ffffff") for k, h in LET.items()], open(d + "/j.json", "w")); subprocess.run(["node", "../tools/text6.js", d + "/j.json", d, "../fonts/hafs.woff2"], check=True)
DARK, CREAM = F((52, 74, 14)), F((205, 236, 246))
S = dict(a=(1.0, 0, 20), b=(1.06, 40, 0), c=(.94, 0, 15))   # size, shift
def scene(n, z, dx, dy): a = cv2.imread(f"cover-src/{n}.jpg").astype(F); h, w = a.shape[:2]; k = 1920 / w * z; return cv2.warpAffine(a, F([[k, 0, 1920 * (1 - z) + dx], [0, k, 540 - h * k / 2 + dy]]), (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), lambda x, y: (x * z + 1920 * (1 - z) + dx, (y - 540) * z + 540 + dy)
def put(o, k, x, y, h, w, c, sq=1.):
    a = cv2.imread(f"{d}/{k}.png", -1)[..., 3].astype(F) / 255; a = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(h / a.shape[0] / sq, w / a.shape[1])
    m = cv2.warpAffine(cv2.GaussianBlur(np.pad(a, 2), (0, 0), .4 / q), F([[q, 0, x - q * a.shape[1] / 2], [0, q * sq, y - q * sq * a.shape[0] / 2]]), (1920, 1080)); o += (c - o) * m[..., None]
# places read on out/cs.jpg (960x640 a scene), brought to 1920x1080: x * 2, y * 1.6875
P = lambda x, y: (x * 2, y * 1.6875)
A = [("qaf", 854, 245, CREAM), ("kaf", 778, 282, DARK), ("jim", 698, 317, CREAM), ("dad", 843, 366, CREAM), ("lam", 733, 374, CREAM)]
B = [("jim", 855, 326), ("shin", 769, 326), ("ya", 684, 326)]
if __name__ == "__main__":
    for n, v in S.items():
        o, at = scene(n, *v)
        if n == "a": [put(o, k, *at(*P(x, y)), 48, 72, c, .85) for k, x, y, c in A]
        if n == "b": [put(o, k, *at(*P(x, y)), 74, 100, DARK) for k, x, y in B]
        if n == "c": q = (o / 255).astype(F); x, y = at(*P(734, 271)); top_view(q, "arch", x, y, 330, 1.); top_view(q, "dad", x, y, 330, 1.); o = q * 255
        cv2.imwrite(f"cover-scene-{n}.jpg", o.clip(0, 255), [1, 95])
