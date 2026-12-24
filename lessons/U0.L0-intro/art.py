"""The story of the introduction with the painted objects: ART=1 PYTHONPATH=../engine python art.py 1..10  -> story2/"""
import sys; A = [int(a) for a in sys.argv[1:]]; sys.argv = ["story.py"]
from story import *
from painted import pic
def shot(n):
    if n == 1: M.act[0] = 9.; M.open[1] = .45; M.draw(o, (3750, 2430, .74), 2, .95); M.open.clear()
    if n == 2: M.draw(o, on(1, 1.05), 2, 1.3); nm("n1", 960, 985)
    if n == 3: M.act[2] = 5.; M.draw(o, on(2, 1.02, 0, -20), 2, 2.3); nm("n2", 960, 1005)
    if n == 4: M.draw(o, on(4, 1.2), 2, 4.3); nm("n4", 560, 1000)
    if n == 5: M.draw(o, on(6, .84, 520, 50), 2, 7.3); nm("n6", 540, 945, 120); nm("n7", 1390, 945, 120)
    if n == 6: M.act[9] = 1.7; M.draw(o, on(9, 1.2), 2, 9.3); nm("n9", 560, 1000)
    if n == 7: M.draw(o, on(11, 1.15), 2, 11.4); nm("n11", 960, 985)
    if n == 8: M.draw(o, on(12, 1.0, 0, -10), 2, 12.4); nm("n12", 960, 1000)
    if n == 9:
        M.draw(o, (2550, 1420, .6), 2, 12.3); o[:] = cv2.GaussianBlur(o, (0, 0), 4) * .42; a = pic(E, "p_arch", (569, 41, 535, 855), 445); h = a.shape[0]
        for x, k in ((1500, "w1"), (960, "w2"), (420, "w3")): glow(o, x, 470, 460, GOLD, .22); m = np.zeros((H, W, 4), F); xx = np.linspace(-1, 1, 60); poly(m, np.vstack([[(x - 150, 118 + h * .92)], np.stack([x + 150 * xx, 118 + h * (.12 + .30 * np.abs(xx) ** 2.2)], 1), [(x + 150, 118 + h * .92)]]), I.hx("#0C3B2F")); o[:] = o * (1 - m[..., 3:]) + m[..., :3]; WO.put(o, a, x - a.shape[1] / 2, 118); text(o, k, x, 930, dark=0)
        for k, x, h_ in (("i5", 1500, 250), ("q", 420, 280)): a = I.flat(T(k, h_), GOLD); WO.put(o, a, x - a.shape[1] / 2, 520 - a.shape[0] / 2)
        r = E.img("reciter"); r = cv2.resize(r, None, fx=330 / r.shape[0], fy=330 / r.shape[0], interpolation=3); WO.put(o, r, 960 - r.shape[1] / 2, 445)
    if n == 10: M.leaps = [(1.5, 2560, 1995, -1, 1.), (1.4, 2050, 1060, 1, .95), (1.65, 3700, 2000, -1, 1.)]; M.draw(o, (2550, 1410, .355), 2, 12.3)
    cv2.imwrite(os.environ.get("OUT", "story2") + f"/{n:02d}.jpg", np.uint8(np.clip(o, 0, 1) * 255), [1, 90])
def isl(i): M.act[i] = 9.; M.draw(o, (POS[i][0], POS[i][1] - 40, 1.02 / POS[i][2]), 2, i + .4); cv2.imwrite(os.environ.get("OUT", "story2") + f"/i{i:02d}.jpg", cv2.resize(np.uint8(np.clip(o[:, 330:1590], 0, 1) * 255), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA), [1, 88])
for n in A: isl(n - 100) if n >= 100 else shot(n)
