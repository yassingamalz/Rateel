"""The organs of speech, one head for the whole course (rules: lessons/ORGANS.md). A side section that looks left, built in MILLIMETRES of a real head
(0,0 = edge of the upper front teeth, x to the back, y up), so that every part has its true proportion and nothing depends on the size on the screen.
    import organs as O
    p = O.pose("noon")                                     # one of POSES; or O.mix(p, q, u), or O.act(keys, t) = the whole movement
    O.head(out, x, y, S, p, t=t)                           # x, y = where (0,0) stands on the frame, S = pixels for one millimetre
    O.spot("uvula", p)                                     # the point ON the organ, in mm, wherever it is now: the line of its name ends here (O.px for pixels)
What never moves: upper teeth, gum, hard palate, nose, back wall of the throat, back of the head: they are drawn from constants.
What moves: jaw (degrees round its joint, with lower teeth, chin, lower lip, floor of the mouth and tongue), tongue (always the same quantity of muscle),
soft palate (0 = down, the way of the nose is open; 1 = up on the back wall), lips, epiglottis (follows the root), folds (0 open .. 1 closed) and their trembling."""
import cv2, math, os, numpy as np
F = np.float32; A = lambda *p: np.array(p, float)
cl = lambda x: min(1., max(0., x)); ez = lambda x: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(cl(x))
hx = lambda h: F([int(h[i:i + 2], 16) / 255 for i in (5, 3, 1)])
def curve(p, closed=False, n=10):
    """a smooth line through the points (centripetal Catmull-Rom: no loops when the points are near each other)"""
    p = np.asarray(p, float); k = len(p); q = np.vstack([p[-1], p, p[:2]]) if closed else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []; u = (np.arange(n) / n)[:, None]
    for i in range(k if closed else k - 1):
        a, b, c, d = q[i:i + 4]; ta = 0.; tb = ta + math.sqrt(np.hypot(*(b - a)) + 1e-6); tc = tb + math.sqrt(np.hypot(*(c - b)) + 1e-6); td = tc + math.sqrt(np.hypot(*(d - c)) + 1e-6); t = tb + (tc - tb) * u
        a1 = (tb - t) / (tb - ta) * a + (t - ta) / (tb - ta) * b; a2 = (tc - t) / (tc - tb) * b + (t - tb) / (tc - tb) * c; a3 = (td - t) / (td - tc) * c + (t - tc) / (td - tc) * d
        b1 = (tc - t) / (tc - ta) * a1 + (t - ta) / (tc - ta) * a2; b2 = (td - t) / (td - tb) * a2 + (t - tb) / (td - tb) * a3; o.append((tc - t) / (tc - tb) * b1 + (t - tb) / (tc - tb) * b2)
    return np.vstack(o if closed else o + [p[-1:]])
area = lambda p: .5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], 1)) - np.dot(p[:, 1], np.roll(p[:, 0], 1)))
# ---------------------------------------------------------------- what never moves (mm)
JOINT = A(92, 42)   # of the jaw, in front of the ear
FACE = A((62, 178), (30, 168), (8, 140), (0, 112), (-1, 92), (1, 77), (-2, 68), (-8, 54), (-15, 40), (-18.5, 32), (-16.5, 26.5), (-11, 24.5), (-6, 23.6), (-1.5, 21.5))   # forehead, nose, down to the upper lip
BACK = A((133, -150), (131, -110), (134, -75), (143, -45), (158, -18), (173, 15), (182, 55), (180, 100), (160, 145), (120, 172), (62, 178))
GUM = A((7.2, 8.2), (9.5, 9.4), (13, 11.6), (17.5, 15), (24, 18.4), (33, 20.4), (43, 20.2), (52, 18.4))   # under side of the hard palate, from the teeth to the soft one
NASALF = A((52, 23.6), (42, 25.2), (30, 25.8), (18, 25.6), (8, 25.6), (0, 26.6), (-4, 25.4))   # floor of the nose, from the back to the nostril
NOSE = A((-11.5, 25.2), (-12, 30), (-8.5, 38), (-2, 48), (6, 59), (18, 66), (32, 67), (46, 63), (58, 56), (68, 47), (76, 38), (80.5, 28))   # from the nostril up and to the back wall
WALL = A((80.5, 28), (81.6, 20), (82, 10), (82, -5), (82.2, -25), (82, -45), (81.4, -62), (80.8, -78), (80, -94))   # back wall of the throat
CONCHA = [A((14, 33.5), (24, 36.5), (38, 36.6), (52, 33), (50, 30.6), (36, 31.6), (22, 31.4), (15, 31.2)), A((20, 45), (32, 48.5), (46, 47), (57, 42), (54, 39.8), (42, 42.6), (30, 42.8), (21, 42.2)), A((34, 57), (44, 57.6), (54, 53), (52, 51), (42, 53.2), (35, 54))]
UPT = A((0, .1), (-.6, 4), (-.2, 10), (2.4, 18), (4.6, 19.5), (6.4, 17), (7.4, 9), (5.2, 5.6), (2.6, 2.4), (1.5, .1))   # upper front tooth with its root
LOT = A((3.4, -1), (3., -5), (3.4, -11), (5.4, -20), (7.2, -21.5), (8.6, -19), (8.8, -11), (6.8, -6), (5., -1))    # lower one (moves with the jaw)
LARYNX = A((58.5, -47), (55.5, -56), (55.5, -66), (57.2, -73), (58.2, -78), (57.2, -83), (57.6, -92), (58.2, -110), (58.2, -150))   # front wall of the windpipe, from the root of the tongue down
ARY = A((74.5, -61), (77.2, -64), (77.6, -72), (76.8, -78), (75.8, -84), (75.6, -95), (75.8, -110), (75.8, -150))   # its back wall
# ---------------------------------------------------------------- what moves with the jaw: (point, how much of the jaw's turn it takes)
CHIN = [(-4.2, -12, 1), (-1.4, -17, 1), (-4, -25, 1), (-5.2, -33, 1), (-2, -41, 1), (6, -45.5, 1), (20, -46.8, .85), (34, -49.4, .56), (45, -54, .28), (50.6, -62, .08), (50, -71, 0), (50.6, -78, 0), (54, -90, 0), (55, -110, 0), (53, -150, 0)]   # chin and neck, with the Adam's apple
JAWB = A((1.6, -9), (.2, -18), (-1.6, -27), (-1.6, -35), (3, -40.5), (9.5, -39), (12.6, -32), (12.6, -24), (11, -16), (9.8, -9.6), (6.4, -8))   # bone of the jaw with its gum
VERT = [(97, 14, 11, 9), (97, -8, 11, 9), (96.5, -30, 11, 9), (95.5, -52, 11, 9), (95, -74, 11.5, 9), (95, -96, 12, 9), (95.5, -118, 12, 9)]   # the bones of the neck behind the throat
FLOOR = [(9.4, -11, 1), (10.4, -16, 1), (12.4, -21, 1), (17, -29, .95)]   # gum behind the lower teeth, down to where the tongue is fastened
def turn(p, deg, w=1.):
    """the jaw opens: a turn round the joint, never a slide"""
    p = np.atleast_2d(np.asarray(p, float)); a = math.radians(deg) * np.broadcast_to(np.asarray(w, float), len(p)); d = p - JOINT; c, s = np.cos(a), np.sin(a); return JOINT + np.stack([d[:, 0] * c - d[:, 1] * s, d[:, 0] * s + d[:, 1] * c], 1)
