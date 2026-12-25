"""Real frames of U2.L1 for the owner, before the film: art.py text | still    -> story/<n>.jpg"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
from multiprocessing import Pool
AYAH = json.load(open("txt/ayah.json"))   # 114:1 from quran.com (curriculum/tools/quran.py screen)
T_ = dict(p1="الْجَوْفُ", p2="الْحَلْقُ", p3="اللِّسَانُ", p4="الشَّفَتَانِ", p5="الْخَيْشُومُ", a="آ", e="عَ", q="قَ", b="بَ", n="نّ", ay=AYAH, q1="مِنْ أَيِّ مَكَانٍ تَخْرُجُ الْحَاءُ<q>؟</q>", h="ح", w1="الْجَوْفُ", w2="الْحَلْقُ", w3="اللِّسَانُ")
def tx(o, n, cx, cy, h, c=GOLD, k=1., wmax=1e9):
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(h / 200, wmax / a.shape[1]); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * c, a]).astype(F), cx, cy, k)
def org(o, name, place, t=2.):
    p = O.act([(0, "rest", 1), (.5, name, .4)], t, [(1., 3.)]); P.head(o, HX, HY, HS, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"]))
    for x in place: at_place(o, x, p, 1.)
    for l, k in P.way(p):
        if k > .02: O.stream(o, l, HX, HY, HS, t, grow=1.06, voice=1., k=k, fold=P.FOLD, amp=.5, wide=.7)
def side(name, pose_, l, w, lights=None):
    def f(o): slope(o); org(o, pose_, lights or [name]); spring(o, name, 350, 985); I.glow(o, 350, 850, 230, GOLD, .28); tx(o, l, 350, 235, 150); tx(o, w, 350, 555, 92, CREAM, wmax=430)
    return f
def f1(o): valley(o, 3.); [spring_light(o, n, 1., 3.) for n in ("jawf", "halq", "lisan", "shafatan", "khayshum")]
def f7(o): tree(o, 3.); tx(o, "ay", 640, 420, 140, CREAM, wmax=1080)
def f8(o):
    pool(o); tx(o, "q1", 960, 150, 84, CREAM); tx(o, "h", 960, 420, 125)
    for i, n in enumerate(("w1", "w2", "w3")): x = 1500 - 540 * i; slab(o, x, 720, 510, 0); tx(o, n, x, 720, 50, CREAM)
N = [("1-valle", f1), ("2-jawf", side("jawf", "alif", "a", "p1")), ("3-halq", side("halq", "ayn", "e", "p2")), ("4-lisan", side("lisan", "qaf", "q", "p3")), ("5-shafatan", side("shafatan", "ba", "b", "p4")), ("6-khayshum", side("khayshum", "noon", "n", "p5", ["khayshum", "lisan"])), ("7-husary", f7), ("8-quiz", f8)]
def one(i): n, f = N[i]; cv2.setNumThreads(1); o = new(); f(o); cv2.imwrite(f"story/{n}.jpg", np.uint8(o.clip(0, 1) * 255), [1, 93])
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=200, lh=1.7, color="#ffffff") for i, h in T_.items()], open("txt/jobs2.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs2.json", "txt", "../fonts/hafs.woff2"], check=True)
    with Pool(4) as p: p.map(one, range(len(N)), 1)
    s = [cv2.resize(cv2.imread(f"story/{n}.jpg"), (960, 540), interpolation=cv2.INTER_AREA) for n, _ in N]; cv2.imwrite("out/sheet.jpg", np.vstack([np.hstack(s[i:i + 2]) for i in range(0, 8, 2)]))
