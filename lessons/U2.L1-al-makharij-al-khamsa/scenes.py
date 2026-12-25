"""The painted places and pieces of U2.L1 (ChatGPT: tools/u2l1bg.list, u2l1.list). The helpers come from U1.L3 and U1.L1."""
import importlib.util as _u, os, sys
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l8scenes", os.path.join(_d, "../U1.L3-huduth-as-sawt/scenes.py")); L8 = _u.module_from_spec(_s); _s.loader.exec_module(L8)
globals().update({k: v for k, v in vars(L8).items() if not k.startswith("_")}); _rec = L8._rec
HX, HY, HS = 930, 441, 5.5   # the head of the lesson: edge of the upper tooth, size
FIVE, CHANNEL, WELL, ROCK, GATE, CAVE = (29, 42, 1620, 871), (50, 299, 1577, 389), (127, 26, 1414, 899), (34, 232, 1614, 524), ((81, 232, 594, 531), (1003, 233, 593, 530)), (242, 158, 1194, 624); SLAB = ((407, 62, 860, 232), (407, 358, 861, 232), (408, 655, 861, 233))
UNIT = [("l9five", FIVE, 390), ("l9channel", CHANNEL, 390), ("l9well", WELL, 290), ("l9rock", ROCK, 390), ("l9gate", (81, 232, 1515, 531), 380), ("l9cave", CAVE, 350)]   # the six small islands of unit 2 (lessons 9-14)
SPOTS = dict(khayshum=(862, 450), shafatan=(406, 690), lisan=(945, 775), halq=(1570, 855))   # the springs in the valley (1920 x 1080)
RUN = [(1440, 925), (1345, 862), (1240, 765), (1130, 684), (1010, 641), (906, 628), (780, 655), (640, 715), (540, 757), (410, 800), (200, 852), (40, 895)]   # the channel, from the well to the gate and out
AYN = [(960 + x, 175 + y * .82, r) for x, y, r in ((118, -128, 15), (62, -160, 13), (4, -146, 17), (-22, -98, 13), (14, -58, 14), (88, -50, 18), (6, -22, 13), (-66, 26, 15), (-94, 96, 17), (-66, 162, 14), (4, 202, 16), (92, 204, 13), (168, 174, 16))]; AYN_WAY = [list(range(13))]   # the sign of unit 2: ع, «spring» and letter
TONE = F((.80, .72, .74))   # the bright pieces in the light before dawn
def sky(o, t, day=0.): lay(o, "l9b_sky", 1.04, 960, 540, 0, 20, tone=1 + F((.10, .20, .30)) * day); stars(o, t, 1 - day)
def valley(o, t, c=(1., 960, 540), day=0.): sky(o, t, day); lay(o, "l9b_valley", *cam(*c), tone=1 + F((.05, .14, .20)) * day)
def slope(o): lay(o, "l9b_slope")
def pool(o): lay(o, "l9b_pool")
def tree(o, t): sky(o, t, .6); lay(o, "l9b_tree"); a = [np.ascontiguousarray(b[:, ::-1]) for b in _rec()]; shadow(o, 1575, 872, 210, 22, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], 1570, 890, 400 / a[0].shape[1])
def ribbon(o, p, w, k, soft=None, c=GOLD):
    """a soft band of light along the points"""
    if k < .01: return
    m = np.zeros((H, W), np.uint8); q = O.curve(np.array(p, float), n=12); cv2.polylines(m, [np.round(q * 16).astype(np.int32)], False, 255, int(w), cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), soft or w * .3).astype(F) / 255 * k; o += (c - o) * m[..., None]
def spring_light(o, name, k, t=0.):
    if name == "jawf": ribbon(o, RUN, 26, .55 * k, 9); ribbon(o, RUN, 8, .5 * k, 3, CREAM); return
    x, y = SPOTS[name]; I.glow(o, x, y, 190, GOLD, .75 * k * (1 + .06 * math.sin(t * 2.4)))
def thing(o, n, b, x, y, w, k=1., tone=TONE): a = piece(n, b, w) * np.append(tone, 1.).astype(F); shadow(o, x, y - 6, w * .46, w * .035, .4 * k); stamp(o, a.astype(F), x, y - a.shape[0] / 2, k)
def spring(o, name, x, y, k=1., gap=70):
    """the spring of this place beside the head, its foot at y"""
    if name == "jawf": thing(o, "l9channel", CHANNEL, x, y, 500, k)
    elif name == "halq": thing(o, "l9well", WELL, x, y, 370, k)
    elif name == "lisan": thing(o, "l9rock", ROCK, x, y, 500, k)
    elif name == "khayshum": thing(o, "l9cave", CAVE, x, y, 440, k, F((.95, .88, .84)))
    else: [thing(o, "l9gate", GATE[i], x + s * (112 + gap / 2), y, 225, k) for i, s in ((0, -1), (1, 1))]