def wj(q, deg): return turn([a[:2] for a in q], deg, [a[2] for a in q])
# ---------------------------------------------------------------- the tongue: 18 points of the muscle, always the same ones, as they stand in each position
TW = A(1, 1, 1, 1, 1, 1, .92, .8, .66, .5, .38, .28, .2, .14, .1, .1, .5, .9)   # how much each one follows the jaw
#        fastened    under        under tip    TIP          blade        ...          middle                      back                       root ...                              vallecula   hyoid      floor
T_ = dict(
 rest =[(13.4, -23), (22.5, -11.5), (17, -2.2), (9.6, 2.2), (12.6, 8.2), (18, 13), (26, 16.8), (36, 18.4), (46, 17.2), (54.5, 12.6), (61, 5), (65, -6), (66.4, -18), (64.8, -32), (59.6, -45), (50, -49), (33, -42.5), (16, -33.5)],
 alif =[(21.4, -36), (31.5, -24.5), (25.4, -18.4), (16.2, -16.8), (20.6, -12), (27, -9), (35, -6), (44, -3), (53, -2.6), (60, -6), (65.4, -13), (68.4, -22), (68.8, -31), (66, -40.6), (60.4, -48.5), (51, -52.5), (36.6, -52), (22, -46.4)],
 waw  =[(16.6, -28), (28, -15), (24.6, -7.6), (18.6, -4.6), (23.4, -.6), (29.6, 2), (36.4, 5.4), (44, 9.8), (52, 13), (59, 12.6), (64, 6.8), (66.4, -3), (65.4, -16), (62.6, -30), (58.6, -44), (50, -49.4), (34.5, -46), (18, -38.6)],
 ya   =[(16, -27), (26, -13.6), (20.4, -7.6), (11.8, -7.6), (14.6, -1), (19.4, 7), (26.4, 13.8), (35.4, 17), (44, 15), (51, 9), (55.4, .4), (57.4, -10), (58, -21.6), (57.6, -33), (56.6, -43.6), (49.6, -49), (34.4, -45), (18, -37.6)],
 noon =[(15.4, -26.6), (25.4, -12), (18.6, .6), (9., 9.), (13.8, 11.9), (19.6, 10.8), (27, 9.8), (36, 10.2), (46, 10.2), (55, 6.8), (62, 0), (66, -9.6), (67.2, -20), (65.4, -33), (60.2, -45.4), (50.4, -49.6), (34.4, -44.6), (17.6, -37)],
)
MASS = dict(ya=.95, waw=.93, alif=.93, fatha=.93)   # what we see is only the middle slice: when the tongue lies low it is wider, when it stands high its middle makes a groove; the whole muscle stays the same
GAP = dict(waw=2.6, ya=2.4, alif=2., jeem=.1, tha=1.2, dal=.1, hold=2.6, fatha=2.)   # the least distance from the palate, in mm: in the letters of madd the way of the voice is NEVER closed
T_["tha"] = [(15.4, -27), (24, -14.6), (12, -7), (-1.6, -3.4), (5, -.6), (12, 5), (21, 9.6), (32, 11.6), (45, 11), (55, 7), (62, 0), (66, -9.6), (67.2, -20), (65.4, -33), (60.2, -45.4), (50.4, -49.6), (34.4, -44.6), (17.6, -37)]   # ث: the tip under the edges of the upper front teeth, the breath goes over it
T_["jeem"] = [(x, y + d) for (x, y), d in zip(T_["rest"], (0, 0, -1, -3, -2, 0, 1.2, 1.8, 1.8, 1, 0, 0, 0, 0, 0, 0, 0, 0))]   # the middle of the tongue leans on the hard palate (as in ج): it shows what the bone is for
T_["dal"] = [(15.4, -26.6), (25.2, -12.4), (17.6, -.6), (7.6, 7.6), (12.2, 11.2), (18.6, 10.9), *T_["noon"][6:]]   # د (U1.L3): the tip at the roots of the upper front teeth (book p. 88, 112), a little in front of the ن
T_["meem"] = [(a + b) * .5 for a, b in zip(map(np.array, T_["rest"]), map(np.array, T_["rest"]))]
# ---------------------------------------------------------------- the lips: upper (stands on the head), lower (moves with the jaw). 7 points: skin, red front, most forward, edge, inside, inside, behind the teeth
UL = dict(shut=[(-3.6, 16), (-5.6, 10.6), (-7.2, 6), (-6, 2.6), (-3, 2.2), (-1.8, 6), (-.6, 12)], press=[(-3.6, 16), (-5.4, 10.6), (-6.4, 6.2), (-5, 2.4), (-2.6, 2.2), (-1.6, 6), (-.6, 12)],
          open=[(-3.4, 16), (-5.6, 11.4), (-7.2, 7.4), (-6.2, 4.2), (-3.4, 3.8), (-2, 7), (-.6, 12)], round=[(-5, 16), (-9.6, 11.6), (-14, 7.8), (-14.2, 4), (-10.6, 2.2), (-4.6, 5), (-.6, 12)], spread=[(-2.8, 16), (-4.4, 11.4), (-5.6, 7.6), (-4.8, 4.8), (-2.4, 4.4), (-1.6, 7), (-.6, 12)])
LL = dict(shut=[(-1.2, -9), (-1.6, -3), (-3, 1.4), (-6, 2.6), (-7, -1), (-6, -6.6), (-4.2, -12)], press=[(-1.2, -9), (-1.4, -3), (-2.6, 1.6), (-5, 2.4), (-6.2, -1), (-5.6, -6.6), (-4.2, -12)],
          open=[(-1.2, -9), (-1.4, -4), (-2.6, -1), (-5.4, -.6), (-6.8, -3.4), (-6, -7.6), (-4.2, -12)], round=[(-1.2, -9), (-4, -2), (-9.4, .8), (-13, .6), (-13.8, -3), (-9.8, -8), (-5, -12.6)], spread=[(-1.2, -9), (-1, -4), (-1.8, -1.6), (-4, -1.2), (-5.2, -3.8), (-5, -7.8), (-4.2, -12)])
UL["firm"], LL["firm"] = UL["press"], LL["press"]
LAB = dict(firm=(5, 16, 6, -27), shut=(0, 8, 0, -4), press=(5, 10, 6, -8), open=(0, 0, 0, 0), round=(-40, 10, -44, -11), spread=(9, -5, 9, 3))   # the same lips in the painting (headpaint.py), pixels: upper (dx, dy), lower on the jaw (dx, dy)
# name: jaw degrees, tongue, soft palate up, upper lip, lower lip, corner of the mouth (x), folds closed, voice
POSES = {k: dict(zip(("jaw", "tongue", "vel", "ul", "ll", "corner", "folds", "voice"), v)) for k, v in dict(
 rest=(0., "rest", 0., "shut", "shut", 4., .35, 0.), breath=(0., "rest", 0., "shut", "shut", 4., 0., 0.), alif=(9., "alif", 1., "open", "open", 10., 1., 1.), waw=(3.2, "waw", 1., "round", "round", -4., 1., 1.),
 ya=(2.6, "ya", 1., "spread", "spread", 12., 1., 1.), meem=(0., "rest", 0., "press", "press", 4., 1., 1.), noon=(2.4, "noon", 0., "open", "open", 9., 1., 1.),
 fatha=(5., "alif", 1., "open", "open", 10., 1., 1.), dal=(2.4, "dal", 1., "open", "open", 9., 0., 0.), both=(9., "alif", .5, "open", "open", 10., 0., 0.), nas=(9., "alif", 0., "open", "open", 10., 0., 0.), tha=(3.6, "tha", 1., "open", "open", 10., 0., 0.), jeem=(2.4, "jeem", 1., "open", "open", 11., 0., 0.), hold=(2.4, "alif", 1., "firm", "firm", 5., .3, 0.), swallow=(0., "rest", 1., "press", "press", 4., 1., 0.)).items()}
