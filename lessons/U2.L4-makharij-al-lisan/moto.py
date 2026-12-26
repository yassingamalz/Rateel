"""The movement test of U2.L4 (ORGANS.md): the eighteen letters of the tongue, sakin after a hamza, with the voice of the channel; beside the head the same place from above or from the front.
  moto.py text | check | film | sync | sheet      -> out/prova-movimento.mp4, story/tavola-bocca.jpg
Take 2; ض and ظ from take 4 (in take 2 the ض bursts at its end, a mistake the book names, p. 219). Every sound was heard blind (ascolta.py): 18 of 18."""
import json, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np
from scenes import *
from scenes import F
from multiprocessing import get_context
from scipy.spatial import cKDTree as K
FPS, X, Y, S, N = 25, HX, HY, HS, 16
# letter: take, second of the take where the tile of ascolta.py begins, then in that tile: end of the vowel, opening of the closed place (or None), end of the sound
C = dict(qaf=(2, -.02, .19, .28, .46), kaf=(2, 1.58, .19, .40, .56), jim=(2, 3.40, .19, .42, .56), shin=(2, 5.12, .17, None, .61), yal=(2, 6.56, .24, None, .69), dad=(4, -.04, .23, None, .66), lami=(2, 9.68, .17, None, .66), noon=(2, 11.20, .19, None, .64), ra=(2, 12.64, .17, None, .59),
         tah=(2, 13.98, .17, .26, .45), daal=(2, 15.30, .14, .46, .54), taa=(2, 16.68, .14, .38, .50), sad=(2, 18.02, .17, None, .53), seen=(2, 19.34, .15, None, .58), zay=(2, 20.68, .17, None, .57), zah=(4, 14.84, .20, None, .72), thal=(2, 23.34, .17, None, .47), tha=(2, 24.64, .14, None, .50))
Z, z_ = {}, 1.75
for i, l in enumerate(LETTERS): z_ += .45 if i and OF[l] != OF[LETTERS[i - 1]] else 0; Z[l] = z_; z_ += 2.45   # a little more time when the place changes
D = z_ + .4; V1 = {k: Z[k] + v[2] for k, v in C.items()}; REL = {k: v[3] and Z[k] + v[3] for k, v in C.items()}; END = {k: Z[k] + v[4] for k, v in C.items()}
QUICK = dict(jaw=(0., 1.), lips=(0., .9), tongue=(0., .95), vel=(0., .9)); HOLD = .95   # the letter stays seen a moment after its sound
BREATH, ECHO = ("kaf", "shin", "taa", "sad", "seen", "tha"), ("qaf", "jim", "tah", "daal")   # only breath after the vowel · the held sound comes out with a small sound of its own
KEYS = [(0, "rest", 1)]
for l in LETTERS: KEYS += [(Z[l] - .10, "fatha", .75), (V1[l] + .02, l, .27, {k: v for k, v in QUICK.items() if k != "vel" or l != "noon"})]
KEYS += [(D - .2, "rest", .9)]
VOICE = [iv for l in LETTERS for iv in ([(Z[l], V1[l])] if l in BREATH else [(Z[l], V1[l]), (REL[l], END[l])] if l in ("qaf", "tah") else [(Z[l], END[l])])]; BLOW = [(REL[l] or V1[l], END[l]) for l in BREATH]
FOLDS = [(V1[l], END[l] + HOLD, .15, 0.) for l in BREATH]
def pose(t):
    p = O.folds_at(O.act(KEYS, t, VOICE, [(.1, 1.0)]), t, FOLDS)
    for l in ("kaf", "taa") + ECHO:   # the closed place opens a little, the jaw does not move (p. 185, 187)
        u = .30 * ez((t - REL[l] + .03) / .07) * (1 - ez((t - END[l] - HOLD + .25) / .3))
        if u > .005: q = O.pose("fatha"); p = O.mix(p, q, dict(tongue=u, all=0.))
    return p
