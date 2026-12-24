"""The introduction, whole. film.py times | still 12 30.5 .. | render <k> <n> [parts] | assemble [parts]      (film.sh does it all)"""
import sys; A_ = sys.argv[1:]; sys.argv = ["story.py"]
from story import *
import subprocess, re
ez = WO.ez; cl = lambda x: min(1., max(0., x)); mix = lambda a, b, e: tuple(x * (1 - e) + y * e for x, y in zip(a, b))
AL = json.load(open("align.json")); bare = lambda w: re.sub("[\u064b-\u0652]", "", w)
# ---- the clock
R0, RA, RB = 1.7, 2.0, 7.3; T0 = {}; AU = [(R0, "audio/husary-073004.mp3", "voice", (RA, RB))]
def nar(s, t): T0[s] = t; AU.append((t, f"audio/orus-{s}-n.wav", "voice", None)); return t + AL[f"orus-{s}-n"]["dur"]
GAP, CUT = 2.0, 4.12   # s05: a rest after «نبدأ», so that the names of the islands can be read
def at(s, w): x = next(a for v, a, b in AL[f"orus-{s}-n"]["words"] if bare(v) == w); return T0[s] + x + (GAP if s == "s05" and x > CUT else 0)
e2 = nar("s02", R0 + RB - RA + 2.0); LAND = at("s02", "صحيحة")
nar("s03", e2 + .9); a1 = T0["s03"] + .3; a2 = a1 + 2.3; a3 = a2 + 2.3; a4 = a3 + 2.3
nar("s04", a4 + 1.7); a5 = T0["s04"] + 1.0; a6 = at("s04", "نمد"); a7 = a6 + 2.9; a8 = a7 + 2.2
nar("s05", a8 + 1.5); AU[-1:] = [(T0["s05"], "audio/orus-s05-n.wav", "voice", (0, CUT)), (T0["s05"] + CUT + GAP, "audio/orus-s05-n.wav", "voice", (CUT, AL["orus-s05-n"]["dur"]))]; a9 = at("s05", "نقف") - .2; a10 = at("s05", "نبدأ") + .3; a11 = at("s05", "المصحف"); a12 = at("s05", "الحفظ") + .1
e6 = nar("s06", a12 + 3.2); B0, B1 = T0["s06"] - .5, e6 + .5
e7 = nar("s07", e6 + 1.6); e8 = nar("s08", e7 + 1.3); GO = T0["s08"] - 1.2; TOTAL = e8 + 4.0
ARR = {0: LAND, 1: a1, 2: a2, 3: a3, 4: a4, 5: a5, 6: a6, 7: a7, 8: a8, 9: a9, 10: a10, 11: a11, 12: a12}; HOP = 1.55
AU += [(max(0, k * 38.), "audio/night.wav", ".7", (0, min(40, TOTAL - k * 38.))) for k in range(int(TOTAL // 38) + 1)] + [(k * 38., "audio/water.wav", ".45", (0, min(40, TOTAL - k * 38.))) for k in range(int(TOTAL // 38) + 1)]
AU += [(ARR[i] - .25, "audio/chime.wav", ".30", None) for i in range(13)] + [(ARR[i] - HOP + .1, "audio/swish.wav", ".55", None) for i in range(1, 13)] + [(t, "audio/swish.wav", ".8", None) for t in (R0 + RB - RA + .4, B0, GO)] + [(at("s02", "هنا"), "audio/swish.wav", ".5", None), (e8 + .1, "audio/chime.wav", ".5", None)] + [(at("s06", w), "audio/chime.wav", ".22", None) for w in ("صورة", "وآيات", "وأسئلة")]
# ---- the camera
ALL = (2550, 1410, .355); CAM = [(-1, .1, on(0, .55, -900, -900)), (R0 + RB - RA + .3, 2.6, on(0, .95, -420, -330)), (ARR[1] - HOP, HOP + .2, on(1, 1.0))]
CAM += [(ARR[i] - HOP, HOP + .2, on(i, 1.0 if i in (2, 3, 5) else 1.08, 0, 40 if i < 12 else -30)) for i in range(2, 13)] + [(B0 - 1.6, 3., ALL), (GO, 2.6, on(0, 1.0, 0, 45))]
def cam(t):
    c = CAM[0][2]
    for t0, d, q in CAM[1:]:
        e = ez((t - t0) / d)
        if e > 0: z = math.exp(math.log(c[2]) * (1 - e) + math.log(q[2]) * e); w = e if abs(z / c[2] - 1) < .2 and abs(q[2] / c[2] - 1) < .2 else (1 / z - 1 / c[2]) / (1 / q[2] - 1 / c[2]); c = (c[0] * (1 - w) + q[0] * w, c[1] * (1 - w) + q[1] * w, z)
    return c[0], c[1], c[2] * (1 + .008 * math.sin(t * .35))
def light(t):
    p = -.3 + .15 * ez((t - LAND + 1.4) / 1.) + .15 * cl((t - LAND + .35) / 1.1); p += .14 * ez((t - ARR[1] + HOP + .3) / .6)
    for i in range(1, 13): p += (1.0 if i < 12 else .98) * ez((t - ARR[i] + HOP) / (HOP + .1))
    return p
SEG = [("وَرَتِّلِ", 2.04, 3.7), ("ٱلۡقُرۡءَانَ", 3.8, 5.3), ("تَرۡتِيلًا", 5.35, 7.2)]
def verse(o, t, a):
    if a < .01: return
    s = T("v"); h, w = s.shape[:2]; x0 = 960 - w / 2; m = np.exp(-((WO.X[None] - 960) / (w * .62)) ** 2 - ((WO.Y - 560) / h) ** 2)[..., None] * .3 * a; o[:] = o * (1 - m) + I.SEA1 * .5 * m
    cum = [0, *VW]; x = np.arange(w, dtype=F); k = np.zeros(w, F); f = t - R0 + RA
    for (wd, b, e), r0, r1 in zip(SEG, cum, cum[1:]): q = cl((f - b) / (e - b)); edge = w - (r0 + (r1 - r0) * q) * w; k = np.maximum(k, np.clip((x - edge) / 40 + .5, 0, 1) * (x < w - r0 * w + 1) * (f > b))
    al = s[..., 3:] * a * ez((t - .7 - (w - x)[None, :, None] / w * .9) / .8) if False else s[..., 3:] * a * np.clip((t - .5 - (w - x)[None, :, None] / w * .9) / .5, 0, 1); c = CREAM * (1 - k[None, :, None]) * (.62) + GOLD * k[None, :, None]; WO.put(o, np.dstack([al * c, al]).astype(F), x0, 560 - h / 2)
def words_width():   # where the three words end, from the columns without ink (right to left)
    a = T("v")[..., 3].max(0) > .3; w = len(a); g = []; i = 0
    while i < w:
        if not a[i]:
            j = i
            while j < w and not a[j]: j += 1
            if 0 < i and j < w: g.append((j - i, (i + j) / 2))
            i = j
        else: i += 1
    g = sorted(sorted(g)[-2:], key=lambda q: -q[1]); return [1 - q[1] / w for q in g] + [1.]
VW = words_width()
def frame(t):
    c, p = cam(t), light(t); X = lambda x: 960 + (x - c[0]) * c[2]; Yy = lambda y: 540 + (y - c[1]) * c[2]
    n = at("s04", "تختفي"); M.fx = {5: (1 - .9 * ez((t - n) / .6) * (1 - ez((t - a7 - 1) / .5)), 1.), 6: (1., 1 + .42 * ez((t - a6 - .2) / 1.4))}
    M.draw(o, c, t + 3, p); d = 1 - ez((t - R0 - RB + RA - .4) / 2.)
    if d > .01: b = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .3 + 3 * d), (W, H)); q = min(1, d * 4); o[:] = (b * q + o * (1 - q)) * (1 - .60 * d)
    m1 = ez((t - .4) / 1.2) * (1 - ez((t - R0 - RB + RA - .3) / 1.2))
    if m1 > .01: glow(o, 960, 215, 420, GOLD, .25 * m1); e = lambda x, y, r_: np.clip(r_ - np.hypot(WO.X[None] - x, WO.Y - y) + .5, 0, 1); m = (e(960, 215, 96) * (1 - e(1000, 193, 82)))[..., None] * m1; o[:] = o * (1 - m) + GOLD * m; al = m1 * ez((t - 1.6) / .8); al > .01 and text(o, "ref", 960, 760, None, al, 0)
    verse(o, t, 1 - ez((t - R0 - RB + RA - .3) / .9))
    # the name, and the thread that leaves it
    nx, ny = POS[0][0] - 420 + (470 - 960) / .95, POS[0][1] - 330 + (520 - 540) / .95; q = ez((t - R0 - RB + RA - .5) / 1.) * (1 - ez((t - ARR[1] + HOP) / .8))
    if q > .01: M.name(o, "name", X(nx), Yy(ny) , t, 330, q, GOLD)
    u0, u1 = at("s02", "هنا"), LAND; f = cl((t - u0) / (u1 - u0)); k = (1 - ez((t - LAND - .3) / 1.))
    if f > 0 and k > .01:
        f = f * f * (3 - 2 * f); u = np.linspace(0, f, max(2, int(140 * f))); l = np.stack([600 + 758 * u, 400 + 10 * u - 230 * np.sin(np.pi * u) + 26 * np.sin(u * 14 - t * 1.2) * (1 - u) * u * 4], 1); z = c[2] / .95; cx, cy = POS[0][0] - 420, POS[0][1] - 330; l = np.stack([X(cx + (l[:, 0] - 960) / .95), Yy(cy + (l[:, 1] - 540) / .95)], 1); line_(o, l, GOLD, 18, .2 * k); line_(o, l, CREAM * .4 + GOLD * .6, 5, .95 * k); glow(o, *l[-1], 90 + 160 * ez((t - LAND + .2) / .6), CREAM, .9 * k)
    for i in range(1, 13):   # the names of the islands
        t1 = ARR[i + 1] - HOP + .4 if i < 12 else B0 - 1.4; a = ez((t - ARR[i] + .5) / .5) * (1 - ez((t - t1) / .45))
        if a > .01: M.name(o, f"n{i}", X(POS[i][0]) - (350 if i in (4, 9) else 0), Yy(POS[i][1] + 40 + 425 / 1.08) + 34 * (1 - ez((t - ARR[i] + .5) / .7)) - (30 if i == 12 else 0), t, 130 if i != 10 else 124, a)
    k = ez((t - B0) / 1.) * (1 - ez((t - B1) / 1.))
    if k > .01:   # what there is in a lesson
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .3 + 2 * k), (W, H)); q = min(1, k * 4); o[:] = (b * q + o * (1 - q)) * (1 - .58 * k)
        for j, (x, lb, w) in enumerate(((1500, "w1", "صورة"), (960, "w2", "وآيات"), (420, "w3", "وأسئلة"))):
            s0 = at("s06", w); a = ez((t - s0 + .35) / .7) * (1 - ez((t - B1) / .8))
            if a < .01: continue
            g = o.copy(); dy = 40 * (1 - a); arch(g, x, 470 + dy, 400, 640); text(g, lb, x, 910 + dy, None, 1, 0)
            if j != 1: s = I.flat(T("i5" if j == 0 else "q", 300 if j == 0 else 330), GOLD); WO.put(g, s, x - s.shape[1] / 2, 480 + dy + 6 * math.sin(t * 1.3 + j) - s.shape[0] / 2)
            else: glow(g, 890, 505 + dy, 190, GOLD, .30 + .06 * math.sin(t * 2)); WO.put(g, REC, 960 - REC.shape[1] / 2, 330 + dy)
            if j == 0:   # the noon with its ghunna, three threads
                for h in range(3): xx = np.linspace(x - 140, x + 140, 60); u = (xx - x) / 140; f = cl((t - s0 - .8) / 1.2); n_ = max(2, int(60 * f)); f > 0 and line_(g, np.stack([xx, 690 + dy + (h - 1) * 13 * np.sqrt(1 - u * u) + 7 * np.sin(u * 5 - t * 3.4 + h * .9)], 1)[::-1][:n_], GOLD, 4, .9)
            o[:] = o * (1 - a) + g * a
    g = ez((t - T0["s08"] + .3) / 1.)
    if g > .01: glow(o, X(POS[0][0]), Yy(POS[0][1] - 50), 330 + 260 * ez((t - e8) / 1.6), GOLD, (.4 + .25 * ez((t - e8) / 1.2)) * g); M.name(o, "go", 960, 1010 + 30 * (1 - g), t, 165, g, GOLD)
    k = min(1, t / .8) * (1 - ez((t - TOTAL + 1.3) / 1.2)); return np.uint8(np.clip((o + GR[int(t * 12) % 6]) * k, 0, 1) * 255)
