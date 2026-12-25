"""The head of organs.py in the painted style chosen by the owner (style 2, 2026-12-25): the same positions and movements, the matter comes from ONE painting (img/head/head.png).
    import organs as O, painted as P
    P.head(out, x, y, S, p, t)                 # as O.head: x, y = where the edge of the upper front teeth stands, S = pixels for one millimetre (5.5 = size of the painting)
    P.air(out, x, y, S, p, t, ...)             # the breath or voice along the open ways
    P.at(name, p, x, y, S)                     # pixel ON the organ, for the line of its name
How: the parts are cut out of the painting along traced outlines. The positions of organs.py (mm) go to the painting through `Fit`, a smooth map that takes teeth, palate, wall and jaw
of the model exactly onto the painted ones: a contact in the model is a contact in the painting. Each part is then the painted matter bent from its painted outline to the wanted one.
What stands still (nose, hard palate, upper tooth, wall, bones, larynx) is never bent: it is copied."""
import cv2, math, os, numpy as np, organs as O
F = np.float32; A = lambda *p: np.array(p, float); W0, H0 = 1920, 1080; X0, Y0, S0 = 800, 480, 5.5; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img/head/")
TOOTH = (803., 441.)   # edge of the upper front tooth in the painting: the point (0, 0) of the model
# ---------------------------------------------------------------- outlines traced on the painting (pixels of 1920 x 1080)
TONGUE = A((884, 603), (923, 581), (890, 554), (848, 543), (863, 524), (895, 503), (935, 478), (992, 450), (1060, 435), (1130, 449), (1190, 486), (1228, 531), (1245, 585), (1238, 632), (1192, 690), (1112, 728), (1000, 690), (905, 655))   # the same 18 points as organs.T_
VTOP = A((1100, 316), (1160, 313), (1212, 304), (1250, 306), (1287, 325), (1312, 352), (1318, 386), (1308, 422), (1299, 452), (1299, 480)); VBOT = A((1108, 346), (1160, 363), (1210, 380), (1240, 394), (1258, 416), (1268, 438), (1272, 455), (1273, 468), (1273, 478), (1280, 489))   # soft palate: back side, mouth side
EPI = A((1268, 600), (1273, 606), (1262, 640), (1246, 672), (1232, 705), (1226, 745), (1231, 790), (1240, 822), (1228, 826), (1214, 795), (1198, 755), (1191, 718), (1193, 690), (1208, 664), (1232, 640), (1252, 612))
ULIP = A((722, 300), (755, 292), (795, 305), (801, 330), (798, 365), (795, 400), (789, 416), (797, 428), (797, 436), (780, 441), (760, 446), (742, 442), (728, 425), (715, 400), (735, 380), (738, 345))   # skin under the nose with the upper lip
UTOOTH = A((813, 361), (826, 359), (835, 372), (835, 395), (827, 420), (815, 438), (803, 443), (796, 434), (798, 412), (804, 385))   # crown of the upper tooth
STRIP = A((752, 436), (782, 438), (798, 465), (809, 500), (806, 530), (799, 552), (774, 553), (781, 520), (778, 490), (765, 460))   # far corner of the mouth, between the lips
# landmarks: model (mm) -> painting; the still ones, and the ones on the jaw (as it stands in the painting)
STILL = [((0, 0), TOOTH), ((7.2, 8.2), (836, 411)), ((13, 11.6), (866, 396)), ((17.5, 15), (890, 366)), ((24, 18.4), (922, 345)), ((33, 20.4), (978, 337)), ((43, 20.2), (1040, 337)), ((52, 18.4), (1098, 344)), ((82, 10), (1310, 425)), ((82, -5), (1303, 507)), ((82.2, -25), (1288, 617)), ((82, -45), (1280, 727)), ((81.4, -62), (1279, 800)),
         ((57.8, -78), (1112, 849)), ((76.4, -78), (1236, 849)), ((58.2, -110), (1118, 1000)), ((75.8, -110), (1211, 1000)), ((51, -51), (1112, 728)), ((-8, 54), (722, 200)), ((80, 28), (1296, 290)), ((40, 39), (985, 235)), ((58, 56), (1130, 130))]
