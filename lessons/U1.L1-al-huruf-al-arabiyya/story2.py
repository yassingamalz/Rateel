"""The frames of the second round (2026-12-25): what the names mean. python story2.py -> story/n*.jpg"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
import maps
J = [("ma", "الْمَشَارِقَةُ", 150), ("mg", "الْمَغَارِبَةُ", 150), ("mas", "أَهْلُ الْمَشْرِقِ", 90), ("mgs", "أَهْلُ الْمَغْرِبِ وَالأَنْدَلُسِ", 90), ("sham", "الشَّامُ", 80), ("iraq", "الْعِرَاقُ", 80), ("magh", "الْمَغْرِبُ", 80), ("anda", "الأَنْدَلُسُ", 80),
 ("sh", "الإِمَامُ الشَّاطِبِيُّ", 150), ("shc", "شَاطِبَةُ", 90), ("hz", "حِرْزُ الأَمَانِي", 110), ("hz2", "قَصِيدَةٌ فِي الْقِرَاءَاتِ السَّبْعِ", 80), ("jz", "الإِمَامُ ابْنُ الْجَزَرِيِّ", 150), ("dm", "دِمَشْقُ", 90), ("tb", "طَيِّبَةُ النَّشْرِ", 110), ("tb2", "قَصِيدَةٌ فِي الْقِرَاءَاتِ الْعَشْرِ", 80),
 ("hf", "رِوَايَةُ حَفْصٍ عَنْ عَاصِمٍ", 130), ("hf2", "مِنْ طَرِيقِ الشَّاطِبِيَّةِ", 100), ("ns", "نَصْرُ بْنُ عَاصِمٍ اللَّيْثِيُّ", 120), ("ns2", "مِنْ عُلَمَاءِ الْبَصْرَةِ فِي الْعِرَاقِ", 84)]
os.makedirs("txt2", exist_ok=True); json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt2/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt2/jobs.json", "txt2", "../fonts/hafs.woff2"], check=True)
_t = {}
def tx(o, k, x, y, col=CREAM, q=1.):
    a = cv2.imread(f"txt2/{k}.png", -1)[..., 3].astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h = dict((i, s) for i, _, s in J)[k]
    q = q * float(os.environ.get("Q", .5)); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)[..., None]; stamp(o, np.dstack([a * col, a]).astype(F), x, y)
BOOK = ((98, 27, 374, 544), (623, 27, 374, 544))
def book(o, i, x, y, h): b = BOOK[i]; I.glow(o, x, y, h * .9, GOLD, .4); shadow(o, x, y + h * .5, h * .4, h * .06, .5); spr(o, mip("l6books", b, .85, .95), b[2] / 2, b[3] / 2, x, y, h / b[3], 0., 1.)
new = lambda: np.zeros((H, W, 3), F); LAND = maps.Wide(E)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
DEEPG = WO.hx("#06302B")
def calm(o, side, a, b):
    """a quiet part of the map for the words: from a (full) to b (nothing)"""
    v = np.arange(H if side == "top" else W, dtype=F); m = np.clip((b - v) / (b - a), 0, 1); m = m * m * (3 - 2 * m) * .97; m = m[:, None, None] if side == "top" else m[None, :, None]; o[:] = o * (1 - m) + DEEPG * m
def n1():
    o = new(); LAND.draw(o, maps.CAM["all"], 1.)
    for lon, lat, r in ((-3, 35.5, 400), (40, 33.5, 400)): I.glow(o, *LAND.p(lon, lat), r, GOLD, .34)
    calm(o, "top", 290, 440)
    for k, lon, lat in (("sham", 39.0, 33.1), ("iraq", 44.4, 29.6), ("magh", -3.6, 31.6), ("anda", -4.1, 40.0)): tx(o, k, *LAND.p(lon, lat), CREAM, .9)
    tx(o, "ma", 1560, 130, GOLD); tx(o, "mas", 1560, 250); tx(o, "mg", 420, 130, GOLD); tx(o, "mgs", 420, 250); save(o, "n1-mashriq-maghrib")
def n2():
    o = new(); LAND.draw(o, maps.CAM["west"], 1.); calm(o, "top", 170, 330); calm(o, "right", 960, 760); LAND.town(o, "shatiba", 3, 150); X, Y = LAND.at("shatiba"); tx(o, "shc", X - 210, Y - 6); tx(o, "sh", 960, 120, GOLD); book(o, 0, 1440, 500, 430); tx(o, "hz", 1440, 800, GOLD); tx(o, "hz2", 1440, 925); save(o, "n2-shatibi")
def n3():
    o = new(); LAND.draw(o, maps.CAM["east"], 1.); calm(o, "top", 170, 330); calm(o, "left", 800, 980); LAND.town(o, "dimashq", 0, 150); X, Y = LAND.at("dimashq"); tx(o, "dm", X + 215, Y - 6); tx(o, "jz", 960, 120, GOLD); book(o, 1, 440, 500, 430); tx(o, "tb", 440, 800, GOLD); tx(o, "tb2", 440, 925); save(o, "n3-jazari")
def n4():
    o = new(); lay(o, "l6b_sheet"); book(o, 0, 1380, 560, 380); b = (101, 51, 883, 528); I.glow(o, 620, 560, 420, GOLD, .3); spr(o, mip("u0mushaf", b, .85, .95), b[2] / 2, b[3] / 2, 620, 560, 640 / b[2], 0., 1.); u = np.linspace(0, 1, 60); I.line_(o, F(np.stack([1190 - 260 * u, 560 - 40 * np.sin(np.pi * u)], 1)), GOLD, 7, .9); tx(o, "hf", 960, 180, GOLD); tx(o, "hf2", 960, 900); save(o, "n4-hafs")
if __name__ == "__main__": [globals()[n]() for n in ("n1", "n2", "n3", "n4")]
