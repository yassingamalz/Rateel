"""The painted places of U1.L1 (ChatGPT: tools/u1l1bg.list, u1l1.list). The helpers come from U0.L4 and U0.L3."""
import importlib.util as _u, os
_s = _u.spec_from_file_location("l4scenes", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../U0.L4-at-taawwudh/scenes.py")); L4 = _u.module_from_spec(_s); _s.loader.exec_module(L4)
globals().update({k: v for k, v in vars(L4).items() if not k.startswith("_")})
_rec = L4._rec; _q = {}
# ---- parts (x, y, w, h in the painted sheet)
PEN, REED, WELL, DROP = (102, 125, 1467, 70), (101, 257, 1468, 239), (269, 588, 447, 282), (1139, 590, 130, 236)
TILES = dict(cream=(100, 174, 428, 595), green=(624, 174, 426, 595), dull=(1145, 174, 428, 595))
SCROLL = ((336, 37, 1008, 277), (336, 336, 1008, 276), (337, 635, 1006, 276)); POST = ((301, 67, 242, 815), (1137, 67, 242, 815))
ROWS = ("أ ب ت ث ج ح خ", "د ذ ر ز س ش ص ض", "ط ظ ع غ ف ق ك", "ل م ن هـ و لا يـ"); BOARD = (349, 513, 673, 838); CX0, CX1 = 548, 1848
def slot(r, c, n): p = 158; return (CX0 + CX1) / 2 + ((n - 1) / 2 - c) * p, BOARD[r]   # from the right; the foot of the tablet
def fit(o, job, x, y, w, h, q, col, k=1.):
    """a letter at the size q, smaller only if it would leave w x h: it never touches its container"""
    if job not in _q: a = E.tp(job)[0]; ys, xs = np.where(a > .2); _q[job] = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    a, b = _q[job]; text(o, job, x, y, None, col, k, min(q, w / a, h / b))
def tab(o, x, yb, h, kind="green", job=None, k=1., col=None, lq=.0026):
    q = h / 595; b = TILES[kind]; spr(o, mip("l6tile", b, .72, .86), b[2] / 2, b[3], x, yb, q, 0., k); job and fit(o, job, x, yb - h * .5, h * .50, h * .60, h * lq, INK if kind == "cream" else (CREAM if col is None else col), k)
def pen(o, x, y, l, th=0., k=1., reed=0.):
    """the reed pen, its nib at x, y; th = turn; reed 0..1 = still a living reed"""
    q = l / PEN[2]; spr(o, mip("l6pen", PEN, .85, .9), 3, 48, x, y, q, th, k * (1 - reed)); reed > 0 and spr(o, mip("l6pen", REED, .8, .85), 3, 108, x, y, q, th, k * reed)
def drop(o, x, y, h, k=1.): I.glow(o, x, y, h * 1.8, GOLD, .5 * k); spr(o, mip("l6pen", DROP, .95, 1.), DROP[2] / 2, DROP[3] / 2, x, y, h / DROP[3], 0., k)
def scroll(o, x, y, w, kind=0, k=1.): b = SCROLL[kind]; spr(o, mip("l6plate", b, .7, (.85, .95, .7)[kind]), b[2] / 2, b[3] / 2, x, y, w / b[2], 0., k)
def post(o, x, yb, h, on, k=1.):
    q = h / 815; shadow(o, x, yb - 3, h * .2, h * .04, .5 * k); spr(o, mip("l6post", POST[0], .75, .82), 121, 815, x, yb, q, 0., k)
    if on > .01: spr(o, mip("l6post", POST[1], .85, .95), 121, 815, x, yb, q, 0., on * k); I.glow(o, x, yb - h * .73, h * .8, GOLD, .5 * on * k)
def rings(o, x, y, r, n=3, k=1., gap=60, c=CREAM):
    for i in range(n): u = np.linspace(0, 2 * math.pi, 120); R = r + i * gap; I.line_(o, F(np.stack([x + R * np.cos(u), y + R * .2 * np.sin(u)], 1)), c, 4, k * (.7 - .18 * i))
# ---- places
def river(o, t=0., day=0., reeds=1., moon=1.):
    lay(o, "l6b_dawn" if day >= 1 else "l6b_river"); day < 1 and (stars(o, t), crescent(o, 420, 250, 54, moon)); reeds and lay(o, "l6b_reeds", 1.02, 960, 1080, 6 * math.sin(t * .7))
def shop(o, t=0., z=1., px=960, py=540, dx=0., dy=0.):
    lay(o, "l2b_sky"); stars(o, t); crescent(o, *at(z, px, py, dx, dy)(275, 400), 28 * z); lay(o, "l6b_shop", z, px, py, dx, dy)
def basin(o, t=0.): lay(o, "l2b_sky"); stars(o, t); lay(o, "l6b_basin")
def porch(o, t=0., day=0.):
    lay(o, "l6b_dawn" if day else "l6b_river", 1., 960, 540, 560, 150); day or crescent(o, 1700, 300, 32); lay(o, "l6b_porch"); a = _rec(); a = [b[:, ::-1] for b in a]; shadow(o, 1500, 990, 270, 30, .5); spr(o, a, a[0].shape[1] / 2, a[0].shape[0], 1500, 1005, 500 / a[0].shape[1])
