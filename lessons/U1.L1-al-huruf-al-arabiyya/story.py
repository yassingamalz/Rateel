"""The frames of the story for the owner, with the real painted places. python story.py [s1 ...] -> story/"""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
from scenes import *
Q = "<span style=\"font-family:sans-serif;font-size:.8em\"> ؟</span>"
J = [("ttl", "الْحُرُوفُ الْعَرَبِيَّةُ", 170), ("how", "كَمْ عَدَدُهَا" + Q, 110), ("n29", "<q>٢٩</q>", 300), ("n28", "<q>٢٨</q>", 300), ("hij", "الْحُرُوفُ الْهِجَائِيَّةُ", 100), ("man", "الْمَنْطُوقَةُ", 100), ("abj", "الْحُرُوفُ الأَبْجَدِيَّةُ", 100), ("mak", "الْمَكْتُوبَةُ", 100),
 ("nasr", "نَصْرُ بْنُ عَاصِمٍ اللَّيْثِيُّ", 90), ("bare", "ٮ", 300), ("T", "ت", 300), ("B", "ب", 300), ("TH", "ث", 300), ("hmz", "أ", 330), ("hl", "الْهَمْزَةُ", 100), ("hl2", "أَوَّلُ الْحُرُوفِ", 80), ("la", "لا", 330), ("al", "الأَلِفُ الْمَدِّيَّةُ", 100), ("al2", "قَبْلَ الْحَرْفِ الأَخِيرِ", 80), ("ba", "بَ", 330), ("baa", "بَا", 330), ("bal", "مَا قَبْلَهَا مَفْتُوحٌ", 90), ("sk", "سَاكِنَةٌ دَائِمًا", 90),
 ("m0", "مۡ", 300), ("m1", "مَ", 300), ("m2", "مُ", 300), ("m3", "مِ", 300), ("l0", "سَاكِنٌ", 90), ("l1", "مَفْتُوحٌ", 90), ("l2", "مَضْمُومٌ", 90), ("l3", "مَكْسُورٌ", 90), ("mut", "مُتَحَرِّكٌ", 100), ("b0", "بۡ", 300), ("b1", "بِ", 300), ("bb", "بِّ", 300), ("mus", "الْحَرْفُ الْمُشَدَّدُ", 110), ("mt", "مُتَحَرِّكٌ", 90),
 ("v1", "قُلۡ أَعُوذُ", 190), ("v2", "بِرَبِّ ٱلنَّاسِ", 190), ("ns", "سُورَةُ النَّاسِ", 80), ("ma", "الْمَشَارِقَةُ", 110), ("mg", "الْمَغَارِبَةُ", 110), ("q1", "كَمْ عَدَدُ الْحُرُوفِ الْمَنْطُوقَةِ" + Q, 100), ("a1", "ثَمَانِيَةٌ وَعِشْرُونَ", 84), ("a2", "ثَلَاثُونَ", 84), ("a3", "تِسْعَةٌ وَعِشْرُونَ", 84),
 ("q2", "فِي أَيِّ كَلِمَةٍ تَجِدُ الأَلِفَ الْمَدِّيَّةَ" + Q, 100), ("c1", "أَحَدٌ", 110), ("c2", "قَالَ", 110), ("c3", "يَلِدۡ", 110), ("q3", "أَيُّ حَرْفٍ سَمِعْتَهُ مُشَدَّدًا" + Q, 100), ("d1", "اللَّامُ", 100), ("d2", "الْقَافُ", 100), ("d3", "الدَّالُ", 100)]
COM, EAST, WEST = "أَبْجَدْ هَوَّزْ حُطِّي كَلَمُنْ".split(), "سَعْفَصْ قَرَشَتْ ثَخَذْ ضَظَغْ".split(), "صَعْفَضْ قَرَسَتْ ثَخَذْ ظَغَشْ".split()
J += [(f"L{r}{c}", h, 200) for r, w in enumerate(ROWS) for c, h in enumerate(w.split())] + [(f"{k}{i}", h, 110) for k, w in (("co", COM), ("ea", EAST), ("we", WEST)) for i, h in enumerate(w)]
if "text" in sys.argv or not os.path.exists("txt/jobs.json"):
    os.makedirs("txt", exist_ok=True); json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
