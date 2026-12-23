#!/usr/bin/env python3
"""U6.L1 anime episode renderer. python r6.py text | anim [ids] | still <shot> t.. | render [ids] | assemble
Images: Codex key frames (kf/), pose drawings (pose/), sprites (w/hand, w/walk). In-betweens: RIFE (rife.py).
The engine adds only Arabic, light and camera. Coordinates: source px 1664x936; output 1920x1080."""
import json, os, sys, subprocess, math
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, SW, SH = 1920, 1080, 25, 1664, 936
AL = json.load(open("align.json")); VH = json.load(open("verses.json"))
KEY = {s["id"].split("-")[0]: s["id"] for s in json.load(open("U6.L1.json"))["steps"]}
F32 = np.float32
def nw(sid, k="n"): return f"audio/orus-{KEY[sid]}-{k}.wav"
def nd(sid, k="n"): return AL[f"orus-{KEY[sid]}-{k}"]["dur"]
def at(sid, i, k="n"): return AL[f"orus-{KEY[sid]}-{k}"]["words"][i][1]
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ez(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x): x = cl(x) - 1; return 1 + 2.2 * x ** 3 + 1.2 * x * x

JOBS, SH_ = {}, []
def job(id, html, size, lh=1.75, color="#fff"): JOBS[id] = dict(id=id, html=html, size=size, lh=lh, color=color); return id
def ws(words): return " ".join(f"<w>{x}</w>" for x in words)
STY = {  # base colour, lit colour, shadow, glow  (BGR 0..1)
 "night": ((.80, .93, .98), (.42, .82, 1.0), .75, .8), "sky": ((.93, .98, 1.0), (.45, .84, 1.0), .55, .45),
 "ink": ((.12, .16, .22), (.05, .38, .70), 0, .0), "gold": ((.42, .82, 1.0), (.42, .82, 1.0), .75, .9)}
def T(id, x, y, t0, t1=1e9, style="night", enter="rise", d=.6, out="fade", od=.45, lit=None, words=None, s=1., mask=None, **k):
    """words: [(start,end)] progressive right-to-left gold fill per word; lit: time when the whole text turns gold."""
    return dict(id=id, x=x, y=y, t0=t0, t1=t1, style=style, enter=enter, d=d, out=out, od=od, lit=lit, words=words, s=s, mask=mask, **k)
def shot(id, img, d, cam, **k): SH_.append(dict(id=id, img=img, d=d, cam=cam, **k))

