"""Short A, «17 times a day»: 1080x1920, 30 fps, one continuous picture (no cuts): the island of the prayer rug, the camera goes left to the tablet, and comes back.
fatiha.py still <seconds...> | film.   LES = lessons folder of the branch `lessons` (emblem, small sounds)."""
import cv2, json, math, os, subprocess, sys, numpy as np
from multiprocessing import Pool
B = os.path.dirname(os.path.abspath(__file__)); LES = os.environ["LES"]; sys.path.insert(0, LES + "/engine"); F = np.float32; W, H, FPS = 1080, 1920, 30; DUR = 25.6; GAP = 300; WW = 2 * W + GAP; BG = F([62, 73, 3]) / 255
ez = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., x))); io = lambda x: (lambda u: u ** 3 * (u * (6 * u - 15) + 10))(min(1., max(0., x))); P3 = {**json.load(open(B + "/txt/pos.json")), **json.load(open(B + "/txt/pos2.json"))}; C = {}
def back(x): u = min(1., max(0., x)) - 1; return 1 + 2.2 * u ** 3 + 1.2 * u ** 2   # arrives with a very small bounce
# ---- times. R0 = second in which the file of al-Husary begins; his words from quran.com (recitation 6), seen on the spectrogram
R0 = 5.75; WORD = [(.35, 1.31), (1.32, 2.21), (2.22, 3.51), (3.52, 5.97)]
VO = [(.05, "orus-f1-n.wav", 0, 5.65), (R0, "husary-001005.mp3", .2, 6.35), (12.35, "orus-f2-n.wav", 0, 4.25), (16.75, "orus-f3-n.wav", 0, 4.35), (21.2, "orus-f5-n.wav", 0, 3.6)]
SGN = 12.75; MEAN = 15.2; SH = 17.15; TWO = 18.65; ONE = 19.75; ASK = 21.25; NUM = 23.6
TOUCH = [(SGN + .1, "chime", .55), (ONE + .26, "chime", .55)]   # small sounds, never on the Qur'an
def isl(n, s, cx, cy=.68, dy=0):
    i = cv2.resize(cv2.imread(f"{B}/img/{n}.png"), (W, H), interpolation=cv2.INTER_CUBIC).astype(F); i = cv2.warpAffine(i, F([[s, 0, 540 - s * cx], [0, s, cy * H * (1 - s) + (30 if n == 'rug' else dy)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); bg = np.median(i[:300].reshape(-1, 3), 0); lim = 690 if n == "mirror" else 785; d = np.abs(i[:lim] - bg).max(2)
    m = cv2.dilate(np.uint8(d > 14) * 255, np.ones((9, 9))); q = i.clip(0, 255).astype(np.uint8); q[:lim] = cv2.inpaint(q[:lim], m, 5, cv2.INPAINT_TELEA); return (q.astype(F) / 255 - bg / 255 + BG).clip(0, 1)   # the painted waves behind the words go away
def world():
    if "world" not in C:
        a, b = isl("slab", 1.02, 535, .67), isl("rug", 1.16, 540); o = np.tile(BG, (H, WW, 1)).astype(F); e = np.ones(W, F); e[:40] = np.linspace(0, 1, 40); e[-40:] = np.linspace(1, 0, 40); e = e[None, :, None]
        o[:, :W] = o[:, :W] * (1 - e) + a * e; o[:, -W:] = o[:, -W:] * (1 - e) + b * e; C["world"] = o
    return C["world"]
RX = W + GAP
def cam(t): return RX * (1 - io((t - 5.0) / 1.05) + io((t - 20.75) / 1.0))
YY, XX = np.mgrid[0:H, 0:W].astype(F)
CYP = [(RX + 238, 1405, 420), (RX + 838, 1405, 420), (122, 1370, 400)]   # foot x, foot y, height of the cypresses
def spr(n):
    if n not in C:
        i = cv2.imread(f"{B}/txt/{n}.png", -1).astype(F) / 255; a = i[..., 3:]; c = i[..., :3] * a
        if n in ("w", "wa", "wm", "wg"):   # the shadda alone: the free piece that stands over the ya
            k, L, st, _ = cv2.connectedComponentsWithStats(np.uint8(a[..., 0] > .3)); x0, x1, y0, y1 = P3[n]["ink"]; ok = [j for j in range(1, k) if .0105 < st[j][4] / 390 ** 2 < .0135 and st[j][0] > x0 + (x1 - x0) * .5 and y0 + (y1 - y0) * .1 < st[j][1] < y0 + (y1 - y0) * .4]; assert len(ok) == 1, st
            m = F(cv2.dilate(np.uint8(L == ok[0]), np.ones((5, 5))))[..., None]; C["sh"] = [st[ok[0]][0] + st[ok[0]][2] / 2 - 600, st[ok[0]][1] + st[ok[0]][3] / 2 - 400]
            if n in ("wa", "wg"): a, c = a * m, c * m
        if n in ("t2", "t5", "t7", "f2", "x2", "d", "x6", "c2", "c4", "l", "cb", "cd"): g = cv2.GaussianBlur(a[..., 0], (0, 0), 11)[..., None] * .3 * (1 - a); c = c + F([.30, .77, 1.]) * g; a = a + g * .8
        C[n] = np.dstack([c, a])
    return C[n]
def put(o, n, x, y, k=1., s=1., mask=None):
    if k <= .004 or s <= .02: return
    i = spr(n); i = i if mask is None else i * mask[None, :, None]; w = cv2.warpAffine(i, F([[s, 0, x - 600 * s], [0, s, y - 400 * s]]), (W, H), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR); ys = slice(max(0, int(y - 400 * s)), min(H, int(y + 400 * s) + 1)); w = w[ys] * k; o[ys] = o[ys] * (1 - w[..., 3:]) + w[..., :3]
def small(o, n, x, y, k, s):   # clean when much smaller
    key = (n, "s"); C.setdefault(key, cv2.resize(spr(n), (600, 400), interpolation=cv2.INTER_AREA)); i = C[key]; w = cv2.warpAffine(i, F([[2 * s, 0, x - 600 * s], [0, 2 * s, y - 400 * s]]), (W, H), flags=cv2.INTER_LINEAR) * k; o[:] = o * (1 - w[..., 3:]) + w[..., :3]
def title(o, n, y, t, a, b=99): k = ez((t - a) / .3) * (1 - ez((t - b + .25) / .25)); put(o, n, 540, y + (1 - ez((t - a) / .35)) * 24, k)
def disc(o, x, y, r, col, k):
    if k <= .01: return
    x0, y0 = int(x - r - 3), int(y - r - 3); n = int(2 * r + 7)
    if x0 < 0 or x0 + n > W: return
    q = o[y0:y0 + n, x0:x0 + n]; a = np.clip(r + .5 - np.hypot(XX[y0:y0 + n, x0:x0 + n] - x, YY[y0:y0 + n, x0:x0 + n] - y), 0, 1)[..., None] * k; q[:] = q * (1 - a) + F(col) * a
def beads(o, t, dx):
    """seventeen, as in the five prayers: 2 4 4 3 4, from the right; one lights after the other while the number is said"""
    x, i = 540 + (16 * 38 + 4 * 34) / 2, 0
    for g in (2, 4, 4, 3, 4):
        for _ in range(g):
            a = .35 + i * .27; k = ez((t - a) / .18); p = math.sin(math.pi * min(1, max(0, (t - a) / .4))); out = 1 - ez((t - 20.5) / .1) if t > 10 else 1; disc(o, x + dx, 785, 11, (.36, .42, .16), .9 * out); disc(o, x + dx, 785, 11 + 3 * p, (.84, .95, 1.), k * out); x -= 38; i += 1
        x -= 34
def waves(o, t, c):
    for j in range(9):   # few thin waves, as on the covers; none near the words
        x = (j * 521 + t * 9 * (1 + j % 2)) % (WW + 200) - 100 - c; y = (150, 1755, 235, 1690, 95, 1815, 200, 1720, 1770)[j]; l = 34 + 8 * (j % 3)
        if (-60 < x < W + 60) and not (y < 280 and 420 < x < 660): p = np.linspace(-l, l, 24); q = o.copy(); cv2.polylines(q, [np.int32(np.stack([x + p, y - 5 * np.cos(p / l * 3) + 2 * math.sin(t + j)], 1) * 16)], False, (.55, .60, .33), 2, cv2.LINE_AA, 4); o = o + (q - o) * .55
    return o
def frame(t):
    c = cam(t); wx = XX + F(c); dx = np.zeros((H, W), F)
    for j, (x, y, h) in enumerate(CYP):   # the cypresses move a little in the air
        if -150 < x - c < W + 150: u = np.clip((y - YY) / h, 0, 1.15); dx += np.exp(-((XX - (x - c)) / 52) ** 4) * u ** 2 * (YY < y) * np.clip((1.15 - u) / .1, 0, 1) * 7 * math.sin(t * 1.5 + j * 1.3)
    o = cv2.remap(world(), wx + dx, YY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    o = waves(o, t, c)
    R, L = RX - c, -c   # where the two islands stand now
    if t < 5.9: beads(o, t, R)
    # the tablet
    if -W < L < W:
        up = ez((t - 12.05) / .55); v = 1 - ez((t - 11.8) / .27); rec = t - R0 + .2; x = np.arange(1200)
        if t < 12.08:
            for n, y, i0 in (("v1", 1018, 0), ("v2", 1210, 2)):
                e = P3[n]["ends"][0]; e += 8; m0 = F(np.clip((x - e) / 6 + .5, 0, 1)); show = v if n == "v2" else None
                for i, m in ((i0, m0), (i0 + 1, 1 - m0)):
                    put(o, n, 540 + L, y, 1. if i == 0 and t < 12.05 else 0. if i == 0 else v, 1., m); a, b = WORD[i]; q = ez((rec - a + .05) / .16) * (1 - .0 * ez((rec - b) / .3)); q *= 1 - ez((rec - WORD[min(3, i + 1)][0]) / .25) if i < 3 else 1 - ez((rec - 6.05) / .3)
                    put(o, n + "a", 540 + L, y, q * v, 1., m)
        if 12.05 < t < 17.6:   # the word leaves the line and comes near
            e = P3["v1"]["ends"][0] + 8; cx0 = 540 + ((e + P3["v1"]["ink"][1]) / 2 - 600); s = (150 + 240 * up) / 390; X, Y = cx0 + (540 - cx0) * up + L, 1012 + (1100 - 1012) * up; k = 1 - ez((t - 17.2) / .3); f = small if s < .75 else (lambda o, n, x, y, k, s: put(o, n, x, y, k, s))
            f(o, "w", X, Y, k, s); q = ez((t - SGN) / .22); spr("wa"); f(o, "wa", X, Y, q * k, s)
            if q > 0:   # a ring opens round the sign, once
                r = (t - SGN) / .9
                if 0 < r < 1: g = o.copy(); cv2.circle(g, (int((X + C["sh"][0] * s) * 16), int((Y + C["sh"][1] * s) * 16)), int((46 + 60 * ez(r)) * 16), (.10, .45, .72), 5, cv2.LINE_AA, 4); o = o + (g - o) * (1 - r) * .8
        if t > 17.3:   # one letter opens into two and closes again
            n = ez((t - 17.35) / .3); d = back((t - TWO) / .45) if t < ONE else 1 - ez((t - ONE) / .4); one = t < TWO or t >= ONE + .26; p = .06 * math.sin(math.pi * min(1, max(0, (t - ONE - .26) / .4)))
            if one: put(o, "ya", 540 + L, 1110, n, 1 + p)
            else: put(o, "y1", 540 + 170 * d + L, 1110, 1, .82 + .18 * (1 - d)); put(o, "y2", 540 - 170 * d + L, 1110, 1, .82 + .18 * (1 - d))
    title(o, "t1", 396, t, -1, 5.1); title(o, "t2", 614, t, -1, 5.1)
    title(o, "t3", 500, t, 5.45, 11.95); title(o, "t4", 410, t, SGN - .1, 17.05); title(o, "t5", 600, t, MEAN, 17.05); title(o, "t6", 396, t, SH, 20.85); title(o, "t7", 612, t, TWO - .05, 20.85); title(o, "f1", 410, t, ASK); title(o, "f2", 600, t, NUM)
    if t > 21.7: k = ez((t - 21.9) / .35); small(o, "wm", 540 + R, 1185, k, .40); small(o, "wg", 540 + R, 1185, k * ez((t - NUM) / .3), .40)
    if t > NUM:   # the same ring as on the tablet: this is what to listen for
        spr("wg"); r = ((t - NUM) % 1.0) / .9
        if r < 1: g = o.copy(); cv2.circle(g, (int((540 + R + C["sh"][0] * .4) * 16), int((1185 + C["sh"][1] * .4) * 16)), int((22 + 26 * ez(r)) * 16), (.12, .69, 1.), 4, cv2.LINE_AA, 4); o = o + (g - o) * (1 - r) * .9
    return done(o)
def done(o):
    """the emblem, always in the same place"""
    if "em" not in C: e = cv2.imread(LES + "/U0.L0-intro/emblem.webp", -1); ys, xs = np.where(e[..., 3] > 25); e = e[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(F) / 255; e[..., :3] *= e[..., 3:]; C["em"] = cv2.resize(e, (124, 124 * e.shape[0] // e.shape[1]), interpolation=cv2.INTER_AREA)
    e = C["em"]; q = o[150:150 + e.shape[0], 478:602]; q[:] = q * (1 - e[..., 3:]) + e[..., :3]; return np.uint8(o.clip(0, 1) * 255 + .5)
def part(a):
    i, N = a; cv2.setNumThreads(1); T = int(DUR * FPS); p = subprocess.Popen(f"ffmpeg -nostdin -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 out/{i:02d}.mp4".split(), stdin=subprocess.PIPE)
    for f in range(T * i // N, T * (i + 1) // N): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def rd(f, a=0, b=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, *(["-af", "afftdn=nr=10:nf=-50,lowpass=f=9000:p=2"] if "husary" in f else []), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, F)[int(a * 48000):b and int(b * 48000)].copy()
def audio():
    """voice and recitation only: no bed. Between the words, true silence"""
    N = int(DUR * 48000); v = np.zeros(N, F); ac = lambda x: np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
    for t, f, a, b in VO:
        x = rd("audio/" + f, a, b); x *= .125 / ac(x); e = np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same")); g = F(e > (.0035 if "husary" in f else .0012)); g = np.convolve(np.maximum.reduce([np.roll(g, k) for k in range(-12000, 12001, 480)]), np.ones(2400) / 2400, "same"); x = x * F(np.clip(g, 0, 1)); x[:960] *= np.linspace(0, 1, 960); n = 14400 if "husary" in f else 2400; x[-n:] *= np.linspace(1, 0, n); i = int(t * 48000); x = x[:N - i]; v[i:i + len(x)] += x
    for t, f, k in TOUCH:
        x = rd(LES + ("/engine/audio/chime.wav" if f == "chime" else f"/engine/audio/sfx/{f}.wav")); x *= .125 * k * .5 / (np.sqrt(np.mean(x[np.abs(x) > .1 * np.abs(x).max()] ** 2)) + 1e-9); x[-4800:] *= np.linspace(1, 0, 4800); i = int(t * 48000); x = x[:N - i]; v[i:i + len(x)] += x
    subprocess.run("ffmpeg -nostdin -y -loglevel error -f f32le -ar 48000 -ac 1 -i - -c:a pcm_f32le out/m.wav".split(), input=v.tobytes(), check=True)
    I = float([l for l in subprocess.run("ffmpeg -nostdin -i out/m.wav -af ebur128 -f null -".split(), stderr=subprocess.PIPE, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1]); subprocess.run(f"ffmpeg -nostdin -y -loglevel error -i out/m.wav -af volume={-15 - I:.2f}dB,alimiter=limit=.82:level=0 -ac 2 out/a.wav".split(), check=True)
def film(name):
    os.makedirs("out", exist_ok=True); audio(); K = 16
    with Pool(4) as p: p.map(part, [(i, K) for i in range(K)], 1)
    open("out/l.txt", "w").write("".join(f"file {i:02d}.mp4\n" for i in range(K))); subprocess.run(f"ffmpeg -nostdin -y -loglevel error -f concat -i out/l.txt -i out/a.wav -c:v copy -c:a aac -aac_coder twoloop -b:a 256k -shortest -movflags +faststart out/{name}.mp4".split(), check=True)
    subprocess.run([sys.executable, LES + "/tools/burst.py", f"out/{name}.mp4"], check=True)   # no burst of noise in the finished film
def stills(ts, name):
    os.makedirs("out", exist_ok=True)
    with Pool(4) as p: r = p.map(frame, ts, 1)
    cv2.imwrite(f"out/{name}.jpg", np.hstack([cv2.resize(i, (270, 480), interpolation=cv2.INTER_AREA) for i in r]))
if __name__ == "__main__":
    if sys.argv[1] == "still": stills(list(map(float, sys.argv[2:])), "still")
    else: film("fatiha")
