"""One real frame for each place, for the owner: python story.py text; python story.py [names] -> story/"""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
J = [("ttl", "الْبَسْمَلَةُ وَأَحْكَامُهَا", 170), ("bas", "الْبَسْمَلَةُ", 200), ("every", "فِي ابْتِدَاءِ كُلِّ سُورَةٍ", 130), ("n0", "الْفَاتِحَةُ", 90), ("n1", "الْبَقَرَةُ", 90), ("n2", "آلُ عِمْرَانَ", 90), ("taw", "إِلَّا سُورَةَ التَّوْبَةِ", 140),
     ("v1", "بَرَآءَةٞ مِّنَ ٱللَّهِ وَرَسُولِهِۦٓ إِلَى", 130), ("v2", "ٱلَّذِينَ عَٰهَدتُّم مِّنَ ٱلۡمُشۡرِكِينَ", 130), ("aw", "أَوَّلُ السُّورَةِ", 90), ("aw2", "لَا بُدَّ مِنْهَا إِلَّا التَّوْبَةَ", 70), ("wa", "وَسَطُ السُّورَةِ", 90), ("wa2", "أَنْتَ مُخَيَّرٌ", 90),
     ("sh", "ٱلشَّيۡطَٰنُ يَعِدُكُمُ ٱلۡفَقۡرَ", 150), ("sh2", "الأَوْلَى أَلَّا تُبَسْمِلَ", 96), ("il", "إِلَيۡهِ يُرَدُّ عِلۡمُ ٱلسَّاعَةِ", 150), ("il2", "قَدْ تَتَعَيَّنُ الْبَسْمَلَةُ", 96), ("ikh", "آخِرُ الإِخْلَاصِ", 90), ("fal", "أَوَّلُ الْفَلَقِ", 90),
     ("w1", "قَطْعُ الْجَمِيعِ", 140), ("w2", "قَطْعٌ ثُمَّ وَصْلٌ", 140), ("w3", "وَصْلُ الْجَمِيعِ", 140), ("w4", "الْوَجْهُ الْمَمْنُوعُ", 140), ("qat", "قَطْعٌ", 90), ("wasl", "وَصْلٌ", 90), ("why", "يُوهِمُ أَنَّ الْبَسْمَلَةَ لِلسُّورَةِ الْمُنْقَضِيَةِ", 90), ("ok", "جَائِزٌ", 90), ("no", "مُمْتَنِعٌ", 90),
     ("q", "أَيُّ سُورَةٍ لَا يُبْتَدَأُ أَوَّلُهَا بِالْبَسْمَلَةِ<q>؟</q>", 100), ("qa", "سُورَةُ الْفَاتِحَةِ", 90), ("qb", "سُورَةُ التَّوْبَةِ", 90), ("qc", "سُورَةُ الْفَلَقِ", 90)]
def jobs(): json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
new = lambda: np.zeros((H, W, 3), F)
def a1(): o = new(); shore(o); text(o, "ttl", 960, 190, None, GOLD); save(o, "01-riva")
def a2():
    o = new(); sea(o, moon=(1700, 130, 40))
    for i, x, n in ((0, 1600, "n0"), (1, 960, "n1"), (2, 330, "n2")): isle(o, i, x, 760, 500); text(o, n, x - 20, 262, 62, CREAM); I.glow(o, x, 560, 260, GOLD, .16)
    boat(o, 1330, 960, 470, 0., "bas"); text(o, "every", 960, 118, None, GOLD); save(o, "02-isole")
def a3(): o = new(); tawba(o); I.line_(o, F([[960, 1070], [960, 740]]), GOLD, 10, .9); I.glow(o, 960, 740, 200, GOLD, .5); text(o, "taw", 960, 190, None, GOLD); save(o, "03-tawba")
def a4():
    o = new(); pavilion(o); a = matte(E.img("reciter"), .95, .95); f = 560 / a.shape[1]; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); shadow(o, 1530, 1010, 340, 34, .5); stamp(o, a, 1530, 1030 - a.shape[0] / 2); text(o, "v1", 640, 370, None, GOLD); text(o, "v2", 640, 580); save(o, "04-husary")