def build():
    JOBS.clear(); SH_.clear()
    # 1 kite, title
    d = .8 + nd("s01") + 1.0; o = .8
    job("ti1", "الْمَدُّ", 150, 1.5); job("ti2", "الطَّبِيعِيُّ", 100, 1.5)
    shot("01", "m01", d, [(0, 520, 380, 1.32), (.45, 800, 440, 1.08), (1, 832, 468, 1.03)], keys=["m01b", "m01c", "m01d"], speed=2.6, au=[(o, nw("s01"))],
         tx=[T("ti1", 900, 128, o + at("s01", 11), style="sky", enter="pop"), T("ti2", 900, 270, o + at("s01", 12), style="sky", enter="pop")],
         fx=["petals", "sun"], amb="wind")
    # 2 stretching
    o = .5; d = o + nd("s02") + 1.0
    for n in range(0, 13): job(f"mk{n}", "الْمَ" + "ـ" * n + "دُّ", 170, 1.6)
    job("lug", "الزِّيَادَةُ وَالتَّطْوِيلُ", 80); job("ist", ws(["إِطَالَةُ", "الصَّوْتِ"]), 104); job("ist2", ws("بِحَرْفٍ مِنْ حُرُوفِ الْمَدِّ".split()), 74)
    a = o + at("s02", 4)
    tx = [T(f"mk{n}", 640, 400, o if n == 0 else o + 1.3 + n * .12, (o + 1.3 + (n + 1) * .12) if n < 12 else a, style="gold", enter="pop" if n == 0 else "cut", out="cut" if n < 12 else "fade") for n in range(13)]
    tx += [T("lug", 640, 610, o + at("s02", 2), a, words=[], style="sky"), T("ist", 640, 420, a + 1.1, words=[(a + 1.2, a + 2.4), (a + 2.4, a + 3.0)], style="sky"),
           T("ist2", 640, 610, o + at("s02", 7) - .1, words=[(o + at("s02", i), o + at("s02", i + 1)) for i in (7, 8, 9, 10)], style="sky")]
    shot("02", "m02", d, [(0, 900, 468, 1.12), (1, 800, 468, 1.03)], keys=["m02b", "m02c", "m02d"], speed=2.2, au=[(o, nw("s02"))], tx=tx, fx=[], amb="wind")
    # 3 three letters by hand
    o = .5; d = o + nd("s03") + 1.0; tx = []; hand = []
    for i, (p, q, y) in enumerate((("ـَا", "ـا", 215), ("ـُو", "ـو", 470), ("ـِي", "ـي", 700))):
        job(f"q{i}", p, 235, 1.5); job(f"q{i}n", q, 235, 1.5)
        t0 = o + (2.0, 3.0, 4.0)[i]; tl = o + at("s03", (11, 14, 17)[i]); th = tl
        tx += [T(f"q{i}", 826, y, t0, style="ink", enter="write", d=.85, lit=tl + .7), T(f"q{i}", 826, y, th, th + 2.0, style="gold", enter="fade", d=.25, out="fade", od=.6, mask=f"q{i}n", spark=1)]
        hand.append((t0, .85, f"q{i}", y))
    shot("03", "m03p", d, [(0, 826, 468, 1.04), (.3, 826, 460, 1.1), (1, 826, 480, 1.04)], au=[(o, nw("s03"))], tx=tx, hand=hand, fx=["dust"], par=5, amb="room")
    # 4 two branches
    o = .5; d = o + nd("s04") + 1.1
    job("asl", "أَصْلِيٌّ", 112, 1.5); job("asl2", "الطَّبِيعِيُّ", 66); job("far", "فَرْعِيٌّ", 112, 1.5); job("far2", ws(["هَمْزٌ", "أَوْ", "سُكُونٌ"]), 66)
    shot("04", "m04", d, [(0, 832, 380, 1.3), (.2, 520, 560, 1.22), (.42, 560, 560, 1.22), (.56, 1120, 540, 1.24), (1, 832, 480, 1.03)], keys=["m04b", "m04c", "m04d"], speed=1.7, au=[(o, nw("s04"))],
         tx=[T("asl", 400, 690, o + at("s04", 2), d=.8), T("asl2", 400, 815, o + at("s04", 4)), T("far", 1230, 690, o + at("s04", 5), d=.8), T("far2", 1230, 815, o + at("s04", 11), words=[(o + at("s04", i), o + at("s04", i) + .5) for i in (11, 12, 13)])],
         water=(0, 640, 1664, 936), fx=["birds"], amb="water")
    # 5 the letter cannot stand without it
    o = .4; d = o + nd("s05") + 1.0
    job("ql", "قَ<i>ا</i>لَ", 230, 1.5); job("qa", "<i>قَ</i>ا<i>لَ</i>", 230, 1.5); job("nh", ws(["بِلَا", "هَمْزٍ"]), 84); job("ns", ws(["وَلَا", "سُكُونٍ"]), 84)
    brk = o + at("s05", 5); heal = o + at("s05", 9)
    shot("05", "m05", d, [(0, 832, 468, 1.03), (.3, 900, 440, 1.12), (.55, 832, 460, 1.04), (1, 860, 455, 1.1)], keys=["m05b", "m05c", "m05d"],
         script=[(0, 0), (brk, 0), (brk + .35, 1), (brk + .8, 2), (heal, 2), (heal + .3, 3), (heal + 1.0, 3), (heal + 1.6, 0)], au=[(o, nw("s05"))],
         tx=[T("ql", 1080, 260, o + .8, style="night", enter="pop", shake=(brk, heal), lit=heal), T("qa", 1080, 260, o + .8, brk, style="gold", enter="pop", out="fall", od=.7), T("qa", 1080, 260, heal, style="gold", enter="drop", d=.5, spark=1),
             T("nh", 1200, 470, o + at("s05", 16)), T("ns", 930, 470, o + at("s05", 18))], fx=["dust"], amb="room")
    # 6 one bead, one haraka
    o = .4; d = o + nd("s06") + 1.0
    job("hrk", "الْحَرَكَةُ", 104, 1.5)
    for i, c in enumerate(("بَ", "بُ", "بِ")): job(f"b{i}", c, 170, 1.5)
    bt = [o + at("s06", i) for i in (11, 13, 15)]
    sc = [(0, 0)]
    for t in [o + at("s06", 4)] + bt: sc += [(t - .3, 0), (t, 1), (t + .25, 2), (t + .6, 3), (t + .9, 0)]
    shot("06", "m06", d, [(0, 980, 468, 1.22), (.35, 860, 468, 1.06), (1, 800, 468, 1.04)], keys=["m06b", "m06c", "m06d"], script=sc, au=[(o, nw("s06"))] + [(t, "audio/click.wav") for t in [o + at("s06", 4)] + bt],
         tx=[T("hrk", 430, 170, o + at("s06", 4), style="gold", enter="pop")] + [T(f"b{i}", 660 - 230 * i, 400, bt[i], enter="pop", d=.4, spark=1) for i in range(3)], fx=["dust"], amb="room")
    # 7 two beads: ba ba -> baa
    o = .4; d = o + nd("s07") + 1.4
    job("h2", ws(["حَرَكَتَانِ"]), 60); job("bb", ws(["بَ", "بَ"]), 128, 1.4); 
    for n in range(0, 1): job("baa", "بَا", 150, 1.4)
    tb = o + at("s07", 14)
    shot("07", "m07", d, [(0, 832, 468, 1.03), (.4, 720, 480, 1.45), (1, 690, 485, 1.55)], keys=["m07b", "m07c"], speed=.8, au=[(o, nw("s07")), (tb, "audio/click.wav"), (tb + .72, "audio/click.wav")],
         tx=[T("baa", 674, 420, o + at("s07", 2), o + at("s07", 6), style="ink", enter="write", d=.8, lit=o + at("s07", 4)), T("h2", 674, 560, o + at("s07", 4), style="ink"),
             T("bb", 674, 420, o + at("s07", 9), tb + 1.35, style="ink", words=[(tb, tb + .4), (tb + .72, tb + 1.1)], od=.35), T("baa", 674, 420, tb + 1.4, style="ink", lit=tb + 1.4, enter="noise", d=.5, spark=1)],
         dots=[(674, 632, 2, [tb, tb + .72], 26), ], fx=["dust"], par=5, amb="room", paper=1, sway=(925, 300, 580, 62, 20))
    # 8 five steps
    o = .5; d = o + nd("s08") + 1.6
    names = ["الْقَصْرُ", "فُوَيْقَ الْقَصْرِ", "التَّوَسُّطُ", "فُوَيْقَ التَّوَسُّطِ", "الطُّولُ"]; job("kt", "كَالطَّبِيعِيِّ", 52, 1.3)
    ti = [o + at("s08", i) for i in (7, 11, 14, 16, 19)]; P = [(800, 838), (800, 729), (800, 630), (800, 536), (800, 446)]; tx = []; dots = []
    for i, n in enumerate(names):
        job(f"l{i}", n, 78, 1.3); tx.append(T(f"l{i}", *P[i], ti[i], lit=ti[i] + .2 if i else None, style="night" if i else "gold", d=.45)); dots.append((P[i][0] - 330, P[i][1] + 2, i + 2, [ti[i] + .3 + .1 * j for j in range(i + 2)], 32))
    shot("08", "m08", d, [(0, 832, 468, 1.03), (.28, 960, 640, 1.42), (.5, 930, 600, 1.36), (.78, 820, 470, 1.18), (1, 832, 468, 1.03)], au=[(o, nw("s08"))], tx=tx, dots=dots,
         walk=[(1450, 787, 0), (1365, 684, ti[1]), (1280, 588, ti[2]), (1190, 494, ti[3]), (1100, 408, ti[4])], fx=["dust", "sun"], par=4, amb="room")
    # 9 listen 79:10
    o = .4; r = o + nd("s09") + .5; d = r + 10.75 + .8
    v = VH["79:10"]; sg = [(650, 2710), (2720, 4890), (4900, 7680), (7690, 8090), (8100, 10200)]
    vh = lambda h: f"{h(0)} {h(1)}<br>{h(2)}<br>{h(3)} {h(4)}"
    job("v79", vh(lambda i: f"<w>{v[i]}</w>"), 116, 1.72); w = v[2]; k = w.index("دُ"); job("v79m", vh(lambda i: f"<w><i>{v[i]}</i></w>" if i != 2 else f"<w><i>{w[:k]}</i>{w[k:k+3]}<i>{w[k+3:]}</i></w>"), 116, 1.72)
    m0 = r + 4.9 + 2.78 * .32
    shot("09", "m09", d, [(0, 780, 440, 1.2), (.4, 740, 440, 1.1), (1, 740, 425, 1.2)], keys=["m09b", "m09c"], speed=.45, au=[(o, nw("s09")), (r, "audio/husary-079010.mp3")],
         tx=[T("v79", 715, 422, .5, style="ink", words=[(r + a / 1000, r + b / 1000) for a, b in sg], enter="fade"), T("v79m", 715, 422, o + at("s09", 8), r - .2, style="gold", ink=1, enter="fade", spark=1), T("v79m", 715, 422, m0, m0 + 1.9, style="gold", ink=1, enter="fade", d=.15, spark=1)],
         dots=[(715, 516, 2, [m0, m0 + .42], 30, m0 + 2.0)], fx=["dust"], par=4, amb=None, quiet=r, paper=1)
    # 10 listen 7:23
    o = .4; r = o + nd("s10") + .5; d = r + 4.0 + .9; v = VH["7:23"][:2]
    job("v7a", f"<w>{v[0]}</w>", 176, 1.5); job("v7b", f"<w>{v[1]}</w>", 176, 1.5)
    x0, x1 = r + .85, r + 2.18
    shot("10", "m10", d, [(0, 832, 468, 1.03), (.5, 850, 430, 1.13), (1, 835, 420, 1.2)], keys=["m10b", "m10c"], speed=1.3, au=[(o, nw("s10")), (r, "audio/husary-007023-cut.wav")],
         tx=[T("v7a", 1041, 370, .5, style="ink", words=[(x0, x1)], enter="fade"), T("v7b", 621, 370, .5, style="ink", words=[(r + 2.19, r + 3.9)], enter="fade")],
         dots=[(1101, 505, 2, [o + at("s10", 7), o + at("s10", 7) + .4], 26, r - .1), (975, 505, 2, [o + at("s10", 9), o + at("s10", 9) + .4], 26, r - .1), (1101, 505, 2, [x0 + .1, x0 + .35], 26), (975, 505, 2, [x0 + .68, x0 + .95], 26)], fx=["petals"], par=5, amb=None, quiet=r, paper=1)
    # 11 quiz kites
    o = .5; an = o + nd("s11") + 3.0; d = an + .3 + nd("s11", "x") + .9
    job("k0", "حَرَكَتَانِ", 74, 1.4); job("k1", "أَرْبَعُ<br>حَرَكَاتٍ", 62, 1.3); job("k2", "سِتُّ<br>حَرَكَاتٍ", 62, 1.3)
    KX = [(1337, 206), (828, 207), (313, 207)]
    shot("11", "m11", d, [(0, 832, 468, 1.03), (.35, 832, 420, 1.1), (1, 900, 400, 1.13)], keys=["m11b", "m11c"], speed=1.2, au=[(o, nw("s11")), (an + .3, nw("s11", "x")), (an, "audio/chime.wav")],
         tx=[T(f"k{i}", *KX[i], o + 1.0 + .35 * i, style="ink", lit=an if i == 0 else None, dimt=an if i else None, enter="pop") for i in range(3)], halo=[(KX[0][0], KX[0][1], 230, an)], count=(832, 60, o + nd("s11"), an), fx=["petals"], par=5, amb="wind")
    # 12 too long + 87:19
    o = .4; r = o + nd("s12") + .6; d = r + 6.2 + .7
    v = VH["87:19"]; job("v87", ws(v), 104, 1.5)
    shot("12", "m12b", d, [(0, 480, 420, 1.35), (.3, 700, 440, 1.15), (.6, 832, 468, 1.03), (1, 900, 420, 1.08)], keys=["m12c", "m12b", "m12d"], base_key=True,
         script=[(0, 0), (.5, 1), (1.1, 0), (1.7, 1), (2.3, 0), (2.9, 1), (3.5, 0), (4.1, 1), (4.7, 0), (5.3, 1), (5.9, 0), (6.5, 1), (7.4, 1), (8.2, 3)], au=[(o, nw("s12")), (r, "audio/husary-087019.mp3")],
         tx=[T("v87", 1080, 170, r - .5, style="sky", words=[(r + .4, r + 1.26), (r + 1.27, r + 3.59), (r + 3.6, r + 5.83)], enter="fade")],
         dots=[(797, 262, 2, [r + 4.6, r + 5.1], 30)], fx=["petals"], amb="water", quiet=r)
    # 13 four gags
    S13 = "s13"; o = .3; full = nd(S13); idx = GAG; tg = [0.] + [o + at(S13, i) - .15 for i in idx[1:]] + [o + full + .8]
    lab = [("التَّطْوِيلُ", "فَوْقَ الْحَدِّ"), ("التَّقْصِيرُ", "حَتَّى تَصِيرَ حَرَكَةً"), ("خَتْمُهَا بِهَمْزَةٍ", "عِنْدَ الْوَقْفِ"), ("خَلْطُهَا", "بِالْغُنَّةِ")]
    for i, c in enumerate("abcd"):
        job(f"g{i}", lab[i][0], 118, 1.5); job(f"g{i}b", lab[i][1], 78, 1.5)
        t0 = o + at(S13, idx[i]) - tg[i]
        shot("13" + c, "m13" + c, tg[i + 1] - tg[i], [(0, 832, 468, 1.14), (.25, 832, 468, 1.03), (1, 850, 460, 1.07)], keys=[f"m13{c}b", f"m13{c}c"], speed=4.2 if c != "b" else 2.2, au=[(o, nw(S13))] if i == 0 else [],
             tx=[T(f"g{i}", (1360, 1300, 1220, 1190)[i], (112, 220, 250, 250)[i], t0, style="gold", enter="pop", d=.4), T(f"g{i}b", (1360, 1300, 1220, 1190)[i], (238, 370, 410, 410)[i], t0 + .6)], amb=None, par=6, snap=1)
    # 14 quiz panels
    o = .5; an = o + nd("s14") + 3.0; d = an + .3 + nd("s14", "x") + .8
    job("p0", "ا و ي", 165, 1.5); job("p1", "ن م", 165, 1.5); job("p2", "ء ه", 165, 1.5); PX = [(831, 290), (1346, 290), (317, 290)]
    shot("14", "m14", d, [(0, 832, 468, 1.03), (.5, 832, 440, 1.08), (1, 832, 420, 1.16)], keys=["m14b", "m14c"], speed=.8, au=[(o, nw("s14")), (an + .3, nw("s14", "x")), (an, "audio/chime.wav")],
         tx=[T(f"p{i}", *PX[i], o + .9 + .35 * j, style="ink", lit=an if i == 0 else None, dimt=an if i else None, enter="pop") for j, i in enumerate((1, 0, 2))], halo=[(831, 320, 330, an)], count=(832, 60, o + nd("s14"), an), fx=["stars", "fire"], par=5, amb="night")
    # 15 the basin
    o = .6; d = o + nd("s15") + 1.4
    L = [("r0", "ا و ي"), ("r1", "أَصْلِيٌّ وَفَرْعِيٌّ"), ("r2", "بِلَا هَمْزٍ وَلَا سُكُونٍ"), ("r3", "حَرَكَتَانِ")]; tx = []
    st = [o + at("s15", i) for i in SUM] + [o + at("s15", SUM_END)]
    for i, (k, h) in enumerate(L): job(k, h, 118 if i in (0, 3) else 84, 1.5); tx.append(T(k, 765, 695, st[i], st[i + 1] - .55, style="gold", d=.6, out="ink", od=1.0, ripple=1))
    shot("15", "m15", d, [(0, 1100, 420, 1.3), (.2, 832, 468, 1.08), (.8, 780, 500, 1.1), (1, 832, 468, 1.03)], keys=["m15b", "m15c", "m15d"], speed=1.3, au=[(o, nw("s15"))], tx=tx, water=(0, 560, 1080, 936), fx=["fire"], amb="night", fadeout=1.0)