win = lambda t, a, b, d0=.12, d1=.3: ez((t - a) / d0) * (1 - ez((t - b) / d1)); _b = {}
T_ = {"s_" + l: f"أَ{AR[l]}ْ" for l in LETTERS}; T_.update(p_qaf="أَقْصَى اللِّسَانِ", p_wasat="وَسَطُ اللِّسَانِ", p_edge="حَافَةُ اللِّسَانِ", p_tip="طَرَفُ اللِّسَانِ")
PART = dict(qaf="p_qaf", kaf="p_qaf", wasat="p_wasat", dad="p_edge", lami="p_edge")
def glyph(o, n, cx, cy, k, q=1., c=GOLD):
    if n not in _b: a = cv2.imread(f"txt/{n}.png", -1); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); _b[n] = cv2.resize(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
    a = _b[n]; stamp(o, np.dstack([a[..., None] * F(c), a]).astype(F), cx, cy, k)
def frac(line, g): d = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]; q = (F(AT12[g][:2]) - P.TOOTH) / P.S0 * (1, -1); i = np.hypot(*(line - q).T).argmin(); return d[i] / d[-1]
def flow(o, p, t):
    W_ = P.way(p); f = lambda l: O.at_folds(l, P.FOLD)
    if t < 1.5: O.stream(o, W_[0][0], X, Y, S, t, grow=ez((t - .1) / .8) * 1.05, back=True, k=1 - ez((t - .85) / .5), wide=.9, fold=P.FOLD)
    for l in LETTERS:
        if not Z[l] - .4 < t < END[l] + .6: continue
        g = OF[l]; mouth = W_[1][0]; c = frac(mouth, g); on = ez((t - V1[l] + .06) / .08); shut = on * (1 - ez((t - REL[l]) / .06)) if REL[l] else 0.   # 1 = the place is closed: the sound comes as far as it and waits
        br = l in BREATH; off = 1 - ez((t - END[l] + (0 if br else .02)) / (.35 if br else .18)); v = (1 - on) if br else 1.; far = 1.06 * (1 - shut) + (c + .015) * shut; gr = f(mouth) * ez((t - Z[l] + .4) / .36) + (far - f(mouth)) * ez((t - Z[l] + .02) / .1)
        wide = dict(shin=1.35, yal=.8).get(l, .75 if not br else 1.); kn = W_[0][1] if l == "noon" else 0.; side = .6 if g in ("dad", "lami", "ra") else 1.   # at the sides of the tongue or through the small gap: behind the middle slice, so it is paler
        O.stream(o, mouth, X, Y, S, t, grow=gr, voice=v * ez((t - Z[l] + .05) / .08), k=off * (1 - kn) * (1 - on * (1 - side)), fold=P.FOLD, amp=.5, wide=.7 * (1 - on) + wide * on)
        kn > .02 and O.stream(o, W_[0][0], X, Y, S, t, grow=1.06, voice=1., k=off * kn, fold=P.FOLD, amp=.5, wide=.7)
def picture(o, g, k, lit, t):
    if g in FACE: face(o, g, 350, 585, 285 if g == "ra" else 430, k, lit)
    else: top_view(o, g, 350, 585, 410 if g in ("dad", "lami", "noon", "nit") else 480, k, lit)
def frame(t):
    if "b" not in _b: _b["b"] = new(); hollow10(_b["b"])
    o = _b["b"].copy(); p = pose(t); P.head(o, X, Y, S, p, t, lit=dict(nose=.85 * O.way(p)[0][1] * p["voice"])); flow(o, p, t)
    for g, L in GROUP.items():
        a, b = Z[L[0]] - .42, END[L[-1]] + 1.15; k = win(t, a, b, .25, .25)
        if k > .01: lit = max(win(t, V1[l] - .05, END[l] + HOLD, .12, .3) for l in L); touch(o, g, .8 * lit, t); picture(o, g, k, lit, t); glyph(o, PART.get(g, "p_tip"), 350, 890, k, .38, CREAM)
    for l in LETTERS: k = win(t, Z[l] - .40, END[l] + 1.12, .2, .22); k > .01 and glyph(o, "s_" + l, 350, 225, k, .40)
    return np.uint8(o.clip(0, 1) * 255)
G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); wall = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
def dist(p):
    """mm on the painting: tongue to hard palate, to soft palate, to the edge of the upper and of the lower front tooth"""
    q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8); e = np.array(P.TOOTH); lo = P.spin(np.array([(823, 541)]), q["jaw"])[0]; return K(G).query(T)[0].min() / 5.5, K(v[v[:, 1] > 335]).query(T)[0].min() / 5.5, np.hypot(*(T - e).T).min() / 5.5, np.hypot(*(T - lo).T).min() / 5.5
