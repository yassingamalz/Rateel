"""Two sketches for the inside of an island (the unit): sketch.py <folder of the texts> <a|b> <out.jpg>.  a = the way of lamps on the island; b = the small islands around it, each with the object of its lesson."""
import sys; D, K, OUT = sys.argv[1:4]; sys.argv = ["story.py"]
from story import *
from islands import *
import world as WO
def TX(n, h): a = cv2.imread(f"{D}/{n}.png", -1).astype(F) / 255; a[..., :3] *= a[..., 3:]; ys, xs = np.where(a[..., 3] > .2); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = h / a.shape[0]; return cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
o = np.zeros((H, W, 3), F); v = np.linspace(0, 1, H)[:, None, None]; o[:] = SEA0 * (1 - v) + SEA1 * v; r = np.random.default_rng(4); t = 5.; NOW = 3
for _ in range(90): x, y, w = r.uniform(0, W), r.uniform(0, H), r.uniform(14, 40); xx = np.linspace(-w, w, 9); line_(o, np.stack([x + xx, y + 4 * np.cos(xx / w * np.pi)], 1), FOAM, 2, .13)
def main_island(cx, cy, q):
    im = M.render(5, t, 1., 5. if K == "b" else 4.); put_e(o, cx, cy + DEEP * q, (RX + 16) * q, (RY + 12) * q, FOAM, .3); glow(o, cx, cy, 640 * q, GOLD, .22); WO.put(o, cv2.resize(im, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC).astype(F), cx - C * q, cy - GY * q)
def tag(n, x, y, h, a=1.): im = TX(n, h); put_e(o, x, y, im.shape[1] * .62, h * .9, DARK, .35); WO.put(o, (im * a).astype(F), x - im.shape[1] / 2, y - h / 2)
E_ = M.E
def obj(n, i, h, x, y, on, flip=False):
    a = WO.tint(E_, n, i, h, TOP, .02)
    if not on: g = a[..., :3] @ F((.2, .6, .2)); a = np.dstack([np.stack([g * .5, g * .6, g * .42], 2) + F((.13, .16, .05)) * a[..., 3:], a[..., 3:]])
    WO.put(o, a.astype(F), x - a.shape[1] / 2, y - a.shape[0])
if K == "b":
    P = [(960 + 770 * math.cos(math.radians(a)), 510 + 385 * math.sin(math.radians(a))) for a in np.linspace(62, 62 - 304, 12)]; OB = [("garden", 0, 150), None, ("hall", 0, 150), ("lake", 0, 66), ("city", 4, 130), ("city", 5, 120), ("garden", 4, 140), ("trees", 1, 130), ("lake", 1, 110), ("trees", 2, 150), ("city", 2, 150), ("city", 3, 120)]
    main_island(960, 500, .80)
    for j in range(11):
        a, b = np.array(P[j]), np.array(P[j + 1]); on = j < NOW
        for u in (.38, .5, .62): x, y = a * (1 - u) + b * u; put_e(o, x, y + 5, 13, 9, hx("#2C4438")); put_e(o, x, y, 13, 8, GOLD if on else STONE); on and glow(o, x, y, 42, GOLD, .35)
    for j in sorted(range(12), key=lambda k: P[k][1]):
        x, y = P[j]; on = j <= NOW; col = (TOP, TOPL, CLIFF) if on else (hx("#2E5F50"), hx("#376B59"), hx("#2A4A3E")); big = 1.22 if j == NOW else 1.; rx, ry = 112 * big, 58 * big
        if j == NOW: glow(o, x, y - 20, 260, GOLD, .55)
        put_e(o, x, y + 20, rx + 7, ry + 6, FOAM, .3); put_e(o, x, y + 18, rx * .96, ry * .95, col[2]); put_e(o, x, y, rx, ry, EDGE if on else col[1]); put_e(o, x, y, rx - 3, ry - 3, col[0]); put_e(o, x - 6, y - 5, rx * .84, ry * .8, col[1], .8)
        if j == 1: [line_(o, np.array([(x, y + 34), (x + d, y - 34 + abs(d) * .35)]), PATH if on else STONE, 9, .95) for d in (-70, -26, 26, 70)]
        else:
            if j == 3: put_e(o, x, y, rx * .7, ry * .62, CREAM); put_e(o, x, y + 1, rx * .66, ry * .56, hx("#2C9A90"))
            obj(OB[j][0], OB[j][1], int(OB[j][2] * big), x, y + (18 if j != 3 else 22), on)
    tag("l4", P[NOW][0] - 250, P[NOW][1] + 62, 62); tag("t", 960, 860, 84)
else:
    main_island(960, 640, 1.62); w = []
    for j in range(12): a = math.radians(100 + 330 * j / 11.); k = 1.; w.append((960 + 590 * math.cos(a), 655 + 318 * math.sin(a)))
    q = np.array([(960 + 590 * math.cos(math.radians(z)), 655 + 318 * math.sin(math.radians(z))) for z in np.linspace(100, 430, 160)]); line_(o, q + (0, 5), TOP * .6, 46, .5); line_(o, q, PATH, 34, .9); n = int(160 * NOW / 11); line_(o, q[:n], GOLD, 20, .6); line_(o, q[:n], CREAM * .5 + GOLD * .5, 8, 1)
    for j in sorted(range(12), key=lambda k: w[k][1]):
        x, y = w[j]; on = j <= NOW; put_e(o, x, y + 6, 46, 24, hx("#6E5232")); put_e(o, x, y - 2, 46, 24, GOLD if on else STONE); on and glow(o, x, y - 70, 190 if j == NOW else 120, GOLD, .6 if j == NOW else .4); obj("hall", j % 3, 150 if j == NOW else 118, x, y + 4, on)
    tag("l4", w[NOW][0] - 225, w[NOW][1] - 20, 66)
cv2.imwrite(OUT, np.uint8(np.clip(o, 0, 1) * 255), [1, 92])