# ---- added in U2.L1
# ع: the root of the tongue goes back with the epiglottis, a narrow way is left (book p. 99: the region of the epiglottis); higher up the way stays wide
T_["ayn"] = [(17, -29), (28, -17), (21, -9), (12.4, -7.6), (17, -2.6), (24, .6), (32, 2.8), (41, 3.4), (50, 1.6), (57.4, -3.4), (64.2, -11), (70.4, -20), (74.6, -29.6), (74, -39.4), (65, -48.2), (52, -51.5), (35.6, -48), (19.5, -40)]
# ق: the farthest back of the tongue on the soft palate (book p. 101), behind the place of ك; its tip stays low
T_["qaf"] = [(16.6, -28), (28, -15.5), (22, -10), (13.6, -9.4), (18, -6), (24.6, -4.4), (33, -2), (42, 3), (51, 10), (60.4, 17.8), (69.6, 19.4), (75, 8), (74.4, -7), (69, -24), (60.6, -44), (50.4, -49.6), (34.5, -46), (18, -38.6)]
T_["wawl"] = [(x, y + d) for (x, y), d in zip(T_["waw"], (0, 0, 0, 0, 0, 0, .4, .8, 1.2, 1.2, .6, 0, 0, 0, 0, 0, 0, 0))]   # و without madd (book p. 96, 120): the same position, narrower at the lips
GAP.update(ayn=2., qaf=0., wawl=1.9); MASS.update(ayn=.95, qaf=.95, wawl=.93)
_n = ("jaw", "tongue", "vel", "ul", "ll", "corner", "folds", "voice")
UL["tight"], LL["tight"] = UL["round"], [(x, y + (.9 if i in (2, 3) else .4)) for i, (x, y) in enumerate(LL["round"])]; LAB["tight"] = (-41, 12, -45, -14)
POSES.update({k: dict(zip(_n, v)) for k, v in dict(ayn=(5., "ayn", 1., "open", "open", 10., 1., 1.), qaf=(4., "qaf", 1., "open", "open", 10., .6, 0.), ba=(0., "rest", 1., "press", "press", 4., 1., 0.), wawl=(2.8, "wawl", 1., "tight", "tight", -4., 1., 1.)).items()})
# the other letters of the recitation (114:1) and ي without madd. ل ر: tip on the gum like the ن (book pp. 109, 113; ر leaves a gap, p. 114), the nose shut; ذ as ث with the voice (p. 118); س the tip behind the lower front teeth (p. 117)
T_["yal"] = [(x, y + d) for (x, y), d in zip(T_["ya"], (0, 0, 0, 0, 0, .2, .5, .7, .6, .4, .1, 0, 0, 0, 0, 0, 0, 0))]   # narrower between the middle of the tongue and the palate (pp. 96, 103)
T_["ra"] = [(x, y + d) for (x, y), d in zip(T_["noon"], (0, 0, 0, -1.2, -1., -.5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))]
T_["seen"] = [(15.4, -27), (24, -15.4), (15, -9), (6.6, -6.4), (8.4, -.6), (12.6, 6.2), (20, 11.6), (30, 13), (44, 11.6), *T_["tha"][9:]]
GAP.update(yal=1.7, lam=.1, ra=1.5, thal=1.2, seen=1.); MASS.update(yal=.95)
UL["fa"], LL["fa"] = UL["open"], [(-1.2, -9), (-1.2, -2), (-1.6, 2.4), (-3.6, 3.2), (-5.4, 0), (-5.4, -6.4), (-4.2, -12)]; LAB["fa"] = (0, 0, 16, -24)   # ف: the inside of the lower lip on the edges of the upper front teeth (p. 119)
POSES.update({k: dict(zip(_n, v)) for k, v in dict(yal=(2.4, "yal", 1., "spread", "spread", 12., 1., 1.), lam=(3., "noon", 1., "open", "open", 9., 1., 1.), ra=(3., "ra", 1., "open", "open", 9., 1., 1.), thal=(3.6, "tha", 1., "open", "open", 10., 1., 1.), seen=(1.4, "seen", 1., "spread", "spread", 12., 0., 0.), fathas=(2.8, "wawl", 1., "open", "open", 9., 1., 1.), fa=(1., "rest", 1., "fa", "fa", 6., 0., 0.)).items()})
# ---- added in U2.L2: ي و of madd as this lesson needs them, the way clearly OPEN (book p. 96: least compressed), beside yal and wawl where it is narrow; the older ya and waw stay as they are for the lessons already made
T_["yaa"] = [(16, -27.6), (26, -14.4), (20.4, -9), (11.8, -9.4), (14.6, -3.4), (19.4, 3.6), (26.4, 10), (35.4, 13.6), (44, 12.6), (51.4, 7.6), (56.2, -.4), (58.4, -10), (59, -21.6), (58.6, -33), (57.4, -43.6), (49.6, -49), (34.4, -45), (18, -37.6)]   # the middle of the tongue rises
T_["waa"] = [(17, -28.4), (29, -15.6), (26.6, -9.4), (21.6, -7.4), (26, -3.8), (32, -1.), (39, 3.2), (46.6, 8), (54.4, 10.8), (61.2, 9.4), (65.6, 3.2), (67.2, -6), (66.4, -17), (63.8, -30), (59, -44), (50, -49.4), (34.5, -46), (18, -38.6)]   # its farthest back rises, under the soft palate
UL["ring"], LL["ring"] = UL["round"], [(x, y - (1.6 if i in (2, 3) else .8)) for i, (x, y) in enumerate(LL["round"])]; LAB["ring"] = (-40, 6, -44, -4)   # lips rounded and forward, the ring open
GAP.update(yaa=4.8, waa=4.4); MASS.update(yaa=.94, waa=.93)
POSES.update({k: dict(zip(_n, v)) for k, v in dict(yaa=(3.4, "yaa", 1., "spread", "spread", 12., 1., 1.), waa=(3.6, "waa", 1., "ring", "ring", -4., 1., 1.)).items()})
# the other letters of 1:5 and 114:5. ك: the back of the tongue on the palate, in front of the place of ق (book p. 102); ت as د without voice; ص: the tip as in س, the back raised (heavy letter)
T_["kaf"] = [(16.6, -28), (28, -15.5), (22, -9.6), (13.6, -8.6), (18, -4.6), (24.6, -1.6), (33, 3), (41, 10.4), (48.4, 17.4), (56.4, 19.6), (64, 14.6), (68.4, 4), (69, -9), (66, -25), (60.2, -44), (50.4, -49.6), (34.5, -46), (18, -38.6)]
T_["sad"] = [(15.4, -27), (24, -15.4), (15, -9), (6.6, -6.4), (8.4, -.8), (12.6, 5.4), (20, 9.4), (30, 9.4), (43, 9.6), (54, 12), (62.6, 8), (67.4, -4), (68, -18), (65.4, -33), (60.2, -45.4), (50.4, -49.6), (34.4, -44.6), (17.6, -37)]
GAP.update(kaf=0., sad=1.)
POSES.update({k: dict(zip(_n, v)) for k, v in dict(kaf=(3.6, "kaf", 1., "open", "open", 10., .6, 0.), sad=(1.8, "sad", 1., "open", "open", 9., 0., 0.)).items()})
# ---- added in U2.L3: the three places of the throat (book pp. 98-100, figures looked at). ء ه: only the folds work (together · a little apart), the tongue rests as in a short َ; ح beside ع: the same place (epiglottis, back wall), breath without voice;
# غ خ: the back of the tongue comes near the end of the soft palate and does NOT shut the way (ق does); خ a little nearer to the mouth, as the book draws it
T_["ghayn"] = [(16.6, -28), (28, -16.4), (22, -11.4), (13.6, -11), (18, -8), (24.6, -6.4), (33, -4.4), (42, -.4), (51.4, 5.4), (60.4, 11.2), (68.4, 10.2), (72.7, 1.2), (72.2, -10.6), (68, -25), (60.2, -44), (50.4, -49.6), (34.5, -46), (18, -38.6)]
T_["khaa"] = [(16.6, -28), (28, -16.4), (22, -11.2), (13.6, -10.8), (18, -7.6), (24.6, -5.8), (33, -3.4), (42, 1.2), (51, 7.4), (59.8, 12.4), (68, 11.4), (72.4, 2.2), (72, -10), (67.8, -25), (60.2, -44), (50.4, -49.6), (34.5, -46), (18, -38.6)]
GAP.update(ghayn=1.2, khaa=1.6, haa=2.); MASS.update(ghayn=.95, khaa=.95, haa=.95)
POSES.update({k: dict(zip(_n, v)) for k, v in dict(ghayn=(4., "ghayn", 1., "open", "open", 10., 1., 1.), khaa=(4., "khaa", 1., "open", "open", 10., 0., 0.), haa=(5., "ayn", 1., "open", "open", 10., 0., 0.)).items()})
# ---- added in U2.L4: the eighteen letters of the tongue, one by one beside the drawings of the book (pp. 101-118). Draft: no teacher has seen them yet
# ج ش: the middle of the tongue on, or near, the middle of the palate, the tip low behind the lower teeth (pp. 103-104; the older `jeem` had the tip up)
T_["jim"] = [(16, -27), (26, -13.6), (18.4, -7.4), (9.6, -5.4), (11.6, 1.6), (17, 9.4), (24.4, 16.4), (34, 19.6), (43.6, 17.4), (51.4, 11), (57, 2.4), (60, -8), (61, -20), (60.4, -33), (58, -44), (49.8, -49), (34.4, -45), (18, -37.6)]
T_["shin"] = [(x, y - d) for (x, y), d in zip(T_["jim"], (0, 0, 0, 0, .3, .8, 1.4, 1.8, 1.6, .8, .3, 0, 0, 0, 0, 0, 0, 0))]
# ض: the whole tongue stands high, its two edges lean on the upper molars (not seen from the side), the tip only touches the gum, the middle a little hollow, the back raised (pp. 107-108)
T_["dad"] = [(15.4, -26.6), (25.2, -11.6), (18.2, 1.6), (9.8, 9.2), (15, 12.4), (21.6, 13.2), (29, 12.8), (37.4, 12.4), (46.6, 13.6), (55.6, 13.4), (63, 8), (67.2, -3), (67.8, -17), (65.4, -33), (60.2, -45.4), (50.4, -49.6), (34.4, -44.6), (17.6, -37)]
# ل: the tip a little higher on the gum than the ن (p. 112: the ن is «a little below the place of the ل»)
T_["lami"] = [(15.4, -26.6), (25.6, -11.4), (20, 2.2), (12.4, 11.2), (17, 12.6), (22, 10.8), (28.4, 9), *T_["noon"][7:]]
# ط ظ: as د and ذ with the back raised and the middle hollow (pp. 116, 118)
T_["tah"] = [*T_["dal"][:5], (18.8, 9.8), (26.4, 7.6), (35, 7.4), (45, 10.4), (55, 12.6), (62.8, 8), (67.4, -4), (68, -18), *T_["dal"][13:]]
T_["zah"] = [*T_["tha"][:5], (12.2, 3.6), (20.6, 5.8), (31, 6.2), (43.6, 9.6), (54.6, 12.2), (62.8, 8), (67.4, -4), (68, -18), *T_["tha"][13:]]
GAP.update(jim=0., shin=1.6, dad=.1, lami=.1, taa=.1, daal=.1, tah=.1, zah=1.2, zay=1.)
POSES.update({k: dict(zip(_n, v)) for k, v in dict(jim=(2.4, "jim", 1., "open", "open", 11., 1., 1.), shin=(2.4, "shin", 1., "open", "open", 11., 0., 0.), dad=(3., "dad", 1., "open", "open", 9., 1., 1.), lami=(3., "lami", 1., "open", "open", 9., 1., 1.), taa=(2.4, "dal", 1., "open", "open", 9., 0., 0.), daal=(2.4, "dal", 1., "open", "open", 9., 1., 1.),
 tah=(2.6, "tah", 1., "open", "open", 9., .6, 0.), zah=(3.6, "zah", 1., "open", "open", 10., 1., 1.), zay=(1.4, "seen", 1., "spread", "spread", 12., 1., 1.)).items()})
