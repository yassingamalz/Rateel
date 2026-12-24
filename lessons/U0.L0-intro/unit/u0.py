"""Pictures of the entrance of unit 0: u0.py <folder of the texts> <1..4> <out.jpg>"""
import sys; D, K, OUT = sys.argv[1:4]; sys.argv = ["story.py"]
from story import *
import unit as UN; from islands import *
_t = {}
def TX(n, h):
    if (n, h) not in _t: a = cv2.imread(f"{D}/{n}.png", -1).astype(F) / 255; a[..., :3] *= a[..., 3:]; ys, xs = np.where(a[..., 3] > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0]; _t[n, h] = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
    return _t[n, h]
U = UN.Unit(M, TX, 0, [UN.mushaf, UN.polished, UN.balance, UN.refuge, UN.firstdoor]); o = np.zeros((H, W, 3), F)
def tag(n, x, y, h): im = TX(n, h); put_e(o, x, y, im.shape[1] * .62, h * .95, DARK, .40); WO.put(o, im.astype(F), x - im.shape[1] / 2, y - h / 2)
if K == "1": U.draw(o, (0, -40, .70), 5., -1); tag("t", 960, 985, 92)
if K == "2": U.draw(o, (U.pos[1][0] - 60, U.pos[1][1] - 60, 1.25), 5., 1.); tag("l2", 1420, 930, 100)
if K == "3": U.draw(o, (U.pos[2][0], U.pos[2][1] - 60, 1.25), 5., 2.); tag("l3", 1510, 330, 100)
if K == "5": U.draw(o, (U.pos[0][0] - 90, U.pos[0][1] - 90, 1.3), 5., 0.); tag("l1", 560, 520, 100)
if K == "4": U.draw(o, (0, -40, .70), 5., 4.); tag("n5", 960, 985, 92)
cv2.imwrite(OUT, np.uint8(np.clip(o, 0, 1) * 255), [1, 92])
