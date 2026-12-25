"""The three sample Shorts, 1080x1920, 30 fps.  shorts.py still <1|2|3> <seconds...> | film <1|2|3> | audio <1|2|3>
SRC = folder with sea, boatk, river, mirror, mushaf pictures; LES = lessons folder of the branch `lessons` (engine, emblem, beds)."""
import cv2, json, math, os, subprocess, sys, numpy as np
from multiprocessing import Pool
B = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ["SRC"]; LES = os.environ["LES"]; sys.path.insert(0, LES + "/engine")
F = np.float32; W, H, FPS = 1080, 1920, 30; cl = lambda x: min(1., max(0., x)); ez = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x))
P3 = json.load(open(B + "/txt/pos.json")); C = {}; YY, XX = np.mgrid[0:H, 0:W].astype(F)
DUR = {1: 15.2, 2: 17.8, 3: 16.4}
# (start in the film, file, from, to) of every sound that speaks
VO = {1: [(.05, "orus-a1-n.wav", 0, 3.5), (3.75, "husary-001001.mp3", .2, 4.3), (8.35, "orus-a2-n.wav", 0, 5.3)],
      2: [(.05, "orus-b1-n.wav", 0, 3.0), (3.3, "husary-001003.mp3", .2, 3.1), (6.6, "orus-b2-n.wav", 0, 6.7), (13.5, "husary-001003.mp3", .2, 3.1)],
      3: [(.05, "orus-c1-n.wav", 0, 3.1), (3.5, "orus-c2-n.wav", 0, 4.3), (8.0, "prova.wav", 2.95, 4.1), (9.35, "orus-c3-n.wav", 0, 4.3), (13.75, "prova.wav", 5.55, 6.9)]}
BED = {1: "water.wav", 2: "water.wav", 3: "night.wav"}
def img(n, a=False):
    if n not in C: C[n] = cv2.imread(n, cv2.IMREAD_UNCHANGED if a else 1).astype(F) / 255
    return C[n]
def tx(n):
    """a text with its soft warm light, premultiplied"""
    k = "t" + n
    if k not in C:
        i = img(B + "/txt/" + ("v3g" if n == "v3a" else n) + ".png", True)
        if n == "v3a":   # the small alif alone, a piece apart in the drawing (seed: its middle, at size 204)
            q = cv2.connectedComponents(np.uint8(i[..., 3] > .35))[1]; i = i * cv2.dilate(np.uint8(q == q[236, 688]), np.ones((3, 3)))[..., None]
        al = i[..., 3:]; pad = np.pad(al[..., 0], 0); g = cv2.GaussianBlur(pad, (0, 0), 16)[..., None] * (0 if n[0] == "e" else .55); col = i[..., :3] * al + F([.30, .77, 1.]) * g * (1 - al); C[k] = (col, np.maximum(al, 0) + g * (1 - al) * .55)
    return C[k]
def put(o, n, cy, k, rise=26, m=None):
    if k <= .004: return
    c, a = tx(n); y = int(round(cy - 250 + (1 - k) * rise)); y0, y1 = max(0, y), min(H, y + 500); c, a = c[y0 - y:y1 - y] * k, a[y0 - y:y1 - y] * k
    if m is not None: c, a = c * m[None, :, None], a * m[None, :, None]
    o[y0:y1] = o[y0:y1] * (1 - a) + c
