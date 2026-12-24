"""SKETCHES of the story for the owner, put together with pieces painted for other lessons (ChatGPT's limit was reached on 2026-12-24): the real places come from tools/u0l4bg.list. python story.py -> story/"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "../U0.L2-ma-huwa-at-tajwid"]
from scenes import *
q_ = lambda s: f"<q>{s}</q>"
J = [("ttl", "التَّعَوُّذُ", 190), ("ist", "أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ", 116), ("v1", "فَإِذَا قَرَأۡتَ ٱلۡقُرۡءَانَ فَٱسۡتَعِذۡ", 120), ("v2", "بِٱللَّهِ مِنَ ٱلشَّيۡطَٰنِ ٱلرَّجِيمِ", 120), ("both", "لَا بُدَّ مِنْهُ فِي الْحَالَيْنِ", 110), ("aw", "أَوَّلُ السُّورَةِ", 72), ("wa", "وَسَطُ السُّورَةِ", 72), ("t0", "التَّعَوُّذُ", 84), ("t1", "الْبَسْمَلَةُ", 84), ("t2", "أَوَّلُ التِّلَاوَةِ", 74), ("ls", "التَّعَوُّذْ", 74), ("w", "وَصْلٌ", 84), ("k", "قَطْعٌ", 84),
     ("n1", "قَطْعُ الْجَمِيعِ", 110), ("n2", "قَطْعٌ ثُمَّ وَصْلٌ", 110), ("n3", "وَصْلٌ ثُمَّ قَطْعٌ", 110), ("n4", "وَصْلُ الْجَمِيعِ", 110), ("r0", "الرَّجِيمْ", 190), ("r1", "الرَّجِيمِ", 190), ("b", "بِسۡمِ", 190), ("iq", "ٱقۡرَأۡ", 190), ("rh", "ٱلرَّحِيمِ", 190), ("irab", "عِنْدَ الْوَصْلِ تُكْسَرُ الْمِيمُ", 100)]
os.makedirs("txt", exist_ok=True); json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
new = lambda: np.zeros((H, W, 3), F)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
FORT, DOOR, TOWER = (37, 12, 760, 643), None, (37, 12, 214, 643)
def ground(o, y, c=(.16, .22, .05), c2=(.10, .14, .03)):
    g = np.clip((WO.Y - y) / 3 + .5, 0, 1)[..., None]; u = np.clip((WO.Y - y) / (H - y), 0, 1)[..., None]; o[:] = o * (1 - g) + (F(c) * (1 - u) + F(c2) * u) * g
def lantern(o, x, y, w, sway):
    """a lamp with its flame; sway = how much the wind bends it (the foot of the flame stays on the wick)"""
    a = ob("l1_lamp", LAMP, w, .85, .85); I.glow(o, x, y - w * .6, w * 1.6, GOLD, .5); f = pic(E, "l1_lamp", FLAME, w * .42, None, 1.); h, v = f.shape[:2]; p = int(abs(sway) * h) + 4; f = cv2.warpAffine(f, F([[1, -sway, p + sway * h], [0, 1, 0]]), (v + 2 * p, h)); stamp(o, a, x, y); stamp(o, f, x, y - a.shape[0] * .5 - h * .36)
_l = cv2.imread("../engine/img/l1_lamp.png", -1)[..., 3] > 120; _n, _, _s, _ = cv2.connectedComponentsWithStats(_l.astype(np.uint8)); _b = sorted((tuple(int(v) for v in s[:4]) for s in _s[1:] if s[4] > 5000), key=lambda b: b[0]); LAMP, FLAME = _b[0], _b[-1]
def wind(o, k=1.):
    r = np.random.default_rng(2)
    for i in range(9): x0, y0, l = r.random() * W, 330 + r.random() * 560, 260 + 260 * r.random(); u = np.linspace(0, 1, 70); I.line_(o, F(np.stack([x0 - l * u, y0 + 16 * np.sin(u * 6 + i)], 1)), CREAM * .7, 3, .28 * k)
def fort(o, z=1., steady=0.):
    lay(o, "l2b_sky"); stars(o, 1.); crescent(o, 300, 200, 56); lay(o, "l2b_city", 1.02, 960, 800, 0, -130); ground(o, 900); w = 900 * z; y = 905 - w * 643 / 760 / 2
    ix = 960; I.glow(o, ix, 760, 260, GOLD, .35); b = pic(E, "u0mushaf", (0, 0, 1100, 619), 330 * z, None, .8); stamp(o, b, ix, 905 - b.shape[0] / 2); stamp(o, ob("u0fort", FORT, round(w), .75, .62), 960, y)
def s1(): o = new(); fort(o); wind(o); lantern(o, 1560, 800, 170, .7); text(o, "ttl", 1640, 230, None, GOLD); save(o, "1-fuori")
def s2(): o = new(); fort(o, .86); wind(o); dark(o, 960, 130, 760, 130, .4); lantern(o, 1560, 800, 170, 0.); text(o, "ist", 960, 130, None, GOLD); save(o, "2-rifugio")
def s3():
    o = new(); r = new(); night(r, 1., 1., 0, 0, 0); crescent(r, 1310, 318, 44); lay(r, "l2b_city", .7, 1100, 800, 0, -110); lay(r, "l2b_hall", 1., 960, 540, 0, 0, .92); a = matte(E.img("reciter"), .95, .95); f = 560 / a.shape[1]; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); shadow(r, 1500, 945, 330, 34, .5); stamp(r, a, 1500, 965 - a.shape[0] / 2); o[:] = r[:, ::-1]; text(o, "v1", 1290, 360); text(o, "v2", 1290, 560); save(o, "3-recitazione")
ARCH = (1104, 552, 444, 462)
def s4():
    o = new(); lay(o, "l2b_sky"); stars(o, 1.); w = np.clip((WO.Y - 330) / 3 + .5, 0, 1)[..., None]; o[:] = o * (1 - w) + F((.21, .27, .06)) * w; c = np.clip(1 - np.abs(WO.Y - 336) / 9, 0, 1)[..., None]; o[:] = o * (1 - c) + CREAM * .6 * c; ground(o, 860, (.27, .33, .10), (.14, .2, .05))
    A = E.key("../engine/img/garden.png")[ARCH[1]:ARCH[1] + ARCH[3], ARCH[0]:ARCH[0] + ARCH[2]]; A = matte(cv2.resize(A, (380, 395), interpolation=cv2.INTER_AREA), .85, .8)
    for x, k in ((1600, "aw"), (890, "wa")): I.glow(o, x, 720, 190, GOLD, .55); stamp(o, A, x, 665); text(o, k, x, 415, None, GOLD)
    for i in range(9):
        x = 1780 - 200 * i; on = i >= 4; stamp(o, ob("l1_lamp", LAMP, 74, .85, .85 if on else .5), x, 945)
        if on: I.glow(o, x, 895, 80, GOLD, .7); stamp(o, pic(E, "l1_lamp", FLAME, 30, None, 1.), x, 875)
    u = np.linspace(0, 1, 60); I.line_(o, F(np.stack([885 + 90 * np.sin(u * 1.57), 760 + 120 * u], 1)), GOLD, 7, .9); I.line_(o, F(np.stack([975 - 1000 * u, 1000 + 0 * u], 1)), GOLD, 6, .8); text(o, "both", 960, 190); save(o, "4-due-porte")
TX, TW, TY = (1590, 960, 330), 290, 610
def deck(o, x0, down, y=TY + 40):
    """bridge from the tower on the right (hinge x0) to the one on the left; down 0..1"""
    n = TX[0] - TX[1] - TW + 26; th = (1 - down) * 1.15; c, s = math.cos(th), math.sin(th); P = lambda a, b: (x0 - a * c + b * s, y - a * s - b * c); p = F([P(0, 0), P(n, 0), P(n, 26), P(0, 26)]); m = np.zeros((H, W), F); cv2.fillPoly(m, [(p * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); o[:] = o * (1 - m[..., None]) + F((.10, .20, .36)) * m[..., None]
    I.line_(o, F([P(0, 26), P(n, 26)]), GOLD, 5, .9); WO.disc(o, x0, y - 10, 11, GOLD, 1.); return [P(0, 44), P(n, 44)]
def towers(o, a, b, z=1., names=True):
    """a, b = the two bridges, 1 down (joined), 0 up (stopped)"""
    lay(o, "l2b_dawn"); sea = np.clip((WO.Y - 800) / 3 + .5, 0, 1)[..., None]; o[:] = o * (1 - sea) + F((.19, .25, .06)) * sea
    for i in range(14): r = np.random.default_rng(i).random(2); u = np.linspace(0, 1, 40); I.line_(o, F(np.stack([r[0] * W + 90 * u, 830 + 220 * r[1] + 5 * np.sin(u * 9)], 1)), CREAM * .6, 3, .3)
    t = ob("u0fort", TOWER, TW, .8, .72)[:round(TW * 1.62)]; tops = []
    for i, x in enumerate(TX):
        shadow(o, x, 1010, 210, 26, .4); stamp(o, t, x, TY + t.shape[0] / 2 - 60)
        if names: m = np.zeros((H, W), F); cv2.rectangle(m, (x - 142, TY + 80), (x + 142, TY + 196), 1., -1); o[:] = o * (1 - m[..., None]) + F((.13, .19, .04)) * m[..., None]; [I.line_(o, F([(x - 142, y), (x + 142, y)]), GOLD, 4, .9) for y in (TY + 80, TY + 196)]; text(o, f"t{i}", x, TY + 138)
    for i, d in enumerate((a, b)): deck(o, TX[i] - TW / 2 + 12, d)
    yy = TY - 104; seg = [[TX[0]], [TX[1]], [TX[2]]]
    for i, x in enumerate(TX): I.glow(o, x, yy, 120, GOLD, .9); WO.disc(o, x, yy, 17, CREAM, 1.)
    for i, d in enumerate((a, b)):
        x0, x1 = TX[i], TX[i + 1]
        if d: I.line_(o, F([(x0 - 14, yy), (x1 + 14, yy)]), GOLD, 9, 1.); I.glow(o, (x0 + x1) / 2, yy, 180, GOLD, .3)
        else: [WO.disc(o, x0 - 44 - 26 * j, yy, 7 - 2 * j, GOLD, .7 - .2 * j) for j in range(3)]
        text(o, "w" if d else "k", (x0 + x1) / 2 - (0 if d else 95), TY - (200 if d else 60), None, GOLD if d else CREAM)
def s5():
    for n, (a, b) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))): o = new(); towers(o, a, b); dark(o, 960, 170, 620, 110, .35); text(o, f"n{n + 1}", 960, 170, None, GOLD); save(o, f"5-modo-{n + 1}")
    S = [cv2.resize(cv2.imread(f"story/5-modo-{k}.jpg"), (955, 537), interpolation=cv2.INTER_AREA) for k in (1, 2, 3, 4)]; g = np.full((1084, 1920, 3), 24, np.uint8); [g.__setitem__((slice(y, y + 537), slice(x, x + 955)), s) for s, (x, y) in zip(S, ((965, 0), (0, 0), (965, 547), (0, 547)))]; cv2.imwrite("story/5-quattro-modi.jpg", g, [1, 91])
def s6():
    o = new(); lay(o, "l2b_dawn"); dark(o, 960, 540, 1100, 520, .45); text(o, "irab", 960, 120, None, GOLD)
    text(o, "r0", 1450, 340); text(o, "b", 480, 340); text(o, "r1", 1450, 610, None, GOLD); text(o, "b", 480, 610, None, GOLD); text(o, "rh", 1450, 890, None, GOLD); text(o, "iq", 480, 890, None, GOLD)
    for y, d in ((340, 0), (610, 1), (890, 1)):
        if d: I.line_(o, F([(1170, y), (690, y)]), GOLD, 9, 1.); I.glow(o, 930, y, 170, GOLD, .4)
        else: WO.disc(o, 1150, y, 13, CREAM, 1.); WO.disc(o, 700, y, 13, CREAM, 1.)
        text(o, "w" if d else "k", 930, y - 62, None, GOLD if d else CREAM)
    save(o, "6-la-mim")
for n in sys.argv[1:] or ["s1", "s2", "s3", "s4", "s5", "s6"]: globals()[n]()
