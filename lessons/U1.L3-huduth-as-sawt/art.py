"""Real frames of U1.L3 for the owner, before the film: art.py text | still    -> story/<n>.jpg"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
from multiprocessing import Pool
T_ = dict(h1="تَخَلْخُلُ طَبَقَاتِ الْهَوَاءِ", tas="تَصَادُمٌ", tab="تَبَاعُدٌ", iht="اهْتِزَازٌ", ihk="احْتِكَاكٌ", m0="مۡ", ma="مَ", a="ا", d="د", muh="مُحَقَّقٌ", muq="مُقَدَّرٌ", ay1="ٱلۡحَمۡدُ لِلَّهِ", ay2="رَبِّ ٱلۡعَٰلَمِينَ", q="صَفَّقْتَ بِيَدَيْكَ. كَيْفَ حَدَثَ الصَّوْتُ<q>؟</q>", o1="بِالِاحْتِكَاكِ", o2="بِالتَّبَاعُدِ", o3="بِالتَّصَادُمِ")
def tx(o, n, cx, cy, h, c=GOLD, k=1., wmax=1e9):
    """h = size of the letters (200 = as made), never wider than wmax"""
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(h / 200, wmax / a.shape[1]); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * c, a]).astype(F), cx, cy, k); return a.shape
def org(o, name, t, voice=1, way=0):
    KEYS = [(0, "rest", 1), (.5, name, .4)]; p = O.act(KEYS, t, [(1., 3.)]); q = O.way(p); head(o, p, t, lit=dict(nose=.85 * q[0][1] * p["voice"]))
    if voice: [O.stream(o, l, HX, HY, HS, t, grow=1.06, voice=1., k=k, fold=P.FOLD, amp=.5, wide=.7) for l, k in P.way(p) if k > .02]
    return p
def f1(o): court(o, 0); bowl(o, 900, 985, 700); mallet(o, 1200, 545, 800, -24); I.glow(o, 1190, 560, 150, GOLD, .25)
def f2(o): bench(o); bowl(o, 400, TOP + 6, 430); I.glow(o, 1130, 540, 620, GOLD, .10); grains(o, 0, 400, 600, 1500, 640, 1690, 330, 775); tx(o, "h1", 1130, 185, 110, wmax=1000)
def f3(o):
    bench(o); X = (1580, 1150, 720, 280); bowl(o, X[0], TOP + 6, 300); mallet(o, X[0] + 105, 602, 270, -24); paper(o, X[1], 625, 270, 60); cord(o, X[2], TOP + 6, 300, .17, 16, 250); file(o, X[3], TOP + 6, 340, 0)
    for n, x in zip(("tas", "tab", "iht", "ihk"), X): tx(o, n, x, 330, 72)
def side(o, l, w): tx(o, l, 342, 175, 118 if l != "a" else 130); tx(o, w, 342, 385, 62, CREAM)
def f4(o): inside(o); org(o, "meem", 2.); bowl(o, 310, 976, 230); mallet(o, 385, 836, 190, -34); niche(o); side(o, "m0", "tas")
def f5(o): inside(o); org(o, "fatha", 2.); paper(o, SMALL[0], 770, 235, 46); niche(o); side(o, "ma", "tab")
def f6(o): inside(o); org(o, "alif", 2.); cord(o, SMALL[0], 976, 230, .17, 20, 330); niche(o); side(o, "a", "iht")
def f7(o): riwaq(o, 0); tx(o, "ay1", 640, 310, 125, CREAM); tx(o, "ay2", 640, 620, 125, CREAM)
def f8(o):
    bench(o); tx(o, "q", 900, 190, 95, CREAM, wmax=1420)
    for i, n in enumerate(("o1", "o2", "o3")): a = piece("l8tray", TRAY[0], 500); stamp(o, a, 900 + (1 - i) * 540, 560); tx(o, n, 900 + (1 - i) * 540, 560, 50)
N = [("1-ingresso", f1), ("2-aria", f2), ("3-quattro-modi", f3), ("4-labbra-mim", f4), ("5-labbra-ma", f5), ("6-corde", f6), ("7-husary", f7), ("8-quiz", f8)]
def one(i): n, f = N[i]; cv2.setNumThreads(1); o = new(); f(o); cv2.imwrite(f"story/{n}.jpg", np.uint8(o.clip(0, 1) * 255), [1, 93])
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=200, lh=1.7, color="#ffffff") for i, h in T_.items()], open("txt/jobs2.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs2.json", "txt", "../fonts/hafs.woff2"], check=True)
    with Pool(4) as p: p.map(one, range(len(N)), 1)
    s = [cv2.resize(cv2.imread(f"story/{n}.jpg"), (960, 540), interpolation=cv2.INTER_AREA) for n, _ in N]; cv2.imwrite("out/sheet.jpg", np.vstack([np.hstack(s[i:i + 2]) for i in range(0, 8, 2)]))
