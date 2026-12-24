"""The YouTube cover of a video: the scene painted by ChatGPT (cover-prompt.txt + the scene of the lesson, tools/cover.sh), our words and emblem over it (real font; no words in the painted picture).
One layout for all the videos: scene on the right, emblem and title on the left, bottom right free (YouTube writes the length there).
    python tools/cover.py scene.png cover.jpg "first line, gold" "second line, cream" [size]      (1920x1080, under 2 MB; words 4-5 at most)"""
import cv2, json, os, subprocess, sys, tempfile, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = np.float32; COL = dict(gold="#FFD77A", cream="#FFF6DC")
def put(o, s, cx, cy):
    h, w = s.shape[:2]; x, y = int(cx - w / 2), int(cy - h / 2); a, b, c, d = max(0, y), min(o.shape[0], y + h), max(0, x), min(o.shape[1], x + w); q = s[a - y:b - y, c - x:d - x]; o[a:b, c:d] = o[a:b, c:d] * (1 - q[..., 3:]) + q[..., :3]
def words(lines):
    d = tempfile.mkdtemp(); json.dump([dict(id=f"c{i}", size=s, color=COL[k], html=f"<span style='-webkit-text-stroke:{s * .03:.1f}px {COL[k]}'>{t}</span>") for i, (t, s, k) in enumerate(lines)], open(d + "/j.json", "w")); subprocess.run(["node", R + "/tools/text6.js", d + "/j.json", d, R + "/fonts/hafs.woff2"], check=True); out = []
    for i in range(len(lines)):
        a = cv2.imread(f"{d}/c{i}.png", -1).astype(F) / 255; a[..., :3] *= a[..., 3:]; ys, xs = np.where(a[..., 3] > .2); m = 40; a = cv2.copyMakeBorder(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], m, m, m, m, 0); out.append(cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    return out
def cover(o, lines, path, x=510, y=610, gap=-30, emblem=(510, 180, 250)):
    H, W = o.shape[:2]; o = o.copy(); X, Y = np.arange(W, dtype=F)[None], np.arange(H, dtype=F)[:, None]
    T = words(lines); hs = [t.shape[0] for t in T]; cy = y - (sum(hs) + gap * (len(T) - 1)) / 2
    for t, h in zip(T, hs):
        a = t[..., 3]; k = cv2.copyMakeBorder(a, 60, 60, 60, 60, 0); k = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))); k = np.clip(cv2.GaussianBlur(k, (0, 0), 7) * 1.1, 0, 1); put(o, np.dstack([k * .10, k * .13, k * .02, k * .85]), x, cy + h / 2 + 5); put(o, t, x, cy + h / 2); cy += h + gap
    if emblem:
        ex, ey, eh = emblem; g = np.exp(-((X - ex) ** 2 + (Y - ey) ** 2) / (eh * .75) ** 2)[..., None] * .09; o = o * (1 - g) + F((122, 215, 255)) / 255 * g
        e = cv2.imread(R + "/U0.L0-intro/emblem.webp", -1).astype(F) / 255; e[..., :3] *= e[..., 3:]; ys, xs = np.where(e[..., 3] > .1); e = e[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; put(o, cv2.resize(e, None, fx=eh / e.shape[0], fy=eh / e.shape[0], interpolation=cv2.INTER_AREA), ex, ey)
    cv2.imwrite(path, np.uint8(np.clip(o, 0, 1) * 255), [1, 93]); print(path, os.path.getsize(path) // 1024, "KB")
if __name__ == "__main__":
    a = cv2.imread(sys.argv[1]).astype(F) / 255; h, w = a.shape[:2]; k = max(1920 / w, 1080 / h); a = cv2.resize(a, (round(w * k), round(h * k)), interpolation=cv2.INTER_CUBIC); y0, x0 = (a.shape[0] - 1080) // 2, (a.shape[1] - 1920) // 2; T = sys.argv[3:]; z = float(T.pop()) if T[-1].isdigit() else 0
    ws = [(t, z or 230, c) for t, c in zip(T, ("gold", "cream", "cream"))]; z = z or min(230, 230 * 900 / max(q.shape[1] - 40 for q in words(ws))); a = a[y0:y0 + 1080, x0:x0 + 1920]; g = a.mean(2, keepdims=True); a = (a * .93 + g * .07) * F((.93, .98, 1)); cover(np.clip(a, 0, 1),   # the painted green is a little stronger than the sea of the film: brought to it
        [(t, z, c) for t, _, c in ws], sys.argv[2])