sp = lambda t, a, b, i=.35, u=.3: ez((t - a) / i) * (1 - ez((t - b + u) / u))   # on from a, gone at b
def glow(o, x, y, r, k, c=(.25, .68, 1.)): o += np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (2 * r * r))[..., None] * F(c) * k * (1 - o)
def cam(o, z, cx, cy): return cv2.warpAffine(o, F([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def emblem(o):
    if "em" not in C:
        e = cv2.imread(LES + "/U0.L0-intro/emblem.webp", -1).astype(F) / 255; C["em"] = cv2.resize(e, (112, 116), interpolation=cv2.INTER_AREA)
    e = C["em"]; s = o[120:236, 484:596]; s[:] = s * (1 - e[..., 3:]) + e[..., :3] * e[..., 3:]
def boat():
    if "boat" not in C:
        i = cv2.resize(img(SRC + "/boatk.png"), (900, 900), interpolation=cv2.INTER_AREA); b, g, r = [i[..., j] for j in range(3)]; mg = np.minimum(b, r) - g; a = 1 - np.clip(mg / .95, 0, 1); a = np.where(mg < .12, 1, a); col = i - F([1, 0, 1]) * (1 - a)[..., None]; q = np.dstack([np.clip(col, 0, 1), a]); q[..., :3] = np.minimum(q[..., :3], a[..., None]); C["boat"] = q
    return C["boat"]
def s1(t):
    if "sea" not in C:   # the painted moon stands where the emblem goes
        z = img(SRC + "/sea.png").copy(); m = np.zeros((H, W), np.uint8); m[40:175, 455:615] = 255; z[40:175, 455:615] = z[40:175, 300:460]; q = cv2.GaussianBlur(z[20:195, 435:635], (0, 0), 9); w = cv2.GaussianBlur(F(m[20:195, 435:635] > 0), (0, 0), 6)[..., None]; z[20:195, 435:635] = z[20:195, 435:635] * (1 - w) + q * w; C["sea"] = z
    o = C["sea"]; d = np.clip((YY - 1002) / 900, 0, 1); dx = d * 16 * np.sin(YY / (9 + 40 * d) - t * 2.4) + d * 7 * np.sin(XX / 90 + YY / 31 + t * 1.7); dy = d * 5 * np.sin(XX / 120 - t * 1.9 + YY / 50); o = cv2.remap(o, XX + dx, YY + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    glow(o, 540, 985, 210 + 8 * math.sin(t * 1.3), .16); u = ez(t / 15.2) * .55 + .45 * t / 15.2; q = 1 - .42 * u; x, y = 420 + 190 * u, 1530 - 260 * u; bob = math.sin(t * 1.55); rot = 2.2 * math.sin(t * 1.2 + .4); b = boat(); k = q * .86
    M = cv2.getRotationMatrix2D((400, 780), rot, k); M[:, 2] += (x - 400, y + 6 * bob - 780); w = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_AREA if k < .5 else cv2.INTER_LINEAR)
    yy = y + 6 * bob + 2; r = cv2.remap(w, XX + 9 * np.sin(YY / 13 - t * 3), F(2 * yy) - YY - 40 * k, cv2.INTER_LINEAR, borderValue=0); fa = np.clip(1 - (YY - yy) / (330 * k), 0, 1)[..., None] * (YY > yy - 60 * k)[..., None] * .42; o = o * (1 - r[..., 3:] * fa) + r[..., :3] * fa * .55
    o = o * (1 - w[..., 3:]) + w[..., :3]; lan = M @ np.array([182, 505, 1.]); glow(o, lan[0], lan[1], 60 * k + 5 * math.sin(t * 7) + 3 * math.sin(t * 11.3), .5)
    o = cam(o, 1.0 + .05 * u, 540, 1000); emblem(o); h = sp(t, -1, 3.75); put(o, "a1", 370, h); put(o, "a2", 530, h)
    if t > 3.7:
        v = sp(t, 3.8, 8.35, .3); put(o, "v1", 480, v)
        for (a, z), (c0, c1) in zip([(.27, .90), (.90, 1.62), (1.62, 2.68), (2.68, 4.14)], P3["v1"]["w"]):   # every word is lit when it is heard
            f = ez((t - (3.75 - .2 + a)) / .18) * v
            if f > .01: m = np.clip((np.arange(W) - c0 + 6) / 12, 0, 1) * np.clip((c1 + 6 - np.arange(W)) / 12, 0, 1); put(o, "v1g", 480, f, 0, F(m))
    k = sp(t, 8.35 + .95, 11.7); put(o, "a3", 460, k); k = ez((t - 11.75) / .3); put(o, "a4", 330, k); put(o, "a5", 540, ez((t - 12.7) / .3)); put(o, "e5", 760, ez((t - 13.5) / .4)); return o
MADD = [(1.10, 1.45), (2.26, 2.75)]
def lit(t):
    """how much each madd is heard now (alif, ya)"""
    return [max(ez((t - (s - .2 + a) + .04) / .17) * (1 - ez((t - (s - .2 + b)) / .25)) for s in (3.3, 13.5)) for a, b in MADD]
def s2(t):
    o = img(SRC + "/river.png"); L = lit(t); k = max(L)
    if "rm" not in C: m = np.clip((o[..., 2] - o[..., 0] - .30) / .25, 0, 1) * (YY > 1320); C["rm"] = cv2.GaussianBlur(m, (0, 0), 5)
    m = C["rm"]; d = np.clip((YY - 1330) / 590, .02, 1); z = 1 / (d + .12); dx = m * (3 + 15 * d) * np.sin(z * 9 + t * 3.0); o = cv2.remap(o, XX + dx, YY + m * 6 * d * np.sin(z * 14 + t * 4), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    wv = .5 + .5 * np.sin(z * 12 + t * 5 + np.sin(XX / 70)); o = o * (1 + (m * (.16 * (wv - .5) + .34 * k))[..., None]); glow(o, 520, 1340, 150 + 110 * k, .10 + .13 * k); o = np.minimum(o, 1.)
    if "st" not in C: r = np.random.default_rng(4); C["st"] = [(int(r.uniform(40, 1040)), int(r.uniform(60, 1250)), r.uniform(0, 6), r.uniform(1.2, 2.6)) for _ in range(46)]
    for x, y, ph, q in C["st"]: cv2.circle(o, (x, y), int(q), [float(c * (.35 + .3 * math.sin(t * 1.6 + ph))) for c in (.75, .95, 1.)], -1, cv2.LINE_AA)
    o = cam(o, 1 + .05 * t / 17.8, 540, 1340); emblem(o); h = sp(t, -1, 6.55); put(o, "b1", 370, h); put(o, "b2", 530, h); put(o, "b3", 470, sp(t, 6.75, 99)); put(o, "v3", 960, 1.)
    x = np.arange(W); p = P3["v3"]; on = [max(q, r) for q, r in zip(L, [ez((t - 8.5) / .25) * (1 if t < 13.3 else 1 - .55 * ez((t - 13.3) / .3) if t < 16.4 else .45 + .55 * ez((t - 16.4) / .4)), ez((t - 9.95) / .25) * (1 if t < 13.3 else 1 - .55 * ez((t - 13.3) / .3) if t < 16.4 else .45 + .55 * ez((t - 16.4) / .4))])]
    if t < 6.6: on = [0, 0]   # the first time one only listens
    for q, w, r in zip(on, ("dag", "ya"), L):
        c = sum(p[w]) / 2; s = 60 if w == "dag" else 36; mm = F(np.exp(-np.abs((x - c) / s) ** 4)); put(o, "v3a" if w == "dag" else "v3g", 960, q, 0, mm)
        if q > .01: o[:] = o + (np.exp(-((XX - c) ** 2 + (YY - (947 if w == "dag" else 1018)) ** 2) / (2 * 52 ** 2)) * q * (.13 + .22 * r))[..., None] * F([.25, .68, 1.]) * (1 - o)
    put(o, "e2", 1250, ez((t - 16.5) / .4)); return o
SND = [(8.07, 9.05), (13.80, 15.00)]   # when the mouth sounds: read on the file (prova.wav: 3.0-4.0 and 5.6-6.8)
KEYS = [(0, "rest", 1), (8.05, "alif", .55), (9.75, "rest", .7), (13.72, "fatha", .5), (13.99, "meem", .30), (15.6, "rest", .5)]
def s3(t):
    import organs as O, headpaint as P
    o = img(SRC + "/mirror.png").copy(); p = O.act(KEYS, t, SND, [(.5, 2.9)]); zo = ez((t - 3.6) / 1.1) * (1 - ez((t - 6.9) / 1.0)); k = .72 + .40 * zo; S_ = P.S0 * k; n = 730; f_ = np.array((1174, 849.)) * .72 - (347, 18); f_ = f_ * (1 - zo) + np.array((385, 500.)) * zo; tr = ez((t - 3.9) / .5) * (1 - ez((t - 6.9) / .5)); ph = dict(p, voice=max(p["voice"], tr), folds=max(p["folds"], tr)); hd = np.ones((n, n, 3), F) * F([.125, .145, .02]); x, y = f_[0] + (P.TOOTH[0] - 1174) * k, f_[1] + (P.TOOTH[1] - 849) * k
    ft = sp(t, 3.7, 9.3, .4); lt = sp(t, 9.4, 15.6, .4); P.head(hd, x, y, S_, ph, t, lit=dict(folds=.55 * ft, lips=.32 * lt, nose=.8 * O.way(p)[0][1] * p["voice"]))
    G = O.stream; w_ = P.way(p)
    if t < 3.6: G(hd, w_[0][0], x, y, S_, t, grow=ez((t - .5) / .9) * 1.05, back=True, k=1 - ez((t - 2.7) / .7), wide=.9, fold=P.FOLD)
    for a, b in SND:
        if a - .5 < t < b + .4: [G(hd, l, x, y, S_, t, grow=O.at_folds(l, P.FOLD) * ez((t - a + .5) / .42) + (1.06 - O.at_folds(l, P.FOLD)) * ez((t - a + .02) / .14), voice=p["voice"], k=q * (1 - ez((t - b) / .35)), fold=P.FOLD, amp=.5, wide=.8) for l, q in w_ if q > .02]
    cx, cy, R = 540, 1070, 352; x0, y0 = cx - n // 2, cy - n // 2; m = np.clip(R - np.hypot(XX[y0:y0 + n, x0:x0 + n] - cx, YY[y0:y0 + n, x0:x0 + n] - cy), 0, 1.5)[..., None] / 1.5; r = np.hypot(XX[y0:y0 + n, x0:x0 + n] - cx, YY[y0:y0 + n, x0:x0 + n] - cy)[..., None]; hd *= 1 - .35 * np.clip((r - R + 60) / 60, 0, 1); q = o[y0:y0 + n, x0:x0 + n]; q[:] = q * (1 - m) + np.clip(hd, 0, 1) * m
    v = p["voice"]; glow(o, 540, 1070, 520, .05 + .10 * v); o = cam(o, 1 + .035 * t / 16.4, 540, 1070); emblem(o); h = sp(t, -1, 3.5); put(o, "c1", 340, h); put(o, "c2", 480, h); put(o, "c3", 340, sp(t, 3.6, 9.3)); put(o, "c4", 475, sp(t, 5.95, 9.3)); put(o, "c5", 340, sp(t, 9.45, 99)); put(o, "c6", 475, sp(t, 11.75, 99)); put(o, "e7", 1600, ez((t - 15.0) / .4)); return o
fr = lambda n, t: np.uint8(np.clip({1: s1, 2: s2, 3: s3}[n](t), 0, 1) * 255 + .5)
def part(a):
    n, i, N = a; cv2.setNumThreads(1); T = int(DUR[n] * FPS); p = subprocess.Popen(f"ffmpeg -nostdin -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 out/{n}-{i:02d}.mp4".split(), stdin=subprocess.PIPE)
    for f in range(T * i // N, T * (i + 1) // N): p.stdin.write(fr(n, f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def rd(f, a=0, b=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, F)[int(a * 48000):b and int(b * 48000)].copy()
def audio(n):
    N = int(DUR[n] * 48000); v = np.zeros(N, F); ac = lambda x: np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
    for t, f, a, b in VO[n]:
        x = rd("audio/" + f, a, b); x *= .125 / ac(x); e = 960; x[:e] *= np.linspace(0, 1, e); x[-e:] *= np.linspace(1, 0, e); i = int(t * 48000); x = x[:N - i]; v[i:i + len(x)] += x
    z = rd(LES + "/engine/audio/" + BED[n]); z = np.tile(z, N // len(z) + 1)[:N]; z *= .125 * 10 ** (-27 / 20) / (np.sqrt(np.mean(z ** 2)) + 1e-9); z[:24000] *= np.linspace(0, 1, 24000); z[-24000:] *= np.linspace(1, 0, 24000)
    m = v + z; m *= min(1, .84 / np.abs(m).max()); subprocess.run(f"ffmpeg -nostdin -y -loglevel error -f f32le -ar 48000 -ac 1 -i - out/{n}m.wav".split(), input=m.tobytes(), check=True)
    I = float([l for l in subprocess.run(f"ffmpeg -nostdin -i out/{n}m.wav -af ebur128 -f null -".split(), stderr=subprocess.PIPE, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])   # one gain for the whole: the bed never comes up in the pauses
    subprocess.run(f"ffmpeg -nostdin -y -loglevel error -i out/{n}m.wav -af volume={-15 - I:.2f}dB,alimiter=limit=.82:level=0 -ac 2 out/{n}.wav".split(), check=True)
    d = lambda q: 20 * np.log10(np.sqrt(np.mean(q ** 2)) + 1e-9); on = np.abs(v) > .02; print(n, "bed under the voice %.1f dB" % (d(v[on]) - d(z[on])))
if __name__ == "__main__":
    c, n = sys.argv[1], int(sys.argv[2]); os.makedirs("out", exist_ok=True)
    if c == "still":
        for t in sys.argv[3:]: cv2.imwrite(f"out/s{n}-{float(t):05.2f}.jpg", cv2.resize(fr(n, float(t)), (432, 768), interpolation=cv2.INTER_AREA))
    elif c == "film":
        audio(n); K = 12
        with Pool(4) as p: p.map(part, [(n, i, K) for i in range(K)], 1)
        open(f"out/{n}.txt", "w").write("".join(f"file {n}-{i:02d}.mp4\n" for i in range(K))); subprocess.run(f"ffmpeg -nostdin -y -loglevel error -f concat -i out/{n}.txt -i out/{n}.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/short-{n}.mp4".split(), check=True)