REC = E.img("reciter"); REC = cv2.resize(REC, None, fx=430 / REC.shape[0], fy=430 / REC.shape[0], interpolation=3)
g_ = np.random.default_rng(5).normal(0, 1, (H, W)).astype(F); GR = [np.roll(g_, (i * 97, i * 53), (0, 1))[..., None] * .008 for i in range(6)]
if __name__ == "__main__":
    c = A_[0]; cv2.setNumThreads(1); os.makedirs("clips", exist_ok=True); os.makedirs("out", exist_ok=True); os.makedirs("stills", exist_ok=True)
    if c == "times": print({i: round(v, 1) for i, v in ARR.items()}, {k: round(v, 1) for k, v in T0.items()}, "arches", round(B0, 1), round(B1, 1), "go", round(GO, 1), "TOTAL", round(TOTAL, 1), VW)
    if c == "still":
        for t in map(float, A_[1:]): cv2.imwrite(f"stills/{t:06.2f}.jpg", cv2.resize(frame(t), (960, 540), interpolation=cv2.INTER_AREA), [1, 90])
    if c == "render":
        k, n, P = int(A_[1]), int(A_[2]), int(A_[3]) if len(A_) > 3 else 24; N = round(TOTAL * 25)
        for j in range(k, P, n):
            f = f"clips/c{j}.mp4"
            if os.path.exists(f): continue
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "25", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-threads", "1", "-pix_fmt", "yuv420p", "clips/tmp%d.mp4" % j], stdin=subprocess.PIPE)
            for q in range(N * j // P, N * (j + 1) // P): p.stdin.write(frame(q / 25).tobytes())
            p.stdin.close(); assert p.wait() == 0; os.replace("clips/tmp%d.mp4" % j, f); print("done", j, flush=True)
    if c == "assemble": E.AU, E.TOTAL = AU, TOTAL; E.assemble(int(A_[1]) if len(A_) > 1 else 24)
