"""Pictures of the history told on the map, for the owner. run: PYTHONPATH=../engine python story_map.py [text] [1 2 ..]"""
import cv2, json, os, subprocess, sys, numpy as np, core as E, world as WD
from things import *; from land import *; from land import Land, CITY
g, c, d = "#FFD77A", "#F6EBCB", "#9CC9B4"; D = "txtmap"; os.makedirs(D, exist_ok=True)
J_ = [("makka", "مَكَّةُ", 62, c), ("madina", "الْمَدِينَةُ", 62, c), ("sham", "الشَّامُ", 62, c), ("kufa", "الْكُوفَةُ", 62, c), ("basra", "الْبَصْرَةُ", 62, c), ("yaman", "الْيَمَنُ", 62, c), ("bahrayn", "الْبَحْرَيْنِ", 62, c), ("rum", "بِلَادُ الرُّومِ", 84, d), ("fars", "بِلَادُ فَارِسَ", 84, d), ("misr", "مِصْرُ", 72, d), ("iraq", "الْعِرَاقُ", 72, d), ("arab", "جَزِيرَةُ الْعَرَبِ", 84, d), ("armin", "أَرْمِينِيَةُ", 66, c), ("adhar", "أَذْرَبِيجَانُ", 66, c), ("shamr", "الشَّامُ", 72, d),
    ("t1", "أَيْنَ نَزَلَ الْقُرْآنُ؟", 104, g), ("t2", "بِلَادُ الْمُسْلِمِينَ زَمَنَ عُثْمَانَ", 96, g), ("t3", "اخْتِلَافٌ فِي الْقِرَاءَةِ", 104, g), ("t4", "نَسْخُ الْمَصَاحِفِ فِي الْمَدِينَةِ", 100, g), ("t5", "مُصْحَفٌ وَقَارِئٌ إِلَى كُلِّ مِصْرٍ", 100, g), ("t6", "مِنَ الْكُوفَةِ إِلَيْنَا", 104, g), ("h", "أَدْرِكْ هٰذِهِ الأُمَّةَ", 88, c), ("b", "رَوَاهُ الْبُخَارِيُّ", 54, g), ("s", "أَبُو عَبْدِ الرَّحْمٰنِ<br>السُّلَمِيُّ", 66, c), ("a", "عَاصِمٌ", 72, c), ("f", "حَفْصٌ", 72, c), ("n", "أَنْتَ", 72, g)]
