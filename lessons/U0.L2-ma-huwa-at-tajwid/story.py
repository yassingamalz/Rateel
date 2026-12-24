"""One real frame for each place, for the owner: PYTHONPATH=../engine python story.py -> story/"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
Q = "<span style='font-family:FreeSerif'>؟</span>"
J = [("jim", "ج", 330), ("nun", "نۡ", 330), ("ttl", "مَا هُوَ عِلْمُ التَّجْوِيدِ" + Q, 130), ("t1", "التَّجْوِيدُ لُغَةً: التَّحْسِينُ", 130), ("t2", "التَّكْرَارُ عَلَى اللَّفْظِ الْمُتَلَقَّى", 100), ("m1", "الْمَخْرَجُ", 130), ("m3", "الصِّفَاتُ الْعَرَضِيَّةُ", 130), ("v", "ٱلۡحَمۡدُ لِلَّهِ رَبِّ ٱلۡعَٰلَمِينَ", 128), ("t3", "التَّرْتِيلُ", 150), ("v1", "التَّحْقِيقُ", 80), ("v2", "التَّدْوِيرُ", 80), ("v3", "الْحَدْرُ", 80)]
json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
new = lambda: np.zeros((H, W, 3), F); os.makedirs("story", exist_ok=True)
def s01():
    o = new(); street(o, 1., 0., lambda r: (bench(r, SX, 930, 1000), gem(r, SX, 660, 270, 0., k=.3))); text(o, "ttl", 960, 190); save(o, "02-via")
def shop(o, x=SX, w=1300): room(o, 1.); bench(o, x, 960, w)
def s02(): o = new(); shop(o); shadow(o, SX, 868, 210, 24); gem(o, SX, 640, 285, .52); stamp(o, ob("l2_cloth", CLOTH, 270, 1., .92), SX - 12, 745); text(o, "t1", 1190, 230); save(o, "03-bottega")
def cave(o): inside(o, 1.); gem(o, 760, 570, 330)
def s03(): o = new(); cave(o); I.glow(o, 730, 640, 150, CREAM, .9); I.put_e(o, 730, 640, 9, 9, CREAM); [I.ring(o, 730, 640, r, r, GOLD, .7 - .2 * j, 3) for j, r in enumerate((40, 74, 108))]; text(o, "m1", 960, 190, None, GOLD); save(o, "04-dentro-punto")
def s04():
    o = new(); cave(o); gem(o, 1240, 570, 330, k=.6, jim="nun")
    for j in range(3): u = np.linspace(0, 1, 60); I.line_(o, np.stack([1070 - 140 * u, 556 + 26 * (j - 1) + 9 * np.sin(u * 7 + j)], 1), GOLD, 5, .95 - .2 * abs(j - 1))
    I.glow(o, 1000, 560, 190, GOLD, .5); text(o, "m3", 960, 190, None, GOLD); save(o, "05-dentro-vicino")
def s07():
    o = new(); shop(o, 1140, 1320)
    for j, (x, b) in enumerate(((1400, (166, 110, 372, 586)), (880, (863, 110, 371, 586)))): shadow(o, x, 885, 160, 22, .5); stamp(o, ob("l2_stand", b, 270, 1., .86), x, 690); gem(o, x, 575, 190, k=1.8 if j == 0 else .8, cut=None if j == 0 else .74)
    for k in range(4): u = np.linspace(-.7, .7, 60); r = 150 + 62 * k; I.line_(o, np.stack([1400 - r * np.cos(u), 575 + r * np.sin(u)], 1), GOLD, 5, .85 - .18 * k)
    text(o, "t2", 1185, 220); save(o, "06-maestro")
def s10():
    o = new(); hall(o, 1.); a = matte(E.img("reciter"), .95, .95); f = 560 / a.shape[1]; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); shadow(o, 1500, 945, 330, 34, .5); stamp(o, a, 1500, 965 - a.shape[0] / 2); text(o, "v", 625, 470); save(o, "07-sala")
def case(o, x, y, w, lits):
    q = w / 1360; stamp(o, ob("l2_case", (20, 45, 1360, 702), w, .82, .86), x, y); X = lambda a: x + (a - 680) * q; Y = lambda b: y + (b - 351) * q
    for (b, a0, a1), l in zip(((377, 200, 1160), (448, 180, 1180), (523, 160, 1200)), lits): strand(o, Y(b), X(a0), X(a1), 13, l, 58 * q, (8,))
    return X, Y
def s12():
    o = new(); terrace(o, 1.); shadow(o, 960, 1030, 760, 40, .55); X, Y = case(o, 960, 690, 1240, ({3: 1.}, {5: 1.}, {10: 1.})); text(o, "t3", X(680), Y(165), None, GOLD); save(o, "08-terrazza")
W_ = sys.argv[1:] or ["s01", "s02", "s03", "s04", "s07", "s10", "s12"]
for n in W_: globals()[n]()