new = lambda: np.zeros((H, W, 3), F)
def save(o, n): cv2.imwrite(f"story/{n}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 91])
def case(o, but=()):
    for r, w in enumerate(ROWS):
        w = w.split()
        for c in range(len(w)): x, y = slot(r, c, len(w)); g = (r, c) in ((0, 0), (3, 5)); (r, c) in but or tab(o, x, y, 140, "cream" if g else "green", f"L{r}{c}")
def s1(): o = new(); river(o, 1.); text(o, "ttl", 960, 250, None, GOLD); text(o, "how", 960, 470); pen(o, 640, 800, 640, -.12); drop(o, 610, 905, 56); save(o, "1-fiume")
def s2():
    o = new(); river(o, 2., moon=0.)
    for x, a, b, c in ((1190, "n29", "hij", "man"), (540, "n28", "abj", "mak")): text(o, a, x, 260, None, GOLD); text(o, b, x, 450); text(o, c, x, 590, None, GOLD)
    save(o, "2-due-numeri")
def s3():
    o = new(); shop(o, 1., 2.6, 1200, 340); dark(o, 960, 500, 1300, 700, .25); text(o, "nasr", 1230, 200, None, GOLD)
    for x, j in ((1500, "B"), (960, "T"), (420, "bare")): tab(o, x, 792, 385, "cream" if j != "bare" else "green", j, lq=.0019)
    drop(o, 420, 478, 44); pen(o, 420, 392, 560, -.62); save(o, "3-goccia")
def s4(): o = new(); shop(o, 1.); case(o); save(o, "4-scaffale")
def s5():
    o = new(); lay(o, "l6b_sheet"); text(o, "hmz", 1370, 370, None, GOLD); text(o, "hl", 1370, 680); text(o, "hl2", 1370, 810, None, GOLD); text(o, "la", 570, 370, None, GOLD); text(o, "al", 570, 680); text(o, "al2", 570, 810, None, GOLD); save(o, "5-due-alif")
def s6():
    o = new(); lay(o, "l6b_sheet"); text(o, "ba", 1330, 500, None, CREAM, 1., .8); a = E.tp("baa")[0]; ys, xs = np.where(a > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; a = cv2.resize(a, None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA)[..., None]; s = a.sum(0)[:, 0]; w = int(a.shape[1] * .16); c = np.where(np.arange(a.shape[1])[None, :, None] < w, F(GOLD), F(CREAM)); stamp(o, np.dstack([a * c, a]).astype(F), 580, 440)
    text(o, "bal", 1330, 830); text(o, "sk", 580, 830, None, GOLD); save(o, "6-alif-ferma")
def s7():
    o = new(); basin(o, 1.); text(o, "mut", 790, 285, None, GOLD, 1., .46); I.line_(o, F([(1180, 368), (400, 368)]), GOLD, 5, .8)
    for i, x in enumerate((1500, 1140, 790, 440)): text(o, f"m{i}", x, 540, None, CREAM if i == 0 else GOLD, 1., .35); text(o, f"l{i}", x, 712, None, CREAM, 1., .44); i and rings(o, x, 860, 50, 3, .9, 34, GOLD)
    save(o, "7-stati")
def s8():
    o = new(); basin(o, 1.); text(o, "mus", 960, 310, None, GOLD); text(o, "b0", 1540, 480, None, CREAM, 1., .45); text(o, "l0", 1540, 680); text(o, "b1", 1080, 520, None, GOLD, 1., .45); text(o, "mt", 1080, 680, None, GOLD); text(o, "bb", 480, 500, None, GOLD, 1., .52); rings(o, 1080, 860, 50, 3, .9, 34, GOLD); I.line_(o, F([(860, 480), (680, 480)]), GOLD, 7, .8); I.line_(o, F([(715, 455), (680, 480), (715, 505)]), GOLD, 7, .8); save(o, "8-shadda")
def s9(): o = new(); porch(o); text(o, "v1", 620, 330); text(o, "v2", 620, 570, None, GOLD); I.line_(o, F([(1000, 705), (240, 705)]), GOLD, 5, .8); text(o, "ns", 620, 790, None, CREAM); save(o, "9-husary")
def road(o, right):
    if right: z, px, py = 1.75, 1920, 540
    else: z, px, py = 1.5, 0, 540
    lay(o, "l6b_road", z, px, py)
def s10():
    o = new(); road(o, 1)
    for i in range(4): x = 1690 - 390 * i; post(o, x, 505, 250, 1.); text(o, f"co{i}", x, 730, None, GOLD, 1., .72)
    save(o, "10-strada-comune")
def s11():
    o = new(); road(o, 0)
    for i in range(4):
        x = 890 - 232 * i
        for k, y in (("ea", 192), ("we", 838)): post(o, x, y, 140, 1.); text(o, f"{k}{i}", x, y + (165 if k == "ea" else 158), None, GOLD, 1., .38)
    text(o, "ma", 545, 480); text(o, "mg", 545, 625); save(o, "11-bivio")
def quiz(n, q, a, ok, day):
    o = new(); porch(o, 1., day); text(o, q, 620, 170, None, CREAM, 1., .5)
    for i, k in enumerate(a): y = 350 + 200 * i; scroll(o, 620, y, 700, int(i == ok)); fit(o, k, 620, y, 520, 92, .46, CREAM)
    save(o, n)
def s12(): quiz("12-quiz-1", "q1", ("a1", "a2", "a3"), 2, 0)
def s13(): quiz("13-quiz-2", "q2", ("c1", "c2", "c3"), 1, 1)
def s14(): quiz("14-quiz-3", "q3", ("d1", "d2", "d3"), 0, 1)
def s15(): o = new(); river(o, 1., 1.); text(o, "baa", 960, 330, None, GOLD); drop(o, 960, 640, 50); save(o, "15-alba")
if __name__ == "__main__":
    for n in [a for a in sys.argv[1:] if a != "text"] or [f"s{i}" for i in range(1, 16)]: globals()[n]()
