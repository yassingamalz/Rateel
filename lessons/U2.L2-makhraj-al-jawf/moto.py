"""The movement test of U2.L2 (ORGANS.md): آ -> إِي -> أُو -> وَ, then يَ, with the voice of the channel (prova_voce.py, take 1).
  moto.py text | check | film | sync | sheet      -> out/prova-movimento.mp4, story/tavola-bocca.jpg
Read on the wave and on the formants of the take (seconds of whole/prova-1.clean.wav): آ .04-.88 · إِي 2.10-3.14 · أُو 4.38-5.48 · وَ from 6.54, the lips open 6.70-6.82, to 7.00 · يَ from 8.28, the tongue goes down 8.40-8.50, to 8.82.
Rule of the lesson: the mouth goes from one letter of madd straight into the next, slowly, never through rest."""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np
from scenes import *
from scenes import F
from multiprocessing import Pool
FPS, D, TAKE = 25, 18.6, "whole/prova-1.clean.wav"; X, Y, S = HX, HY, HS
CUT = [(.0, .94, 2.0), (2.06, 3.20, 5.4), (4.34, 5.54, 9.0), (6.48, 7.06, 12.6), (8.22, 8.88, 15.8)]   # from, to (take) -> second of the film
AA, II, UU, WA, YA = [z + a - c for (c, _, z), a in zip(CUT, (.04, 2.10, 4.38, 6.54, 8.28))]; WO, YO = WA + .16, YA + .12   # where each sound begins; where the narrow way opens
SLOW = dict(jaw=(0., .9), tongue=(.04, 1.), lips=(.0, .92), vel=(0., .8)); QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(0., .95), vel=(0., .9))
KEYS = [(0, "rest", 1), (AA - .02, "alif", .8), (II - .04, "yaa", 1.5, SLOW), (UU - .04, "waa", 1.5, SLOW), (WA - .7, "wawl", 1.1, SLOW), (WO + .14, "fatha", .26, QUICK), (YA - .7, "yal", 1.2, SLOW), (YO + .12, "fatha", .24, QUICK), (YA + 2.0, "rest", .8)]
VOICE = [(AA, AA + .84), (II, II + 1.04), (UU, UU + 1.10), (WA, WA + .46), (YA, YA + .54)]
LET = [("a", AA, II, "wa_"), ("i", II, UU, "wi"), ("u", UU, WA, "wu"), ("w", WA, YA, "ww"), ("y", YA, YA + 1.8, "wy")]
J = [("a", "آ", 300), ("i", "إِ<q>ي</q>", 300), ("u", "أُو", 300), ("w", "وَ", 300), ("y", "<q>يَ</q>", 300), ("wa_", "طَرِيقٌ مَفْتُوحٌ", 170), ("ww", "طَرِيقٌ ضَيِّقٌ", 170)]
WORD = dict(wa_="wa_", wi="wa_", wu="wa_", ww="ww", wy="ww"); pose = lambda t: O.act(KEYS, t, VOICE, [(.1, 1.1)]); _b = {}
win = lambda t, a, b, d0=.12, d1=.3: ez((t - a) / d0) * (1 - ez((t - b) / d1))
def glyph(o, n, cx, cy, k, q=1., c=GOLD):
    a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = cv2.resize(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA); stamp(o, np.dstack([a[..., None] * F(c), a]).astype(F), cx, cy, k)
def stream(o, p, t):
    W_ = P.way(p); a, b = .1, 1.1
    if a - .1 < t < b + .5: O.stream(o, W_[0][0], X, Y, S, t, grow=ez((t - a) / .9) * 1.05, back=True, k=1 - ez((t - b + .3) / .6), wide=.9, fold=P.FOLD)
    for a, b in VOICE:
        if a - .4 < t < b + .35: [O.stream(o, l, X, Y, S, t, grow=O.at_folds(l, P.FOLD) * ez((t - a + .4) / .36) + (1.06 - O.at_folds(l, P.FOLD)) * ez((t - a + .02) / .14), voice=ez((t - a + .05) / .08), k=q * (1 - ez((t - b + .02) / .28)), fold=P.FOLD, amp=.5, wide=.7) for l, q in W_ if q > .02]
def frame(t):
    if "b" not in _b: _b["b"] = new(); slope(_b["b"])
    o = _b["b"].copy(); p = pose(t); P.head(o, X, Y, S, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"]))
    k = max(win(t, a - .05, b, .3, .4) for a, b in VOICE[:3]); k > .01 and hollow(o, p, .8 * k); stream(o, p, t)
    k = win(t, WA - .8, WO + .08, .3, .2); k > .01 and lamp(o, *px_((728, 440)), 95, k); k = win(t, YA - .8, YO + .08, .3, .2); k > .01 and lamp(o, *px_((1010, 345)), 110, k)   # the narrow place
    for n, a, b, w in LET:
        c = ez((t - a + .42) / .22) * (1 - ez((t - b + .62) / .2)); c > .01 and glyph(o, n, SX, 330, c, .62)   # the written letter begins about .4 s before its sound
    for n, a, b in (("wa_", AA, WA - 1.5), ("ww", WA - .8, WO), ("ww", YA - .8, YO)): c = win(t, a, b, .4, .3); c > .01 and glyph(o, n, SX, 720, c, .5, CREAM)
    return np.uint8(o.clip(0, 1) * 255)
SX = 350
def lips(p): q = P.place(p); return (q["s1"][len(P.FLOORP) + 1][1] - q["u1"][1][1] - 1) / P.S0
G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
def dist(p):
    """mm on the painting: tongue to hard palate, tongue to soft palate, soft palate to back wall, lips"""
    from scipy.spatial import cKDTree as K
    q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8); b = v[v[:, 1] < 480]; return K(G).query(T)[0].min() / 5.5, K(v[v[:, 1] > 335]).query(T)[0].min() / 5.5, (wall(b[:, 1]) - b[:, 0]).min() / 5.5, lips(p)
