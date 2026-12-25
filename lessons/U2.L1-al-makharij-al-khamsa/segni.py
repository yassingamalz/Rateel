"""The sign of unit 2 (the owner did not like the ع, and it need not be made of stars): segni.py -> story/segno-*.jpg, out/segni.jpg"""
import sys; sys.path[:0] = ["../engine", "."]
from scenes import *
def whole(n): a = img(n); ys, xs = np.where(a[..., 3] > .3); return (int(xs.min()), int(ys.min()), int(np.ptp(xs)) + 1, int(np.ptp(ys)) + 1)
def base(): o = new(); valley(o, 3.); return o
def acqua(o):
    """the light has fallen into the well: the water carries it and the five springs wake"""
    [spring_light(o, n, 1., 3.) for n in ("jawf", "halq", "lisan", "shafatan", "khayshum")]; I.glow(o, 1552, 800, 300, GOLD, .5); I.put_e(o, 1552, 640, 15, 21, GOLD, 1.); I.glow(o, 1552, 640, 110, GOLD, .6); ribbon(o, [(1552, 430), (1552, 500), (1552, 560), (1552, 615)], 9, .5, 5, CREAM)
def fontana(o): b = whole("l9fount"); I.glow(o, 1290, 470, 330, GOLD, .3); a = piece("l9fount", b, 380) * np.append(TONE * 1.08, 1.).astype(F); shadow(o, 1290, 604, 130, 14, .5); stamp(o, a, 1290, 606 - a.shape[0] / 2)
def uccelli(o): b = whole("l9birds"); a = piece("l9birds", b, 760); I.glow(o, 960, 250, 520, GOLD, .14); stamp(o, a, 960, 250)
out = []
for n, f in (("acqua", acqua), ("fontana", fontana), ("uccelli", uccelli)): o = base(); f(o); i = np.uint8(o.clip(0, 1) * 255); cv2.imwrite(f"story/segno-{n}.jpg", i, [1, 93]); out.append(cv2.resize(i, (960, 540), interpolation=cv2.INTER_AREA))
cv2.imwrite("out/segni.jpg", np.vstack(out))
# the six objects of the small islands, close and in colour, first lesson at the right
o = new(); lay(o, "l9b_slope")
for i, (n, b, w) in enumerate(UNIT): x, y = 1590 - 630 * (i % 3), (500, 960)[i // 3]; a = piece(n, b, min(500, 340 * b[2] / b[3])); shadow(o, x, y - 6, a.shape[1] * .45, 16, .4); stamp(o, a, x, y - a.shape[0] / 2)
cv2.imwrite("story/0-oggetti.jpg", np.uint8(o.clip(0, 1) * 255), [1, 92])