def folds_at(p, t, W):
    """the folds when it is they who make the letter: W = [(from, to, how closed, voice)]: ء (1, 0) together and silent · ه (.55, 0) a little apart, only breath"""
    for a, b, f, v in W:
        k = ez((t - a + .06) / .08) * (1 - ez((t - b + .02) / .10))
        if k > 0: p = dict(p, folds=p["folds"] * (1 - k) + f * k, voice=p["voice"] * (1 - k) + v * k)
    return p
# ---------------------------------------------------------------- positions as numbers
def velum(v):
    """the soft palate: v 0 down .. 1 up: a flap that turns on the edge of the bone, thicker in the middle, and the uvula at its end"""
    lo = A((51, 21.2), (58, 19.6), (64, 16), (68.6, 9.6), (71, 2.4), (72, -4.6)); hi = A((51, 21.2), (59, 23), (69.4, 26), (81.6, 24), (82.6, 15), (80.6, 7)); c = lo * (1 - v) + hi * v
    L0 = np.hypot(*np.diff(lo, axis=0).T); o = [c[0]]   # it keeps its length while it turns
    for i in range(5): d = c[i + 1] - c[i]; o.append(o[-1] + d / np.hypot(*d) * L0[i] * (1 + .19 * v))
    c = curve(o, n=8); w = np.interp(np.linspace(0, 1, len(c)), (0, .2, .45, .66, .8, .93, 1), (2.5, 3.2, 4.3, 3.8, 2.5, 2.3, 1.7)); g = np.gradient(c, axis=0); g /= np.hypot(*g.T)[:, None]; nn = np.stack([-g[:, 1], g[:, 0]], 1); bk = c + nn * w[:, None]; bk[:, 0] = np.minimum(bk[:, 0], np.interp(-bk[:, 1], -WALL[:, 1], WALL[:, 0]) + .3); return c, bk, c - nn * w[:, None]   # middle, back side, mouth side
def _roof(v):
    c, bk, fr = velum(v); return np.vstack([curve(GUM, n=8)[:-1], fr]), c
def _tidy(T, jaw, v, A0, gap=.7):
    """the tongue keeps its quantity and never enters teeth, palate, soft palate or the back wall"""
    T = T.copy(); fr, _ = _roof(v); w = A(0, 0, 0, 0, .2, .6, 1, 1, 1, 1, .9, .8, .6, .3, 0, 0, 0, 0)
    for it in range(6):
        g = np.roll(T, -1, 0) - np.roll(T, 1, 0); nn = np.stack([-g[:, 1], g[:, 0]], 1) / (np.hypot(*g.T)[:, None] + 1e-6); l = np.hypot(*g.T) / 2
        e = A0 - area(curve(T, True, 6)); T += nn * (w * np.clip(e / max(1., (w * l).sum()), -2.5, 2.5))[:, None]
        for i in range(3, 13):
            j = np.argmin(np.hypot(*(fr - T[i]).T)); k = min(max(j, 1), len(fr) - 2); d = fr[k + 1] - fr[k - 1]; n = A(d[1], -d[0]) / (np.hypot(*d) + 1e-6); h = (T[i] - fr[j]) @ n   # n points into the mouth
            lim = 0. if i in (3, 4) and gap < 1 else gap
            z = np.hypot(*(fr[j] - T[i])); z = cl((14 - z) / 6)   # far from it (behind the uvula) it does not count: little by little, or the tongue jumps
            if h < lim and z > 0: T[i] += n * (lim - h) * z * z * (3 - 2 * z)
            T[i, 0] = min(T[i, 0], np.interp(-T[i, 1], -WALL[:, 1], WALL[:, 0]) - 3.)
    return T
_P = {}
def pose(name):
    """a position as numbers: they can be mixed"""
    if name not in _P:
        d = POSES[name]; A0 = area(curve(np.array(T_["rest"]), True, 6)); T = np.array(T_[d["tongue"]], float); low = turn(np.array(T_["rest"], float), d["jaw"], TW); T[[0, 15, 16, 17]] = low[[0, 15, 16, 17]]; T[14] = (T[14] + low[14]) / 2; T = _tidy(T, d["jaw"], d["vel"], A0 * MASS.get(name, 1.), GAP.get(name, .7))   # below, it is fastened to jaw and hyoid: always the same points
        _P[name] = dict(d, lab=np.array(LAB[d["ul"]], float), tongue=turn(T, -d["jaw"], TW), ul=np.array(UL[d["ul"]], float), ll=np.array(LL[d["ll"]], float), cover=float(name == "swallow"), gap=GAP.get(name, .7), mass=MASS.get(name, 1.))   # the tongue is kept as it is with the jaw closed: so it is always carried by it
    return _P[name]
def mix(p, q, u):
    """u = one number, or one for each part: dict(jaw=, tongue=, lips=, vel=, folds=)"""
    g = (lambda k: u.get(k, u.get("all", 0.))) if isinstance(u, dict) else (lambda k: u); k = dict(jaw="jaw", tongue="tongue", ul="lips", ll="lips", corner="lips", vel="vel", folds="folds", voice="voice", gap="tongue", mass="tongue", cover="vel", lab="lips"); return {a: p[a] * (1 - g(b)) + q[a] * g(b) for a, b in k.items()}