JAW = [((3.4, -1), (823, 541)), ((9.4, -11), (860, 583)), ((13.4, -23), (886, 607)), ((3, -40.5), (846, 738)), ((-1.6, -27), (818, 650))]   # (mm with the jaw closed) -> painting
HINGE = A(1290, 430); OPEN0, JAW0 = 11.4, 9.   # the point round which the painted jaw turns: about 40 mm below the condyle, not the condyle itself, because it also glides forward when the mouth opens (PMC12553608, NOTES.md of U1.L2); degrees in the painting = 9 of the model
VDOWN = A((1106, 331), (1150, 340), (1192, 362), (1222, 398), (1240, 446), (1247, 505))   # middle of the soft palate when it hangs
# ---------------------------------------------------------------- bending
def tps(a, b, lam=0.):
    """a smooth map that takes the points a onto b: -> f(points)"""
    a, b = np.asarray(a, float), np.asarray(b, float); c = a.mean(0); s = a.std() + 1e-9; a = (a - c) / s; n = len(a); r = lambda d2: d2 * np.log(d2 + 1e-12) * .5; K = r(((a[:, None] - a[None]) ** 2).sum(2)) + lam * np.eye(n); Q = np.hstack([np.ones((n, 1)), a]); M = np.block([[K, Q], [Q.T, np.zeros((3, 3))]]); w = np.linalg.solve(M, np.vstack([b, np.zeros((3, 2))]))
    def f(q): q = (np.asarray(q, float) - c) / s; d = (q ** 2).sum(1)[:, None] + (a ** 2).sum(1)[None] - 2 * q @ a.T; return r(np.maximum(d, 0)) @ w[:n] + np.hstack([np.ones((len(q), 1)), q]) @ w[n:]
    return f
def spin(q, deg):
    q = np.atleast_2d(np.asarray(q, float)); a = math.radians(deg); d = q - HINGE; return HINGE + np.stack([d[:, 0] * math.cos(a) - d[:, 1] * math.sin(a), d[:, 0] * math.sin(a) + d[:, 1] * math.cos(a)], 1)
closing = lambda jaw: OPEN0 * (1 - jaw / JAW0)   # degrees the painted jaw has to rise
class Fit:
    """the map model -> painting in this position. The soft palate is a landmark too: where the tongue of the model leaves a way open, the painted one does"""
    def __init__(s, p):
        j = p["jaw"]; a = [m for m, _ in STILL] + [tuple(O.turn([m], j)[0]) for m, _ in JAW]; b = [q for _, q in STILL] + [tuple(spin(q, closing(j))[0]) for _, q in JAW]; v = O.velum(p["vel"])[2]; w = soft(p["vel"])[1][len(VTOP):]; w = O.curve(w, n=8); along = lambda c, u: np.array([np.interp(u * l[-1], l, c[:, i]) for l in [np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]] for i in (0, 1)]); a += [tuple(along(v, u)) for u in (.28, .55)]; b += [tuple(along(w, u) + (0, 13 * p['vel'] * min(1., p['gap'] / 2))) for u in (.28, .55)]; s.f = tps(a, b, 1e-4)
    def __call__(s, q): return s.f(np.atleast_2d(np.asarray(q, float)))
# ---------------------------------------------------------------- the sheet of jaw, chin, floor of the mouth and front of the neck: (point of the painting, how much it follows the jaw)
FLOORP = [((815, 540), 1), ((858, 585), 1), ((845, 742), 1), ((896, 695), 1), ((812, 640), 1), ((884, 625), 1), ((768, 702), 1), ((780, 640), 1), ((800, 760), 1), ((855, 778), .96), ((930, 776), .80), ((915, 700), .92), ((985, 782), .52), ((970, 740), .55), ((1015, 806), .24), ((1010, 690), .5), ((1030, 750), .2),
          ((1040, 850), .03), ((1008, 860), .03), ((1066, 750), 0), ((1112, 728), 0), ((1120, 790), 0), ((1110, 900), 0), ((1190, 700), 0), ((1190, 800), 0), ((1030, 950), 0), ((980, 1000), 0), ((1100, 1000), 0), ((1050, 1078), 0), ((1000, 1078), 0), ((1200, 900), 0)]
