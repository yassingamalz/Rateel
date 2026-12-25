"""Real frames of U2.L2 for the owner, before the film: art.py text | still    -> story/<n>.jpg"""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
from scenes import F
from multiprocessing import Pool
AY = {}
for n, z in (("a5", 5), ("n5", 5)): AY[n] = " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", "1:5" if n == "a5" else "114:5"], capture_output=True, text=True).stdout.strip().splitlines())
T_ = dict(AY, tit="مَخْرَجُ الْجَوْفِ", one="طَرِيقٌ وَاحِدٌ<q>،</q> وَثَلَاثَةُ أَشْكَالٍ", a="آ", i="إِ<q>ي</q>", u="أُو", w="وَ", y="<q>يَ</q>", rah="اللِّسَانُ فِي وَضْعِ الرَّاحَةِ", was="يَرْتَفِعُ وَسَطُ اللِّسَانِ", aq="يَرْتَفِعُ أَقْصَى اللِّسَانِ", op="طَرِيقٌ مَفْتُوحٌ", na="طَرِيقٌ ضَيِّقٌ", q="فِي أَيِّ كَلِمَةٍ وَاوٌ مَدِّيَّةٌ<q>؟</q>", o1="خَوْفٌ", o2="وَلَدٌ", o3="سُوقٌ", ma="مَا هٰذَا<q>؟</q>")
def tx(o, n, cx, cy, h, c=GOLD, k=1., wmax=1e9):
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(h / 200, wmax / a.shape[1]); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * F(c), a]).astype(F), cx, cy, k)
def org(o, name, voice=True, x=HX, y=HY, s=HS, t=2.):
    p = O.act([(0, "rest", 1), (.5, name, .4)], t, [(1., 3.)] if voice else [(9., 9.1)]); P.head(o, x, y, s, p, t); name in ("alif", "yaa", "waa") and voice and hollow(o, p, .8, x, y, s)
    for l, k in P.way(p):
        if k > .02 and voice: O.stream(o, l, x, y, s, t, grow=1.06, voice=1., k=k, fold=P.FOLD, amp=.5, wide=.7)
def f1(o): valley10(o, 3.); doves(o, 3., 0., 9.)
def big(sh, w1, w2=None):
    def f(o): bank(o, 3.); duct(o, 3.3, SHAPES[sh]); tx(o, w1, 1500 if w2 else 960, 170, 100, wmax=1100); w2 and tx(o, w2, 800, 190, 84, CREAM)
    return f
def side(sh, l, w):
    def f(o): hollow10(o); org(o, sh); tx(o, l, 350, 250, 150); tx(o, w, 350, 520, 84, CREAM, wmax=600); small_duct(o, 3.3, SHAPES[sh], 350, 810, 620)
    return f
def two(o):
    bank(o, 3.); 
    for x, a, b, l, m, w in ((1420, "yaa", "waa", "i", "u", "op"), (500, "yal", "wawl", "y", "w", "na")): tx(o, w, x, 110, 74, CREAM); small_duct(o, 3.3, SHAPES[a], x, 420, 640); small_duct(o, 3.3, SHAPES[b], x, 830, 640); tx(o, l, x + 400, 400, 60, wmax=110); tx(o, m, x + 400, 810, 60, wmax=110)
def f7(o): arbour(o, 3.); tx(o, "n5", 640, 330, 130, CREAM, wmax=1120)
def f8(o):
    basin(o); tx(o, "q", 960, 150, 90, CREAM)
    for i, n in enumerate(("o1", "o2", "o3")): x = 1500 - 540 * i; tray(o, x, 760, 500, 0); tx(o, n, x, 760, 46, CREAM)
def f9(o): hollow10(o); org(o, "waa", False); tx(o, "ma", 370, 480, 110)
N = [("1-valle", f1), ("2-canale-alif", big("alif", "one")), ("3-canale-ya", big("yaa", "i", "was")), ("4-canale-waw", big("waa", "u", "aq")), ("5-testa-ya", side("yaa", "i", "was")), ("6-largo-stretto", two), ("7-husary", f7), ("8-quiz", f8), ("9-tocca-a-te", f9), ("4b-testa-waw", side("waa", "u", "aq")), ("6b-waw-stretta", big("wawl", "w", "na"))]
def one(i): n, f = N[i]; cv2.setNumThreads(1); o = new(); f(o); cv2.imwrite(f"story/{n}.jpg", np.uint8(o.clip(0, 1) * 255), [1, 92])
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=200, lh=1.7, color="#ffffff") for i, h in T_.items()], open("txt/jobs2.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs2.json", "txt", "../fonts/hafs.woff2"], check=True)
    with Pool(4) as p: p.map(one, range(len(N)), 1)
    s = [cv2.resize(cv2.imread(f"story/{n}.jpg"), (800, 450), interpolation=cv2.INTER_AREA) for n, _ in N]; s += [s[0] * 0] * (-len(s) % 3); cv2.imwrite("out/sheet.jpg", np.vstack([np.hstack(s[i:i + 3]) for i in range(0, len(s), 3)]))