LAG = dict(jaw=(0., 1.), vel=(-.08, .82), tongue=(.10, 1.06), lips=(.06, 1.02), folds=(.30, .95), voice=(.62, 1.))   # when each part starts and ends, in parts of the movement: the jaw first, tongue and lips follow
def act(keys, t, voice=(), breath=()):
    """keys = [(second, position, how long the movement lasts)], the movement ENDS (the parts touch) at that second. A living rest: a very slow breath in the jaw and tongue"""
    p = pose(keys[0][1])
    for (s, n, d, *own) in keys[1:]:   # own = a fourth item, {part: (from, to)}: for this movement only, in place of LAG (U1.L3: مَ, the lips part while the soft palate is still going up)
        if t <= s - d * 1.1: break
        x = (t - (s - d)) / d; p_ = pose(n); late = p_["vel"] < p["vel"] and p_["voice"] > 0; p = mix(p, p_, {k: ez((x - a) / (b - a)) for k, (a, b) in dict(LAG, **({"vel": (.55, 1.1)} if late else {}), **(own[0] if own else {})).items()})   # from a vowel to م ن: the soft palate comes down only when the mouth is closing
    if voice:   # [(from, to)] of the recorded sound: the folds are together just before it and part after it; breath = [(from, to)] of the breaths: wide open
        v = max(ez((t - a + .05) / .08) * (1 - ez((t - b + .06) / .12)) for a, b in voice); f = max(ez((t - a + .32) / .28) * (1 - ez((t - b) / .45)) for a, b in voice); w = max([ez((t - a + .1) / .6) * (1 - ez((t - b + .2) / .6)) for a, b in breath] or [0.]); p = dict(p, voice=v, folds=(.35 * (1 - w)) * (1 - f) + f)
    return dict(p, jaw=p["jaw"] + .10 * math.sin(t * 1.5) * (1 - p["voice"]))
_LAST = {}
def tongue(p):
    k = (p["tongue"].tobytes(), p["jaw"], p["vel"], p["mass"], p["gap"])
    if k not in _LAST:
        if len(_LAST) > 40: _LAST.clear()
        A0 = area(curve(np.array(T_["rest"]), True, 6)); _LAST[k] = _tidy(turn(p["tongue"], p["jaw"], TW), p["jaw"], p["vel"], A0 * p["mass"], p["gap"])
    return _LAST[k]
def _cap(c, r):
    """a round end"""
    d = c[-1] - c[-3]; a = math.atan2(d[1], d[0]); v = a + np.linspace(math.pi / 2, -math.pi / 2, 9)[1:-1]; return np.stack([r * np.cos(v), r * np.sin(v)], 1)
def epi(T, p):
    """the epiglottis: a leaf fastened in front of the larynx; it stands behind the root of the tongue and follows it. cover 0..1 = it bends down on the windpipe (only in swallowing)"""
    C = curve(T[9:16], n=8); C = C[np.argsort(C[:, 1], kind="stable")]; X = lambda y: np.interp(y, C[:, 1], C[:, 0])   # how far back the tongue stands at this height
    b = A(56.2, -61); tip = A(max(66.5, X(-36) + 3.), -35.5); m = A(max(62.4, X(-47) + 2.6), -47.5); q = p.get("cover", 0.); tip2, m2 = A(79.2, -59.5), A(69.5, -52.5); tip = tip * (1 - q) + tip2 * q; m = m * (1 - q) + m2 * q
    for _ in range(4):   # never inside the root: the leaf bends back as much as it needs
        c = curve([b, m, tip], n=10); z = [(X(y) + 1.9 - x) for x, y in c[6:] if y > -52]; e = max(z + [0.]) * (1 - q)
        if e < .05: break
        m = m + (e * 1.1, 0); tip = tip + (e * .5, 0)
    c = curve([b, m, tip], n=10); w = np.interp(np.linspace(0, 1, len(c)), (0, .3, .75, 1), (2.4, 1.8, 1.4, .8)); g = np.gradient(c, axis=0); g /= np.hypot(*g.T)[:, None]; n = np.stack([-g[:, 1], g[:, 0]], 1) * w[:, None]; return c, np.vstack([c + n, c[-1] + _cap(c, .8), (c - n)[::-1]])
def parts(p):
    """every outline of this position, in mm"""
    j = p["jaw"]; T = tongue(p); c, vb, vf = velum(p["vel"]); ul = p["ul"]; ll = turn(p["ll"], j); ch = wj(CHIN, j); fl = wj(FLOOR, j); gum = curve(GUM, n=8); lt = turn(curve(LOT, True, 8), j)
    cor = A(p["corner"], (ul[4, 1] + ll[2, 1]) / 2); hh = ul[-1, 1] - ll[0, 1]; mm = (ul[-1] + ll[0]) / 2; v_ = np.linspace(math.pi / 2, -math.pi / 2, 7)[:, None]; corner = mm + (ul[-1] - mm) * np.sin(v_) + A(cor[0] + 1.5 - mm[0], cor[1] - mm[1]) * np.cos(v_)
    up = curve(np.vstack([FACE, ul]), n=8); lo = curve(np.vstack([ll, ch[1:]]), n=8); i_n = 10 * 8
    skin = np.vstack([up, curve(corner, n=8)[1:-1], lo, curve(BACK, n=8)]); far = np.vstack([curve(ul[2:], n=6), curve(corner, n=8), curve(ll[:5], n=6)])   # far = the other half of the lips, seen behind
    e, ep = epi(T, p); wall = curve(WALL, n=8); air = np.vstack([[ul[-1]], [(1.2, 10)], [(7.2, 8.2)], gum, [(52, 21), (57, 26), (68, 31)], wall, [(80.4, -84), (79.9, -92), (79.2, -84), (78.2, -70), (76.2, -62), (74.5, -61), (66, -56), (57, -58)], T[14:18], T[:1], fl[::-1], turn([(10.2, -12), (8.6, -9.6), (6.9, -6.2), (5.2, -1.5), (2.4, -9.6)], j), corner[::-1]])
    pipe = np.vstack([curve(LARYNX, n=8), curve(ARY, n=8)[::-1], [(82, -58)], [(82, -20)], T[12:14]]); nose = np.vstack([curve(NOSE, n=8), wall[wall[:, 1] > 4], vb[::-1][6:], curve(NASALF, n=8)])
    return dict(T=curve(T, True, 10), Tp=T, vel=np.vstack([vb, c[-1] + _cap(c, 1.7), vf[::-1]]), velc=c, velf=vf, velb=vb, skin=skin, up=up, lo=lo, back=curve(BACK, n=8), far=far, ep=ep, epc=e, air=air, pipe=pipe, nose=nose, wall=wall, gum=gum, nf=curve(NASALF, n=8), ut=curve(UPT, True, 8), lt=lt, jb=turn(curve(JAWB, True, 8), j), nos=i_n, fl=curve(np.vstack([ll[:1], fl]), n=8), ul=ul, ll=ll, cor=cor)
def spot(n, p):
    """the point ON an organ, in mm"""
    T = curve(tongue(p), False, 10); g = lambda i: T[int(i * 10)]; j = p["jaw"]; c = velum(p["vel"])[0]
    S = dict(folds=(66, -78), epiglottis=epi(tongue(p), p)[0][16], root=g(12.4) - (3, 0), back=g(9.6) + (-1.5, -3), middle=g(7) + (0, -3), front=g(4.8) + (1.5, -3.5), tip=g(3) + (2.4, -1), gum=(9.4, 11.4), fore=(18, 18), hard=(34, 23), soft=tuple(c[12]), uvula=tuple(c[-7]), khayshum=(40, 39), jawf=(74, -22), teeth=(1.2, 5), lteeth=tuple(turn([(4.4, -5)], j)[0]), lips=(-5, 5), windpipe=(67, -105), jaw=tuple(turn([(2, -33)], j)[0]))
    return np.array(S[n], float)
