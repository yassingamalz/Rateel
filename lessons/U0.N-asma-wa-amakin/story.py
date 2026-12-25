"""Names and places: the frames of the story. python story.py -> story/*.jpg (uses the map and the helpers of U1.L1)"""
import json, os, subprocess, sys; _l = os.path.abspath("../U1.L1-al-huruf-al-arabiyya"); sys.path[:0] = ["../engine", _l]; os.environ["Q"] = ".5"
from scenes import *
import maps
import scenes as SC
LA = maps.LA; LA.CITY.update(tanta=(31.0, 30.79)); G = GOLD
J = [("t", "أَسْمَاءٌ وَأَمَاكِنُ", 220), ("t2", "مَنْ هُمْ<q>؟</q> وَأَيْنَ عَاشُوا<q>؟</q>", 110), ("ma", "الْمَشَارِقَةُ", 150), ("mg", "الْمَغَارِبَةُ", 150), ("mas", "أَهْلُ الْمَشْرِقِ", 90), ("mgs", "أَهْلُ الْمَغْرِبِ وَالأَنْدَلُسِ", 90), ("sham", "الشَّامُ", 80), ("iraq", "الْعِرَاقُ", 80), ("magh", "الْمَغْرِبُ", 80), ("anda", "الأَنْدَلُسُ", 80), ("misr", "مِصْرُ", 80),
 ("ns", "نَصْرُ بْنُ عَاصِمٍ اللَّيْثِيُّ", 130), ("bs", "الْبَصْرَةُ", 90), ("ba", "ب", 260), ("ta", "ت", 260), ("tha", "ث", 260), ("nq", "نَقَطَ الْحُرُوفَ الْمُتَشَابِهَةَ", 80),
 ("ah", "عَاصِمٌ وَحَفْصٌ", 150), ("kf", "الْكُوفَةُ", 90), ("as", "عَاصِمٌ", 100), ("hf", "حَفْصٌ", 100), ("hfa", "رِوَايَةُ حَفْصٍ عَنْ عَاصِمٍ", 90),
 ("sh", "الإِمَامُ الشَّاطِبِيُّ", 150), ("shc", "شَاطِبَةُ", 90), ("hz", "الشَّاطِبِيَّةُ", 110), ("hz2", "قَصِيدَةٌ فِي الْقِرَاءَاتِ السَّبْعِ", 80), ("jz", "الإِمَامُ ابْنُ الْجَزَرِيِّ", 150), ("dm", "دِمَشْقُ", 90), ("tb", "طَيِّبَةُ النَّشْرِ", 110), ("tb2", "قَصِيدَةٌ فِي الْقِرَاءَاتِ الْعَشْرِ", 80),
 ("jm", "سُلَيْمَانُ الْجَمْزُورِيُّ", 150), ("tn", "طَنْطَا", 90), ("tu", "تُحْفَةُ الأَطْفَالِ", 110), ("tu2", "أَبْيَاتٌ لِلصِّغَارِ", 80), ("end", "مِنْ شَيْخٍ إِلَى تِلْمِيذٍ", 120)]
os.makedirs("txt2", exist_ok=True); json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt2/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt2/jobs.json", "txt2", "../fonts/hafs.woff2"], check=True)
def ink(k):
    a = cv2.imread(f"txt2/{k}.png", -1)[..., 3].astype(F) / 255; ys, xs = np.where(a > .2); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def tx(o, k, x, y, col=CREAM, q=1., a=None):
    a = ink(k) if a is None else a; a = cv2.resize(a, None, fx=q * .5, fy=q * .5, interpolation=cv2.INTER_AREA)[..., None]; stamp(o, np.dstack([a * col, a]).astype(F), x, y)
def dotted(o, k, x, y, q=1.):
    a = ink(k); n, m, s, _ = cv2.connectedComponentsWithStats((a > .15).astype(np.uint8)); j = 1 + s[1:, 4].argmax(); tx(o, k, x, y, CREAM, q, a * (m == j)); tx(o, k, x, y, G, q, a * (m != j))
