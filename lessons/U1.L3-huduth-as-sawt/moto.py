"""The movement test of U1.L3 (ORGANS.md): أَمْ, مَ, آ, أُو, إِي with the voice of the channel (whole/prova-2 -> audio/prova.wav).
  moto.py text | check | film | sync        -> out/prova-movimento.mp4
Read on the wave (energy over 550 Hz, steps of 20 ms, seconds of the recording): أَمْ the lips meet at 0.18, the hum goes on to 0.62; مَ the hum 2.43-2.63 with the lips shut, they part at 2.64, vowel to 2.78; آ 4.58-5.28; أُو 6.77-7.45; إِي 8.81-9.45."""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np, organs as O, headpaint as P
from multiprocessing import Pool
F = np.float32; W, H, FPS, D, T0 = 1920, 1080, 25, 13., 1.8; GOLD, CREAM = O.hx("#F0C060"), O.CREAM; ez = O.ez
SHUT, PART = T0 + .18, T0 + 2.64   # the two moments of the lesson: the lips meet, the lips part
QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(.05, 1.), vel=(.0, .90))   # مَ: from the nose to the mouth. The soft palate closes the nose only when the lips have already parted, so the voice always has a way out
KEYS = [(0, "rest", 1), (T0 + .03, "fatha", .55), (SHUT + .04, "meem", .25), (T0 + 1.5, "rest", .7), (T0 + 2.36, "meem", .5), (PART + .17, "fatha", .25, QUICK), (T0 + 3.5, "rest", .6), (T0 + 4.60, "alif", .62), (T0 + 5.9, "rest", .55), (T0 + 6.76, "waw", .62), (T0 + 7.95, "rest", .5), (T0 + 8.80, "ya", .62), (T0 + 10.2, "rest", .65)]
VOICE = [(T0 + a, T0 + b) for a, b in ((.03, .62), (2.43, 2.82), (4.58, 5.28), (6.77, 7.45), (8.81, 9.45))]
LET = [("m0", SHUT, T0 + 1.6), ("ma", PART, T0 + 3.7), ("a", T0 + 4.58, T0 + 6.), ("w", T0 + 6.77, T0 + 8.1), ("y", T0 + 8.81, T0 + 10.5)]; CAP = [("c0", SHUT, T0 + 1.6), ("c1", PART, T0 + 3.7), ("c2", T0 + 4.7, T0 + 10.5)]
J = [("m0", "مۡ", 300), ("ma", "مَ", 300), ("a", "ا", 300), ("w", "و", 300), ("y", "يـ", 300), ("c0", "تَصَادُمٌ", 150), ("c1", "تَبَاعُدٌ", 150), ("c2", "اهْتِزَازٌ", 150)]
pose = lambda t: O.act(KEYS, t, VOICE, [(.1, 1.1)]); X, Y, S = 860, 441, 5.5; _b = {}
def bg():
    if "b" not in _b: _b["b"] = cv2.resize(cv2.imread("../engine/img/l7b_inside.jpg"), (W, H)).astype(F) / 255
    return _b["b"].copy()
def glyph(o, n, cx, cy, k, q=1., c=GOLD):
    a = cv2.imread(f"txt/{n}.png", cv2.IMREAD_UNCHANGED); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = cv2.resize(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA); h, w = a.shape; x, y = max(0, int(cx - w / 2)), max(0, int(cy - h / 2)); s = o[y:y + h, x:x + w]; s += (c - s) * (a[:s.shape[0], :s.shape[1]] * k)[..., None]
def air(o, p, t):
    W_ = P.way(p)
    for a, b in [(.1, 1.1)]:
        if a - .1 < t < b + .5: O.stream(o, W_[0][0], X, Y, S, t, grow=ez((t - a) / .9) * 1.05, back=True, k=1 - ez((t - b + .3) / .6), wide=.9, fold=P.FOLD)
    for a, b in VOICE:
        if a - .4 < t < b + .35: [O.stream(o, l, X, Y, S, t, grow=O.at_folds(l, P.FOLD) * ez((t - a + .4) / .36) + (1.06 - O.at_folds(l, P.FOLD)) * ez((t - a + .02) / .14), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / .28)), fold=P.FOLD, amp=.5, wide=.7) for l, q in W_ if q > .02]
