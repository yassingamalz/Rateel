"""Pictures of the story for the owner (story/*.jpg). run: PYTHONPATH=../engine python story.py"""
import cv2, json, math, os, subprocess, sys, numpy as np
import core as E, world as WO, islands as I
from islands import W, H, F, GOLD, CREAM, NAMES, POS, glow, over, poly, line_, put_e
os.makedirs("txt", exist_ok=True); os.makedirs("story", exist_ok=True)
g, c = "#FFD77A", "#F6EBCB"
J = [("i1", "ض", 300, g), ("i5", "ن", 300, g), ("i6", "آ", 300, g), ("i7a", "بَ", 300, "#1B5A41"), ("i7b", "بُ", 300, "#1B5A41"), ("i7c", "بِ", 300, "#1B5A41"), ("i10", "أ", 300, g), ("v", "وَرَتِّلِ ٱلۡقُرۡءَانَ تَرۡتِيلًا", 170, c), ("v1", f"<span style='color:{g}'>وَرَتِّلِ</span> ٱلۡقُرۡءَانَ تَرۡتِيلًا", 170, c), ("ref", "سُورَةُ الْمُزَّمِّلِ", 60, g), ("name", "رَتِّلْ", 330, g), ("q", "؟", 260, g), ("w1", "صُورَةٌ", 80, c), ("w2", "آيَاتٌ", 80, c), ("w3", "أَسْئِلَةٌ", 80, c), ("go", "هَيَّا نَبْدَأُ", 170, g), ("s1", "ع", 300, g), ("s2", "ق", 300, g), ("va", "وَرَتِّلِ", 190, c), ("vb", "ٱلۡقُرۡءَانَ", 190, c), ("vc", "تَرۡتِيلًا", 190, c), ("vv", " ".join(f"<span style='color:{k}'>{w}</span>" for w, k in zip("وَرَتِّلِ ٱلۡقُرۡءَانَ تَرۡتِيلًا".split(), ("#FF0000", "#00FF00", "#0000FF"))), 190, c)] + [(f"n{i}", n, 104, c) for i, n in enumerate(NAMES)]
if "text" in sys.argv: json.dump([dict(id=i, html=h if i != "q" else "<span style='font-family:FreeSerif'>؟</span>", size=s, color=k) for i, h, s, k in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
_c = {}
def T(k, h=None):
    if (k, h) not in _c:
        a = cv2.imread(f"txt/{k}.png", -1).astype(F) / 255; a[..., :3] *= a[..., 3:]; ys, xs = np.where(a[..., 3] > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0] if h else .5; _c[k, h] = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
    return _c[k, h]
def text(o, k, x, y, h=None, a=1., dark=.45):
    s = T(k, h); hh, w = s.shape[:2]; m = np.exp(-((WO.X[None] - x) / (w * .62)) ** 2 - ((WO.Y - y) / (hh * 1.0)) ** 2)[..., None] * dark; o[:] = o * (1 - m) + I.SEA1 * .5 * m; WO.put(o, s * a, x - w / 2, y - hh / 2)
import painted; M = (painted.Painted if os.environ.get("ART", "1") == "1" else I.Map)(E, T); o = np.zeros((H, W, 3), F)
def on(i, z, dx=0, dy=40): return (POS[i][0] + dx, POS[i][1] + dy, z)
def arch(o, x, y, w, h):
    glow(o, x, y, h * .8, GOLD, .28); im = np.zeros((H, W, 4), F)
    for k, col in ((12, GOLD), (0, I.hx("#0C3B2F"))): r = w / 2 + k; th = np.linspace(0, np.pi, 40); poly(im, np.vstack([[(x + r, y + h / 2 + k)], np.stack([x + r * np.cos(th), y - h / 2 + r - k - r * np.sin(th) * (1 + .12 * np.sin(th) ** 6)], 1), [(x - r, y + h / 2 + k)]]), col)
    o[:] = o * (1 - im[..., 3:]) + im[..., :3]
def nm(k, x, y, h=130, c=CREAM): M.name(o, k, x, y, 2., h, 1., c)
def scene(n):
    if n == 1: M.draw(o, on(0, .55, -900, -900), 1, -1); o[:] = cv2.GaussianBlur(o, (0, 0), 5) * .42; glow(o, 960, 215, 420, GOLD, .25); d = lambda x, y, r_: np.clip(r_ - np.hypot(WO.X[None] - x, WO.Y - y) + .5, 0, 1); m = (d(960, 215, 96) * (1 - d(1000, 193, 82)))[..., None]; o[:] = o * (1 - m) + GOLD * m; text(o, "v1", 960, 560, dark=.3); text(o, "ref", 960, 760, dark=0)
    if n == 2:
        M.draw(o, on(0, .95, -420, -330), 2, .02, 1, 1); nm("name", 470, 520, 330, GOLD); u = np.linspace(0, 1, 90); l = np.stack([600 + 758 * u, 400 + 10 * u - 230 * np.sin(np.pi * u) + 26 * np.sin(u * 14) * (1 - u)], 1); line_(o, l, GOLD, 18, .2); line_(o, l, CREAM * .4 + GOLD * .6, 5, .95); glow(o, *l[-1], 90, CREAM, .9)
    if n == 3: M.draw(o, on(1, 1.05), 2, 1.3); nm("n1", 960, 965)
    if n == 4: M.draw(o, on(5, 1.05), 2, 5.5); nm("n5", 960, 965)
    if n == 5: M.draw(o, on(6, .84, 520, 50), 2, 7.3); nm("n6", 540, 930, 120); nm("n7", 1390, 930, 120)
    if n == 6: M.draw(o, on(11, 1.05), 2, 11.4); nm("n11", 960, 965)
    if n == 7:
        M.draw(o, (2550, 1420, .6), 2, 12.3); o[:] = cv2.GaussianBlur(o, (0, 0), 4) * .42
        for x, k in ((1500, "w1"), (960, "w2"), (420, "w3")): arch(o, x, 470, 400, 640); text(o, k, x, 910, dark=0)
        for k, x, h in (("i5", 1500, 300), ("q", 420, 330)): a = I.flat(T(k, h), GOLD); WO.put(o, a, x - a.shape[1] / 2, 480 - a.shape[0] / 2)
        r = E.img("reciter"); r = cv2.resize(r, None, fx=430 / r.shape[0], fy=430 / r.shape[0], interpolation=3); WO.put(o, r, 960 - r.shape[1] / 2, 330)
    if n == 8: M.draw(o, (2550, 1410, .355), 2, 12.3)
    if n == 9: M.draw(o, on(0, 1., 0, 45), 2, .02); glow(o, 960, 640, 420, GOLD, .4); nm("go", 960, 1010, 165, GOLD)
    f = np.uint8(np.clip(o, 0, 1) * 255); cv2.imwrite(f"story/{n:02d}.jpg", cv2.resize(f, (1280, 720), interpolation=cv2.INTER_AREA), [1, 88])
if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:] if a.isdigit()] or range(1, 10): scene(n)