LLIP = [((752, 575), 1.), ((790, 548), 1.), ((770, 598), .7), ((808, 575), .35)]   # lower lip: jaw and its own movement
SHEET = A((730, 540), (800, 535), (812, 532), (836, 536), (852, 560), (862, 574), (884, 600), (905, 618), (960, 640), (1040, 662), (1100, 690), (1176, 694), (1196, 716), (1206, 762), (1222, 806), (1236, 838), (1112, 838), (1108, 900), (1125, 960), (1125, 1080), (900, 1080), (720, 800))
JAWP = A((813, 541), (820, 536), (834, 541), (850, 566), (858, 578), (872, 592), (888, 616), (898, 655), (899, 690), (888, 722), (866, 743), (838, 746), (815, 732), (807, 700), (811, 650), (814, 600))   # tooth, bone and gum: they turn, they never bend
CAV = dict(still=A((800, 330), (806, 300), (1108, 312), (1190, 250), (1290, 285), (1335, 360), (1322, 520), (1300, 700), (1300, 800), (1236, 846), (1116, 846), (1100, 770), (1000, 716)), jaw=A((905, 700), (842, 690), (808, 600)))
class Layer:
    """a piece of the painting with its own edge (premultiplied), made once"""
    def __init__(s, img, m): s.k = img.shape[1] / W0; s.a = np.dstack([img * m[..., None], m]).astype(F)
