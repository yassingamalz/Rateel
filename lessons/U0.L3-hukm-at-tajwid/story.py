"""One real frame for each place, for the owner: PYTHONPATH=../engine python story.py [names] -> story/"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
Q = "<span style='font-family:FreeSerif'>؟</span>"
J = [("ttl", "حُكْمُ التَّجْوِيدِ", 170), ("lahn", "اللَّحْنُ: الْمَيْلُ عَنِ الصَّوَابِ", 124), ("jali", "اللَّحْنُ الْجَلِيُّ", 120), ("khafi", "اللَّحْنُ الْخَفِيُّ", 120), ("tha", "ث", 330), ("sin", "س", 330), ("w1", "فَكَثَّرَكُمۡ", 120), ("nun", "نۡ", 330),
     ("sawab", "الصَّوَابُ", 74), ("v", "سُوٓءَ ٱلۡعَذَابِ", 170), ("g1", "فِي التَّلَقِّي", 84), ("g2", "فِي التِّلَاوَةِ الْمُعْتَادَةِ", 84), ("d2", "مِنَ الْمُتْقِنِ", 84), ("d3", "مِنْ عَامَّةِ الْمُسْلِمِينَ", 70), ("r1", "حَرَامٌ", 84), ("r2", "مَعِيبٌ", 84), ("r3", "لَا شَيْءَ عَلَيْهِ", 78), ("same", "اللَّحْنُ الْخَفِيُّ نَفْسُهُ", 100), ("tab", "طَبَقَاتُ الصَّوْتِ", 124), ("arab", "لُحُونُ الْعَرَبِ", 150), ("arab2", "الْقِرَاءَةُ بِالطَّبْعِ وَالسَّلِيقَةِ", 100), ("khword", "أَنفُسَكُمۡ", 170)]
def jobs(): json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
new = lambda: np.zeros((H, W, 3), F)
T = lambda kind, job, w=122: lambda o, x, y, q: tile(o, x, y, w * q, kind, job)
BX, BY, BQ = 930, 1022, 1.15
def s01(): o = new(); quay(o); text(o, "ttl", 960, 160); save(o, "02-molo")
def s02(): o = new(); house(o); balance(o, BX, BY, BQ, .13, needle=.30); text(o, "lahn", 960, 130, None, GOLD); save(o, "03-pende")
def s03(): o = new(); house(o); balance(o, BX, BY, BQ, -.22, T("coral", "sin"), T("green", "tha"), -.6, CORAL); text(o, "jali", 960, 130, None, CORAL); save(o, "04-chiaro")
def s04():
    o = new(); house(o); balance(o, BX, BY, BQ, -.02, T("green", "nun"), T("green", "nun"), -.10, AMBER); o[:] = warp(o, 2.3, BX, 400, 960, 760); dark(o, 960, 300, 1500, 700, .35)
    dial(o, 960, 905, 1180, -.13, AMBER); text(o, "khafi", 960, 130, None, AMBER); save(o, "05-nascosto")
def s05():
    o = new(); house(o); a = matte(E.img("reciter"), .95, .95); f = 520 / a.shape[1]; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); shadow(o, 1540, 1010, 330, 34, .5); stamp(o, a, 1540, 1030 - a.shape[0] / 2)
    dial(o, 720, 860, 420, 0.); text(o, "v", 720, 400); save(o, "06-husary")
def s11():
    o = new(); doors(o); text(o, "same", 960, 100, None, AMBER); text(o, "g1", 1580, 235, None, GOLD); text(o, "g2", 650, 235, None, GOLD); I.line_(o, F([[300, 300], [1000, 300]]), GOLD, 4, .8); I.line_(o, F([[1450, 300], [1710, 300]]), GOLD, 4, .8)
    for x, a, b, c in ((1580, None, "r1", CORAL), (960, "d2", "r2", AMBER), (340, "d3", "r3", CREAM)): a and text(o, a, x, 358, None, CREAM, 1., .42); dial(o, x, 700, 270, -.13, AMBER); letter(o, b, x, 778, 236, 74, c)
    save(o, "07-tre-archi")
def s13():
    o = new(); stairs(o); text(o, "tab", 1180, 190, None, GOLD); xs = [1920 - 137 - 273 * i for i in range(7)]; ys = [805 - 97 * i for i in range(7)]; ST = 1
    Y = lambda i: 1080 * (631 - 360 - 32.2 * i) / 360 - 6
    for i in range(1, 6):
        a, b = 1920 * (549 - 91.3 * (i - 1)) / 640 , 1920 * (549 - 91.3 * i) / 640; y = Y(i) - 46; u = np.linspace(a - 26, b + 26, 40)
        if i != 3: I.glow(o, (a + b) / 2, y, 130, GOLD, .35); I.line_(o, F(np.stack([u, np.full(40, y)], 1)), GOLD, 12, .95)
        else: [I.line_(o, F(np.stack([np.linspace(b + 30 + 76 * j, b + 30 + 76 * j + 46, 8), np.full(8, y - (0, 34, 10)[j])], 1)), CORAL, 12, .95) for j in range(3)]
    save(o, "08-scala")
def s15(): o = new(); seawall(o); text(o, "arab", 960, 260, None, GOLD); text(o, "arab2", 960, 440); balance(o, 960, 1010, .62, 0., needle=0.); save(o, "09-mura")
if __name__ == "__main__":
    if sys.argv[1:] == ["text"]: jobs()
    else: [globals()[n]() for n in sys.argv[1:]]