def part(i):
    cv2.setNumThreads(1); n = int(D * FPS); p = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "1", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", f"clips/p{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(n * i // N, n * (i + 1) // N): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, F)
def sound():
    y = np.zeros(int(D * 24000), F); T = {n: rd(f"whole/prova-{n}.clean.wav") for n in (2, 4)}
    for l, (n, a, v, r, e) in C.items():
        i0 = int(round((a) * 24000)); s = np.pad(T[n], (2400, 0))[i0 + 2400:i0 + 2400 + int((e + .03) * 24000)].copy(); s[:200] *= np.linspace(0, 1, 200); s[-900:] *= np.linspace(1, 0, 900); i = int(Z[l] * 24000); y[i:i + len(s)] = s
    subprocess.run("ffmpeg -nostdin -y -loglevel error -f f32le -ar 24000 -ac 1 -i - audio/prova.wav".split(), input=y.tobytes(), check=True); subprocess.run("ffmpeg -nostdin -y -loglevel error -i audio/prova.wav -b:a 128k audio/prova.mp3".split(), check=True)
def film():
    sound()
    with get_context("spawn").Pool(4) as p: p.map(part, range(N), 1)
    open("clips/l.txt", "w").write("".join(f"file p{i}.mp4\n" for i in range(N))); subprocess.run("ffmpeg -nostdin -y -loglevel error -f concat -i clips/l.txt -i audio/prova.wav -c:v copy -c:a aac -b:a 160k -movflags +faststart out/prova-movimento.mp4", shell=True, check=True)
def _m(f):
    t = f / FPS; p = pose(t); q = P.place(p); T = O.curve(q["T"], True, 8); a = T[(T[:, 0] > 836) & (T[:, 0] < 1098)]; m = len(P.VTOP); v = np.vstack([q["v1"][:m], q["v1"][m:][::-1]]).astype(np.float32); ins = max(cv2.pointPolygonTest(v, (float(x), float(y)), True) for x, y in T[::3])
    return t, (np.interp(a[:, 0], G[:, 0], G[:, 1]) - a[:, 1]).max() / 5.5 if len(a) else -9, (T[:, 0] - wall(T[:, 1])).max() / 5.5, ins / 5.5, O.way(p)[0][1] * p["voice"], np.vstack([q["T"], q["v1"], q["s1"], q["e1"], q["u1"]])
def check():
    for l in LETTERS: t = min(V1[l] + .06, (V1[l] + (REL[l] or END[l])) / 2 + .02); p = pose(t); print("%-5s %5.2f  hard %.1f soft %.1f upper edge %.1f lower edge %.1f mm | folds %.2f voice %.2f nose %.2f" % (l, t, *dist(p), p["folds"], p["voice"], O.way(p)[0][1] * p["voice"]) + (" | opened: %.1f mm" % min(dist(pose(REL[l] + .08))[:2]) if REL[l] else ""))
    with get_context("spawn").Pool(4) as o: R = o.map(_m, range(int(D * FPS)), 20)
    st = np.r_[0, [np.hypot(*(b[5] - a[5]).T).max() / 5.5 for a, b in zip(R, R[1:])]]; A = np.array([r[:5] for r in R]); no = [(Z["noon"] - .1 > t or t > END["noon"] + .3) for t in A[:, 0]]; i = st.argmax()
    print("deepest inside (mm): palate %.1f, back wall %.1f, soft palate %.1f | fastest %.1f mm a frame at %.2f | voice in the nose outside of the ن at most %.3f" % (*A[:, 1:4].max(0), st[i], A[i, 0], A[no, 4].max()))
def sync(f="out/prova-movimento.mp4"):
    """the FILE: where every sound begins, against the plan; frames; flashes"""
    x = rd(f); v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vf", "crop=1100:1080:820:0,scale=220:216", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 216, 220).astype(F); d = np.r_[0, np.abs(np.diff(v, axis=0)).mean((1, 2))]
    k = np.array([d[i] / (np.median(np.r_[d[max(0, i - 4):i], d[i + 1:i + 5]]) + .15) for i in range(len(d))]); e = np.sqrt(np.convolve(x ** 2, np.ones(240) / 240, "same")); print("frames", len(v), "of", int(D * FPS), "| largest jump x%.1f at %.2f" % (k.max(), k.argmax() / 25))
    for n in C: a = int((Z[n] - .3) * 24000); w = e[a:a + 14400]; b = a / 24000 + np.argmax(w > .06 * w.max()) / 24000; j = round(V1[n] * 25); print("%-5s sound %.2f planned %.2f | picture moves most at %.2f (letter %.2f)" % (n, b, Z[n], (j - 8 + d[j - 8:j + 6].argmax()) / 25, V1[n]))
def _s(l): cv2.setNumThreads(1); return cv2.resize(frame(V1[l] + .7 * ((REL[l] or END[l]) - V1[l]))[60:1060, 60:1560], None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA)
def sheet():
    with get_context("spawn").Pool(4) as p: s = p.map(_s, LETTERS, 1)
    for n, L in (("tavola-bocca", range(18)),): cv2.imwrite(f"story/{n}.jpg", np.vstack([np.hstack(s[i:i + 3]) for i in range(0, 18, 3)]), [1, 90])
if __name__ == "__main__":
    if "text" in sys.argv: json.dump([dict(id=i, html=h, size=270 if i[0] == "s" else 160, lh=1.7, color="#ffffff") for i, h in T_.items()], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True); json.dump([dict(id="s_yal", html="أَيْ", size=230, lh=1.7, color="#ffffff")], open("txt/j2.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/j2.json", "txt", "../fonts/cover.woff2"], check=True)
    for n in ("check", "film", "sync", "sheet"): n in sys.argv and globals()[n]()
