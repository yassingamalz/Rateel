"""Short C, «at-Tawba in your khatma»: the boat of the basmala does not land there; it goes to every other sura.  tawba.py still <seconds...> | film"""
import sys; import fatiha as E; from fatiha import *
E.DUR = 23.4; Q = 8.4; G = 13.4; R0 = 18.55; WORD = [(.27, .90), (.90, 1.62), (1.62, 2.68), (2.68, 4.14)]
E.VO = [(.05, "orus-h1-n.wav", 0, 5.9), (Q, "orus-h2-n.wav", 0, 4.7), (G, "orus-h3-n.wav", 0, 4.97), (R0, "husary-001001.mp3", .2, 4.35)]; E.TOUCH = [(Q + 2.95, "chime", .5)]
def world():
    if "world" not in C:
        a, b = isl("slab", .85, 535, .67, -110), isl("tawba", 1.32, 540, .6, -95); o = np.tile(BG, (H, WW, 1)).astype(F); e = np.ones(W, F); e[:40] = np.linspace(0, 1, 40); e[-40:] = np.linspace(1, 0, 40); e = e[None, :, None]; o[:, :W] = o[:, :W] * (1 - e) + a * e; o[:, -W:] = o[:, -W:] * (1 - e) + b * e; C["world"] = o
    return C["world"]
def boat():
    if "boat" not in C:
        rgba = lambda n: cv2.imread(f"{B}/img/{n}.png", -1).astype(F) / 255; o = np.zeros((640, 1000, 4), F)
        def lay(i, x, y): i = i.copy(); i[..., :3] *= i[..., 3:]; h, w = i.shape[:2]; q = o[y:y + h, x:x + w]; q[:] = q * (1 - i[..., 3:]) + i
        lay(rgba("hull"), 0, 0); lay(rgba("sail"), 202, 82); t = cv2.imread(f"{B}/txt/bs.png", -1).astype(F) / 255; lay(t[300:500, 400:800], 505 - 200, 240 - 100); C["boat"] = o; C["boat2"] = cv2.resize(o, (500, 320), interpolation=cv2.INTER_AREA)
    return C["boat2"]
def frame(t):
    c = RX * (1 - io((t - 13.0) / 1.3)); y, x = np.float32(np.mgrid[0:H, 0:W]); o = cv2.remap(world(), x + F(c), y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o = waves(o, t, c); go = io((t - 8.9) / 6.0); bx = RX + 540 - RX * go - c; yw = 1650 + 80 * go; w = 560 - 230 * go; s = w / 955 * 2; b = boat()
    if -400 < bx < W + 400:
        g = o.copy(); [cv2.ellipse(g, (int(bx), int(yw)), (int(w * (.44 + .05 * j)), int(w * (.05 + .02 * j))), 0, 0, 360, (.60, .72, .55), 3, cv2.LINE_AA) for j in range(3)]; o = o + (g - o) * .28
        M = cv2.getRotationMatrix2D((256, 286), 1.3 * math.sin(t * 1.4), s); M[:, 2] += (bx - 256, yw + 4 * math.sin(t * 1.7) - 286); i = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_AREA if s < .75 else cv2.INTER_LINEAR); o = o * (1 - i[..., 3:]) + i[..., :3]
    for j in range(3):   # three seconds to answer: three lights go out
        k = ez((t - 5.7) / .2) * (1 - ez((t - 6.4 - j * .65) / .2)); disc(o, 540 + 60 - j * 60, 755, 14, (.84, .95, 1.), k); disc(o, 540 + 60 - j * 60, 755, 14, (.36, .42, .16), ez((t - 5.7) / .2) * (1 - ez((t - 8.2) / .2)) * (1 - k))
    if c < W:
        xx = np.arange(1200)
        for n, yy, i0, s_ in (("b1", 945, 0, .92), ("b2", 1112, 2, .92)):
            e = P3[n]["ends"][0] + 8; m0 = F(np.clip((xx - e) / 6 + .5, 0, 1)); put(o, n, 540 - c, yy, 1, s_)
            for i, m in ((i0, m0), (i0 + 1, 1 - m0)): rc = t - R0 + .2; q = ez((rc - WORD[i][0] + .05) / .16) * (1 - ez((rc - (WORD[i + 1][0] if i < 3 else 4.5)) / .25)); put(o, n + "a", 540 - c, yy, q, s_, m)
    title(o, "c1", 400, t, -1, 4.35); title(o, "c2", 595, t, -1, 4.35); title(o, "c3", 400, t, 4.4, 8.35); title(o, "c4", 585, t, 4.9, 8.35); title(o, "l", 500, t, Q + .05, Q + 1.25); title(o, "ca", 400, t, Q + 1.25, 13.1); title(o, "cb", 590, t, Q + 2.9, 13.1); title(o, "cc", 400, t, G + .5); title(o, "cd", 590, t, G + 2.8); return done(o)
E.frame = frame; E.world = world
if __name__ == "__main__": E.stills(list(map(float, sys.argv[2:])), "sC") if sys.argv[1] == "still" else E.film("tawba")