r1 = [("r_madina", "زَيْدُ بْنُ ثَابِتٍ", 44, g), ("r_makka", "عَبْدُ اللَّهِ بْنُ السَّائِبِ", 44, g), ("r_sham", "الْمُغِيرَةُ بْنُ شِهَابٍ", 44, g), ("r_kufa", "أَبُو عَبْدِ الرَّحْمٰنِ السُّلَمِيُّ", 60, g), ("r_basra", "عَامِرُ بْنُ قَيْسٍ", 44, g)]
if "text" in sys.argv: json.dump([dict(id=i, html=h.replace("؟", "<span style='font-family:FreeSerif'>؟</span>"), size=s, color=k, lh=1.5) for i, h, s, k in J_ + r1], open(D + "/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", D + "/jobs.json", D, "../fonts/hafs.woff2"], check=True)
def T(k): a = cv2.imread(f"{D}/{k}.png", -1).astype(F) / 255; a[..., :3] *= a[..., 3:]; ys, xs = np.where(a[..., 3] > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; return cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
def say(o, k, x, y, a=1., dark=.42):
    s = T(k); h, w = s.shape[:2]; m = np.exp(-((WD.X[None] - x) / (w * .62)) ** 2 - ((WD.Y - y) / (h * .75)) ** 2)[..., None] * dark; o[:] = o * (1 - m) + hx("#06211C") * m; WD.put(o, s * a, x - w / 2, y - h / 2)
def title(o, k): m = np.exp(-((WD.X[None] - 960) / 900) ** 4 - ((WD.Y - 60) / 130) ** 2)[..., None] * .8; o[:] = o * (1 - m) + hx("#04201B") * m; say(o, k, 960, 84, dark=0)
def under(o, M, k, dy=42, dx=0): x, y = M.at(k); say(o, k, x + dx, y + dy)
EL = dict(makka=1, madina=0, sham=3, kufa=4, basra=4, yaman=3, bahrayn=2); t = 2.
def scene(n):
    M = Land(E); o = np.zeros((H, W, 3), F)
    if n == 1:
        M.draw(o, (41.5, 23.6, 92), t)
        for k in ("makka", "madina"): x, y = M.at(k); m = np.exp(-((WD.X[None] - x) / 70) ** 2) * np.clip((y - WD.Y) / 80, 0, 1) * .5; WD.lit_(o, m); M.town(o, k, EL[k], 130)
        under(o, M, "makka", 62); under(o, M, "madina", 62); say(o, "arab", *M.p(46, 22.6)); title(o, "t1")
    if n == 2:
        M.draw(o, (42, 31, 36), t); [M.town(o, k, EL[k], 72) for k in ("madina", "makka")]; under(o, M, "madina", 42); under(o, M, "makka", 42)
        for k, q in (("rum", (32.4, 38.6)), ("fars", (54.5, 32.6)), ("misr", (27.8, 27.6)), ("iraq", (43, 31.6)), ("shamr", (37.6, 33.9)), ("arab", (46.4, 21.8))): say(o, k, *M.p(*q))
        title(o, "t2")
    if n == 3:
        M.draw(o, (43, 33.2, 44), t)
        for a, b, up in ((CITY["sham"], (43.2, 39.6), 60), (CITY["kufa"], (46.6, 37.6), -50)): dots(o, M.road(a, b, up), 1, t)
        [M.town(o, k, EL[k], 96) for k in ("sham", "kufa", "madina")]; under(o, M, "sham", 48); under(o, M, "kufa", 48); under(o, M, "madina", 48)
        for q, s_, col in (((43.6, 40.), 1, GOLD), ((47.4, 38.), 2, CORAL)): x, y = M.p(*q); opened(o, x, y, 120, 1, .6, 3); path(o, voice(curve((x - 70, y + 66), (x + 70, y + 66), 0), t + s_, 14 * s_, 30), col, 5)
        say(o, "armin", *M.p(39.4, 40.2)); say(o, "adhar", *M.p(51.6, 38.4)); p = M.road((45.2, 38.4), CITY["madina"], -130); dots(o, p, .62, t, col=CREAM); q = p[int(139 * .62)]; camel(o, q[0], q[1] + 12, 118, t, load=False); say(o, "h", 1480, 850); say(o, "b", 1480, 930, dark=.2); title(o, "t3")
    if n == 4:
        M.draw(o, (39.9, 24.9, 150), t); x, y = M.at("madina"); M.town(o, "madina", 0, 250); under(o, M, "madina", 95)
        [sheet(o, 1500 + 13 * (3 - q), 440 + 11 * (3 - q), 210, 240, 1, 6, seed=q) for q in range(4)]; light(o, curve((1390, 470), (x + 150, y - 90), 50), 1, 5)
        for i, (X, Y) in enumerate(((560, 400), (400, 560), (560, 720), (720, 860))): light(o, curve((x - 140, y - 80), (X + 70, Y), 30), .8, 4, head=False); opened(o, X, Y, 170, 1, .5, 4)
        title(o, "t4")
    if n == 5:
        M.draw(o, (43.2, 28.8, 46), t)
        for k, up in (("makka", -40), ("sham", 50), ("kufa", 60), ("basra", 50), ("yaman", -110), ("bahrayn", 50)):
            old = k in ("yaman", "bahrayn"); p = M.road(CITY["madina"], CITY[k], up); dots(o, p, 1 if not old else 1, t, .45 if old else 1)
        for k in ("bahrayn", "yaman", "makka", "sham", "kufa", "basra", "madina"):
            old = k in ("yaman", "bahrayn"); k != "yaman" and M.town(o, k, EL[k], 104 if k == "madina" else 92, .75 if old else 1); x, y = M.at(k); dx, dy = dict(madina=(-92, -6), makka=(-84, 0), sham=(-96, 0), kufa=(-84, 4), basra=(92, -4)).get(k, (0, 0))
            k != "yaman" and under(o, M, k, 46)
            if not old: opened(o, x + dx, y + dy, 74, 1, .6, 3)
        x, y = M.at("kufa"); say(o, "r_kufa", x, y - 104)
        for k, up, u in (("kufa", 60, .55), ("sham", 50, .6)): q = M.road(CITY["madina"], CITY[k], up)[int(139 * u)]; camel(o, q[0], q[1] + 10, 96, t + u, flip=k == "kufa")
        title(o, "t5")
    if n == 6:
        M.draw(o, (45.8, 31.2, 100), t); o[:] = o * .8; M.town(o, "kufa", 4, 230); under(o, M, "kufa", 80); x, y = M.at("kufa"); opened(o, x - 170, y - 10, 130, 1, .7, 4); X = (1500, 1500, 1500, 1500); xs = (1240, 1420, 1600, 1780); 
        for i, (k, xx, yy) in enumerate((("s", 1290, 360), ("a", 1370, 540), ("f", 1450, 720), ("n", 1530, 900))): lamp(o, xx, yy - 40, 84, 1, 1, t); say(o, k, xx - (190 if i == 0 else 150), yy - 10) if 0 else say(o, k, xx + (250 if i == 0 else 170), yy - 10)
        pts = [(x + 60, y - 160), (1290, 350), (1370, 530), (1450, 710), (1530, 890)]; [light(o, voice(curve(a, b, 12), t, 9, 30), .9, 4, head=False) for a, b in zip(pts, pts[1:])]; title(o, "t6")
    os.makedirs("story", exist_ok=True); cv2.imwrite(f"story/map{n}.jpg", np.uint8(np.clip(cv2.resize(o, (1280, 720), interpolation=cv2.INTER_AREA), 0, 1) * 255), [1, 90])
for n in [int(a) for a in sys.argv[1:] if a.isdigit()] or (1, 2, 3, 4, 5, 6): scene(n)