BOOK = ((98, 27, 374, 544), (623, 27, 374, 544))
def book(o, i, x, y, h, src="l6books"): b = BOOK[i]; I.glow(o, x, y, h * .9, G, .4); shadow(o, x, y + h * .5, h * .4, h * .06, .5); spr(o, mip(src, b, .85, .95), b[2] / 2, b[3] / 2, x, y, h / b[3], 0., 1.)
new = lambda: np.zeros((H, W, 3), F); LAND = maps.Wide(E); DEEPG = WO.hx("#06302B")
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91]); print(n)
def calm(o, side, a, b):
    v = np.arange(H if side in "top" else W, dtype=F); m = np.clip((b - v) / (b - a), 0, 1); m = m * m * (3 - 2 * m) * .97; m = m[:, None, None] if side == "top" else m[None, :, None]; o[:] = o * (1 - m) + DEEPG * m
def lamp(o, x, y, h):
    """the lamp of U0.L1: the body, and its flame standing on the wick"""
    a = cv2.imread("../engine/img/l1_lamp.png", -1).astype(F) / 255; n, m, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > .3).astype(np.uint8)); big = np.argsort(-st[1:, 4])[:2] + 1; body, fl = big if st[big[0], 2] > st[big[1], 2] else big[::-1]
    def cut(j): x0, y0, w, k = st[j, :4]; b = a[y0:y0 + k, x0:x0 + w].copy(); b[..., 3] *= m[y0:y0 + k, x0:x0 + w] == j; b[..., :3] *= b[..., 3:]; return b
    B, L = cut(body), cut(fl); q = h / B.shape[0]; I.glow(o, x, y - h * .55, h * 1.2, G, .5); rs = lambda b, q: cv2.resize(b, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, rs(B, q), x, y); l = rs(L, q * .8); stamp(o, l, x, y - h / 2 - l.shape[0] * .36)
def arc(p, q, up): u = np.linspace(0, 1, 140)[:, None]; d = np.subtract(q, p); return np.array(p) * (1 - u) + np.array(q) * u + np.array([[0, -up * np.hypot(*d)]]) * np.sin(np.pi * u)
def road(o, a, b, up=.18): LA.dots(o, arc(LAND.at(a), LAND.at(b), up), 1., 0.)
def place(o, cam, side, town, el, size=150):
    LAND.draw(o, cam, 1.); calm(o, "top", 170, 330); calm(o, *(("right", 960, 760) if side == "right" else ("left", 800, 980))); LAND.town(o, town, el, size); return LAND.at(town)
def s0():
    o = new(); LAND.draw(o, maps.CAM["all"], 1.); o *= .42
    for a, b, u in (("basra", "kufa", .12), ("kufa", "shatiba", .37), ("shatiba", "dimashq", -.20), ("dimashq", "tanta", -.2)): road(o, a, b, u)
    for k in ("basra", "kufa", "shatiba", "dimashq", "tanta"): x, y = LAND.at(k); I.glow(o, x, y, 80, G, .8); I.glow(o, x, y, 16, CREAM, 1.)
    m = np.exp(-((np.arange(W) - 960) / 620.)[None] ** 4 - ((np.arange(H) - 510) / 260.)[:, None] ** 4)[..., None].astype(F) * .9; o[:] = o * (1 - m) + DEEPG * .7 * m; tx(o, "t", 960, 400, G); tx(o, "t2", 960, 660); save(o, "1-apertura")
def s1():
    o = new(); LAND.draw(o, maps.CAM["all"], 1.)
    for lon, lat, r in ((-3, 35.5, 400), (40, 33.5, 400)): I.glow(o, *LAND.p(lon, lat), r, G, .34)
    calm(o, "top", 290, 440)
    for k, lon, lat in (("sham", 39.0, 33.1), ("iraq", 44.4, 29.6), ("magh", -3.6, 31.6), ("anda", -4.1, 40.0), ("misr", 27.2, 28.2)): tx(o, k, *LAND.p(lon, lat), CREAM, .9)
    tx(o, "ma", 1560, 130, G); tx(o, "mas", 1560, 250); tx(o, "mg", 420, 130, G); tx(o, "mgs", 420, 250); save(o, "2-oriente-occidente")
