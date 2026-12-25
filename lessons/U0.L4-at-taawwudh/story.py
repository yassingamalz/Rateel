"""The frames of the story for the owner, with the real painted places. python story.py [s1 ...] -> story/"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
J = [("ttl", "التَّعَوُّذُ", 190), ("ist", "أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ", 116), ("v1", "فَإِذَا قَرَأۡتَ ٱلۡقُرۡءَانَ فَٱسۡتَعِذۡ", 120), ("v2", "بِٱللَّهِ مِنَ ٱلشَّيۡطَٰنِ ٱلرَّجِيمِ", 120), ("both", "لَا بُدَّ مِنْهُ فِي الْحَالَيْنِ", 110), ("aw", "أَوَّلُ السُّورَةِ", 72), ("wa", "وَسَطُ السُّورَةِ", 72), ("t0", "التَّعَوُّذُ", 84), ("t1", "الْبَسْمَلَةُ", 84), ("t2", "أَوَّلُ التِّلَاوَةِ", 74), ("ls", "التَّعَوُّذْ", 74), ("w", "وَصْلٌ", 84), ("k", "قَطْعٌ", 84),
     ("n1", "قَطْعُ الْجَمِيعِ", 110), ("n2", "قَطْعٌ ثُمَّ وَصْلٌ", 110), ("n3", "وَصْلٌ ثُمَّ قَطْعٌ", 110), ("n4", "وَصْلُ الْجَمِيعِ", 110), ("r0", "الرَّجِيمْ", 190), ("r1", "الرَّجِيمِ", 190), ("b", "بِسۡمِ", 190), ("iq", "ٱقۡرَأۡ", 190), ("rh", "ٱلرَّحِيمِ", 190), ("qz", "كَمْ وَجْهًا يَجُوزُ عِنْدَ التَّعَوُّذِ وَالْبَسْمَلَةِ<span style=\"font-family:sans-serif;font-size:.8em\"> ؟</span>", 110), ("o1", "وَجْهٌ وَاحِدٌ", 84), ("o2", "وَجْهَانِ", 84), ("o3", "أَرْبَعَةُ أَوْجُهٍ", 84), ("irab", "عِنْدَ الْوَصْلِ تُكْسَرُ الْمِيمُ", 100)]
os.makedirs("txt", exist_ok=True); json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
new = lambda: np.zeros((H, W, 3), F)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
def s1(): o = new(); gate(o, 1.); wind(o, 1.); lantern(o, 1690, 150, 150, .9, .10); text(o, "ttl", 956, 190, None, GOLD); save(o, "1-fuori")
def s2(): o = new(); gate(o, 1.); wind(o, 1.); lantern(o, 1690, 150, 150, 0., .10); dark(o, 760, 130, 760, 120, .4); text(o, "ist", 760, 130, None, GOLD); save(o, "2-rifugio")
def s3(): o = new(); iwan(o, 1.); text(o, "v1", 1290, 330); text(o, "v2", 1290, 530); save(o, "3-recitazione")
def s4():
    o = new(); wall(o, 1.); text(o, "both", 385, 430)
    for x, k in zip(GX, ("aw", "wa")): text(o, k, x, 270, None, GOLD)
    for i in range(9): small(o, 1800 - 200 * i, 955, 150, float(i >= 5))
    x = GX[1]; u = np.linspace(0, math.pi / 2, 30); I.line_(o, F(np.concatenate([[(GX[1], 775), (x, 890)], np.stack([x - 100 + 100 * np.cos(u), 890 + 100 * np.sin(u)], 1), [(0, 990)]])), GOLD, 7, .8)
    save(o, "4-due-porte")
def s5():
    for n, (a, b) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
        o = new(); towers(o, 1., a, b); text(o, f"n{n + 1}", 960, 150, None, GOLD)
        for x in TX: orb(o, x, YL)
        for i, d in enumerate((a, b)):
            x = (TX[i] + TX[i + 1]) / 2
            if d: I.line_(o, F([(TX[i], YL), (TX[i + 1], YL)]), GOLD, 9, 1.); I.glow(o, x, YL, 180, GOLD, .3)
            text(o, "w" if d else "k", x, 330 if d else 660, None, GOLD if d else CREAM)
        save(o, f"5-modo-{n + 1}")
    S = [cv2.resize(cv2.imread(f"story/5-modo-{k}.jpg"), (955, 537), interpolation=cv2.INTER_AREA) for k in (1, 2, 3, 4)]; g = np.full((1084, 1920, 3), 24, np.uint8); [g.__setitem__((slice(y, y + 537), slice(x, x + 955)), s) for s, (x, y) in zip(S, ((965, 0), (0, 0), (965, 547), (0, 547)))]; cv2.imwrite("story/5-quattro-modi.jpg", g, [1, 91])
def s6():
    o = new(); lay(o, "l4b_sea"); dark(o, 960, 540, 1100, 520, .45); text(o, "irab", 960, 120, None, GOLD)
    text(o, "r0", 1450, 340); text(o, "b", 480, 340); text(o, "r1", 1450, 610, None, GOLD); text(o, "b", 480, 610, None, GOLD); text(o, "rh", 1450, 890, None, GOLD); text(o, "iq", 480, 890, None, GOLD)
    for y, d in ((340, 0), (610, 1), (890, 1)):
        if d: I.line_(o, F([(1170, y), (690, y)]), GOLD, 9, 1.); I.glow(o, 930, y, 170, GOLD, .4)
        else: WO.disc(o, 1150, y, 13, CREAM, 1.); WO.disc(o, 700, y, 13, CREAM, 1.)
        text(o, "w" if d else "k", 930, y - 62, None, GOLD if d else CREAM)
    save(o, "6-la-mim")
def s7():
    o = new(); court(o, t=1., mushaf=0.); text(o, "qz", 960, 250)
    for i, (k, c) in enumerate((("o1", 0), ("o2", 0), ("o3", 1))): x = 1390 - 450 * i; plate(o, x, 560, 420, 170, c); text(o, k, x, 566, None, CREAM, 1., .44)
    save(o, "7-quiz")
def s8(): o = new(); court(o, t=1.); text(o, "ttl", 960, 330, None, GOLD); save(o, "2-mushaf")
for n in sys.argv[1:] or ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8"]: globals()[n]()
