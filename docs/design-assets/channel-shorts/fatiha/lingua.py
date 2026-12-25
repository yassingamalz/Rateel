"""Short B, «where is your tongue?»: the mirror, with the painted head of the lessons.  lingua.py still <seconds...> | film"""
import sys; import fatiha as E; from fatiha import *; import organs as O, headpaint as P
E.DUR = 24.6; R0 = 4.2; A0 = .45; WORD = [(.60, 1.18), (1.19, 2.51), (2.52, 4.09), (4.10, 5.45)]
E.VO = [(.05, "orus-g1-n.wav", 0, 4.3), (R0, "husary-113001.mp3", A0, 5.95), (9.75, "orus-g2-n.wav", 0, 4.68), (14.6, "orus-g3-n.wav", 0, 4.93), (19.75, "orus-g4-n.wav", 0, 4.27)]; E.TOUCH = [(15.75, "chime", .5)]
O.T_["zay"] = [(15.4, -27), (22, -15), (14, -8.6), (6.6, -4.6), (9.4, -.6), (14, 4.6)] + list(O.T_["tha"][6:]); O.GAP["zay"] = 1.; O.POSES["zay"] = dict(O.POSES["tha"], jaw=2.0, tongue="zay")   # ز: the tip stays behind the teeth
KEYS = [(0, "rest", 1), (10.9, "zay", .8), (15.6, "tha", .7), (20.6, "rest", .6), (22.5, "tha", .7)]; SND = [(13.2, 14.3), (16.0, 19.2), (22.6, 24.2)]; CX, CY, RR = 540, 0, 0
def glass():
    if "mir" not in C:
        i = cv2.resize(cv2.imread(B + "/img/mirror.png"), (W, H), interpolation=cv2.INTER_CUBIC).astype(F); g = F((i[..., 2] > i[..., 1] + 45) & (i[..., 0] > i[..., 1] + 45)); a = isl("mirror", 1.1, 536, .66, -50); m = cv2.warpAffine(cv2.dilate(g, np.ones((5, 5))), F([[1.1, 0, 540 - 1.1 * 536], [0, 1.1, .66 * H * -.1 - 50]]), (W, H)); m = cv2.GaussianBlur(m, (0, 0), 1.); ys, xs = np.where(m > .5); C["mir"] = (a, m[..., None], (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, (xs.max() - xs.min()) / 2)
    return C["mir"]
def frame(t):
    a, m, cx, cy, r = glass(); y, x = np.float32(np.mgrid[0:H, 0:W]); u = np.clip((1478 - y) / 260, 0, 1.15); dx = np.exp(-((x - 184) / 46) ** 4) * u ** 2 * (y < 1478) * 6 * math.sin(t * 1.5) * np.clip((1.15 - u) / .1, 0, 1); o = cv2.remap(a, x + F(dx), y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o = waves(o, t, 0)
    z = .45 * io((t - 1.8) / 3.5) + .55 * io((t - 9.6) / 1.2) - .55 * io((t - 19.7) / 1.2); k = .69 * (1.5 / .69) ** z; n = int(2 * r) + 12; x0, y0 = int(cx) - n // 2, int(cy) - n // 2; foc = (985 + (835 - 985) * z, 480 - 40 * z); at = (n / 2 - 10 - 80 * z, n / 2 + 10 * z); p = O.act(KEYS, t, SND)
    hd = np.ones((n, n, 3), F) * BG * .95; hx, hy = at[0] + (P.TOOTH[0] - foc[0]) * k, at[1] + (P.TOOTH[1] - foc[1]) * k; tip = max(ez((t - 10.6) / .5) * (1 - ez((t - 14.4) / .3)), ez((t - 15.4) / .4) * (1 - ez((t - 19.6) / .3))); P.head(hd, hx, hy, P.S0 * k, p, t, lit=dict(tongue=.10 * tip))
    for q0, q1 in SND:
        if q0 - .5 < t < q1 + .4: [O.stream(hd, l, hx, hy, P.S0 * k, t, grow=O.at_folds(l, P.FOLD) * ez((t - q0 + .5) / .42) + (1.06 - O.at_folds(l, P.FOLD)) * ez((t - q0 + .02) / .2), voice=p["voice"], k=q * (1 - ez((t - q1) / .35)), fold=P.FOLD, amp=.5, wide=.8) for l, q in P.way(p) if q > .02]
    mm = m[y0:y0 + n, x0:x0 + n]; q = o[y0:y0 + n, x0:x0 + n]; q[:] = q * (1 - mm) + hd.clip(0, 1) * mm
    bad = ez((t - 11.0) / .3) * (1 - ez((t - 14.3) / .3)); good = ez((t - 15.7) / .3) * (1 - ez((t - 19.5) / .3))   # where to look: a ring round the tip
    for kk, col in ((bad, (.45, .54, .94)), (good, (.47, .85, 1.))):
        if kk > .01: X, Y = x0 + hx + (-4 + 14 * bad) * k * 2, y0 + hy + 22 * k; g = o.copy(); cv2.circle(g, (int(X * 16), int(Y * 16)), int((64 + 3 * math.sin(t * 4)) * 16), col, 6, cv2.LINE_AA, 4); o = o + (g - o) * kk * .9
    put(o, "x1", 540, 418, 1 - ez((t - 3.85) / .25), .84); title(o, "x2", 610, t, -1, 4.1); v = ez((t - 4.15) / .25) * (1 - ez((t - 9.4) / .25)); xx = np.arange(1200)
    if v > 0:
        ed = [1300] + [e + 9 for e in P3["q"]["ends"][:-1]] + [-100]; put(o, "q", 540, 520, v, .98)
        for i, (s0, s1) in enumerate(WORD): rc = t - R0 + A0; k_ = ez((rc - s0 + .05) / .16) * (1 - ez((rc - (WORD[i + 1][0] if i < 3 else 5.6)) / .25)); put(o, "qa", 540, 520, k_ * v, .98, F(np.clip((ed[i] - xx) / 6 + .5, 0, 1) * np.clip((xx - ed[i + 1]) / 6 + .5, 0, 1)))
    title(o, "x3", 400, t, 10.4, 14.45); title(o, "z", 590, t, 13.15, 14.45); title(o, "d", 400, t, 15.6, 19.6); title(o, "x4", 610, t, 17.05, 19.6); title(o, "x5", 410, t, 19.8); title(o, "x6", 600, t, 22.1); return done(o)
E.frame = frame
if __name__ == "__main__": E.stills(list(map(float, sys.argv[2:])), "sB") if sys.argv[1] == "still" else E.film("lingua")