def _poly(q, sh, soft=1.2, smooth=True):
    k = sh[1] / W0; m = np.zeros(sh[:2], np.uint8); q = O.curve(q, True, 10) if smooth else np.asarray(q, float); cv2.fillPoly(m, [np.round(q * k * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), soft).astype(F) / 255
_L = {}
def layers():
    if _L: return _L
    U = 1.5; rd = lambda n: cv2.resize(cv2.imread(D + n + ".png"), None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC).astype(F) / 255; h, v = rd("head"), rd("vuota"); sh = h.shape; k = sh[1] / W0
    def alpha(i):   # the head without the ground of the painting
        g = cv2.medianBlur(np.uint8(i * 255), 5); d = np.abs(g.astype(int) - np.array(g[int(60 * k), int(60 * k)], int)).sum(2); b = np.uint8(d < 34); n, lab = cv2.connectedComponents(b, connectivity=4); o = np.uint8((lab == lab[int(60 * k), int(60 * k)]) | (lab == lab[int(500 * k), int(1900 * k)])) * 255; o = cv2.morphologyEx(o, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); return 1 - cv2.GaussianBlur(cv2.dilate(o, np.ones((3, 3), np.uint8)), (0, 0), 1.3).astype(F) / 255
    red = lambda i: np.clip((i[..., 2] - .24) / .14, 0, 1)   # flesh against the dark cavity: the edge follows the painted one
    tooth = _poly(UTOOTH, sh, .9); ah = alpha(h); av = alpha(v); wide = lambda q, e: cv2.dilate(_poly(q, sh, .6), np.ones((e, e), np.uint8))
    t = wide(TONGUE, 13) * red(h) * (1 - wide(EPI, 15)) * (1 - wide(A((1122, 742), (1150, 728), (1181, 699), (1186, 706), (1160, 735)), 7)) * (1 - _poly(JAWP, sh)); y = np.arange(sh[0], dtype=F)[:, None] / k; x = np.arange(sh[1], dtype=F)[None] / k
    low = np.interp(x[0], (880, 905, 1000, 1112, 1192, 1240), (606, 655, 690, 722, 684, 640)).astype(F)[None]; t = t * np.clip((low + 8 - y) / 26, 0, 1); _L["tongue"] = Layer(h, cv2.GaussianBlur(t, (0, 0), .8))
    ve = np.maximum(_poly(np.vstack([VTOP, VBOT[::-1]]), sh, 1.), 0); ve = ve * np.clip((x - 1096) / 22, 0, 1); _L["velum"] = Layer(h, ve)
    _L["epi"] = Layer(h, _poly(EPI, sh, 1.) * np.clip((818 - y) / 40, 0, 1)); _L["strip"] = Layer(h, _poly(STRIP, sh, 1.2) * np.clip((h[..., 2] - .16) / .12, 0, 1))
    sk = _poly(SHEET, sh, 1., False); sk = sk * ah; dark = np.clip((h.max(2) - .13) / .08, 0, 1); up = np.clip((y - np.interp(x[0], (800, 812, 836, 862, 884, 905, 960), (520, 530, 530, 574, 600, 618, 618)).astype(F)[None]) / 6, 0, 1); st = wide(STRIP, 15); _L["sheet"] = Layer(h, sk * np.maximum(up, 0) * np.where(y < 610, dark, 1) * (1 - st * (y < 547)) * (1 - wide(JAWP, 5) * np.clip((606 - y) / 10, 0, 1)))
    _L["jaw"] = Layer(h, _poly(JAWP, sh, 1.) * np.clip((h.max(2) - .16) / .1, 0, 1)); ul = _poly(ULIP, sh, 1.); _L["ulip"] = Layer(v, ul * (1 - tooth) * av * np.where((y > 380) & (x > 770), np.clip((v.max(2) - .22) / .12, 0, 1), 1))
    pl = av * (1 - np.maximum(_poly(np.vstack([ULIP[2:], [(690, 455), (690, 330), (716, 306)]]), sh, 1.), _poly(A((770, 380), (800, 385), (812, 400), (808, 452), (770, 460)), sh, 1., False)) * (1 - tooth)); cut = _poly(A((600, 470), (900, 470), (1100, 650), (1108, 760), (1108, 846), (1104, 900), (1110, 1090), (600, 1090)), sh, 1., False); pl = pl * (1 - cut)
    cavity = _poly(CAV["still"], sh, 1., False); cav = v.copy(); m = np.uint8(255 * (_poly(A((600, 340), (828, 330), (850, 440), (850, 500), (900, 590), (960, 640), (1010, 660), (1080, 740), (1080, 846), (1100, 1080), (600, 1080)), sh, 1., False) > .3)); s_ = 8; q = cv2.inpaint(cv2.resize(np.uint8(np.clip(cav, 0, 1) * 255), None, fx=1 / s_, fy=1 / s_, interpolation=cv2.INTER_AREA), cv2.dilate(cv2.resize(m, None, fx=1 / s_, fy=1 / s_, interpolation=cv2.INTER_AREA), np.ones((5, 5), np.uint8)), 9, cv2.INPAINT_TELEA)
    q = cv2.GaussianBlur(q, (0, 0), 3); q = cv2.resize(q, sh[1::-1], interpolation=cv2.INTER_CUBIC).astype(F) / 255; w = cv2.GaussianBlur(m, (0, 0), 6).astype(F)[..., None] / 255; w = np.maximum(w, m[..., None] / 255.); q = np.minimum(q, F([.075, .085, .045])); cav = cav * (1 - w) + q * w; _L["cav"] = Layer(cav, np.ones(sh[:2], F)); _L["plate"] = Layer(v, pl)
    _L["front"] = Layer(v, np.maximum(tooth, pl * _poly(A((800, 300), (806, 316), (1100, 316), (1116, 330), (1104, 348), (1040, 340), (978, 340), (922, 348), (890, 370), (866, 400), (838, 416), (822, 432), (806, 446), (797, 441), (800, 415), (806, 385), (812, 360)), sh, .8, False) * np.clip((v.max(2) - .22) / .12, 0, 1))); f = cv2.imread(D + "folds.png").astype(F) / 255; y, x = np.mgrid[:f.shape[0], :f.shape[1]]; m = np.clip(601 - np.hypot(x - 621, y - 614), 0, 1); _L["top"] = np.dstack([f * m[..., None], m]).astype(F)
    _L["fold"] = Layer(v, _poly(A((1118, 838), (1174, 832), (1234, 838), (1234, 864), (1174, 868), (1118, 862)), sh, 3., False)); return _L   # teeth and palate again, over the tongue
# ---------------------------------------------------------------- drawing
class View:
    """where the painting stands on the frame"""
    def __init__(s, out, x, y, S): s.o, s.k, s.x, s.y = out, S / S0, x - TOOTH[0] * S / S0, y - TOOTH[1] * S / S0; s.h, s.w = out.shape[:2]
    def px(s, q): return np.atleast_2d(q) * s.k + (s.x, s.y)
    def paint(s, L, box, f=None, k=1., step=8, tint=None, clip=None):
        """box = part of the painting to cover (wanted place); f = wanted place -> place in the painting (None = the same)"""
        (a, b), (c, d) = s.px(box); x0, y0, x1, y1 = max(0, int(a)), max(0, int(b)), min(s.w, int(c) + 1), min(s.h, int(d) + 1)
        if x1 <= x0 or y1 <= y0: return
        w, h = x1 - x0, y1 - y0
        if f is None: M = np.array([[L.k / s.k, 0, ((x0 - s.x) / s.k + .5) * L.k - .5], [0, L.k / s.k, ((y0 - s.y) / s.k + .5) * L.k - .5]], float); p = cv2.warpAffine(L.a, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        else:
            n, m = max(4, w // step + 1), max(4, h // step + 1); gx = (np.arange(n) + .5) * w / n - .5 + x0; gy = (np.arange(m) + .5) * h / m - .5 + y0; G = np.stack(np.meshgrid(gx, gy), -1).reshape(-1, 2); q = (G - (s.x, s.y)) / s.k; r = ((f(q) + .5) * L.k - .5).reshape(m, n, 2).astype(F); R = cv2.resize(r, (w, h), interpolation=cv2.INTER_LINEAR); p = cv2.remap(L.a, R[..., 0], R[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        if clip is not None: p = p * clip[y0:y1, x0:x1, None]
        if tint: p = np.dstack([p[..., :3] + (O.hx("#FFD98A") * p[..., 3:] - p[..., :3]) * .42 * tint, p[..., 3]])
        o = s.o[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - p[..., 3:] * k) + p[..., :3] * k
    def mask(s, q, soft=1.):
        m = np.zeros((s.h, s.w), np.uint8); cv2.fillPoly(m, [np.round(s.px(q) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), soft).astype(F) / 255
box = lambda q, e=14: (np.min(q, 0) - e, np.max(q, 0) + e)
def _bend(c0, c1, q0, w=1.):
    """points q0 stand round the middle line c0; the same points round c1"""
    a, b = O.curve(c0, n=16), O.curve(c1, n=16); la, lb = [np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))] for c in (a, b)]; u = np.linspace(0, 1, 80); a, b = [np.stack([np.interp(u * l[-1], l, c[:, i]) for i in (0, 1)], 1) for c, l in ((a, la), (b, lb))]; ga, gb = [np.gradient(c, axis=0) / np.hypot(*np.gradient(c, axis=0).T)[:, None] for c in (a, b)]; o = []
    for q in np.asarray(q0, float): i = int(np.argmin(np.hypot(*(a - q).T))); d = q - a[i]; t, n = d @ ga[i], d @ A(-ga[i, 1], ga[i, 0]); o.append(b[i] + gb[i] * t + A(-gb[i, 1], gb[i, 0]) * n * w)
    return np.array(o)
EMID = A((1234, 824), (1212, 762), (1208, 706), (1234, 656), (1270, 604)); EDOWN = A((1233, 824), (1208, 766), (1213, 712), (1246, 698), (1279, 728))   # middle of the epiglottis: as painted, bent over the windpipe
VMID = A((1106, 331), (1160, 338), (1212, 344), (1256, 362), (1284, 398), (1287, 440), (1286, 486))
VUP = VMID + A((0, 0), (2, -2), (7, -4), (13, -4), (15, 0), (13, 0), (12, 0))   # raised: its back really leans on the wall
def soft(u):
    """the soft palate, u 0 hanging .. 1 raised -> (outline in the painting, outline now); it keeps its length while it turns"""
    q0 = np.vstack([VTOP, VBOT]); mid = np.array([O.curve(VDOWN, n=12)[int(i)] for i in np.linspace(0, 60, 7)]) * (1 - u) + VUP * u; L0 = np.hypot(*np.diff(VMID, axis=0).T); m = [mid[0]]
    for i in range(6): d = mid[i + 1] - mid[i]; m.append(m[-1] + d / np.hypot(*d) * L0[i] * (.93 + .07 * u))
    return q0, _bend(VMID, np.array(m), q0)
def place(p):
    """where every part stands now, on the painting"""
    f = Fit(p); j = closing(p["jaw"]); T = f(O.tongue(p)); lab = p["lab"]; q0, q1 = soft(p["vel"])
    vb = O.curve(q1[len(VTOP):], n=8); need = (p["gap"] + .3) * S0 * np.clip((p["vel"] - .6) / .4, 0, 1)   # in the letters of madd the way under the soft palate stays open too
    vo = np.vstack([O.curve(q1[:len(VTOP)], n=8), vb[::-1]]).astype(np.float32)
    for _ in range(5):
        for i in range(4, 12):
            d = T[i] - vb; h = np.hypot(*d.T); m = int(h.argmin()); e = need + h[m] if cv2.pointPolygonTest(vo, (float(T[i, 0]), float(T[i, 1])), False) > 0 else need - h[m]   # really inside, or only in front of the uvula
            if e > 0 and (m or T[i, 1] > vb[0, 1]): T[i] += A(-.25, 1) * e * .7
    s0 = np.array([a for a, _ in FLOORP] + [a for a, _ in LLIP], float); wj = A(*[w for _, w in FLOORP], *[1.] * len(LLIP)); s1 = np.vstack([spin(a, j * w) for a, w in zip(s0, wj)]); s1[len(FLOORP):] += lab[2:] * A(*[w for _, w in LLIP])[:, None]
    dx = float(np.clip(T[12, 0] - TONGUE[12, 0], -70, 30)); e1 = EPI + A(1, 0) * (dx * .62 * np.clip((800 - EPI[:, 1]) / 200, 0, 1) ** 1.2)[:, None] + A(0, 1) * (dx * -.10 * np.clip((800 - EPI[:, 1]) / 200, 0, 1))[:, None]
    if p.get("cover", 0.) > .01: c = p["cover"]; e1 = _bend(EMID, EMID * (1 - c) + EDOWN * c, EPI) + (e1 - EPI) * (1 - c)   # swallowing: the leaf bends back and down over the windpipe
    ul0 = np.array([(740, 415), (770, 440), (724, 405), (792, 425), (745, 385), (722, 300), (755, 292), (795, 305), (801, 330), (738, 340), (795, 365)], float); wu = A(1, 1, 1, .7, .55, 0, 0, 0, 0, .12, .05); u1 = ul0 + lab[:2] * wu[:, None]
    st0 = np.vstack([STRIP, [(790, 495)]]); a, b = u1[1] - ul0[1], s1[len(FLOORP) + 1] - s0[len(FLOORP) + 1]; v = np.clip((st0[:, 1] - 440) / 108, 0, 1)[:, None]; st1 = st0 + a * (1 - v) + b * v; ya, yb = 440 + a[1], max(548 + b[1], 440 + a[1] + 1)
    def sf(w): v = (w[:, 1:] - ya) / (yb - ya); u_ = np.clip(v, 0, 1); return np.hstack([w[:, :1] - a[0] * (1 - u_) - b[0] * u_, 440 + 108 * np.where(v < 0, v * (yb - ya) / 108, np.where(v > 1, 1 + (v - 1) * (yb - ya) / 108, v))])   # the corner of the mouth only gets shorter
    return dict(T=T, jaw=j, v0=q0, v1=q1, s0=s0, s1=s1, e1=e1, u0=ul0, u1=u1, st0=st0, st1=st1, f=f, sf=sf, sa=np.minimum(a, 0), sb=b)
def head(out, x, y, S, p, t=0., k=1., lit={}, under=None):
    """under(view) draws something behind the tongue and the epiglottis (food that is swallowed)"""
    L = layers(); s = View(out, x, y, S); q = place(p); g = lambda n: float(lit.get(n, 0.)); full = (A(0, 0), A(W0, H0)); j = q["jaw"]
    cav = np.vstack([CAV["still"], spin(CAV["jaw"], j), q["st1"][[3, 2]] - (12, 0)]); cl = s.mask(cav); s.paint(L["cav"], box(cav), clip=cl)
    s.paint(L["plate"], full, k=1.)
    if g("nose") > .01: n = O.curve(A((760, 268), (800, 180), (870, 110), (980, 78), (1090, 90), (1170, 130), (1230, 190), (1290, 270), (1300, 330), (1200, 330), (1100, 316), (900, 300), (800, 298)), True, 8); m = s.mask(n, 14 * s.k) * g("nose") * .55; r = out[..., :3]; r += (np.minimum(1, r * F([.75, 1.25, 1.35]) + F([.02, .20, .34])) - r) * m[..., None]
    s.paint(L["strip"], (q["sa"] + (735, 425), q["sb"] + (825, 566)), q["sf"], step=4)
    if p["voice"] > .02: s.paint(L["fold"], (A(1105, 815), A(1246, 885)), lambda w: w + np.stack([0 * w[:, 0], p["voice"] * 3.6 * np.sin(w[:, 0] / 9. - t * 26) * np.sin(np.pi * np.clip((w[:, 0] - 1115) / 120, 0, 1))], 1), step=3, tint=g("folds"))
    elif g("folds"): s.paint(L["fold"], (A(1105, 815), A(1246, 885)), tint=g("folds"))
    s.paint(L["sheet"], (np.minimum(q["s1"].min(0), (690, 420)) - 20, A(1246, 1080)), tps(q["s1"], q["s0"]))
    if under: under(s)
    s.paint(L["epi"], box(q["e1"]), tps(q["e1"][::2], EPI[::2], 1e-3), tint=g("epiglottis"))
    a, b = [O.curve(z, True, 3) for z in (q["T"], TONGUE)]; s.paint(L["tongue"], box(a, 16), tps(a, b, 1e-4), step=6, tint=g("tongue"))
    s.paint(L["velum"], box(q["v1"], 20), tps(q["v1"], q["v0"], 1e-3), step=5, tint=g("soft"))
    s.paint(L["front"], (A(780, 290), A(1130, 460)), tint=max(g("hard"), g("teeth")))
    z = spin(JAWP, j); s.paint(L["jaw"], box(z), lambda w: spin(w, -j), tint=g("teeth"))
    b = [w_ for w_ in (q["u1"], q["u0"])]; s.paint(L["ulip"], box(b[0], 22), tps(b[0], b[1], 1e-3), step=5, tint=g("lips")); return q
FOLD = -(849 - TOOTH[1]) / S0   # height of the painted folds, in "millimetres" of the painting
def way(p):
    """O.way(p) carried to the painting: lines for O.stream(..., fold=P.FOLD)"""
    q = place(p); f = q["f"]; T = O.curve(q["T"], True, 10); v = O.curve(np.vstack([q["v1"][:len(VTOP)], q["v1"][len(VTOP):][::-1]]), True, 6); e = O.curve(q["e1"], True, 6); o = []; wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
    def back(y, L): return max([z[abs(z[:, 1] - y) < 9][:, 0].max() if (abs(z[:, 1] - y) < 9).any() else 1150. for z in L])   # how far back the parts stand at this height
    def gap(y, L): return (back(y, L) + wall(y)) / 2
    low = [(1168, 1075), (1168, 980), (1168, 900), (1174, 849), (1196, 800)]; ys = (745, 700, 655, 615, 580, 545, 510, 475, 440, 405, 365); X = lambda L: (lambda a: np.maximum(a, np.convolve(np.pad(a, 2, 'edge'), [.1, .22, .36, .22, .1], 'valid')))(np.array([max(1240., gap(y, L)) for y in ys])); xn, xm = X((e, v, T)), X((e, T)); thr = list(zip(xm, ys))[:6]
    n = low + list(zip(xn, ys)) + [(1262, 292), (1205, 246), (1120, 222), (1010, 212), (900, 222), (815, 252), (775, 280), (748, 300), (722, 318), (690, 333), (640, 350), (585, 358)]
    top = T[T[:, 0] > q["T"][3, 0]]; u = q["u1"][1] + (0, 4); l = q["s1"][len(FLOORP) + 1] + (0, 0); g = (u + l) / 2; up = v[v[:, 1] > 330]; m = []
    for x in (1215, 1165, 1110, 1050, 985, 920): a = top[abs(top[:, 0] - x) < 7]; b = np.vstack([up[abs(up[:, 0] - x) < 7], [(x, np.interp(x, (836, 866, 890, 922, 978, 1040, 1098), (411, 396, 366, 345, 337, 337, 344)))]]); (len(a) and x > q["T"][3, 0] + 25) and m.append((x, (a[:, 1].min() + b[:, 1].max()) / 2))
    m = low + thr + [((back(505, (T,)) + 1268) / 2, 495)] + m + [((q["T"][3, 0] + 800) / 2 - 4, (441 + spin(A(823, 541), q["jaw"])[0, 1]) / 2 + 6), tuple(g), tuple(g + (-70, 4)), tuple(g + (-160, 10))]
    kn, km = [k for _, k in O.way(p)]; kn = max(kn, 1 - km) if p["vel"] < .95 and p["voice"] > .5 else kn   # from vowel to م ن the voice changes way, it never goes out in between
    for l_, k in zip((n, m), (kn, km)): c = O.curve(A(*l_), n=16); o.append((np.stack([(c[:, 0] - TOOTH[0]) / S0, (TOOTH[1] - c[:, 1]) / S0], 1), k))
    return o
def at(n, p, x, y, S):
    """pixel ON the organ, for the line of its name"""
    k = S / S0; f = Fit(p); q1 = soft(p["vel"])[1]; n_ = len(VTOP); e = place(p)["e1"]; still = dict(khayshum=(1010, 210), hard=(960, 325), fore=(885, 345), gum=(843, 391), teeth=(815, 410), folds=(1174, 849), windpipe=(1168, 940), lips=(745, 418), jawf=(1276, 555), adna=(1268, 575)); jaw = dict(lteeth=(835, 565), jaw=(840, 720))
    q = still[n] if n in still else spin(jaw[n], closing(p["jaw"]))[0] if n in jaw else (q1[4] + q1[n_ + 3]) / 2 if n == "soft" else (q1[n_ - 1] + q1[-3]) / 2 if n == "uvula" else (e[3] + e[-3]) / 2 if n == "epiglottis" else f(O.spot(n, p))[0]
    return np.array([x + (q[0] - TOOTH[0]) * k, y + (q[1] - TOOTH[1]) * k])
def folds_top(out, cx, cy, r, p, t, k=1., lit=0.):
    """the folds from above (painted, img/head/folds.png): open like a V in the breath; together, trembling in slow motion, with the voice"""
    T = layers()["top"]; f, v = p["folds"], p["voice"]; f = f * 1. + (1 - f) * 0; R = int(r * 1.15) + 2; x0, y0, x1, y1 = max(0, int(cx - R)), max(0, int(cy - R)), min(out.shape[1], int(cx + R)), min(out.shape[0], int(cy + R)); z = 600 / (r * 1.15)
    u = np.linspace(.06, 1, 7); inn = np.stack([623 - 275 * u, 400 + 492 * u], 1); wd = np.interp(u, (0, .15, .5, 1), (8, 40, 76, 52)); to = np.stack([623 - 275 * u * (1 - f) - f * 4 - v * (7 + 7 * np.sin(t * 9.)) * np.sin(np.pi * u), 400 + 492 * u], 1); a = np.linspace(np.pi * .5, np.pi * 1.5, 9); ring = np.stack([621 + 480 * np.cos(a), 614 + 480 * np.sin(a)], 1); ary = A((327, 961), (327 - 48, 965), (327 + 46, 965), (327, 1000)); da = A(248, -4) * f
    s0 = np.vstack([inn, inn - np.stack([wd, 0 * wd], 1), ary, ring, [(623, 1016), (623, 300), (560, 330), (250, 620), (180, 780)]]); s1 = np.vstack([to, to - np.stack([wd, 0 * wd], 1), ary + da, ring, [(623, 1016 - 22 * f), (623, 300), (560, 330), (250 + 70 * f, 620), (180 + 30 * f, 780)]]); g = tps(s1, s0, 1e-4)
    w, h = x1 - x0, y1 - y0; n = 5; gx = (np.arange(w // n + 1) + .5) * w / (w // n + 1) - .5 + x0; gy = (np.arange(h // n + 1) + .5) * h / (h // n + 1) - .5 + y0; G = np.stack(np.meshgrid(gx, gy), -1).reshape(-1, 2); q = (G - (cx, cy)) * z + (621, 614); m = q[:, 0] > 623; q[m, 0] = 1246 - q[m, 0]; b = g(q); b[:, 0] = np.minimum(b[:, 0], 623); d = b - q; d[m, 0] *= -1; e = np.hypot(q[:, 0] - 621, q[:, 1] - 614); d *= np.clip((560 - e) / 90, 0, 1)[:, None]; dd = cv2.resize(d.reshape(len(gy), len(gx), 2).astype(F), (w, h), interpolation=cv2.INTER_LINEAR); X, Y = np.meshgrid(np.arange(x0, x1, dtype=F), np.arange(y0, y1, dtype=F))
    i = cv2.remap(cv2.GaussianBlur(T, (0, 0), max(.3, z * .38)) if z > 1.2 else T, (X - F(cx)) * F(z) + 621 + dd[..., 0], (Y - F(cy)) * F(z) + 614 + dd[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); o = out[y0:y1, x0:x1]; o[..., :3] = o[..., :3] * (1 - i[..., 3:] * k) + i[..., :3] * k
