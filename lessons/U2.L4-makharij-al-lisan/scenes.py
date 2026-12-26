"""Places and pieces of U2.L4 (both parts). The helpers of the unit come from U2.L3 (and through it U2.L2, U2.L1)."""
import importlib.util as _u, os
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l11scenes", os.path.join(_d, "../U2.L3-makharij-al-halq/scenes.py")); L11 = _u.module_from_spec(_s); _s.loader.exec_module(L11)
globals().update({k: v for k, v in vars(L11).items() if not k.startswith("_")}); _rec = L11._rec; _bk = {}
LETTERS = "qaf kaf jim shin yal dad lami noon ra tah daal taa sad seen zay zah thal tha".split()
AR = dict(zip(LETTERS, "ق ك ج ش ي ض ل ن ر ط د ت ص س ز ظ ذ ث".split()))
GROUP = dict(qaf=("qaf",), kaf=("kaf",), wasat=("jim", "shin", "yal"), dad=("dad",), lami=("lami",), noon=("noon",), ra=("ra",), nit=("tah", "daal", "taa"), asal=("sad", "seen", "zay"), lith=("zah", "thal", "tha")); OF = {l: g for g, L in GROUP.items() for l in L}
# where the tongue touches, in pixels of the painted head, and how large the light is there
AT12 = dict(qaf=(1190, 372, 88), kaf=(1098, 352, 84), wasat=(985, 345, 92), dad=(900, 372, 70), lami=(876, 380, 60), noon=(852, 398, 56), ra=(862, 398, 56), nit=(836, 414, 52), asal=(815, 474, 50), lith=(803, 446, 50))
def touch(o, g, k, t=0., x=HX, y=HY, s=HS): a = AT12[g]; k > .01 and lamp(o, *px_(a[:2], x, y, s), a[2] * s / 5.5 * (1 + .05 * math.sin(t * 3)), k)
# ---- the tongue seen from above, its tip to the left like the head. Everything in the square of the painting (1100 x 1100, tip up), turned at the end
def _hd(n): 
    if n not in _bk: a = cv2.imread(os.path.join(_d, "../engine/img/head", n + ".png"), -1).astype(F) / 255; a[..., :3] *= a[..., 3:]; _bk[n] = a
    return _bk[n]
def _on(a, b): return a * (1 - b[..., 3:]) + b
def _glow(a, pts, w, k, close=False, c=GOLD, core=CREAM):
    """a soft light along a line of the picture"""
    m = np.zeros(a.shape[:2], np.uint8); q = O.curve(np.array(pts, float), close, 12) if len(pts) > 2 else np.array(pts, float); q = np.round(q * 16).astype(np.int32)
    cv2.polylines(m, [q], close, 255, int(w), cv2.LINE_AA, 4) if len(pts) > 1 else cv2.circle(m, tuple(int(v) for v in q[0]), int(w * 8), 255, -1, cv2.LINE_AA, 4)
    s = cv2.GaussianBlur(m, (0, 0), w * .55).astype(F)[..., None] / 255 * k * .95; a[..., :3] += (F(c) * a[..., 3:] - a[..., :3]) * s; m = cv2.erode(m, np.ones((int(w * .5) | 1,) * 2)); s = cv2.GaussianBlur(m, (0, 0), w * .16).astype(F)[..., None] / 255 * k * .8; a[..., :3] += (F(core) * a[..., 3:] - a[..., :3]) * s
SIDE = [(322, 660), (316, 560), (320, 470), (334, 390)]; R_ = lambda L: [(1100 - x, y) for x, y in L]   # inner edge of the upper molars in the picture of the palate
FRONT = [(352, 352), (392, 290), (464, 254), (550, 244), (636, 254), (708, 290), (748, 352)]; NECKS = [(462, 246), (505, 238), (550, 236), (595, 238), (638, 246)]
MOLARS = [(190, 750), (208, 628), (228, 515), (252, 420), (287, 345)]
ARCH = ("arch", "molars", "press", "dad", "lami", "noon", "nit")   # the kinds with the upper teeth round the tongue
def mouth_top(kind, k=1.):
    """tongue: only the tongue, a zone lit (qaf kaf wasat edge tip) · dad, lami, nit: the tongue inside the arch of the upper teeth, as if one looked down through the palate, with the light where it leans"""
    if kind in ("qaf", "kaf", "wasat", "edge", "tip", "back", "none"):
        a = _hd("lingua").copy(); kind == "back" and _glow(a, [(430, 752), (550, 768), (670, 752)], 210, k); g = dict(qaf=[(430, 800), (550, 815), (670, 800)], kaf=[(420, 700), (550, 712), (680, 700)], wasat=[(420, 500), (550, 508), (680, 500)], tip=[(440, 205), (550, 165), (660, 205)]).get(kind); g and _glow(a, g, 105, k)
        if kind == "edge": e = [(338, 720), (328, 600), (330, 480), (352, 370), (392, 290)]; _glow(a, e, 62, k); _glow(a, R_(e), 62, k)
        return cv2.rotate(a, cv2.ROTATE_90_COUNTERCLOCKWISE)
    a = _hd("palato") * F((.62, .62, .62, 1)); g = F(a[..., :3].sum(2) > 1.15)[..., None]; a = np.where(g > 0, _hd("palato"), a); q, y0 = (1.06, 246) if kind != "nit" else (1.04, 238); m = F([[q, 0, 550 - 550 * q], [0, q * .80, y0 - 137 * q * .80]]); a = _on(a, cv2.warpAffine(_hd("lingua"), m, (1100, 1100), flags=cv2.INTER_AREA))
    if kind in ("dad", "press"): _glow(a, SIDE, 58, k); _glow(a, R_(SIDE), 58, k); kind == "dad" and _glow(a, FRONT[1:-1], 26, .55 * k, core=GOLD)
    if kind == "molars": _glow(a, MOLARS, 88, k); _glow(a, R_(MOLARS), 88, k)
    if kind == "lami": _glow(a, FRONT, 66, k)
    if kind == "noon": _glow(a, FRONT[2:5], 50, k)
    if kind == "nit": _glow(a, NECKS, 44, k)
    return cv2.rotate(a, cv2.ROTATE_90_COUNTERCLOCKWISE)
