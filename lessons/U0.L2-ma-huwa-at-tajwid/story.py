"""Four pictures of the story of U0.L2 with the painted objects: PYTHONPATH=../engine python story.py  -> story/"""
import cv2, json, math, os, subprocess, sys, numpy as np
sys.path.insert(0, "../engine"); import core as E, world as WO, islands as I
from painted import pic; F = np.float32; W, H = 1920, 1080; GOLD, CREAM = I.GOLD, I.CREAM
J = [("jim", "ج", 330), ("q", "مَا مَعْنَى التَّجْوِيدِ فِي اللُّغَةِ؟", 92), ("a", "التَّكْرَارُ", 74), ("b", "التَّحْسِينُ", 74), ("c", "السُّرْعَةُ", 74), ("t1", "التَّجْوِيدُ لُغَةً: التَّحْسِينُ", 84), ("t2", "التَّكْرَارُ عَلَى اللَّفْظِ الْمُتَلَقَّى مِنْ فَمِ الْمُحْسِنِ", 72), ("v1", "التَّحْقِيقُ", 58), ("v2", "التَّدْوِيرُ", 58), ("v3", "الْحَدْرُ", 58), ("t3", "التَّرْتِيلُ", 80)]
if not os.path.exists("txt/meta.json"): json.dump([dict(id=i, html=h.replace("؟", "<span style='font-family:FreeSerif'>؟</span>"), size=s, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
def T(o, i, x, y, h=None, col=CREAM, k=1.):
    a = cv2.imread(f"txt/{i}.png", -1)[..., 3].astype(F) / 255; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f = h / a.shape[0] if h else .5; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)[..., None] * k; WO.put(o, np.dstack([a * col, a]).astype(F), x - a.shape[1] / 2, y - a.shape[0] / 2)
def P(o, n, box, w, x, y, h=None, tone=.93): a = pic(E, n, box, w, h, tone); WO.put(o, a, x - a.shape[1] / 2, y - a.shape[0] / 2); return a
def shadow(o, x, y, rx, ry, k=.35): Y, X = np.mgrid[0:H, 0:W].astype(F); m = np.exp(-(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2) * 1.6)[..., None] * k; o *= 1 - m
ROOM = (0, 0, 1400, 788); GEM = [(131, 169, 285, 449), (557, 169, 285, 449), (983, 169, 285, 449)]; BEAD, LIT, STAR = (81, 306, 218, 174), (406, 303, 223, 180), (728, 264, 249, 250)
def room(z=1., dx=0, dy=0, dark=1., mx=1176, my=420):
    o = np.zeros((H, W, 3), F); v = np.linspace(0, 1, H)[:, None, None]; o[:] = I.hx("#0B2E3A") * (1 - v) + I.hx("#1D6A5C") * v
    for i, x, h in ((3, 700, 300), (5, 1180, 250), (0, 960, 280)): a = WO.tint(E, "city", i, h, I.hx("#123F3B"), .55, 0, False); WO.put(o, a, x - a.shape[1] / 2, 770 - a.shape[0])
    m = np.zeros((H, W), F); cv2.circle(m, (mx, my), 62, 1., -1, cv2.LINE_AA); c = np.zeros((H, W), F); cv2.circle(c, (mx - 24, my - 14), 54, 1., -1, cv2.LINE_AA); m = (m * (1 - c))[..., None]; I.glow(o, mx, my, 260, GOLD, .35); o[:] = o * (1 - m) + CREAM * m
    a = pic(E, "l2_room", ROOM, W, 1081, .80); o[:] = o * (1 - a[:H, :, 3:]) + a[:H, :, :3]; o = cv2.warpAffine(o, F([[z, 0, 960 * (1 - z) + dx], [0, z, 540 * (1 - z) + dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return o * dark
def veil(o, k=.5): o[:] = cv2.GaussianBlur(o, (0, 0), 5) * (1 - k)
def bench(o, y=930, w=1700): shadow(o, 960, y + 170, 900, 60); P(o, "l2_bench", (23, 247, 1354, 317), w, 960, y)
def gem(o, x, y, w, u=1., cut=None, k=1.):
    """the stone at x, y; cut 0..1 = how far it has been polished from the right"""
    g = [pic(E, "l2_gem", b, w, None, .90) for b in GEM]; a = g[2].copy()
    if k > 0: I.glow(o, x, y, w * 1.2, GOLD, .22 * k)
    h, w_ = a.shape[:2]; WO.put(o, a, x - w_ / 2, y - h / 2); T(o, "jim", x, y, h * .46, GOLD)
    if cut is not None: X = np.arange(w_, dtype=F); q = np.clip((w_ * (1 - cut) - X) / 26 + .5, 0, 1)[None, :, None]; b = g[0] * .55 + g[1] * .45 if cut > .3 else g[0]; WO.put(o, (g[1] * q).astype(F), x - w_ / 2, y - h / 2); q2 = np.clip((w_ * (.72 - cut) - X) / 26 + .5, 0, 1)[None, :, None]; WO.put(o, (g[0] * q2).astype(F), x - w_ / 2, y - h / 2)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 90])
def s02():
    o = room(1.12, 0, -30, .82); bench(o); shadow(o, 960, 842, 260, 34); gem(o, 960, 570, 350, cut=.52); P(o, "l2_cloth", (73, 137, 327, 206), 330, 925, 722); P(o, "l2_cloth", (84, 482, 255, 187), 210, 420, 800); a = pic(E, "l2_cloth", (442, 545, 464, 34), 360); WO.put(o, a, 1340, 838); I.glow(o, 1030, 520, 240, CREAM, .30); T(o, "t1", 960, 200, 118); save(o, "s02")
def s07():
    o = room(1.12, 0, -30, .62, 960, 380); bench(o)
    for j, (x, b) in enumerate(((1330, (166, 110, 372, 586)), (590, (863, 110, 371, 586)))): shadow(o, x, 868, 210, 30); P(o, "l2_stand", b, 330, x, 610); gem(o, x, 470, 236, k=2.2 if j == 0 else 1.2, cut=None if j == 0 else .80)
    for k in range(3): u = np.linspace(-.9, .9, 60); r = 190 + 46 * k; I.line_(o, np.stack([1330 - r * np.cos(u), 470 + r * np.sin(u)], 1), GOLD, 5 - k, .75 - .2 * k)
    T(o, "t2", 960, 165); save(o, "s07")
def strand(o, y, x0, x1, n, lit, s, star):
    I.line_(o, np.stack([np.linspace(x0 - 40, x1 + 40, 40), np.full(40, y)], 1), GOLD * .8, 4, .9)
    for i in range(n):
        x = x1 - (x1 - x0) * i / (n - 1)
        if i == star: P(o, "l2_strand", STAR, s * 1.0, x, y); continue
        if i in lit: I.glow(o, x, y, s * 1.3, GOLD, .5)
        P(o, "l2_strand", LIT if i in lit else BEAD, s, x, y)
def s12():
    o = room(1.12, 0, -30, .55); veil(o, .15); shadow(o, 960, 960, 860, 70, .5); c = pic(E, "l2_case", (20, 45, 1360, 702), 1660, 857); WO.put(o, c, 130, 190); T(o, "t3", 960, 390, None, GOLD)
    for y, x0, x1, v, i in ((652, 400, 1470, "v1", 2), (738, 390, 1480, "v2", 5), (829, 380, 1490, "v3", 9)): strand(o, y, x0, x1 - 180, 12, (i,), 66, 7); T(o, v, x1 - 30, y - 4)
    save(o, "s12")
def s06():
    o = room(1.12, 0, -30, .50); veil(o, .15); T(o, "q", 960, 190)
    for i, (n, b) in enumerate((("a", (353, 551, 694, 173)), ("b", (353, 306, 695, 174)), ("c", (353, 551, 694, 173)))):
        y = 420 + 210 * i; n == "b" and I.glow(o, 960, y, 520, GOLD, .35); P(o, "l2_plate", b, 760, 960, y); T(o, n, 960, y - 4, None, I.hx("#0B2A1E") if n == "b" else CREAM, 1. if n == "b" else .55)
    save(o, "s06")
s02(); s07(); s12(); s06()
r = [cv2.resize(cv2.imread(f"story/{n}.jpg"), (960, 540), interpolation=cv2.INTER_AREA) for n in ("s02", "s06", "s07", "s12")]; cv2.imwrite("story/all.jpg", np.vstack([np.hstack(r[:2]), np.hstack(r[2:])]), [1, 90])
