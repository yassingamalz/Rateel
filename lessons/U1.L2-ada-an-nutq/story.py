"""Frames of the story with the real mouth of the engine (the places are still to be painted: here a plain ground). story.py [text] [s1 ...] -> story/"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np, organs as O, headpaint as P; from moto import bg, glyph, W, H, F, GOLD, CREAM, ez; from multiprocessing import Pool
N = dict(aqsa="أَقْصَى الْحَلْقِ", wasat="وَسَطُ الْحَلْقِ", adna="أَدْنَى الْحَلْقِ", khay="الْخَيْشُومُ", jawf="الْجَوْفُ", lith="اللِّثَةُ", muq="مُقَدَّمُ الْحَنَكِ", azm="الْحَنَكُ الْعَظْمِيُّ", lah="الْحَنَكُ اللَّحْمِيُّ", lahat="اللَّهَاةُ",
 jidh="جِذْرُهُ", aq="أَقْصَاهُ", wa="وَسَطُهُ", tar="طَرَفُهُ", ras="رَأْسُهُ", thanaya="الثَّنَايَا", rabaiyat="الرَّبَاعِيَاتُ", anyab="الأَنْيَابُ", dawahik="الضَّوَاحِكُ", tawahin="الطَّوَاحِنُ", nawajidh="النَّوَاجِذُ", nafas="نَفَسٌ", sawt="صَوْتٌ", fam="مِنَ الْفَمِ", anf="مِنَ الْخَيْشُومِ", mzm="لِسَانُ الْمِزْمَارِ", hanak="الْحَنَكُ الأَعْلَى", lisan="اللِّسَانُ", asnan="الأَسْنَانُ",
 a="ا", m="مۡ")
def new(): return bg() * np.ones((H, W, 3), F)
def size(n): a = cv2.imread(f"txt/{n}.png", cv2.IMREAD_UNCHANGED)[..., 3]; ys, xs = np.where(a > 50); return xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
def name(o, n, cx, cy, to=None, q=.5, c=CREAM, side=None):
    """a name and its line, which ends ON the organ with a point"""
    w, h = [v * q for v in size(n)]
    if to is not None:
        to = np.asarray(to, float); s = np.sign(to[0] - cx) if side is None else side; a = np.array([cx + s * (w / 2 + 22), cy]) if s else np.array([cx, cy + np.sign(to[1] - cy) * (h / 2 + 18)]); m = np.uint8(np.zeros((H, W))); I_ = lambda v: tuple(int(round(z * 16)) for z in v); cv2.line(m, I_(a), I_(to), 255, 4, cv2.LINE_AA, 4); cv2.circle(m, I_(to), 9 * 16, 255, -1, cv2.LINE_AA, 4); m = m.astype(F)[..., None] / 255; o += (GOLD - o) * m
    glyph(o, n, cx, cy, 1., q, c)
def H_(o, p, x, y, S, t=.3, **k): P.head(o, x, y, S, p, t, **k); return lambda n: P.at(n, p, x, y, S)
def flow(o, p, x, y, S, t=.9): [O.stream(o, l, x, y, S, t, voice=p["voice"], k=q, fold=P.FOLD, amp=.5, wide=.8) for l, q in P.way(p) if q > .02]
def s1(o):
    p = dict(O.pose("rest")); at = H_(o, p, 860, 441, 5.5)
    for n, y, q in (("khay", 190, "khayshum"), ("lisan", 400, "middle"), ("adna", 590, "root"), ("wasat", 770, "epiglottis"), ("aqsa", 950, "folds")): name(o, n, 400, y, at(q), .42)
def s2(o):
    for i, (n, x) in enumerate((("breath", 1390), ("alif", 530))): p = dict(O.pose(n), voice=float(i)); P.folds_top(o, x, 640, 270, p, .35); glyph(o, "sawt" if i else "nafas", x, 150, 1., .6, GOLD if i else CREAM)
def s3(o):
    for n, l, g, x0 in (("alif", "fam", "a", 964), ("meem", "anf", "m", 0)): p = O.pose(n); c = new(); H_(c, p, 330, 441, 5.5, lit=dict(nose=.85 * (n == "meem"), soft=.8)); flow(c, p, 330, 441, 5.5); glyph(c, l, 260, 900, 1., .36, CREAM); glyph(c, g, 150, 300, 1., .6); o[:, x0:x0 + 956] = c[:, :956]
    o[:, 957:963] = GOLD * .5
def s4(o):
    p = O.pose("alif"); at = H_(o, p, 800, 480, 7.4, lit=dict(hard=.5, soft=.5))
    for n, cx, cy, q in (("azm", 330, 170, "hard"), ("muq", 330, 380, "fore"), ("lith", 330, 590, "gum"), ("lah", 1690, 100, "soft"), ("lahat", 1790, 270, "uvula")): name(o, n, cx, cy, at(q), .36)
def s5(o):
    p = O.pose("rest"); at = H_(o, p, 780, 380, 7.6, lit=dict(tongue=.35))
    for n, cx, cy, q in (("wa", 360, 190, "middle"), ("tar", 360, 400, "front"), ("ras", 360, 610, "tip"), ("aq", 1770, 150, "back"), ("jidh", 1770, 480, "root")): name(o, n, cx, cy, at(q), .5)
def s6(o):
    S = 11.; O.teeth(o, 960, 210, S, True, ("tawahin",), 1., .25); T = O.arch(True)
    for n, cx, cy in (("thanaya", 1480, 130), ("rabaiyat", 430, 150), ("anyab", 1600, 340), ("dawahik", 330, 390), ("tawahin", 1640, 600), ("nawajidh", 330, 760)): sd = 1 if cx > 960 else -1; q = [t.mean(0) for g, s_, t in T if g == n and s_ == sd]; q = q[len(q) // 2]; name(o, n, cx, cy, (960 + q[0] * S, 210 + q[1] * S), .45, GOLD if n == "tawahin" else CREAM)
C = dict(s1=("1-viaggio", "Il viaggio del fiato: ogni nome arriva sull'organo"), s2=("2-corde", ""), s3=("3-bivio", ""), s4=("4-palato", ""), s5=("5-lingua", ""), s6=("6-denti", ""))
def go(n): cv2.setNumThreads(1); o = new(); globals()[n](o); cv2.imwrite(f"story/{C[n][0]}.jpg", np.uint8(o.clip(0, 1) * 255), [1, 90])
if __name__ == "__main__":
    if "text" in sys.argv: J = json.load(open("txt/jobs.json")); ids = {j["id"] for j in J}; J += [dict(id=i, html=h, size=150, lh=1.6, color="#ffffff") for i, h in N.items() if i not in ids]; json.dump(J, open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
    with Pool(4) as P: P.map(go, [a for a in sys.argv[1:] if a != "text"] or list(C), 1)