BOX = dict(top=(137, 319, 835, 462), arch=(130, 108, 842, 884)); FACE = dict(ra=("bocca", (245, 149, 607, 788)), lith=("bocca_tha", (200, 284, 499, 333)), asal=("bocca_sin", (201, 312, 496, 270)))
def top_view(o, kind, x, y, w, k=1., lit=1.):
    if k < .01: return
    key = ("top", kind, round(w), round(lit * 12))
    if key not in _bk:
        a = mouth_top(kind, round(lit * 12) / 12); b = BOX["arch" if kind in ARCH else "top"]; a = a[b[1]:b[1] + b[3], b[0]:b[0] + b[2]]; q = w / b[2]; _bk[key] = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
    stamp(o, _bk[key], x, y, k)
def face(o, g, x, y, w, k=1., lit=1.):
    """the mouth from the front: ر with its little gap · ظ ذ ث the tip is seen · ص س ز it is not seen"""
    n, b = FACE[g]; key = ("face", g, round(w))
    if key not in _bk: a = _hd(n)[b[1]:b[1] + b[3], b[0]:b[0] + b[2]]; q = w / b[2]; _bk[key] = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
    stamp(o, _bk[key], x, y, k); q = w / b[2]
    if g == "ra": lamp(o, x + (548 - b[0] - b[2] / 2) * q, y + (300 - b[1] - b[3] / 2) * q, 62 * w / 330, .75 * k * lit)
# ---- the places (ChatGPT: tools/u2l4bg.list, u2l4.list)
RK, BAS, TAB, MIR = (55, 95, 1387, 652), ((69, 219, 400, 405), (549, 219, 400, 405), (1028, 219, 400, 405)), ((322, 37, 853, 229), (322, 308, 853, 228), (322, 579, 853, 227)), (457, 24, 577, 797)
def arrive12(o, c=(1., 960, 540)): lay(o, "l12b_arrive", *cam(*c))
def ground(o): lay(o, "l12b_ground")
def steps(o): lay(o, "l12b_steps")
def gold(o, up=0): kept(o, ("gold", up), lambda c: lay(c, "l12b_gold", 1.06, 960, 540, 0, -up))
def sitting(o, x, y, w): a = [np.ascontiguousarray(b[:, ::-1]) for b in _rec()]; shadow(o, x, y - 12, w * .47, w * .05, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], x, y, w / a[0].shape[1])
def seat(o, t): kept(o, "seat", lambda c: (lay(c, "l12b_arrive", 1.0, 960, 540, 0, -120), lay(c, "l12b_seat"))); sitting(o, 1424, 868, 350)
def seat2(o, t): kept(o, "seat2", lambda c: (gold(c, 260), lay(c, "l12b_seat2"))); sitting(o, 1590, 770, 330)
def rock(o, x, y, w, k=1., tone=1.): a = piece("l12rock", RK, w); stamp(o, (a * F((tone, tone, tone, 1))).astype(F) if tone != 1 else a, x, y, k)
def basin12(o, x, y, w, kind, k=1.): kind == 2 and I.glow(o, x, y, w * 1.1, GOLD, .45 * k); stamp(o, piece("l12basins", BAS[kind], w), x, y, k)
def tablet(o, x, y, w, kind, k=1.): stamp(o, piece("l12tablets", TAB[kind], w), x, y, k)
def mirror12(o, x, y, w, k=1.): stamp(o, piece("l12mirror", MIR, w), x, y, k); return x, y - w * .186
def top_at(kind, px, py, x, y, w): b = BOX["arch" if kind in ARCH else "top"]; q = w / b[2]; return x + (py - b[0] - b[2] / 2) * q, y + (1100 - px - b[1] - b[3] / 2) * q   # a point of the painting (tip up) on the screen, where the tip is to the left
TIPS = ((.215, -.52), (.135, -.36), (.085, -.02), (.125, .32), (.205, .10))   # the five springs of the tip (part 2): small, not named
# the ten springs on the rock seen from above: parts of its length (0 tip .. 1 back) and of its width (-1 .. 1)
SPR = dict(qaf=(.87, 0), kaf=(.73, 0), wasat=(.53, 0), dad=(.52, .74), lami=(.235, .56))
def on_rock(g, x, y, w): u, v = SPR[g]; return x - w / 2 + u * w, y + v * w * .235
