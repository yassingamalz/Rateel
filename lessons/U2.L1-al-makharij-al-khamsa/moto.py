"""The movement test of U2.L1 (ORGANS.md): one letter for each of the five places, آ عَ قَ بَ إِنّْ, with the voice of the channel (prova_voce.py, take "nun-3").
  moto.py text | check | film | sync        -> out/prova-movimento.mp4
Read on the wave (wave.py, seconds of the recording): آ 0.04-0.82; عَ the narrow way 2.10-2.27, then it opens, to 2.80; قَ bursts at 4.25, to 4.84; بَ the voice behind the shut lips from 6.10, they part at 6.29, to 6.76; إِنّْ vowel 8.28-8.40, noon to 9.08."""
import json, math, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np, organs as O, headpaint as P
from multiprocessing import Pool
F = np.float32; W, H, FPS, D, T0 = 1920, 1080, 25, 13.2, 1.8; GOLD, CREAM = O.hx("#F0C060"), O.CREAM; ez = O.ez; TAKE = "whole/nun-3.clean.wav"
AYN, QAF, BA, NUN = [T0 + v for v in (2.28, 4.25, 6.29, 8.42)]   # the way opens; the tongue leaves the soft palate; the lips part; the tip meets the gum
QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(0., .95), vel=(0., .9))
KEYS = [(0, "rest", 1), (T0 + .02, "alif", .75), (T0 + 1.45, "rest", .6), (T0 + 2.08, "ayn", .6), (AYN + .16, "fatha", .26, QUICK), (T0 + 3.5, "rest", .6), (T0 + 4.1, "qaf", .55), (QAF + .25, "fatha", .30, QUICK), (T0 + 5.5, "rest", .6), (T0 + 6.02, "ba", .45), (BA + .17, "fatha", .24, QUICK), (T0 + 7.5, "rest", .6), (T0 + 8.26, "ya", .5), (NUN + .04, "noon", .22), (T0 + 10.3, "rest", .7)]
VOICE = [(T0 + a, T0 + b) for a, b in ((.04, .82), (2.10, 2.80), (4.26, 4.84), (6.10, 6.76), (8.28, 9.10))]
LET = [("a", T0 + .04, T0 + 1.4, "p0"), ("e", T0 + 2.1, T0 + 3.5, "p1"), ("q", T0 + 4.1, T0 + 5.5, "p2"), ("b", T0 + 6.05, T0 + 7.5, "p3"), ("n", NUN, T0 + 10.3, "p4")]
J = [("a", "ا", 300), ("e", "عَ", 300), ("q", "قَ", 300), ("b", "بَ", 300), ("n", "نّۡ", 300)] + [(f"p{i}", h, 170) for i, h in enumerate(("الْجَوْفُ", "الْحَلْقُ", "اللِّسَانُ", "الشَّفَتَانِ", "الْخَيْشُومُ"))]
J[4] = ("n", "نّ", 300)
pose = lambda t: O.act(KEYS, t, VOICE, [(.1, 1.1)]); X, Y, S = 860, 441, 5.5; _b = {}
def bg():
    if "b" not in _b: _b["b"] = cv2.resize(cv2.imread("../engine/img/l7b_inside.jpg"), (W, H)).astype(F) / 255
    return _b["b"].copy()
def glyph(o, n, cx, cy, k, q=1., c=GOLD):
    a = cv2.imread(f"txt/{n}.png", cv2.IMREAD_UNCHANGED); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = cv2.resize(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA); h, w = a.shape; x, y = max(0, int(cx - w / 2)), max(0, int(cy - h / 2)); s = o[y:y + h, x:x + w]; s += (c - s) * (a[:s.shape[0], :s.shape[1]] * k)[..., None]
def air(o, p, t):
    W_ = P.way(p); a, b = .1, 1.1
    if a - .1 < t < b + .5: O.stream(o, W_[0][0], X, Y, S, t, grow=ez((t - a) / .9) * 1.05, back=True, k=1 - ez((t - b + .3) / .6), wide=.9, fold=P.FOLD)
    for a, b in VOICE:
        if a - .4 < t < b + .35: [O.stream(o, l, X, Y, S, t, grow=O.at_folds(l, P.FOLD) * ez((t - a + .4) / .36) + (1.06 - O.at_folds(l, P.FOLD)) * ez((t - a + .02) / .14), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / .28)), fold=P.FOLD, amp=.5, wide=.7) for l, q in W_ if q > .02]
def spark(o, x, y, r, k):
    if k > .01: d = np.clip(1 - np.hypot(np.arange(W, dtype=F)[None] - x, np.arange(H, dtype=F)[:, None] - y) / r, 0, 1); o += (GOLD - o) * (d * d * .75 * k)[..., None]