def part(a):
    i, n = a; cv2.setNumThreads(1); N = int(D * FPS); p = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "1", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", f"clips/p{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(N * i // n, N * (i + 1) // n): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def film(todo=range(12)):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", TAKE, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, F); y = np.zeros(int(D * 24000), F)
    for a, b, z in CUT: s = x[int(a * 24000):int(b * 24000)].copy(); s[:480] *= np.linspace(0, 1, 480); s[-1200:] *= np.linspace(1, 0, 1200); i = int(z * 24000); y[i:i + len(s)] = s
    subprocess.run("ffmpeg -nostdin -y -loglevel error -f f32le -ar 24000 -ac 1 -i - audio/prova.wav".split(), input=y.tobytes(), check=True)
    with Pool(4) as p: p.map(part, [(i, 12) for i in todo], 1)
    open("clips/l.txt", "w").write("".join(f"file p{i}.mp4\n" for i in range(12))); subprocess.run("ffmpeg -nostdin -y -loglevel error -f concat -i clips/l.txt -i audio/prova.wav -c:v copy -c:a aac -b:a 160k -movflags +faststart out/prova-movimento.mp4", shell=True, check=True)
def check():
    for n, z in (("aa", AA + .4), ("ii", II + .5), ("uu", UU + .5), ("wa narrow", WA + .06), ("ya narrow", YA + .05)): print("%-10s %.2f  palate %.1f  soft palate %.1f  soft-wall %.1f  lips %.1f mm" % (n, z, *dist(pose(z))))
    old = None; R = []
    for f in range(int(D * FPS)):
        t = f / FPS; p = pose(t); q = P.place(p); T = O.curve(q["T"], True, 8); X_ = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; ins = (np.interp(X_[:, 0], G[:, 0], G[:, 1]) - X_[:, 1]).max() / 5.5 if len(X_) else -9; pts = np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]]); v = 0 if old is None else np.hypot(*(pts - old).T).max() / 5.5; old = pts; R.append((t, ins, (T[:, 0] - wall(T[:, 1])).max() / 5.5, v, O.way(p)[0][1] * p["voice"], p["vel"]))
    R = np.array(R); print("tongue inside palate %.1f mm, inside back wall %.1f mm; fastest %.1f mm a frame at %.2f; voice in the nose at most %.3f; soft palate from first to last sound at least %.2f up" % (R[:, 1].max(), R[:, 2].max(), R[:, 3].max(), R[R[:, 3].argmax(), 0], R[:, 4].max(), R[(R[:, 0] > AA) & (R[:, 0] < YA + .5), 5].min())); a = np.abs(np.diff(R[:, 3])); print("largest change of speed", [(round(float(R[j + 1, 0]), 2), round(float(a[j]), 1)) for j in np.argsort(-a)[:5]])
def sync(f="out/prova-movimento.mp4"):
    """the FILE: the sound over 550 Hz and how much the picture of the head changes, round every letter"""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, F); v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vf", "crop=800:1080:700:0,scale=200:270", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 270, 200).astype(F)
    d = np.r_[0, np.abs(np.diff(v, axis=0)).mean((1, 2))]; k = np.array([d[i] / (np.median(np.r_[d[max(0, i - 4):i], d[i + 1:i + 5]]) + .15) for i in range(len(d))]); print("frames", len(v), "sound s", round(len(x) / 16000, 2), "largest flash x%.1f at %.2f" % (k.max(), k.argmax() / 25))
    for n, z in (("aa", AA), ("ii", II), ("uu", UU), ("wa", WA), ("lips open", WO), ("ya", YA), ("tongue down", YO)):
        r = range(round(z * 25) - 6, round(z * 25) + 7); rms = [20 * np.log10(np.sqrt((x[i * 640:i * 640 + 640] ** 2).mean()) + 1e-6) for i in r]; print("%s (%.2f)" % (n, z)); print("  s    ", *("%6.2f" % (i / 25) for i in r)); print("  sound", *("%6.0f" % h for h in rms)); print("  moves", *("%6.2f" % d[i] for i in r))
def sheet():
    s = []
    for z in (AA + .4, II + .5, UU + .5, WA + .06, YA + .05): s.append(cv2.resize(frame(z)[40:1060, 760:1560], None, fx=.62, fy=.62, interpolation=cv2.INTER_AREA))
    cv2.imwrite("story/tavola-bocca.jpg", np.hstack(s), [1, 92])
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=s, lh=1.7, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
    for n in ("check", "film", "sync", "sheet"): n in sys.argv and globals()[n]()
    if "again" in sys.argv: film([int(x) for x in sys.argv[sys.argv.index("again") + 1:]])   # only some of the 12 pieces