def s2():
    o = new(); X, Y = place(o, (54.5, 32.6, 74), "right", "basra", 1); tx(o, "bs", X - 220, Y + 60); tx(o, "ns", 960, 120, G)
    for i, k in enumerate(("ba", "ta", "tha")): dotted(o, k, 1690 - 290 * i, 540, .9)
    tx(o, "nq", 1400, 860); save(o, "3-basra")
def s3():
    o = new(); X, Y = place(o, (40.0, 32.6, 74), "left", "kufa", 2); tx(o, "kf", X - 10, Y + 150); tx(o, "ah", 960, 120, G); lamp(o, 640, 520, 330); lamp(o, 240, 520, 330); u = np.linspace(0, 1, 60); I.line_(o, F(np.stack([560 - 240 * u, 470 - 60 * np.sin(np.pi * u)], 1)), G, 7, .9); tx(o, "as", 640, 770); tx(o, "hf", 240, 770); tx(o, "hfa", 440, 930, G); save(o, "4-kufa")
def s4():
    o = new(); X, Y = place(o, maps.CAM["west"], "right", "shatiba", 3); tx(o, "shc", X - 210, Y - 6); tx(o, "sh", 960, 120, G); book(o, 0, 1440, 500, 430); tx(o, "hz", 1440, 800, G); tx(o, "hz2", 1440, 925); save(o, "5-shatiba")
def s5():
    o = new(); X, Y = place(o, maps.CAM["east"], "left", "dimashq", 0); tx(o, "dm", X + 215, Y - 6); tx(o, "jz", 960, 120, G); book(o, 1, 440, 500, 430); tx(o, "tb", 440, 800, G); tx(o, "tb2", 440, 925); save(o, "6-dimashq")
def s6():
    o = new(); X, Y = place(o, (37.2, 30.4, 74), "right", "tanta", 4, 110); tx(o, "tn", X - 200, Y + 40); tx(o, "jm", 960, 120, G); b = (101, 51, 883, 528); b0 = o.copy(); book(o, 0, 1440, 520, 320); r = o[330:710, 1290:1590]; g = np.clip((r[..., 1] - np.maximum(r[..., 0], r[..., 2])) * 9, 0, 1)[..., None]; w = np.zeros((380, 300, 1), F); w[36:344, 34:266] = 1; w = cv2.GaussianBlur(w, (0, 0), 2)[..., None]; g = g * w * (np.abs(r - b0[330:710, 1290:1590]).sum(-1, keepdims=True) > .06); r[:] = r * (1 - g) + r[..., 1:2] * F((.42, .38, 1.55)) * g; tx(o, "tu", 1440, 790, G); tx(o, "tu2", 1440, 915); save(o, "7-tanta")
def s7():
    o = new(); LAND.draw(o, maps.CAM["all"], 1.); calm(o, "top", 200, 380)
    for a, b, u in (("basra", "kufa", .1), ("kufa", "shatiba", .20), ("shatiba", "dimashq", -.05), ("dimashq", "tanta", -.2)): road(o, a, b, u)
    for i, k in enumerate(("basra", "kufa", "dimashq", "tanta", "shatiba")): LAND.town(o, k, (1, 2, 0, 4, 3)[i], 84)
    p = np.array(LAND.at("tanta")); q = np.array([760, 860]); LA.dots(o, arc(p, q, -.12), 1., 0.); b = (101, 51, 883, 528); I.glow(o, 620, 860, 330, G, .5); spr(o, mip("u0mushaf", b, .85, .95), b[2] / 2, b[3] / 2, 620, 860, 470 / b[2], 0., 1.); tx(o, "end", 960, 130, G); save(o, "8-fine")
if __name__ == "__main__": [globals()[n]() for n in (sys.argv[1:] or ["s%d" % i for i in range(8)])]