def slab(o, x, y, w, kind, k=1.): stamp(o, piece("l9slab", SLAB[kind], w), x, y, k)
def px_(v, x=HX, y=HY, s=HS): return x + (v[0] - P.TOOTH[0]) * s / P.S0, y + (v[1] - P.TOOTH[1]) * s / P.S0
def hollow(o, p, k, x=HX, y=HY, s=HS):
    """الجوف lit: the whole empty way of throat and mouth, from the folds to the lips"""
    ribbon(o, hollow_pts(p, x, y, s), 62 * s / 5.3, .58 * k, 15 * s / 5.3); ribbon(o, hollow_pts(p, x, y, s), 20 * s / 5.3, .35 * k, 9 * s / 5.3, CREAM)
def hollow_pts(p, x=HX, y=HY, s=HS):
    l = P.way(p)[1][0]; l = np.stack([x + l[:, 0] * s, y - l[:, 1] * s], 1); a = int(np.argmin(abs(l[:, 1] - px_((0, 800), x, y, s)[1]))); b = int(np.argmin(abs(l[:, 0] - px_((790, 0), x, y, s)[0]) + 9 * (np.arange(len(l)) < a + 20))); return l[a:b:6]
def lamp(o, x, y, r, k): I.glow(o, x, y, r, GOLD, .85 * k); I.glow(o, x, y, r * .62, F(CREAM), .55 * k)   # a light that is seen on the painted head too
PLACE = dict(halq=(1288, 640), lisan=(1010, 540), shafatan=(784, 440), khayshum=(1010, 205))   # where the light of each place stands on the head
def at_place(o, name, p, k, x=HX, y=HY, s=HS, r=1.): name == "jawf" and hollow(o, p, k, x, y, s); name != "jawf" and lamp(o, *px_(PLACE[name], x, y, s), dict(halq=170, lisan=230, shafatan=130, khayshum=240)[name] * r * s / 5.3, k)
# ---- the sign of unit 2 (owner, 2026-12-25): five white doves come out of the light and rise over the valley
DOVES = (((84, 41, 209, 253), (24, 129), 36.6, 169), ((392, 184, 234, 219), (24, 98), 31., 188), ((647, 354, 337, 175), (115, 46), 36.6, 174), ((977, 515, 306, 175), (111, 11), 28.4, 198), ((1297, 675, 311, 213), (100, 11), 27.5, 214))   # box, eye, slope and length of the body: the five positions are one beat of the wings
BEAT = (0, 1, 2, 3, 4, 3, 2, 1); FLOCK = [(560, 118), (742, 176), (930, 238), (1112, 306), (1288, 382)]; HEART = (930, 176)   # where they stand in the sky, and where the light opens
def dove(o, x, y, w, ph, k=1., tilt=0.):
    """one dove, its eye at x, y; w = length of the body; ph = beats of the wings"""
    b, e, a, l = DOVES[BEAT[int(ph * 8) % 8]]; g = math.radians(30. + tilt - a); q = w / l; c, s = math.cos(g) * q, math.sin(g) * q; n = int(w * 3.6); m = n / 2; im = img("l9birds")[b[1]:b[1] + b[3], b[0]:b[0] + b[2]]; im = cv2.GaussianBlur(im, (0, 0), .35 / q) if q < .8 else im
    stamp(o, cv2.warpAffine(im, F([[c, -s, m - c * e[0] + s * e[1]], [s, c, m - s * e[0] - c * e[1]]]), (n, n), flags=cv2.INTER_LINEAR).astype(F), x, y, k)
def doves(o, t, t0, t1=1e6):
    """t0 = the light opens; t1 = they fly away to the left"""
    for i in (4, 3, 2, 1, 0):
        u = t - t0 - .10 * i
        if u <= 0: continue
        e = 1 - (1 - min(1, u / 1.7)) ** 3; v = max(0., t - t1 - .07 * i); X_, Y_ = FLOCK[i]; x = HEART[0] + (X_ - HEART[0]) * e - 210 * v ** 1.7 - 5 * u; y = HEART[1] + (Y_ - HEART[1]) * e + 46 * math.sin(math.pi * e) * (1 - e) - 34 * v ** 1.6; ph = u / .66 + i * .29
        if x > -300: dove(o, x, y - 5 * math.cos(2 * math.pi * ph), 26 + 84 * e, ph, ez(u / .22), 5 * (1 - e))
HAND = (0, 185, 1577, 602)   # the hand that closes the nose; its fingertips are at the right end, 262 px under the top
def hand(o, x, y, w, k=1.):
    """the fingertips at x, y"""
    a = piece("l9hand", HAND, w); stamp(o, a, x - w / 2 + 8, y + a.shape[0] / 2 - 262 * w / HAND[2], k)
def nearer(z, x, y):
    """a camera on the valley, never past the border of the painting"""
    return z, min(1920 - 960 / z, max(960 / z, x)), min(1080 - 540 / z, max(540 / z, y))
