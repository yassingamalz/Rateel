"""The movement test of U2.L3 (ORGANS.md): بَأْ · أَ · أَهْ (the folds) · أَعْ · أَحْ (epiglottis) · أَغْ · أَخْ (back of the tongue, soft palate), with the voice of the channel.
  moto.py text | check | film | sync | sheet      -> out/prova-movimento.mp4, story/tavola-bocca.jpg
Every letter is sakin after a hamza: the way Ibn al-Jazari gives to find its place. Times read on the wave of the takes (whole/prova-4, ع from prova-3)."""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np
from scenes import *
from scenes import F
from multiprocessing import Pool
from scipy.spatial import cKDTree as K
FPS, D = 25, 22.4; X, Y, S = HX, HY, HS; N = 12
# name: take, from, to, second of the film where the sound begins, seconds of: end of the vowel, end of the sound (from the beginning)
C = dict(bas=(4, .02, .46, 2.0, .42, .42), ham=(4, 2.28, 2.44, 4.6, .12, .12), ha=(4, 4.10, 4.56, 7.2, .26, .44), ayn=(3, 6.18, 6.70, 10.4, .20, .48), hha=(4, 7.88, 8.48, 13.2, .16, .56), ghayn=(4, 9.76, 10.30, 16.4, .16, .48), khaa=(4, 11.62, 12.08, 19.2, .14, .42))
Z = {k: v[3] for k, v in C.items()}; V1 = {k: v[3] + v[4] for k, v in C.items()}; END = {k: v[3] + v[5] for k, v in C.items()}
QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(0., .95), vel=(0., .9)); HOLD = .75   # the letter stays seen a moment after its sound
KEYS = [(0, "rest", 1), (Z["bas"] - .1, "ba", .7), (Z["bas"] + .46, "fatha", .28, QUICK), (Z["bas"] + 2.1, "rest", .8), (Z["ham"] - .15, "fatha", .8)]
for a, n in (("ha", None), ("ayn", "ayn"), ("hha", "haa"), ("ghayn", "ghayn"), ("khaa", "khaa")): KEYS += [(Z[a] - .15, "fatha", .8)] + ([(V1[a] + .02, n, .22, QUICK)] if n else []) + [(END[a] + HOLD + .8, "rest", .8)]
KEYS = [k for k in KEYS]; VOICE = [(Z["bas"], V1["bas"]), (Z["ham"], V1["ham"]), (Z["ha"], V1["ha"]), (Z["ayn"], END["ayn"]), (Z["hha"], V1["hha"]), (Z["ghayn"], END["ghayn"]), (Z["khaa"], V1["khaa"])]; BLOW = [(V1[k], END[k]) for k in ("ha", "hha", "khaa")]
FOLDS = [(V1["bas"], V1["bas"] + 1.0, 1., 0.), (Z["ham"] - .7, Z["ham"], 1., 0.), (Z["ham"] + .02, Z["ham"] + .5, .42, 0.), (V1["ha"], END["ha"] + HOLD, .62, 0.), (V1["hha"], END["hha"] + HOLD, .15, 0.), (V1["khaa"], END["khaa"] + HOLD, .15, 0.)]
ON = [("bas", "aqsa", V1["bas"], 1.0), ("ham", "aqsa", Z["ham"] - .5, 1.1), ("ha", "aqsa", V1["ha"], .95), ("ayn", "wasat", V1["ayn"], 1.05), ("hha", "wasat", V1["hha"], 1.15), ("ghayn", "adna", V1["ghayn"], 1.1), ("khaa", "adna", V1["khaa"], 1.05)]
J = [("bas", "بَ<w>أْ</w>", 250), ("ham", "أَ", 300), ("ha", "أَهْ", 270), ("ayn", "أَعْ", 270), ("hha", "أَحْ", 270), ("ghayn", "أَغْ", 270), ("khaa", "أَخْ", 270), ("aqsa", "أَقْصَى الْحَلْقِ", 150), ("wasat", "وَسَطُ الْحَلْقِ", 150), ("adna", "أَدْنَى الْحَلْقِ", 150)]
pose = lambda t: O.folds_at(O.act(KEYS, t, VOICE, [(.1, 1.2)]), t, FOLDS); win = lambda t, a, b, d0=.12, d1=.3: ez((t - a) / d0) * (1 - ez((t - b) / d1)); _b = {}
def glyph(o, n, cx, cy, k, q=1., c=GOLD):
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = cv2.resize(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * F(c), a]).astype(F), cx, cy, k)
def flow(o, p, t):
    W_ = P.way(p); f = lambda l: O.at_folds(l, P.FOLD)
    if t < 1.8: O.stream(o, W_[0][0], X, Y, S, t, grow=ez((t - .1) / .9) * 1.05, back=True, k=1 - ez((t - 1.0) / .6), wide=.9, fold=P.FOLD)
    for a, b in VOICE:
        if a - .4 < t < b + .3: [O.stream(o, l, X, Y, S, t, grow=f(l) * ez((t - a + .4) / .36) + (1.06 - f(l)) * ez((t - a + .02) / .1), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / (.05 if b == V1["bas"] else .2))), fold=P.FOLD, amp=.5, wide=.7) for l, q in W_ if q > .02]
    for a, b in BLOW:   # breath without voice: pale, it does not tremble
        if a - .05 < t < b + .6: [O.stream(o, l, X, Y, S, t, grow=1.06, voice=0., k=q * ez((t - a + .04) / .1) * (1 - ez((t - b - .1) / .4)), fold=P.FOLD, wide=1.1) for l, q in W_ if q > .02]