win = lambda t, a, b, d0=.12, d1=.3: ez((t - a) / d0) * (1 - ez((t - b) / d1))
def frame(t):
    o = bg(); p = pose(t); no = O.way(p)[0][1] * p["voice"]; P.head(o, X, Y, S, p, t, lit=dict(nose=.85 * no)); air(o, p, t)
    q = P.place(p); k_ = S / P.S0; T = lambda v: (X + (v[0] - P.TOOTH[0]) * k_, Y + (v[1] - P.TOOTH[1]) * k_)   # a light on the place that works
    spark(o, *T((1284, 640)), 130, win(t, T0 + 2.0, AYN + .1)); spark(o, *T((1238, 392)), 120, win(t, T0 + 4.0, QAF)); spark(o, *P.at("lips", p, X, Y, S), 90, win(t, T0 + 5.95, BA)); spark(o, *T((846, 398)), 80, win(t, NUN, T0 + 9.1))
    for n, a, b, w in LET: k = ez((t - a + .04) / .12) * (1 - ez((t - b) / .4)); k > .01 and (glyph(o, n, 330, 330, k, .62), glyph(o, w, 330, 740, k, .62, CREAM))
    return np.uint8(o.clip(0, 1) * 255)
def lips(p): q = P.place(p); return (q["s1"][len(P.FLOORP) + 1][1] - q["u1"][1][1] - 1) / P.S0
G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
def dist(p):
    """mm: tongue to soft palate, tongue tip to gum, epiglottis to back wall, soft palate to back wall"""
    from scipy.spatial import cKDTree as K
    q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8); E = O.curve(q["e1"], True, 8); E = E[E[:, 1] < 790]; b = v[v[:, 1] < 480]; return K(v[v[:, 1] > 335]).query(T)[0].min() / 5.5, K(G[:70]).query(T)[0].min() / 5.5, (wall(E[:, 1]) - E[:, 0]).min() / 5.5, (wall(b[:, 1]) - b[:, 0]).min() / 5.5
def part(a):
    i, n = a; cv2.setNumThreads(1); N = int(D * FPS); p = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", f"clips/p{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(N * i // n, N * (i + 1) // n): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def film():
    subprocess.run(f"ffmpeg -nostdin -y -loglevel error -i {TAKE} -af 'atrim=0:9.10,afade=t=out:st=9.03:d=0.07,adelay={int(T0 * 1000)}:all=1,apad,atrim=0:{D}' -ar 24000 audio/prova.wav", shell=True, check=True)
    with Pool(4) as p: p.map(part, [(i, 8) for i in range(8)], 1)
    open("clips/l.txt", "w").write("".join(f"file p{i}.mp4\n" for i in range(8))); subprocess.run("ffmpeg -nostdin -y -loglevel error -f concat -i clips/l.txt -i audio/prova.wav -c:v copy -c:a aac -b:a 160k out/prova-movimento.mp4", shell=True, check=True)
def check():
    for n, z, k in (("AYN epiglottis-wall", AYN, 2), ("QAF tongue-soft palate", QAF, 0), ("NUN tip-gum", NUN, 1), ("NUN soft palate-wall", NUN, 3)): print("%-24s at %.2f:" % (n, z), *("%.2f:%.1f" % (f / 25, dist(pose(f / 25))[k]) for f in range(round(z * 25) - 7, round(z * 25) + 7)))
    print("%-24s at %.2f:" % ("BA lips", BA), *("%.2f:%.1f" % (f / 25, lips(pose(f / 25))) for f in range(round(BA * 25) - 7, round(BA * 25) + 7)))
    old = None; R = []
    for f in range(int(D * FPS)):
        t = f / FPS; p = pose(t); q = P.place(p); T = O.curve(q["T"], True, 8); X_ = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; ins = (np.interp(X_[:, 0], G[:, 0], G[:, 1]) - X_[:, 1]).max() / 5.5 if len(X_) else -9; pts = np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]); v = 0 if old is None else np.hypot(*(pts - old).T).max() / 5.5; old = pts; R.append((t, ins, (T[:, 0] - wall(T[:, 1])).max() / 5.5, v, O.way(p)[0][1] * p["voice"] * (t < T0 + 8.25)))
    R = np.array(R); print("tongue inside palate %.1f mm, inside back wall %.1f mm; fastest %.1f mm a frame at %.2f; voice through the nose before the noon: %.2f" % (R[:, 1].max(), R[:, 2].max(), R[:, 3].max(), R[R[:, 3].argmax(), 0], R[:, 4].max()))
def sync(f="out/prova-movimento.mp4"):
    """the FILE: the sound over 550 Hz and how much the picture of the head changes, frame by frame round the contacts"""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, F); c = cv2.VideoCapture(f); V = []
    while True:
        k, i = c.read()
        if not k: break
        V.append(cv2.resize(i[:, 700:1500], (200, 270), interpolation=cv2.INTER_AREA).astype(float))
    print("frames", len(V), "sound s", round(len(x) / 16000, 2))
    for n, z in (("ayn opens", AYN), ("qaf bursts", QAF), ("ba lips part", BA), ("nun tip meets", NUN)):
        r = range(round(z * 25) - 6, round(z * 25) + 7); q_ = np.fft.rfftfreq(640, 1 / 16000); hi = [10 * np.log10((np.abs(np.fft.rfft(x[i * 640:i * 640 + 640] * np.hanning(640))) ** 2)[(q_ > 550) & (q_ < 3500)].sum() + 1e-9) for i in r]; print("%s (%.2f)" % (n, z)); print("  s    ", *("%6.2f" % (i / 25) for i in r)); print("  sound", *("%6.0f" % h for h in hi)); print("  moves", *("%6.2f" % np.abs(V[i] - V[i - 1]).mean() for i in r))
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
    for n in ("check", "film", "sync"): n in sys.argv and globals()[n]()