def frame(t):
    o = bg(); p = pose(t); no = O.way(p)[0][1] * p["voice"]; P.head(o, X, Y, S, p, t, lit=dict(nose=.85 * no)); air(o, p, t); P.folds_top(o, 330, 800, 175, p, t)
    for a in np.linspace(0, 1, 22)[1:-1:2]: q = np.array([535, 800]) * (1 - a) + (P.at("folds", p, X, Y, S) - (72, 0)) * a; cv2.circle(o, tuple(int(v) for v in q), 3, [float(v) for v in GOLD * .8], -1, cv2.LINE_AA)
    for n, a, b in LET: k = ez((t - a + .04) / .12) * (1 - ez((t - b) / .4)); k > .01 and glyph(o, n, 330, 215, k, .54)
    for n, a, b in CAP: k = ez((t - a - .1) / .3) * (1 - ez((t - b) / .4)); k > .01 and glyph(o, n, 330, 492, k, .42, CREAM)
    return np.uint8(o.clip(0, 1) * 255)
def lips(t): q = P.place(pose(t)); return (q["s1"][len(P.FLOORP) + 1][1] - q["u1"][1][1] - 1) / P.S0   # how far apart, mm
def part(a):
    i, n = a; cv2.setNumThreads(1); N = int(D * FPS); p = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", f"clips/p{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(N * i // n, N * (i + 1) // n): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def film():
    subprocess.run(f"ffmpeg -nostdin -y -loglevel error -i whole/prova-2.clean.wav -af 'atrim=0:9.52,afade=t=out:st=9.46:d=0.06,adelay={int(T0 * 1000)}:all=1,apad,atrim=0:{D}' -ar 24000 audio/prova.wav", shell=True, check=True)
    with Pool(4) as p: p.map(part, [(i, 8) for i in range(8)], 1)
    open("clips/l.txt", "w").write("".join(f"file p{i}.mp4\n" for i in range(8))); subprocess.run("ffmpeg -nostdin -y -loglevel error -f concat -i clips/l.txt -i audio/prova.wav -c:v copy -c:a aac -b:a 160k out/prova-movimento.mp4", shell=True, check=True)
def check():
    print("lips apart (mm), frame by frame:"); print(" أَمْ, they meet at %.2f:" % SHUT, *("%.2f:%.1f" % (t, lips(t)) for t in np.arange(round(SHUT * 25) - 6, round(SHUT * 25) + 4) / 25)); print(" مَ, they part at %.2f:" % PART, *("%.2f:%.1f" % (t, lips(t)) for t in np.arange(round(PART * 25) - 5, round(PART * 25) + 7) / 25))
    from scipy.spatial import cKDTree as K; old = None; R = []
    G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
    for f in range(int(D * FPS)):
        t = f / FPS; p = pose(t); q = P.place(p); T = O.curve(q["T"], True, 8); X_ = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; ins = (np.interp(X_[:, 0], G[:, 0], G[:, 1]) - X_[:, 1]).max() / 5.5 if len(X_) else -9; pts = np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]); v = 0 if old is None else np.hypot(*(pts - old).T).max() / 5.5; old = pts; w = [k for _, k in P.way(p)]; R.append((t, ins, (T[:, 0] - wall(T[:, 1])).max() / 5.5, v, max(w) if p["voice"] > .5 else 1.))
    R = np.array(R); print("tongue inside palate %.1f mm, inside back wall %.1f mm; fastest %.1f mm a frame at %.2f; while there is voice the most open way is never under %.2f (at %.2f)" % (R[:, 1].max(), R[:, 2].max(), R[:, 3].max(), R[R[:, 3].argmax(), 0], R[:, 4].min(), R[R[:, 4].argmin(), 0]))
def sync(f="out/prova-movimento.mp4"):
    """the FILE: sound over 550 Hz and the picture of the lips, frame by frame, round the two contacts"""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, F); c = cv2.VideoCapture(f); V = []
    while True:
        k, i = c.read()
        if not k: break
        V.append(i[405:500, 780:850].mean(2))
    V = np.array(V); print("frames", len(V), "sound s", round(len(x) / 16000, 2)); ref = V[round((SHUT + .25) * 25)]
    for n, z in (("am", SHUT), ("ma", PART)):
        r = range(round(z * 25) - 6, round(z * 25) + 7); hi = [10 * np.log10((lambda S: S[(q_ > 550) & (q_ < 3500)].sum())(np.abs(np.fft.rfft(x[i * 640:i * 640 + 640] * np.hanning(640))) ** 2) + 1e-9) for q_ in [np.fft.rfftfreq(640, 1 / 16000)] for i in r]; print(n); print("  s    ", *("%6.2f" % (i / 25) for i in r)); print("  sound", *("%6.0f" % h for h in hi)); print("  lips ", *("%6.1f" % np.abs(V[i] - ref).mean() for i in r))
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
    for n in ("check", "film", "sync"): n in sys.argv and globals()[n]()