px = lambda q, x, y, S: np.stack([x + np.atleast_2d(q)[:, 0] * S, y - np.atleast_2d(q)[:, 1] * S], 1)
# ---------------------------------------------------------------- the way of the breath
def way(p):
    """from the windpipe to outside, only through the places that are OPEN in this position -> [(line in mm, how open 0..1)]: first the nose, then the mouth"""
    T = curve(tongue(p), False, 10); pt = parts(p); low = A((67, -150), (67, -110), (66.8, -92), (66.4, -78), (67.4, -68), (max(70.5, pt["epc"][10, 0] + 5), -56)); X = lambda y: T[100:142][np.argmin(abs(T[100:142, 1] - y)), 0]
    thr = A(((max(X(-40), pt["epc"][-1, 0]) + 82) / 2, -38), ((X(-20) + 82) / 2 + .6, -20)); v = pt["velb"]; roof, _ = _roof(p["vel"]); mid = []; clear = 99.
    nose = np.vstack([low, thr, [(78.4, -4)], [((v[24, 0] + 81.6) / 2, 9)], [((v[16, 0] + 80) / 2 + 1, 22)], [(66, 34)], [(52, 38.6)], [(34, 39.6)], [(16, 38.6)], [(3, 35.5)], [(-4, 31)], [(-7.6, 25)], [(-11, 17)], [(-20, 8)], [(-34, 2)]])
    for x in (62, 54, 46, 36, 26, 18): a = T[30:112]; a = a[abs(a[:, 0] - x) < 1.6]; y0 = a[:, 1].max() if len(a) else T[30, 1]; b = roof[np.argmin(abs(roof[:, 0] - x)), 1]; mid.append((x, (y0 + b) / 2)); clear = min(clear, b - y0)
    clear = min([clear] + [np.hypot(*(roof - T[i]).T).min() for i in (30, 35, 40)]); tl = pt["lt"][:, 1].max(); lips = pt["ul"][3, 1] - pt["ll"][3, 1]; g = (pt["ul"][3] + pt["ll"][3]) / 2; mouth = np.vstack([low, thr, [((T[104][0] + 80) / 2 + 1, 1)], mid, [(6, tl / 2)], [g], [g + (-14, -1)], [g + (-30, -3)]])
    s = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(cl((x - a) / (b - a))); return [(curve(nose, n=24), 1 - s(.3, .75, p["vel"])), (curve(mouth, n=24), s(.3, .75, p["vel"]) * s(1., 3., lips) * s(.6, 1.6, clear))]
# ---------------------------------------------------------------- the picture
FLESH, SHADE, DARK, DARK2, ROSE, ROSEL, ROSED, CREAM, GOLD, GUMC, BONE, AMB, AMBL, SOFT, FAR = map(hx, ("#1E6A50", "#134A39", "#0A2A22", "#0E3A2D", "#C0655A", "#DE9080", "#8C463E", "#F6EBCB", "#E9BA58", "#C98A74", "#D9C69A", "#B8752A", "#EBAA44", "#A9685A", "#154B3B"))
SS = 2; _tex = {}
def texture(n):
    """painted matter (ChatGPT), engine/img/o_<n>.jpg: it is fastened to the organ and goes with it. None = plain colour"""
    if n not in _tex:
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"img/o_{n}.jpg"); _tex[n] = cv2.imread(f).astype(F) / 255 if os.path.exists(f) else None
    return _tex[n]
class Sheet:
    """a drawing larger than the frame (SS times), then made small: every shape touches only its own box, so it is quick"""
    def __init__(s, w, h, x, y, S): s.w, s.h = w, h; s.a = np.zeros((h * SS, w * SS, 4), F); s.x, s.y, s.S = x, y, S
    def P(s, q, o=(0, 0)): return np.round((px(q, s.x, s.y, s.S) * SS - o) * 16).astype(np.int32)
    def mask(s, q, line=None, closed=False, pad=2):
        z = px(q, s.x, s.y, s.S) * SS; e = pad + (line or 0); x0, y0 = np.maximum(np.floor(z.min(0) - e), 0).astype(int); x1, y1 = np.ceil(z.max(0) + e).astype(int); x1 = min(x1, s.a.shape[1]); y1 = min(y1, s.a.shape[0])
        if x1 <= x0 or y1 <= y0: return None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        if line: cv2.polylines(m, [s.P(q, (x0, y0))], closed, 255, line, cv2.LINE_AA, 4)
        else: cv2.fillPoly(m, [s.P(q, (x0, y0))], 255, cv2.LINE_AA, 4)
        return m.astype(F) / 255, np.s_[y0:y1, x0:x1]
    def put(s, M, col, k=1., clip=None):
        if M is None: return
        m, b = M; m = m * k if clip is None else m * clip[b] * k; m = m[..., None]; a = s.a[b]; c = col if np.ndim(col) == 3 else F(col); a[..., :3] += (c - a[..., :3]) * m; a[..., 3:] += (1 - a[..., 3:]) * m
    def line(s, q, col, wd, closed=False, k=1.): s.put(s.mask(q, max(1, round(wd * s.S * SS)), closed), col, k)
    def round(s, M, col, lit, dark, r=3., clip=None):
        """a soft body: light from the upper left, shade at the lower right, inside its own outline"""
        if M is None: return
        m, b = M; f = max(1, int(r * s.S * SS / 14)); sm = cv2.resize(m, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA) if f > 1 else m; k = max(1, int(r * s.S * SS / f)) | 1; e = k * 2; sm = cv2.copyMakeBorder(sm, e, e, e, e, cv2.BORDER_CONSTANT)
        g = cv2.blur(cv2.blur(sm, (k, k)), (k, k)); d = max(1, k // 2); h = np.roll(g, (-d, -d), (0, 1)) - np.roll(g, (d, d), (0, 1)); h = h[e:-e, e:-e]; h = cv2.resize(h, m.shape[::-1], interpolation=cv2.INTER_LINEAR) * 1.5; c = np.broadcast_to(F(col), m.shape + (3,)) if np.ndim(col) < 3 else col
        a = np.clip(h, 0, 1)[..., None] * .8; q = np.clip(-h, 0, 1)[..., None] * .8; s.put(M, c + (F(lit) - c) * a + (F(dark) - c) * q, 1., clip)
def head(out, x, y, S, p, t=0., k=1., lit={}, dim=1., names=None, neck=True):
    """draws the section. lit = {"nose": 0..1, "air": 0..1, "tongue":.., "soft":.., "hard":.., "folds":.., "epiglottis":.., "teeth":.., "lips":.., "gum":..}: this organ shines (it is the one being explained)"""
    H, W = out.shape[:2]; q = parts(p); x0, x1 = int(max(0, x - 24 * S)), int(min(W, x + 190 * S)); y0, y1 = int(max(0, y - 182 * S)), int(min(H, y + 150 * S))
    if x1 <= x0 or y1 <= y0 or k <= .01: return q
    s = Sheet(x1 - x0, y1 - y0, x - x0, y - y0, S); g = lambda n: float(lit.get(n, 0.)); warm = lambda c, n: F(c) * (1 - .45 * g(n)) + hx("#FFD98A") * .45 * g(n)
    M = s.mask(q["skin"]); full = np.zeros(s.a.shape[:2], F); full[M[1]] = M[0]; s.put(s.mask(q["far"]), LIP * .42 + DARK * .30); yy = ((np.arange(s.h * SS, dtype=F) / SS + y0) - y)[:, None, None] / S; xx = ((np.arange(s.w * SS, dtype=F) / SS + x0) - x)[None, :, None] / S
    base = (FLESH * (1 - .22 * np.clip((yy + 60) / 200, 0, 1)) * (1 - .20 * np.clip((xx - 40) / 140, 0, 1))).astype(F); s.round(M, base[M[1]], hx("#2C8467"), SHADE, 9.)
    for a, b, rx, ry in VERT: v = np.linspace(0, 2 * np.pi, 48); c = np.stack([a + rx * np.sign(np.cos(v)) * abs(np.cos(v)) ** .55, b + ry * np.sign(np.sin(v)) * abs(np.sin(v)) ** .55], 1); s.round(s.mask(c), FLESH * .92 + CREAM * .10, FLESH * .72 + CREAM * .30, SHADE, 3., full)
    both = np.maximum(full, 0); fr = s.mask(q["far"]); both[fr[1]] = np.maximum(both[fr[1]], fr[0])
    for n in ("air", "pipe"): s.put(s.mask(q[n]), DARK, 1., both)
    n = s.mask(q["nose"]); s.put(n, DARK, 1., both); s.put(n, AMB, g("nose"), both * np.clip((-yy[..., 0] + 2) / 26, 0, 1)) if g("nose") > .01 else None; nz = np.zeros_like(full); nz[n[1]] = n[0]
    for c in CONCHA: s.round(s.mask(curve(c, True, 8)), GUMC * .62 + DARK * .30, GUMC * .9, DARK2, 2., nz)
    for z in (LIPS(q["ul"]), LIPS(q["ll"][::-1])): s.round(s.mask(z), warm(LIP, "lips"), warm(hx("#E8A48E"), "lips"), hx("#8F4E44"), 1.6)
    s.round(s.mask(q["T"]), warm(ROSE, "tongue"), warm(ROSEL, "tongue"), ROSED, 4.5); s.line(q["T"], ROSED, .5, True)   # the tongue first, what stands still over it: nothing can be seen to pass through teeth or palate
    # hard palate and gum: bone with its cover, they never move
    bone = np.vstack([curve(GUM, n=8), curve(NASALF[:6], n=8), [(-.4, 22)], [(-.4, 11)], [(3, 9)]]); s.round(s.mask(bone), warm(GUMC, "hard"), warm(hx("#E3A890"), "hard"), hx("#94594B"), 2.2); core = np.vstack([curve(GUM + (0, 2.0), n=8)[8:], curve(NASALF[:5] - (0, 1.6), n=8)]); s.round(s.mask(core), warm(BONE, "hard"), CREAM, hx("#B79C6C"), 1.2)
    s.round(s.mask(q["vel"]), warm(SOFT, "soft"), warm(hx("#D08A78"), "soft"), hx("#74403A"), 2.6)
    s.round(s.mask(q["ep"]), warm(hx("#D9A878"), "epiglottis"), CREAM, hx("#9A6A4A"), 1.4)
    jb = q["jb"]; s.round(s.mask(jb), GUMC, hx("#E3A890"), hx("#94594B"), 2.); jc = jb.mean(0); s.round(s.mask(jc + (jb - jc) * (.66, .80) + (0, -1.2)), BONE, CREAM, hx("#B79C6C"), 1.4)
    for z in (q["ut"], q["lt"]): s.round(s.mask(z), warm(CREAM, "teeth"), hx("#FFF8E4"), hx("#CDB98A"), 1.4)
    folds(s, p, t, g("folds"))
    L = lambda a, c=GOLD, w=.55, cl_=False, k_=1.: s.line(a, c, w, cl_, k_)
    L(q["vel"], ROSED, .45); L(q["ep"], hx("#8A5A3C"), .4, True); L(q["ut"], hx("#A88F5C"), .3, True); L(q["lt"], hx("#A88F5C"), .3, True)
    L(q["wall"]); L(curve(NOSE, n=8)); L(q["nf"]); L(q["gum"]); L(curve(np.vstack([q["Tp"][14:15], LARYNX[1:]]), n=8)); L(curve(ARY, n=8)); n_ = q["nos"]; L(q["up"][:n_ + 4], GOLD, .95); L(q["up"][n_ + 17:], GOLD, .95); L(q["lo"], GOLD, .95); L(q["back"], GOLD, .95)
    a = cv2.resize(s.a, (s.w, s.h), interpolation=cv2.INTER_AREA) * k; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - a[..., 3:]) + a[..., :3] * dim; return q