def mid(o, bx, bw=430, yw=870, lit=(1, 1)):
    longisle(o); bridge(o, 960, 752); boat(o, bx, yw, bw, 0., "bas")
    if lit[0]: I.line_(o, F([[960, 1075], [960, 700]]), GOLD, 10, .9); I.glow(o, 960, 690, 150, GOLD, .5)
def a5():
    o = new(); mid(o, 1450); I.line_(o, F([[960, 700], [60, 690]]), GOLD, 8, .8)
    text(o, "aw", 1720, 270, 78, GOLD); text(o, "aw2", 1680, 385, 62); text(o, "wa", 960, 270, 82, GOLD); text(o, "wa2", 960, 385, 78); save(o, "05-meta")
def a6(): o = new(); mid(o, 1660, 380, 850); text(o, "sh2", 960, 130, None, GOLD); text(o, "sh", 960, 330); save(o, "06-meglio-senza")
def a7(): o = new(); mid(o, 1450, 470, 880, (0, 0)); I.line_(o, F([[1250, 772], [990, 712]]), GOLD, 9, .9); I.glow(o, 960, 690, 150, GOLD, .5); text(o, "il2", 960, 130, None, GOLD); text(o, "il", 960, 330); save(o, "07-pronome")
YW, BW = 912, 640
def way(o, r, l, ttl, col=GOLD, dx=0):
    """r, l = plank at the right (surah that is over), at the left (surah that comes): 1 down, 0 up"""
    bad = r and not l; sea(o, 0., 1.); (hr, yr), sr = quay(o, 1, YW, job="ikh", col=CORAL if bad else CREAM); (hl, yl), sl = quay(o, -1, YW, job="fal"); x = 960 + dx; boat(o, x, YW, BW, 0., "bas", still=True); (xl, ye), (xr, _) = ends(x, YW, BW)
    plank(o, hr, yr, xr, 0. if r else 1., 1); plank(o, hl, yl, xl, 0. if l else 1., -1); y = yr - 22; c = CORAL if bad else GOLD; z = [hr + 170, x + 150, x - 150, hl - 170]
    if r and l: beam(o, z[0], z[3], y)
    elif l: beam(o, x + 150, z[3], y); spark(o, z[0], y)
    elif r: beam(o, z[0], x - 150, y, c); spark(o, z[3], y)
    else: [spark(o, v, y) for v in (z[0], x, z[3])]
    text(o, ttl, 960, 120, None, col)
    for on, xx in ((r, (hr + xr) / 2 + 6), (l, (hl + xl) / 2 - 6)): text(o, "wasl" if on else "qat", xx, 455, 96, c if on else CREAM)
    return o
def a8(): q = [way(new(), *a) for a in ((0, 0, "w1"), (0, 1, "w2"), (1, 1, "w3"), (1, 0, "w4", CORAL))]; q = [cv2.resize(v, (954, 537), interpolation=cv2.INTER_AREA) for v in q]; g = np.zeros((537, 12, 3), F); o = np.vstack([np.hstack([q[1], g, q[0]]), np.zeros((6, 1920, 3), F), np.hstack([q[3], g, q[2]])]); save(o, "08-quattro-modi"); save(way(new(), 0, 1, "w2"), "08-modo-2")
def a9():
    o = way(new(), 1, 0, "w4", CORAL, 26); x0, x1, y = 760, 1850, 312; I.line_(o, F([[x0, y + 40], [x0, y], [x1, y], [x1, y + 40]]), CORAL, 6, .95); text(o, "why", 1130, 230, 72, CREAM); save(o, "09-vietato")
def a10():
    o = new(); sea(o, moon=(1700, 150, 46)); lay(o, "l5b_shore"); text(o, "q", 900, 150, None, GOLD)
    for i, (n, y) in enumerate((("qa", 350), ("qb", 560), ("qc", 770))): sail(o, 960, y, 700, 1 if i == 1 else 2); i == 1 and I.glow(o, 960, y, 360, GOLD, .15); text(o, n, 960, y + 16, 70, CREAM, 1. if i == 1 else .6)
    save(o, "10-quiz")
if __name__ == "__main__":
    if sys.argv[1:] == ["text"]: jobs()
    else: [globals()[n]() for n in sys.argv[1:]]
