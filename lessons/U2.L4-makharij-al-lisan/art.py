"""Real frames of U2.L4 (both parts) for the owner, before the film: art.py text | still   -> story/<n>.jpg, out/sheet.jpg"""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
from scenes import F
from multiprocessing import get_context
qr = lambda k: " ".join(l.split("\t")[1] for l in subprocess.run(["python3", "../curriculum/tools/quran.py", "screen", k], capture_output=True, text=True, check=True).stdout.strip().splitlines())
T_ = {"l_" + l: a for l, a in AR.items()}; T_.update(z_aqsa="أَقْصَى", z_wasat="وَسَط", z_hafa="حَافَة", z_taraf="طَرَف", one="ثَلَاثَةُ حُرُوفٍ مِنْ مَكَانٍ وَاحِدٍ", q1="أَيُّ حَرْفَيْنِ مِنْ مَكَانٍ وَاحِدٍ<q>؟</q>", w1="شَجَرَةٌ", q2="كَلِمَةٌ تَبْدَأُ مِنَ الْأَقْصَى<br>وَتَنْتَهِي بِالْحَافَةِ<q>؟</q>", a1="قُلْ", a2="جَبَلٌ", a3="شَكٌّ", r1="أَقْصَى اللِّسَانِ", r2="مَعَ الْحَنَكِ اللَّحْمِيِّ", qm="<q>؟</q>",
          g1="اللِّثَةُ", g2="أُصُولُ الثَّنَايَا الْعُلْيَا", g3="أَطْرَافُ الثَّنَايَا الْعُلْيَا", g4="خَلْفَ الثَّنَايَا السُّفْلَى", s_ath="أَثْ", s_as="أَسْ", see="أَرَاهُ", nosee="لَا أَرَاهُ")
def tx(o, n, cx, cy, h, c=GOLD, k=1., wmax=1e9, q=None):
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = min(q or h / 200, wmax / a.shape[1]); a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * F(c), a]).astype(F), cx, cy, k)
RX_, RY_, RW = 960, 590, 1180; T0 = 3.
def f1(o): arrive12(o); doves(o, T0, 0., 9.)
def f2(o):
    ground(o); rock(o, RX_, RY_, RW)
    for g, L in GROUP.items():
        if g not in SPR: continue
        x, y = on_rock(g, RX_, RY_, RW); basin12(o, x, y, 132, 2 if g == "qaf" else 1)
def f3(o):
    ground(o); top_view(o, "none", RX_, RY_, RW)
    for g, x, y in (("z_aqsa", 1385, 590), ("z_wasat", 985, 590), ("z_hafa", 985, 965), ("z_taraf", 590, 590)): tx(o, g, x, y, 0, CREAM, q=.32)
    b = lambda u, v: (RX_ - RW / 2 + u * RW, RY_ + v * RW * .275)
    for u in (.33, .66): x = RX_ - RW / 2 + u * RW; I.line_(o, np.array([(x, RY_ - 285), (x, RY_ + 285)]), CREAM, 3, .35)
def mv(l, u=.6):
    def g(o): import moto as M; o[:] = M.frame(M.V1[l] + u * ((M.REL[l] or M.END[l]) - M.V1[l])).astype(F) / 255
    return g
def f5(o):
    hollow10(o); tx(o, "one", 960, 185, 0, CREAM, q=.40)
    for l, x in (("jim", 1540), ("shin", 960), ("yal", 380)):
        br = l == "shin"; a = new(); hollow10(a); X_, Y_, S_ = 760, 520, 4.4; p = O.act([(0, "rest", 1), (.5, l, .4)], 2., [(1e5, 1e5 + 1)] if br else [(1., 3.)]); br and p.update(folds=.15); P.head(a, X_, Y_, S_, p, 2.); m = P.way(p)[1][0]
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(m, axis=0).T))]; c = d[np.hypot(*(m - (F(AT12["wasat"][:2]) - P.TOOTH) / P.S0 * (1, -1)).T).argmin()] / d[-1]; O.stream(a, m, X_, Y_, S_, 2., grow=c if l == "jim" else 1.06, voice=0. if br else 1., k=1., fold=P.FOLD, amp=.5, wide=1.3 if br else .7); touch(a, "wasat", .7, x=X_, y=Y_, s=S_)
        R, cx, cy, yy = 250, 880, 500, 560; v = a[cy - R:cy + R, cx - R:cx + R]; g_ = np.mgrid[-R:R, -R:R]; m_ = np.clip(R - 2 - np.hypot(*g_), 0, 1).astype(F)[..., None]; stamp(o, np.dstack([v * m_, m_]).astype(F), x, yy); I.ring(o, x, yy, R, R, GOLD, .9, 5); tx(o, "l_" + l, x, 890, 0, q=.36)