def smooth(d0, d1, x): x = np.clip((x - d0) / (d1 - d0), 0, 1); return x * x * (3 - 2 * x)
MIST, VOICE = hx("#CFE6DA"), hx("#FFD56B")
def stream(out, line, x, y, S, t, grow=1., back=False, voice=0., k=1., tail=None, wide=1., fold=-78., amp=.75):
    """the breath that goes along `line` (from way()): pale and even while it is only breath, golden and trembling after the folds when there is voice.
    grow 0..1 = how far it has come (it starts from below; back=True: it comes in, from outside down); tail = its length (None = all the way behind it)"""
    if k <= .01 or grow <= 0: return
    q = px(line, x, y, S); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; q = np.stack([np.interp(np.linspace(0, d[-1], 420), d, q[:, i]) for i in (0, 1)], 1); m = np.stack([np.interp(np.linspace(0, d[-1], 420), d, line[:, i]) for i in (0, 1)], 1); u = np.linspace(0, 1, 420); L = d[-1]
    if back: q, m = q[::-1], m[::-1]
    f = int(np.argmin(abs(m[:, 1] - fold) + 9 * (abs(m[:, 0] - 66.5) > 6))); g = np.gradient(q, axis=0); nn = np.stack([-g[:, 1], g[:, 0]], 1) / (np.hypot(*g.T)[:, None] + 1e-6); H, W = out.shape[:2]
    a = np.clip((grow - u) * 14, 0, 1) * np.clip(u * 12, 0, 1) * (1 if tail is None else np.clip((u - grow + tail) * 8, 0, 1)) * np.clip((1.0 - u) * 9, 0, 1); v = voice * smooth(f - 2, f + 12, np.arange(420.)) if not back else np.zeros(420)
    x0, y0 = np.maximum(q.min(0) - 60, 0).astype(int); x1, y1 = np.minimum(q.max(0) + 60, (W, H)).astype(int)
    if x1 <= x0 or y1 <= y0: return
    for j in (-1, 0, 1):
        s_ = u * L / S; w = j * 1.15 * wide * (.75 + .25 * np.sin(s_ / 9 - t * 2 + j)) + v * amp * np.sin(s_ / 1.55 - t * 11 + j * .7); p = q + nn * (w * S)[:, None]; flow = .62 + .38 * np.sin(s_ / 5.2 - t * (7. if not back else 6.) + j * 1.9)   # the light runs along the thread: one sees which way it goes
        M = np.zeros((y1 - y0, x1 - x0), np.uint8); G = np.zeros_like(M)
        for n in range(0, 418, 2):
            al = a[n] * flow[n]
            if al > .03: b = np.round((p[[n, n + 1, n + 2]] - (x0, y0)) * 16).astype(np.int32); cv2.polylines(M, [b], False, int(255 * al), max(1, round((.62 if j else .85) * S)), cv2.LINE_AA, 4); cv2.polylines(G, [b], False, int(255 * v[n]), max(3, round(3.2 * S)), cv2.LINE_8, 4)
        G = cv2.blur(G, (9, 9)).astype(F)[..., None] / 255; c = MIST * (1 - G) + VOICE * G; h = cv2.GaussianBlur(M, (0, 0), max(1., 1.6 * S)) .astype(F)[..., None] / 255; M = M.astype(F)[..., None] / 255; o = out[y0:y1, x0:x1]; o[..., :3] += (c - o[..., :3]) * np.clip(M + h * .45, 0, 1) * k