def frame(t):
    if "b" not in _b: _b["b"] = new(); hollow10(_b["b"])
    o = _b["b"].copy(); p = pose(t); P.head(o, X, Y, S, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"])); flow(o, p, t); folds_view(o, p, t)
    for n, w, a, d in ON: place_light(o, w, .8 * win(t, a - .05, a + d, .15, .35), t, r=78 if w == "aqsa" else 92)
    for n, w, a, d in ON: k = win(t, Z[n] - .42, END[n] + 1.0, .2, .25); k > .01 and glyph(o, n, FX, 215, k, .46); k > .01 and glyph(o, w, FX, 520, k, .42, CREAM)
    return np.uint8(o.clip(0, 1) * 255)
wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281)); G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20)
def dist(p):
    """mm on the painting: tongue to soft palate, epiglottis to back wall, tongue to back wall"""
    q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8); e = O.curve(q["e1"], True, 6); return K(v[v[:, 1] > 335]).query(T)[0].min() / 5.5, (wall(e[:, 1]) - e[:, 0]).min() / 5.5, (wall(T[:, 1]) - T[:, 0]).min() / 5.5
def part(i):
    cv2.setNumThreads(1); n = int(D * FPS); p = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "1", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", f"clips/p{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(n * i // N, n * (i + 1) // N): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, F)
def film():
    y = np.zeros(int(D * 24000), F); T = {n: rd(f"whole/prova-{n}.clean.wav") for n in (3, 4)}
    for n, a, b, z, *_ in C.values(): s = T[n][int((a - .01) * 24000):int(b * 24000)].copy(); s[:200] *= np.linspace(0, 1, 200); s[-700:] *= np.linspace(1, 0, 700); i = int((z - .01) * 24000); y[i:i + len(s)] = s
    subprocess.run("ffmpeg -nostdin -y -loglevel error -f f32le -ar 24000 -ac 1 -i - audio/prova.wav".split(), input=y.tobytes(), check=True)
    with Pool(4) as p: p.map(part, range(N), 1)
    open("clips/l.txt", "w").write("".join(f"file p{i}.mp4\n" for i in range(N))); subprocess.run("ffmpeg -nostdin -y -loglevel error -f concat -i clips/l.txt -i audio/prova.wav -c:v copy -c:a aac -b:a 160k -movflags +faststart out/prova-movimento.mp4", shell=True, check=True)
def check():
    for n in C: t = (V1[n] + END[n]) / 2 + .05; p = pose(t); print("%-6s %.2f  tongue-soft palate %.1f  epiglottis-wall %.1f  tongue-wall %.1f mm | folds %.2f voice %.2f nose %.2f" % (n, t, *dist(p), p["folds"], p["voice"], O.way(p)[0][1] * p["voice"]))
    old = None; R = []
    for f in range(int(D * FPS)):
        t = f / FPS; p = pose(t); q = P.place(p); T = O.curve(q["T"], True, 8); a = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; m = len(P.VTOP); v = np.vstack([q["v1"][:m], q["v1"][m:][::-1]]).astype(np.float32); ins = max(cv2.pointPolygonTest(v, (float(x), float(y)), True) for x, y in T[::3]); pts = np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]); s = 0 if old is None else np.hypot(*(pts - old).T).max() / 5.5; old = pts; R.append((t, (np.interp(a[:, 0], G[:, 0], G[:, 1]) - a[:, 1]).max() / 5.5, (T[:, 0] - wall(T[:, 1])).max() / 5.5, ins / 5.5, s, O.way(p)[0][1] * p["voice"], (q["e1"][:, 0] - wall(q["e1"][:, 1])).max() / 5.5))
    R = np.array(R); i = R[:, 4].argmax(); print("deepest inside (mm, >0 = through): palate %.1f, back wall %.1f, soft palate %.1f, epiglottis in wall %.1f | fastest %.1f mm a frame at %.2f | voice in the nose at most %.3f at %.2f" % (*R[:, 1:4].max(0), R[:, 6].max(), R[i, 4], R[i, 0], R[:, 5].max(), R[R[:, 5].argmax(), 0]))
def sync(f="out/prova-movimento.mp4"):
    """the FILE: where every sound begins, against the plan; frames; flashes"""
    x = rd(f); v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vf", "crop=1100:1080:820:0,scale=220:216", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 216, 220).astype(F); d = np.r_[0, np.abs(np.diff(v, axis=0)).mean((1, 2))]
    k = np.array([d[i] / (np.median(np.r_[d[max(0, i - 4):i], d[i + 1:i + 5]]) + .15) for i in range(len(d))]); e = np.sqrt(np.convolve(x ** 2, np.ones(240) / 240, "same")); print("frames", len(v), "of", int(D * FPS), "| largest jump x%.1f at %.2f" % (k.max(), k.argmax() / 25))
    for n in C: a = int((Z[n] - .3) * 24000); w = e[a:a + 14400]; b = a / 24000 + np.argmax(w > .06 * w.max()) / 24000; j = round(V1[n] * 25); print("%-6s sound %.2f planned %.2f | picture moves most round the letter at %.2f (letter %.2f)" % (n, b, Z[n], (j - 8 + d[j - 8:j + 6].argmax()) / 25, V1[n]))
def sheet():
    s = []
    for n, *_ in ON: s.append(cv2.resize(frame((END[n] + .3 if n in ("bas", "ham") else (V1[n] + END[n]) / 2 + .06))[40:1060, 90:1560], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    s.append(s[0] * 0); cv2.imwrite("story/tavola-bocca.jpg", np.vstack([np.hstack(s[i:i + 4]) for i in (0, 4)]), [1, 90])
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=s, lh=1.7, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
    for n in ("check", "film", "sync", "sheet"): n in sys.argv and globals()[n]()