def f7(o): seat(o, T0); tx(o, "v1", 640, 300, 150, CREAM, wmax=1000)
def f8(o): ground(o); tx(o, "q1", 960, 250, 0, CREAM, q=.42); tablet(o, 960, 600, 900, 0); tx(o, "w1", 960, 600, 0, CREAM, q=.52)
def f9(o):
    ground(o); tx(o, "q2", 960, 300, 0, CREAM, q=.32)
    for i, n in enumerate(("a1", "a2", "a3")): x = 1500 - 540 * i; tablet(o, x, 720, 500, 0); tx(o, n, x, 720, 0, CREAM, q=.34)
def f10(o): ground(o); top_view(o, "qaf", 520, 560, 620); tx(o, "r1", 1290, 250, 0, CREAM, q=.42); tx(o, "r2", 1290, 460, 0, CREAM, q=.42); basin12(o, 1290, 770, 300, 1); tx(o, "qm", 1290, 770, 0, CREAM, q=.40)
ST = [("g1", ("noon", "ra"), 1525, 536), ("g2", GROUP["nit"], 1188, 612), ("g3", GROUP["lith"], 845, 701), ("g4", GROUP["asal"], 505, 790)]
def f11(o):
    steps(o)
    for i, (g, L, x, y) in enumerate(ST): w_ = 135 if i == 3 else 104; I.glow(o, x, y, 170, GOLD, .5); [tx(o, "l_" + l, x + (len(L) - 1) * w_ / 2 - w_ * j, y - 128, 0, q=.27) for j, l in enumerate(L)]; tx(o, g, x + (60, 110, 110, -10)[i], y + (175, 165, 160, 150)[i], 0, CREAM, q=.17)
def f12(o):
    hollow10(o); X_ = (1440, 960, 480)
    for i, (x, v) in enumerate(zip(X_, (.0, 1., None))):
        if v is None: top_view(o, "qaf", x, 230, 330)
        else: P.folds_top(o, x, 230, 105, folds_at_rest(v, 2., v), 2., 1.); I.ring(o, x, 230, 107, 107, GOLD, .9, 4)
    for j, r in enumerate((("taa", "daal", "tah"), ("tha", "thal", "zah"), ("seen", "zay", "sad"))): [tx(o, "l_" + l, x, 470 + 190 * j, 0, q=.36) for l, x in zip(r, X_)]
def f13(o):
    hollow10(o)
    for x, g, s, e in ((1380, "lith", "s_ath", "see"), (560, "asal", "s_as", "nosee")): X_, Y_ = mirror12(o, x, 590, 470); face(o, g, X_, Y_ + 4, 300); tx(o, s, x + 330, 330, 0, q=.32)
def f14(o): seat2(o, T0); tx(o, "v2", 640, 330, 150, CREAM, wmax=1080)
N = [("1-valle", f1), ("2-roccia", f2), ("3-lingua", f3), ("4-qaf", mv("qaf")), ("5-tre-lettere", f5), ("6-dad", mv("dad")), ("6b-lam", mv("lami")), ("7-husary", f7), ("8-quiz", f8), ("9-quiz", f9), ("10-prova", f10), ("11-gradini", f11), ("12-chiave", f12), ("13-specchio", f13), ("14-husary", f14)]
def one(i): n, f = N[i]; cv2.setNumThreads(1); o = new(); f(o); cv2.imwrite(f"story/{n}.jpg", np.uint8(o.clip(0, 1) * 255), [1, 92])
if __name__ == "__main__":
    if "text" in sys.argv: T_["v1"] = qr("84:1"); T_["v2"] = qr("1:6"); json.dump([dict(id=i, html=h, size=200, lh=1.7, color="#ffffff") for i, h in T_.items()], open("txt/jobs2.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs2.json", "txt", "../fonts/hafs.woff2"], check=True); json.dump([dict(id="l_yal", html="ي", size=180, lh=1.7, color="#ffffff")], open("txt/j3.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/j3.json", "txt", "../fonts/cover.woff2"], check=True)
    with get_context("spawn").Pool(4) as p: p.map(one, range(len(N)), 1)
    s = [cv2.resize(cv2.imread(f"story/{n}.jpg"), (800, 450), interpolation=cv2.INTER_AREA) for n, _ in N]; s += [cv2.resize(cv2.imread("../tools/cover-style.jpg"), (800, 450))]; s += [s[0] * 0] * (-len(s) % 3); cv2.imwrite("out/sheet.jpg", np.vstack([np.hstack(s[i:i + 3]) for i in range(0, len(s), 3)]))