def at_folds(line, fold=-78.):
    """how far along the way the folds are, 0..1: before the voice the breath waits here, under the closed folds"""
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]; return d[np.argmin(abs(line[:, 1] - fold + 3))] / d[-1]
def folds_top(out, cx, cy, r, p, t, k=1., lit=0.):
    """the vocal folds seen from above (front of the neck at the top): open like a V when one breathes, side by side and trembling when there is voice. The trembling is in slow motion"""
    if k <= .01: return
    H, W = out.shape[:2]; n = int(r * 1.35); x0, y0, x1, y1 = max(0, int(cx - n)), max(0, int(cy - n)), min(W, int(cx + n)), min(H, int(cy + n)); w, h = (x1 - x0) * 2, (y1 - y0) * 2; a = np.zeros((h, w, 4), F); O_ = (cx - x0, cy - y0)
    P = lambda q: np.round((np.asarray(q, float) * r + O_) * 32).astype(np.int32); f, v = p["folds"], p["voice"]
    def fill(q, c, blur=0, lit_=None, clip=None):
        z = P(q); e = blur * 2 + 3; X0, Y0 = np.maximum(z.min(0) // 16 - e, 0); X1, Y1 = np.minimum(z.max(0) // 16 + e, (w, h)); b_ = np.s_[Y0:Y1, X0:X1]; m = np.zeros((Y1 - Y0, X1 - X0), np.uint8); cv2.fillPoly(m, [z - F((X0 * 16, Y0 * 16)).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(F) / 255; b = cv2.blur(cv2.blur(m, (blur | 1,) * 2), (blur | 1,) * 2) if blur else m; m = m if clip is None else m * clip[b_]; c = F(c); A_ = a[b_]
        if blur: s_ = max(1, blur // 3); d = np.roll(b, (-s_, -s_), (0, 1)) - np.roll(b, (s_, s_), (0, 1)); c = c + (F(lit_) - c) * np.clip(d * 1.5, 0, 1)[..., None] * .8 + (c * .55 - c) * np.clip(-d * 1.5, 0, 1)[..., None] * .8
        A_[..., :3] += (c - A_[..., :3]) * m[..., None]; A_[..., 3:] += (1 - A_[..., 3:]) * m[..., None]; f_ = np.zeros((h, w), F); f_[b_] = m; return f_
    th = np.linspace(0, 2 * math.pi, 90); ov = lambda rx, ry, dy=0.: np.stack([rx * np.cos(th), ry * np.sin(th) + dy], 1); fill(ov(1.12, 1.18), GOLD); fill(ov(1.09, 1.15), SOFT * .72, int(r * .2), GUMC); inn = fill(ov(.88, .97), SOFT * .50, int(r * .14), SOFT)
    u = np.linspace(0, 1, 40); top, bot = -.78, .66; Y = top + (bot - top) * u; op = .40 * (1 - f) ** 1.2   # the gap: a V with its point in front (up)
    wave = v * (.035 + .035 * np.sin(t * 9.)) * np.sin(math.pi * np.clip(u / .86, 0, 1)); gap = op * u ** 1.05 + .006 + np.maximum(0, wave)
    fill(np.vstack([np.stack([-gap, Y], 1), np.stack([gap, Y], 1)[::-1]]), DARK * .8, clip=inn); fill(ov(.62, .30, .82), DARK * .9 * (1 - f) + SOFT * .42 * f, clip=inn * 0 + 1) if False else None
    for s_ in (-1, 1):
        wd = .27 + .015 * np.sin(t * 9. + u * 5) * v; wd = wd * np.clip(.35 + u * 1.6, 0, 1); fill(np.vstack([np.stack([s_ * gap, Y], 1), np.stack([s_ * (gap + wd), Y], 1)[::-1]]), CREAM * (1 - .2 * lit) + VOICE * .2 * lit, int(r * .10), hx("#FFFFFF"), inn)
        ax, ay = s_ * (gap[-1] + .10), bot + .06; fill(np.stack([ax + .13 * np.cos(th), ay + .15 * np.sin(th)], 1), GUMC, int(r * .08), hx("#EDB59E"), inn)
    e = np.linspace(math.pi * 1.16, math.pi * 1.84, 30); fill(np.vstack([np.stack([.62 * np.cos(e), .86 * np.sin(e) + .02], 1), np.stack([.50 * np.cos(e), .60 * np.sin(e) - .06], 1)[::-1]]), hx("#D9A878"), int(r * .08), CREAM, inn)   # edge of the epiglottis, in front
    a = cv2.resize(a, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) * k; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - a[..., 3:]) + a[..., :3]
def LIPS(z): return np.vstack([curve(z[1:6], n=8), [z[5] * .5 + z[1] * .5 + (0, 0)]])
LIP = hx("#C9796A")
def folds(s, p, t, g=0.):
    """the vocal folds from the side: the fold of the far half, a pale band from the front of the larynx to the back; it trembles with the voice"""
    v = p["voice"]; u = np.linspace(0, 1, 40); q = np.stack([57.8 + 18.6 * u, -77.4 - 1.2 * u], 1); w = 1.5 + .9 * np.sin(np.pi * u) + v * .45 * np.sin(u * 9 - t * 26) * np.sin(np.pi * u); a = q + np.stack([0 * u, w], 1); b = q - np.stack([0 * u, w * .8], 1); z = np.vstack([a, b[::-1]])
    up = np.stack([58.5 + 17.5 * u, -72.2 - .6 * u + .9 * np.sin(np.pi * u)], 1); s.line(up, hx("#B98A6C"), 1.6, False, .7); s.round(s.mask(z), CREAM * (1 - .3 * g) + hx("#FFE59A") * .3 * g, hx("#FFFFFF"), hx("#C9A56E"), 1.2)
# ---------------------------------------------------------------- the teeth, seen from inside the mouth: 16 above and 16 below
TEETH = [("thanaya", 8.6, 7.2), ("rabaiyat", 6.8, 6.6), ("anyab", 7.6, 8.4), ("dawahik", 7.1, 9.2), ("tawahin", 6.9, 9.4), ("tawahin", 10.4, 11.2), ("tawahin", 9.8, 11), ("nawajidh", 8.8, 10)]   # one half of a row, from the middle: group (book p. 77: 4 4 4 4 12 4), width, depth in mm
def arch(upper=True):
    """[(group, side, outline in mm)]: the row as an arch open towards the throat; upper row opens down, lower row opens up; the front teeth of the two rows look at each other"""
    u = np.linspace(0, 1, 400); a = np.stack([30 * np.sin(u * np.pi / 2) ** .92, 48 * (1 - np.cos(u * np.pi / 2)) ** .94], 1); d = np.r_[0, np.cumsum(np.hypot(*np.diff(a, axis=0).T))]; o = []; s = .25; L = sum(w for _, w, _ in TEETH) + 4.2; d = d / d[-1] * L
    for n, w, h in TEETH:
        m = s + w / 2; s += w + .5; p = np.array([np.interp(m, d, a[:, i]) for i in (0, 1)]); q = np.array([np.interp(m + .5, d, a[:, i]) for i in (0, 1)]) - p; q /= np.hypot(*q); r = A(-q[1], q[0]); v = np.linspace(0, 2 * np.pi, 40, False); e = .62 if n in ("tawahin", "dawahik", "nawajidh") else .8
        t = p + np.outer(np.sign(np.cos(v)) * abs(np.cos(v)) ** e * w / 2, q) + np.outer(np.sign(np.sin(v)) * abs(np.sin(v)) ** e * h / 2, r)
        for side in (-1, 1): o.append((n, side, t * (side, 1 if upper else -1)))
    return o
def teeth(out, cx, cy, S, upper=True, lit=(), k=1., dim=.0):
    """cx, cy = the point between the two front teeth; lit = groups that shine"""
    H, W = out.shape[:2]; x0, x1, y0, y1 = [int(v) for v in (max(0, cx - 46 * S), min(W, cx + 46 * S), max(0, cy - (12 if upper else 66) * S), min(H, cy + (66 if upper else 12) * S))]; s = Sheet(x1 - x0, y1 - y0, cx - x0, cy - y0, S); fl = lambda q: np.asarray(q, float) * (1, -1); T = arch(upper); g = 1 if upper else -1
    u = np.linspace(-1, 1, 80); X = np.sign(u) * np.interp(abs(u), np.linspace(0, 1, 400), 30 * np.sin(np.linspace(0, 1, 400) * np.pi / 2) ** .92); Y = np.interp(abs(u), np.linspace(0, 1, 400), 48 * (1 - np.cos(np.linspace(0, 1, 400) * np.pi / 2)) ** .94)
    base = np.vstack([np.stack([X * 1.27, Y * 1.08 - 6.5], 1), [(33, 57), (20, 57)], np.stack([X * .64, Y * .86 + 9.5], 1)[::-1] if not upper else [(0, 60)], [(-20, 57), (-33, 57)]]) * (1, g); s.round(s.mask(fl(curve(base, True, 4))), GUMC, hx("#E3A890"), hx("#94594B"), 3.)
    for n, side, t in T:
        on = n in lit; c = CREAM * (1 - dim * (not on)) + GUMC * dim * (not on); s.round(s.mask(fl(t)), hx("#FFD56B") * .75 + CREAM * .25 if on else c, hx("#FFFFFF"), hx("#B99A5E"), 1.6); s.line(fl(t), hx("#A88F5C"), .3, True)
        if n in ("tawahin", "nawajidh", "dawahik"): m = t.mean(0); s.line(fl(m + (t[[0, 20]] - m) * .5), hx("#C6AC74"), .5, False, .8)
    a = cv2.resize(s.a, (s.w, s.h), interpolation=cv2.INTER_AREA) * k; o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - a[..., 3:]) + a[..., :3]
