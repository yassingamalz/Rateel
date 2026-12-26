"""Real frames of U2.L3 for the owner, before the film: art.py text | still   -> story/<n>.jpg, out/sheet.jpg (`run.py text` goes AFTER `art.py text`: both write the sizes of the texts)"""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
from scenes import F
from multiprocessing import Pool
qr = lambda k: " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", k], capture_output=True, text=True, check=True).stdout.strip().splitlines())
T_ = dict(tit="مَخَارِجُ الْحَلْقِ", aqsa="أَقْصَى الْحَلْقِ", wasat="وَسَطُ الْحَلْقِ", adna="أَدْنَى الْحَلْقِ", hz="ء", hh="هـ", ay="ع", ha="ح", gh="غ", kh="خ", s_ba="بَأْ", s_ay="أَعْ", s_ha="أَحْ", s_gh="أَغْ", s_kh="أَخْ", q="فِي أَيِّ كَلِمَةٍ حَرْفَانِ مِنْ طَابِقٍ وَاحِدٍ<q>؟</q>", o1="أَخٌ", o2="أَهْلٌ", o3="صُبْحٌ")
LET = dict(aqsa=("hz", "hh"), wasat=("ay", "ha"), adna=("gh", "kh"))
def tx(o, n, cx, cy, h, c=GOLD, k=1., wmax=1e9, q=None):
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = q or min(h / 200, wmax / a.shape[1]); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * F(c), a]).astype(F), cx, cy, k)
def f1(o): well_top(o, 3.); doves(o, 3., 0., 9.)
def f2(o):
    hollow10(o); at = section(o, 760, 20, 584)
    for f, y in FLOORY.items():
        x_, y_ = at(960, y + 640); tx(o, f, 1400, y_, 0, CREAM, q=.42); [tx(o, n, *at(x, y + 680), 0, q=.17) for n, x in zip(LET[f], NX)]
def floor(f, b=640, lt=None):
    def g(o):
        inside_well(o, FLOORY[f] + (60 if f == "aqsa" else 0)); d = -60 if f == "aqsa" else 0; bucket(o, 960, b + d, 230); tx(o, f, 960, 975 + d / 3, 0, CREAM, q=.34)
        for i, (n, x) in enumerate(zip(LET[f], NX)):
            tx(o, n, x, 285 + d, 0, q=.62)
            if f == "aqsa": P.folds_top(o, x, 700 + d, 84, folds_at_rest((1., .62)[i]), 2., 1.)
            else: oil_lamp(o, x, SILL + d, 176, i, 2.)
    return g
def head(f, s, pose, voice, v):
    def g(o):
        hollow10(o); at = section(o, 330, 10, 610);
        p = O.act([(0, "rest", 1), (.5, pose, .4)], 2., [(1., 3.)] if voice else [(1e5, 1e5 + 1)]); p["folds"] = v; P.head(o, HX, HY, HS, p, 2.)
        for l, k in P.way(p):
            if k > .02 and s != "s_ba": O.stream(o, l, HX, HY, HS, 2., grow=1.06, voice=1. if voice else 0., k=k, fold=P.FOLD, amp=.5, wide=.7 if voice else 1.1)
        place_light(o, f, .8, r=78 if f == "aqsa" else 92)
        for q, y in FLOORY.items():
            on = q == f; [tx(o, m, *at(x, y + 680), 0, q=.17, k=1 if on else .45) for m, x in zip(LET[q], NX)]
            if on: x_, y_ = at(960, y + 600); tx(o, s, x_, y_ - (178 if f == "aqsa" else 0), 0, q=.34 if f != "aqsa" else .29)
        x_, y_ = at(960, FLOORY["aqsa"] + 650); P.folds_top(o, x_, y_, 96, p, 2., 1.); I.ring(o, x_, y_, 98, 98, GOLD, .9, 4)
    return g
def f8(o): shade(o, 3.); tx(o, "v", 700, 270, 150, CREAM, wmax=1040)
def f9(o):
    rim(o); tx(o, "q", 960, 190, 0, CREAM, q=.4)
    for i, n in enumerate(("o1", "o2", "o3")): x = 1500 - 540 * i; tray11(o, x, 560, 490, 0); tx(o, n, x, 572, 0, CREAM, q=.23)
N = [("1-valle", f1), ("2-pozzo", f2), ("3-aqsa", floor("aqsa")), ("4-testa-hamza", head("aqsa", "s_ba", "fatha", False, 1.)), ("5-wasat", floor("wasat")), ("6-testa-ayn", head("wasat", "s_ay", "ayn", True, 1.)), ("7-adna", floor("adna")), ("8-testa-kha", head("adna", "s_kh", "khaa", False, .15)), ("9-husary", f8), ("10-quiz", f9)]
def one(i): n, f = N[i]; cv2.setNumThreads(1); o = new(); f(o); cv2.imwrite(f"story/{n}.jpg", np.uint8(o.clip(0, 1) * 255), [1, 92])
if __name__ == "__main__":
    if "text" in sys.argv: T_["v"] = qr("87:5"); json.dump([dict(id=i, html=h, size=200, lh=1.7, color="#ffffff") for i, h in T_.items()], open("txt/jobs2.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs2.json", "txt", "../fonts/hafs.woff2"], check=True)
    with Pool(4) as p: p.map(one, range(len(N)), 1)
    s = [cv2.resize(cv2.imread(f"story/{n}.jpg"), (800, 450), interpolation=cv2.INTER_AREA) for n, _ in N]; s += [cv2.resize(cv2.imread("../tools/cover-style.jpg"), (800, 450))] + [s[0] * 0] * ((-len(s) - 1) % 3); cv2.imwrite("out/sheet.jpg", np.vstack([np.hstack(s[i:i + 3]) for i in range(0, len(s), 3)]))