def _idx():
    global GAG, SUM, SUM_END
    f = lambda sid, pre, st=0: next(i for i, w in enumerate(AL[f"orus-{KEY[sid]}-n"]["words"]) if i >= st and plain(w[0]).startswith(pre))
    GAG = [f("s13", "التطويل"), f("s13", "والتقصير"), f("s13", "وختم"), f("s13", "وخلط")]
    SUM = [f("s15", "اول") + 1, f("s15", "ثاني") + 1, f("s15", "ثالث") + 1, f("s15", "رابع") + 1]; SUM_END = f("s15", "بارك")
import re
def plain(w): return re.sub(r"[\u064B-\u065F\u0670\u0640]", "", w).replace("أ", "ا").replace("إ", "ا")

# ---------------------------------------------------------------- drawings: masked composites on the key frame + RIFE in-betweens
NB = 6
def rd(p): return cv2.imread(p)
def comp(a, k):
    """Put drawing k on key frame a only where it differs (static background, no flicker)."""
    f = f"pose/{k}.png"; b = rd(f)
    ga, gb = [cv2.cvtColor(cv2.resize(x, (832, 468)), cv2.COLOR_BGR2GRAY).astype(F32) / 255 for x in (a, b)]
    Wm = np.eye(2, 3, dtype=F32)
    try:
        cc, Wm = cv2.findTransformECC(ga, gb, Wm, cv2.MOTION_AFFINE, (3, 80, 1e-5), None, 5)
        if abs(Wm[0, 2]) < 12 and abs(Wm[1, 2]) < 12 and abs(Wm[0, 0] - 1) < .03:
            Wm = Wm.copy(); Wm[:, 2] *= 2; b = cv2.warpAffine(b, Wm, (SW, SH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    except cv2.error: pass
    d = np.abs(cv2.GaussianBlur(a, (0, 0), 3).astype(F32) - cv2.GaussianBlur(b, (0, 0), 3).astype(F32)).max(2)
    m = cv2.morphologyEx((d > 20).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.dilate(m, np.ones((31, 31), np.uint8))
    if k in LIMIT:
        z = np.zeros_like(m)
        for x0, y0, x1, y1 in LIMIT[k]: z[y0:y1, x0:x1] = 1
        m *= z
    m = cv2.GaussianBlur(m.astype(F32), (0, 0), 8)[..., None]
    return (a * (1 - m) + b * m).astype(np.uint8), float(m.mean())
_all = (0, 0, SW, SH)
LIMIT = {"m10b": [(0, 0, 1280, SH), (0, 220, SW, SH)], "m10c": [(0, 0, 1280, SH), (0, 220, SW, SH)], "m11b": [(0, 385, SW, SH)], "m11c": [(0, 385, SW, SH)], "m14b": [(520, 505, 1150, SH), (0, 640, SW, SH)], "m14c": [(520, 505, 1150, SH), (0, 640, SW, SH)],
         "m07b": [(0, 0, 470, SH), (1130, 610, SW, SH)], "m07c": [(0, 0, 470, SH), (1130, 610, SW, SH)], "m09b": [(1130, 300, SW, SH)], "m09c": [(1130, 300, SW, SH)]}
def anim(ids=None):
    import rife
    for S in SH_:
        if (ids and S["id"] not in ids) or not S.get("keys"): continue
        out = f"anim/{S['id']}"; os.makedirs(out, exist_ok=True); a = rd((("pose/" if S["img"][-1] == "b" and S["img"] == "m12b" else "kf/")) + S["img"] + ".png"); K = [a]
        for k in S["keys"]:
            c, f = (comp(a, k)) if not S.get("base_key") else (rd(f"pose/{k}.png"), 1); K.append(c); print(S["id"], k, "changed %.2f" % f, flush=True)
        n = len(K); fl = [x.astype(F32) / 255 for x in K]
        for i in range(n):
            cv2.imwrite(f"{out}/{i}_0.jpg", K[i], [1, 96])
            j = (i + 1) % n
            for q in range(1, NB): cv2.imwrite(f"{out}/{i}_{q}.jpg", rife.mid(fl[i], fl[j], q / NB) * 255, [1, 96])
        print("anim", S["id"], n, flush=True)

class Drawings:
    def __init__(s, S):
        s.S = S; s.n = len(S.get("keys", [])) + 1; s.c = {}
        s.base = rd(("pose/" if S["img"] in ("m12b", "m03p") else "kf/") + S["img"] + ".png")
    def g(s, i, q):
        if (i, q) not in s.c: s.c[(i, q)] = cv2.imread(f"anim/{s.S['id']}/{i}_{q}.jpg")
        return s.c[(i, q)]
    def __call__(s, t):
        if s.n == 1: return s.base
        S = s.S
        if "script" in S:
            sc = S["script"]; i = max(j for j, x in enumerate(sc) if x[0] <= t); a = sc[i]; b = sc[i + 1] if i + 1 < len(sc) else a
            if a[1] == b[1] or b[0] <= a[0]: return s.g(a[1], 0)
            u = ez((t - a[0]) / min(b[0] - a[0], .45)); q = int(round(u * NB)); i0, i1 = a[1], b[1]
            if q == 0: return s.g(i0, 0)
            if q == NB: return s.g(i1, 0)
            if i1 == (i0 + 1) % s.n: return s.g(i0, q)
            if i0 == (i1 + 1) % s.n: return s.g(i1, NB - q)
            return s.g(i0 if q < NB / 2 else i1, 0)
        p = t * S.get("speed", 1.5); i = int(p) % s.n; u = p % 1
        u = cl(u * max(1, 1 / (.5 * S.get("speed", 1.5)))) if not S.get("snap") else ez(cl(u * 1.8))      # held drawings for the gags, continuous flow elsewhere
        q = int(u * NB); return s.g(i, min(q, NB - 1)) if u < 1 else s.g((i + 1) % s.n, 0)

# ---------------------------------------------------------------- text
_m = {}; META = None
def tp(id):
    global META
    if META is None: META = json.load(open("txt/meta.json"))
    if id not in _m: _m[id] = cv2.imread(f"txt/{id}.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(F32) / 255
    return _m[id], META[id]
_nz = {}
def nz(h, w):
    if (h, w) not in _nz:
        r = np.random.default_rng(3).random((h // 14 + 3, w // 14 + 3)).astype(F32); n = cv2.resize(cv2.GaussianBlur(r, (0, 0), 1.3), (w, h), interpolation=cv2.INTER_CUBIC); _nz[(h, w)] = (n - n.min()) / (n.max() - n.min())
    return _nz[(h, w)]
_g = {}
def blur(id, key, a, s):
    k = (id, key, s)
    if k not in _g: _g[k] = cv2.GaussianBlur(a, (0, 0), s)
    return _g[k]

def draw_text(out, o, t, cam):
    if t < o["t0"] or t > o["t1"] + (o["od"] if o["out"] != "cut" else 0): return
    if o["out"] == "cut" and t >= o["t1"]: return
    A, m = tp(o["id"])
    if o["mask"]:
        k = ("mk", o["id"])
        if k not in _g:
            B = tp(o["mask"])[0]; B2 = np.zeros_like(A); h, w = min(A.shape[0], B.shape[0]), min(A.shape[1], B.shape[1])
            B2[:h, A.shape[1] - w:] = 0; B2[:h, (A.shape[1] - w) // 2:(A.shape[1] - w) // 2 + w] = B[:h, (B.shape[1] - w) // 2:(B.shape[1] - w) // 2 + w]
            _g[k] = np.clip(A - cv2.dilate(B2, np.ones((9, 9), np.uint8)), 0, 1)
        A = _g[k]
    hh, ww = A.shape; p = cl((t - o["t0"]) / o["d"]); e = o["enter"]; al = 1.; sc = o["s"]; dx = dy = 0.; M = None; rot = 0.
    if e == "rise": al = ez(p); dy = (1 - ez(p)) * 26
    elif e == "fade": al = ez(p)
    elif e == "pop": al = cl(p * 2.5); sc *= .6 + .4 * back(p)
    elif e == "drop": al = cl(p * 3); dy = -(1 - ez(p)) * 140 if p < 1 else 0
    elif e == "write":
        cols = np.where(A.max(0) > .1)[0]; x0, x1 = cols[0], cols[-1]; edge = x1 + 20 - p * (x1 - x0 + 60); M = np.clip((np.arange(ww, dtype=F32) - edge) / 24, 0, 1)[None]
    elif e == "noise": M = np.clip((p * 1.3 - nz(hh, ww)) / .3, 0, 1)
    if t > o["t1"]:
        q = cl((t - o["t1"]) / o["od"])
        if o["out"] == "fade": al *= 1 - ez(q)
        elif o["out"] == "fall": al *= 1 - q ** 3; dy += 260 * q * q; rot = 40 * q
        elif o["out"] == "ink": M = np.clip(1 - (q * 1.4 - nz(hh, ww)) / .4, 0, 1); dy += 14 * q; sc *= 1 + .06 * q
    if o.get("shake") and o["shake"][0] < t < o["shake"][1]:
        u = t - o["shake"][0]; rot += 7 * math.sin(u * 21) * math.exp(-u * 1.1) + 5 * ez(u); dy += 22 * ez(u)
    base, lit, sh, gl = STY[o["style"]]; L = np.zeros((hh, ww), F32)
    if o["lit"] is not None: L[:] = ez((t - o["lit"]) / .5)
    for (a, b), (x, y, w, h) in zip(o["words"] or [], m["words"]):
        if t <= a: continue
        x0, x1 = int(x * 2) - 6, int((x + w) * 2) + 6; y0, y1 = int(max(0, y * 2 - 10)), int((y + h) * 2 + 10)
        ed = x1 - cl((t - a) / max(.05, (b - a) * .92)) * (x1 - x0 + 40); L[y0:y1, max(0, x0):x1] = np.maximum(L[y0:y1, max(0, x0):x1], np.clip((np.arange(max(0, x0), min(ww, x1), dtype=F32) - ed) / 36, 0, 1)[None])
    a = A if M is None else A * M; a = a * al
    if o.get("dimt") and t > o["dimt"]: a = a * (1 - .72 * ez((t - o["dimt"]) / .5))
    X, Y, z = cam; k = z * W / SW; s = sc * k / 2
    if o.get("ripple"): dx += 3 * math.sin(t * 2.1)
    th = math.radians(rot); c_, s_ = math.cos(th) * s, math.sin(th) * s
    tx = (o["x"] + dx - X) * k + W / 2; ty = (o["y"] + dy - Y) * k + H / 2
    R = F32([[c_, -s_, tx - c_ * ww / 2 + s_ * hh / 2], [s_, c_, ty - s_ * ww / 2 - c_ * hh / 2]])
    r = int(math.hypot(ww, hh) * s / 2) + 20 if rot else 0
    x0, x1 = (int(tx - ww * s / 2) - 4, int(tx + ww * s / 2) + 4) if not rot else (int(tx) - r, int(tx) + r); y0, y1 = (int(ty - hh * s / 2) - 4, int(ty + hh * s / 2) + 4) if not rot else (int(ty) - r, int(ty) + r)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    R[:, 2] -= (x0, y0); wp = lambda im: cv2.warpAffine(im, R, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR)
    if s < .75: a_, L_ = cv2.GaussianBlur(a, (0, 0), .55), L
    else: a_, L_ = a, L
    ao, Lo = wp(a_), wp(L_)
    roi = out[y0:y1, x0:x1]
    if o.get("ripple"):
        yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(F32); ao = cv2.remap(ao, xx + 3.2 * np.sin(yy / 13 + t * 3), yy, cv2.INTER_LINEAR)
    if sh and not o.get("ink"):
        sd = cv2.GaussianBlur(ao, (0, 0), 11) * .75 + cv2.GaussianBlur(ao, (0, 0), 3) * .6; roi *= 1 - np.clip(sd, 0, 1)[..., None] * sh
    col = (F32(base) * (1 - Lo[..., None]) + F32(lit) * Lo[..., None]) if not o.get("ink") else np.broadcast_to(F32((.02, .42, .82)), roi.shape)
    roi *= 1 - ao[..., None] * (1 if o["style"] != "ink" else .93); roi += col * ao[..., None] * (1 if o["style"] != "ink" else .93)
    if gl and not o.get("ink"):
        G = ao * (Lo if o["style"] in ("night", "sky") else 1); fl = .85 + .15 * math.sin(t * 3); roi += cv2.GaussianBlur(G, (0, 0), 14)[..., None] * F32((.10, .42, .75)) * gl * fl
    if o.get("spark"):
        u = t - o["t0"]
        if 0 < u < .9:
            rn = np.random.default_rng(len(o["id"]) + int(o["x"])); lay = np.zeros((H, W, 3), F32)
            for q in range(16):
                an, sp, z_ = rn.random() * 6.28, 60 + 130 * rn.random(), rn.random(); R_ = sp * (1 - (1 - u / .9) ** 2) * k
                cv2.circle(lay, (int(tx + R_ * math.cos(an)), int(ty + R_ * math.sin(an) * .7)), 2 + int(z_ * 3), (.25, .7, 1.), -1, cv2.LINE_AA)
            f = (1 - u / .9); lay = cv2.GaussianBlur(lay, (0, 0), 2.2); 
            if o["style"] == "ink" or o.get("ink"): out[:] = out * (1 - lay[..., 2:3] * f * .8) + F32((.05, .5, .9)) * lay[..., 2:3] * f * .8
            else: out += lay * f * 1.6

# ---------------------------------------------------------------- sprites
def key(im):
    im = im.astype(F32) / 255; a = np.clip(((np.minimum(im[..., 0], im[..., 2]) - im[..., 1]) - .12) / .45, 0, 1); a = 1 - a
    ex = np.maximum(0, np.minimum(im[..., 0], im[..., 2]) - im[..., 1]); im = im.copy(); im[..., 0] -= ex * .9; im[..., 2] -= ex * .9; a = cv2.erode(a, np.ones((3, 3), np.uint8)); return np.dstack([im * a[..., None], a])
_sp = {}
def hand_sprite():
    if "h" not in _sp:
        s = key(cv2.imread("w/hand/hand.png")); xs = np.where(s[..., 3].max(0) > .6)[0]; tipx = xs[0]; tipy = int(np.median(np.where(s[:, tipx + 6, 3] > .5)[0])); _sp["h"] = (s, tipx, tipy)
    return _sp["h"]
def walk_sprites():
    if "w" not in _sp:
        s = key(cv2.imread("w/walk/walk.png")); n, l, st, c = cv2.connectedComponentsWithStats((s[..., 3] > .5).astype(np.uint8)); b = sorted([tuple(st[i]) for i in range(1, n) if st[i][4] > 15000])[:4]
        _sp["w"] = [s[max(0, y - 6):y + h + 6, x - 8:x + w + 8] for x, y, w, h, _ in b]; _sp["wh"] = b[0][3]
    return _sp["w"]
def put(src, spr, s, ax, ay, px, py, shade=1.):
    """sprite anchor (ax,ay) at source point (px,py)"""
    M = F32([[s, 0, px - ax * s], [0, s, py - ay * s]]); w = cv2.warpAffine(spr, M, (SW, SH), flags=cv2.INTER_AREA); return src * (1 - w[..., 3:]) + w[..., :3] * shade

def pen(S, t):
    """pen tip follows the revealed edge of the ink"""
    rest = (1190, 500)
    for i, (t0, d, id, y) in enumerate(S["hand"]):
        A, m = tp(id); c = np.where(A.max(0) > .1)[0]; k = .5
        def pos(p):
            e = int(np.clip(c[-1] - p * (c[-1] - c[0]), c[0], c[-1])); ys = np.where(A[:, max(0, e - 4):e + 5].max(1) > .3)[0]; yy = ys.mean() if len(ys) else A.shape[0] / 2
            return 826 + (e - A.shape[1] / 2) * k, y + (yy - A.shape[0] / 2) * k + 10 * math.sin(p * 26)
        prev = rest if i == 0 else last
        if t < t0:
            u = ez((t - (t0 - (.6 if i == 0 else .15))) / (.6 if i == 0 else .15)); q = pos(0); return prev[0] + (q[0] - prev[0]) * u, prev[1] + (q[1] - prev[1]) * u
        if t < t0 + d: return pos((t - t0) / d)
        last = pos(1)
    u = ez((t - t0 - d - .1) / .9); return last[0] + (1230 - last[0]) * u, last[1] + (560 - last[1]) * u + 4 * math.sin(t * 1.3)

def walk(S, t):
    P = S["walk"]; x, y, pose_ = P[0][0], P[0][1], 0; D = .95
    for i in range(1, len(P)):
        t0 = P[i][2] - .55
        if t >= t0:
            u = cl((t - t0) / D); a, b = P[i - 1], P[i]; e = ez(u); x = a[0] + (b[0] - a[0]) * e; y = a[1] + (b[1] - a[1]) * ez(cl(u * 1.5)) - 10 * math.sin(math.pi * u); pose_ = 0 if u >= 1 else [1, 2, 3, 0][min(3, int(u * 4))]
    return x, y + (2.0 * math.sin(t * 2.2) if pose_ == 0 else 0), pose_

# ---------------------------------------------------------------- frame
def cam_at(c, f):
    for (f0, *a), (f1, *b) in zip(c, c[1:]):
        if f <= f1: u = ez((f - f0) / max(1e-6, f1 - f0)); return [p + (q - p) * u for p, q in zip(a, b)]
    return list(c[-1][1:])
_yx = np.mgrid[0:H, 0:W].astype(F32)
VIG = (1 - .16 * (((_yx[1] - W / 2) / (W / 2)) ** 2 + ((_yx[0] - H / 2) / (H / 2)) ** 2))[..., None]
def depth(S):
    k = S["img"][:4] if S["img"][:3] == "m13" else S["img"][:3]; d = cv2.imread(f"depth/{k}.png", -1).astype(F32) / 65535; return cv2.GaussianBlur(cv2.resize(d, (SW, SH)), (0, 0), 9)
class Ctx:
    def __init__(s, S):
        s.dr = Drawings(S); s.d = depth(S); s.rng = np.random.default_rng(sum(map(ord, S["id"]))); s.P = s.rng.random((60, 5)); b = s.dr.base.astype(F32) / 255
        w = ((b[..., 2] > .8) & (b[..., 1] > .55) & (b[..., 0] < .62)).astype(F32)[..., None] * b; s.glow = cv2.resize(cv2.GaussianBlur(cv2.resize(w, (416, 234)), (0, 0), 7), (SW, SH))
def frame(S, t, C):
    f = t / S["d"]; src = C.dr(t)
    if "hand" in S or "walk" in S:
        src = src.astype(F32) / 255
        if "hand" in S:
            sp, ax, ay = hand_sprite(); x, y = pen(S, t); src = ("late", sp, ax, ay, x, y, src)
        else:
            sp = walk_sprites(); x, y, p = walk(S, t); q = sp[p]; s = (285 + (y - 408) / 379 * 85) / _sp["wh"]
            sh = np.zeros((SH, SW), F32); cv2.ellipse(sh, (int(x), int(y) - 2), (46, 6), 0, 0, 360, .55, -1); src = src * (1 - cv2.GaussianBlur(sh, (0, 0), 6)[..., None]); src = put(src, q, s, q.shape[1] / 2, q.shape[0] - 8, x, y, .97); src = (src * 255).clip(0, 255).astype(np.uint8)
    X, Y, z = cam_at(S["cam"], f); X += 2.6 * math.sin(t * .7) + 1.1 * math.sin(t * 1.9 + 1); Y += 2.0 * math.sin(t * .53 + 2)
    if S.get("snap"): z *= 1 + .05 * math.exp(-t * 7)
    z = max(z, 1.03); hw, hh = SW / 2 / z, SH / 2 / z; X = cl(X, hw + 12, SW - hw - 12); Y = cl(Y, hh + 7, SH - hh - 7); k = z * W / SW
    late = None
    if isinstance(src, tuple): late = src; src = (src[-1] * 255).astype(np.uint8)
    mx = X + (_yx[1] - W / 2) / k; my = Y + (_yx[0] - H / 2) / k
    d0 = cv2.remap(C.d, mx, my, cv2.INTER_LINEAR); par = S.get("par", 12); mx = mx - (f - .5) * par * (d0 - .4) * 2; my = my - math.sin(f * 3.1) * par * .15 * (d0 - .4)
    if "water" in S:
        x0, y0, x1, y1 = S["water"]; m = np.clip((mx - x0) / 40 + 1, 0, 1) * np.clip((x1 - mx) / 60, 0, 1) * np.clip((my - y0) / 60, 0, 1); mx = mx + m * 2.4 * np.sin(my / 6 + t * 3.4) * (.4 + (my - y0) / 400); my = my + m * 1.1 * np.sin(mx / 33 + t * 2.2)
    if "sway" in S:   # hanging beads as a pendulum
        x0, y0, y1, w_, A_ = S["sway"]; v = np.clip((my - y0) / (y1 - y0), 0, 1.15); q = A_ * math.sin(t * 2.3); mx = mx - q * v * np.clip((w_ - np.abs(mx - x0 - q * v * .4)) / 22, 0, 1) * (my < y1 + 40)
    out = cv2.remap(src, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(F32) / 255
    out += cv2.remap(C.glow, mx, my, cv2.INTER_LINEAR) * (.10 + .07 * math.sin(t * 5.3) * math.sin(t * 2.1 + 1))
    cam = (X, Y, z); S2 = lambda x, y: (int((x - X) * k + W / 2), int((y - Y) * k + H / 2))
    if S.get("quiet") and t > S["quiet"] - .4: out *= 1 - .05 * ez((t - S["quiet"] + .4) / .8)
    for x, y, r, tm in S.get("halo", []):
        if t > tm:
            c = S2(x, y); g = np.exp(-(((_yx[1] - c[0]) ** 2 + (_yx[0] - c[1]) ** 2) / (r * k) ** 2) * 1.6)[..., None]; out += g * F32((.05, .22, .36)) * ez((t - tm) / .5) * (.85 + .15 * math.sin(t * 4))
    lay = np.zeros((H, W, 3), F32); any_ = 0
    for it in S.get("dots", []):
        x, y, n, ts, gap = it[:5]; end = it[5] if len(it) > 5 else 1e9
        for j in range(n):
            if ts[j] < t < end + .4:
                p = back((t - ts[j]) / .25); a = 1 - cl((t - end) / .4); c = S2(x + ((n - 1) / 2 - j) * gap, y); R = int(max(1, 7.5 * k * p))
                if S.get("paper"):
                    m_ = np.zeros((4 * R + 8,) * 2, F32); cv2.circle(m_, (2 * R + 4,) * 2, R, float(a), -1, cv2.LINE_AA); yy, xx = c[1] - 2 * R - 4, c[0] - 2 * R - 4; m_ = m_[..., None]
                    if 0 <= yy and yy + len(m_) < H and 0 <= xx and xx + len(m_) < W: q_ = out[yy:yy + len(m_), xx:xx + len(m_)]; q_ *= 1 - m_; q_ += m_ * F32((.05, .40, .76))
                    continue
                cv2.circle(out, c, R + 1, (.05, .30, .55), -1, cv2.LINE_AA) if a == 1 else None; cv2.circle(out, c, R - 1, (.42 * a, .80 * a, 1. * a), -1, cv2.LINE_AA) if a == 1 else None; cv2.circle(lay, c, R, (.12 * a, .42 * a, .7 * a), -1, cv2.LINE_AA); any_ = 1
    if "count" in S:
        x, y, a, b = S["count"]
        for j in range(3):
            if t > a and t < b: c = S2(x + (1 - j) * 46, y); on = cl((t - a) * 3 / (b - a) - j); cv2.circle(lay, c, int(9 * k * (.4 + .6 * ez(on * 3))), (.25 * on, .6 * on, .9 * on), -1, cv2.LINE_AA); any_ = 1
    if any_: out += cv2.GaussianBlur(lay, (0, 0), 9) * 1.5
    for o in S["tx"]: draw_text(out, o, t, cam)
    if late:
        _, sp, ax, ay, x, y, _ = late; s = 1.1 * 1664 / sp.shape[1] * k; px, py = (x - X) * k + W / 2, (y - Y) * k + H / 2; M = F32([[s, 0, px - ax * s], [0, s, py - ay * s]]); w = cv2.warpAffine(sp, M, (W, H), flags=cv2.INTER_AREA)
        sh = cv2.GaussianBlur(cv2.warpAffine(sp[..., 3], M + F32([[0, 0, 16], [0, 0, 26]]), (W, H)), (0, 0), 12)[..., None] * .33; out = out * (1 - sh); out = out * (1 - w[..., 3:]) + w[..., :3]
    fx = S.get("fx", [])
    if "dust" in fx or "fire" in fx or "petals" in fx or "stars" in fx:
        l = np.zeros((H, W, 3), F32)
        for px, py, ph, sp, sz in C.P[: 34 if "dust" in fx else 22]:
            if "petals" in fx:
                x = (px * W + t * (90 + 120 * sp)) % (W + 80) - 40; y = (py * H + t * 26 + 34 * math.sin(t * 1.4 + ph * 7)) % (H + 40) - 20; cv2.ellipse(out, (int(x), int(y)), (int(4 + 5 * sz), int(2 + 2 * sz)), (t * 170 * (sp - .3) + ph * 360) % 360, 0, 360, (.72, .90, .97), -1, cv2.LINE_AA)
            else:
                a = (.5 + .5 * math.sin(t * (1 + sp) + ph * 9)) ** 2 * (.5 if "dust" in fx else 1); x = px * W + 50 * math.sin(t * .35 + ph * 6) + t * 6; y = py * H - t * (5 + 7 * sp) + 20 * math.cos(t * .4 + ph * 5); cv2.circle(l, (int(x) % W, int(y) % H), 2 + int(sz * 2.5), (.35 * a, .75 * a, .95 * a), -1, cv2.LINE_AA)
        out += cv2.GaussianBlur(l, (0, 0), 2.2)
    if "string" in fx:   # light running along the kite string
        u = (t * .45) % 1.3; p0, p1, p2 = (1180, 247), (650, 330), (150, 105); l = np.zeros((H, W, 3), F32)
        for j in range(26):
            v = u - j * .008
            if 0 < v < 1: q = [(1 - v) ** 2 * a + 2 * v * (1 - v) * b + v * v * c for a, b, c in zip(p0, p1, p2)]; cv2.circle(l, S2(*q), 4, (.3 * (1 - j / 26), .75 * (1 - j / 26), 1 - j / 26), -1, cv2.LINE_AA)
        out += cv2.GaussianBlur(l, (0, 0), 4) * 1.8
    out *= VIG
    ti = min(1, t / .28) if S["id"] in ("01",) else 1; to = 1 - ez((t - S["d"] + S["fadeout"]) / S["fadeout"]) if S.get("fadeout") else 1
    return (np.clip(out * ti * to, 0, 1) * 255).astype(np.uint8)

def sounds():
    """soft synthetic nature: wind, water, night, bead click, chime (no music)"""
    sr = 48000; r = np.random.default_rng(1)
    from scipy.signal import butter, sosfilt
    def wr(n, x): x = (np.clip(x, -1, 1) * 32767).astype("<i2"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(sr), "-ac", "1", "-i", "-", f"audio/{n}.wav"], input=x.tobytes(), check=True)
    n = sr * 45; t = np.arange(n) / sr; N = r.standard_normal(n); bp = lambda a, b: sosfilt(butter(2, [a, b], "band", fs=sr, output="sos"), N); nr = lambda x: x / np.abs(x).max()
    wr("wind", nr(bp(150, 700)) * (.55 + .45 * np.sin(t * .8) * np.sin(t * .33 + 1)) * .16); wr("water", (nr(bp(300, 2200)) * (.6 + .3 * np.sin(t * 1.7) * np.sin(t * .6))) * .13); wr("room", nr(bp(100, 400)) * .03)
    ck = sum(np.sin(2 * np.pi * f * t) * ((np.sin(2 * np.pi * 17 * t) > 0) * (np.sin(2 * np.pi * .55 * t + p) > .55)) for f, p in ((4100, 0), (4500, 2))) * .006; wr("night", ck + nr(bp(200, 900)) * .035)
    tt = np.arange(int(sr * .25)) / sr; wr("click", (np.sin(2 * np.pi * 1700 * tt) * np.exp(-tt * 70) + .6 * np.sin(2 * np.pi * 2900 * tt) * np.exp(-tt * 110) + .4 * r.standard_normal(len(tt)) * np.exp(-tt * 260)) * .35)
    tt = np.arange(int(sr * 1.6)) / sr; wr("chime", sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * (3 + i)) for i, f in enumerate((1318, 1976, 2637))) * .09)
    subprocess.run("ffmpeg -y -loglevel error -i audio/husary-007023.mp3 -t 3.99 -af afade=t=out:st=3.88:d=0.1 audio/husary-007023-cut.wav", shell=True, check=True)

def render(ids):
    os.makedirs("clips", exist_ok=True)
    for S in SH_:
        if ids and S["id"] not in ids: continue
        C = Ctx(S); n = round(S["d"] * FPS); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/{S['id']}.mp4"], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(S, i / FPS, C).tobytes())
        p.stdin.close(); p.wait(); print("shot", S["id"], n, flush=True)

def assemble():
    open("clips/list.txt", "w").write("".join(f"file '{S['id']}.mp4'\n" for S in SH_)); ins, fl, t0, k = [], [], 0., 0
    for S in SH_:
        d = round(S["d"] * FPS) / FPS
        for t, a in S["au"]: ins += ["-i", a]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo{',loudnorm=I=-17:TP=-2:LRA=9,aresample=48000' if 'orus' in a or 'husary' in a else ''},adelay={int((t0+t)*1000)}:all=1[a{k}]"); k += 1
        if S.get("amb"): L = (S.get("quiet") or d) - (.5 if S.get("quiet") else 0); ins += ["-i", f"audio/{S['amb']}.wav"]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{L},afade=t=in:d=0.4,afade=t=out:st={max(0,L-.5)}:d=0.5,adelay={int(t0*1000)}:all=1[a{k}]"); k += 1
        t0 += d
    fl.append("".join(f"[a{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0:duration=longest,alimiter=limit=0.93[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl), "-map", "[o]", "-t", str(t0), "out/a.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "clips/list.txt", "-i", "out/a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "out/U6.L1-anime-v1.mp4"], check=True); print("total", t0)

if __name__ == "__main__":
    cv2.setNumThreads(1); _idx(); build(); c, a = sys.argv[1], sys.argv[2:]
    if c == "text": json.dump(list(JOBS.values()), open("txt/jobs.json", "w"), ensure_ascii=False); subprocess.run(["node", "text6.js", "txt/jobs.json", "txt"], check=True); print([(S["id"], round(S["d"], 1)) for S in SH_], sum(S["d"] for S in SH_))
    elif c == "anim": anim(a)
    elif c == "sounds": sounds()
    elif c == "render": render(a)
    elif c == "assemble": assemble()
    elif c == "still":
        S = [s for s in SH_ if s["id"] == a[0]][0]; C = Ctx(S)
        for t in a[1:]: cv2.imwrite(f"stills/{a[0]}-{float(t):05.1f}.jpg", cv2.resize(frame(S, float(t), C), (960, 540), interpolation=cv2.INTER_AREA))
