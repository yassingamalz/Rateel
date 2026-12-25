"""The test of the mouth, before the video (ORGANS.md, «Checks»).
  moto.py text | film | tavola | check       -> out/prova-movimento.mp4, story/tavola-bocca.jpg
The sounds are of the voice of the channel (Orus): ا «آ», م inside «أَمْ», ن inside «أَنْ»; the times are read on the spectrum: when the energy over 550 Hz falls, the mouth has closed."""
import json, os, subprocess, sys; sys.path[:0] = ["../engine", "."]
import cv2, numpy as np, organs as O, headpaint as P
from multiprocessing import Pool
F = np.float32; W, H, FPS, D = 1920, 1080, 25, 11.; GOLD, CREAM = O.hx("#F0C060"), O.CREAM
KEYS = [(0, "rest", 1), (3.0, "alif", .55), (4.75, "rest", .7), (5.52, "fatha", .5), (5.79, "meem", .30), (7.35, "rest", .5), (7.92, "fatha", .5), (8.16, "noon", .32), (9.6, "rest", .7)]
VOICE = [(3.0, 4.0), (5.6, 6.8), (8.0, 8.85)]; BREATH = [(.3, 1.9)]; LET = [("a", 3.0, 4.5), ("m", 5.78, 7.2), ("n", 8.15, 9.4)]
J = [("a", "ا", 300), ("m", "مۡ", 300), ("n", "نۡ", 300), ("w", "و", 300), ("y", "يـ", 300)]
ez = O.ez; pose = lambda t: O.act(KEYS, t, VOICE, BREATH)
def bg(): y = np.linspace(0, 1, H, dtype=F)[:, None, None]; x = np.linspace(-1, 1, W, dtype=F)[None, :, None]; return (O.hx("#0D3530") * (1 - y) + O.hx("#082521") * y) * (1 - .18 * x * x)
def glyph(o, n, cx, cy, k, q=1., c=GOLD):
    a = cv2.imread(f"txt/{n}.png", cv2.IMREAD_UNCHANGED); a = (a[..., 3] if a.shape[2] == 4 else a[..., 0]).astype(F) / 255; ys, xs = np.where(a > .2); a = cv2.resize(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA); h, w = a.shape; x, y = max(0, int(cx - w / 2)), max(0, int(cy - h / 2)); s = o[y:y + h, x:x + w]; s += (c - s) * (a[:s.shape[0], :s.shape[1]] * k)[..., None]
def air(o, x, y, S, p, t):
    W_ = P.way(p)
    for a, b in BREATH:
        if a - .1 < t < b + .5: O.stream(o, W_[0][0], x, y, S, t, grow=ez((t - a) / .9) * 1.05, back=True, k=1 - ez((t - b + .3) / .6), wide=.9, fold=P.FOLD)
    for a, b in VOICE:
        if a - .5 < t < b + .4: [O.stream(o, l, x, y, S, t, grow=O.at_folds(l, P.FOLD) * ez((t - a + .5) / .42) + (1.06 - O.at_folds(l, P.FOLD)) * ez((t - a + .02) / .14), voice=p["voice"], k=q * (1 - ez((t - b) / .35)), fold=P.FOLD, amp=.5, wide=.7) for l, q in W_ if q > .02]   # the breath waits under the closed folds, then it is voice
def frame(t):
    o = bg() * np.ones((H, W, 3), F); p = pose(t); x, y, S = 860, 441, 5.5; no = O.way(p)[0][1] * p["voice"]; P.head(o, x, y, S, p, t, lit=dict(nose=.85 * no)); air(o, x, y, S, p, t); P.folds_top(o, 330, 790, 175, p, t)
    for a in np.linspace(0, 1, 22)[1:-1:2]: q = np.array([535, 790]) * (1 - a) + (P.at("folds", p, x, y, S) - (72, 0)) * a; cv2.circle(o, tuple(int(v) for v in q), 3, [float(v) for v in GOLD * .8], -1, cv2.LINE_AA)
    for n, a, b in LET: k = ez((t - a + .05) / .15) * (1 - ez((t - b) / .4)); k > .01 and glyph(o, n, 330, 285, k, .76)
    return np.uint8(o.clip(0, 1) * 255)
def part(a):
    i, n = a; cv2.setNumThreads(1); N = int(D * FPS); p = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", f"clips/p{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(N * i // n, N * (i + 1) // n): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def sound(f):
    """the sounds of a finished file, [(from, to)]: read again from the FILE that the owner will hear"""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.int16) / 32768.; e = np.array([np.sqrt((x[i:i + 320] ** 2).mean()) for i in range(0, len(x) - 320, 320)]) > .01; d = np.diff(np.r_[0, e.astype(int), 0]); return [(a * .02, b * .02) for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if b - a > 2]
def sync(f="out/prova-movimento.mp4"):
    R = sound(f); print("sound in the film", [(round(a, 2), round(b, 2)) for a, b in R], "movement", VOICE); assert len(R) == len(VOICE) and all(abs(a - c) < .08 and abs(b - d) < .12 for (a, b), (c, d) in zip(R, VOICE)), "voice and mouth are NOT together"
def film():
    os.makedirs("clips", exist_ok=True); os.makedirs("out", exist_ok=True)
    with Pool(4) as P: P.map(part, [(i, 8) for i in range(8)], 1)
    open("clips/l.txt", "w").write("".join(f"file p{i}.mp4\n" for i in range(8))); subprocess.run("ffmpeg -nostdin -y -loglevel error -f concat -i clips/l.txt -i audio/prova.wav -c:v copy -c:a aac -b:a 160k out/prova-movimento.mp4", shell=True, check=True); sync()
def check():
    """in numbers, frame by frame: the still parts stay still, nothing passes through, nothing jumps"""
    S = 8; m = lambda q: cv2.fillPoly(np.zeros((900, 900), np.uint8), [np.round(O.px(q, 200, 400, S) * 16).astype(np.int32)], 1, cv2.LINE_8, 4); C = O.curve
    bone = np.vstack([C(O.GUM, n=8), C(O.NASALF[:6], n=8), [(-.4, 22)], [(-.4, 11)], [(3, 9)]]); st = m(bone) | m(C(O.UPT, True, 8)); wall = np.zeros((900, 900), np.uint8); wall[:, int(200 + 82.6 * S):] = 1; old = None; R = []
    for f in range(int(D * FPS)):
        t = f / FPS; p = pose(t); q = O.parts(p); T = m(q["T"]); a = [(T & x).sum() / S / S for x in (st, m(q["vel"]), m(q["lt"]), m(q["jb"]), wall, m(q["ep"]))]; L = C(q["Tp"][3:15], n=8); pts = np.vstack([q["Tp"], q["velc"], q["ul"], q["ll"], q["epc"]]); v = 0 if old is None else np.hypot(*(pts - old).T).max(); old = pts; R.append((t, O.area(q["T"]), np.hypot(*np.diff(L, axis=0).T).sum(), v, *a))
    R = np.array(R); print("tongue: slice %.0f..%.0f mm2, back %.0f..%.0f mm; fastest point %.1f mm a frame at %.2f s" % (R[:, 1].min(), R[:, 1].max(), R[:, 2].min(), R[:, 2].max(), R[:, 3].max(), R[R[:, 3].argmax(), 0]))
    print("tongue inside: palate and upper tooth, soft palate, lower tooth, jaw, back wall, epiglottis (mm2):", R[:, 4:].max(0).round(1), "at", R[R[:, 4:].argmax(0), 0])
    for n in ("meem", "noon"): p = O.pose(n); q = O.parts(p); print(n, "lips apart %.1f mm" % (q["ul"][3, 1] - q["ll"][3, 1]), "| tip to gum %.1f mm" % np.hypot(*(C(O.GUM, n=20) - q["Tp"][3]).T).min(), "| ways open nose/mouth", [round(float(w), 2) for _, w in O.way(p)])
    for n in ("alif", "waw", "ya"): p = O.pose(n); q = O.parts(p); print(n, "soft palate to back wall %.1f mm" % min(np.interp(-b[1], -O.WALL[:, 1], O.WALL[:, 0]) - b[0] for b in q["velb"]), "| ways", [round(float(w), 2) for _, w in O.way(p)])
def paint():
    """the contacts measured on the PAINTED head (mm), and the finished film: what must stand still does, nothing jumps"""
    from scipy.spatial import cKDTree as K_
    G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); wall = np.array([(np.interp(y, (300, 425, 507), (1318, 1324, 1306)), y) for y in range(310, 480, 3)])
    for n in ("rest", "alif", "waw", "ya", "meem", "noon"):
        q = P.place(O.pose(n)); T = O.curve(q["T"], True, 12); k_ = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:k_], q["v1"][k_:][::-1]]), True, 8); d = lambda a, b: K_(b).query(a)[0].min() / P.S0; tip = O.curve(q["T"][2:6], n=12); up = q["u1"][1] + (0, 1); lo = q["s1"][len(P.FLOORP) + 1]
        print("%-5s lips %.1f | tip-gum %.1f | tongue-hard palate %.1f | tongue-soft palate %.1f | soft palate-wall %.1f mm" % (n, (lo[1] - up[1]) / P.S0, d(tip, G), d(T, G), d(T, v[v[:, 1] > 335]), d(v, wall)))
    c = cv2.VideoCapture("out/prova-movimento.mp4"); X = []
    while True:
        k, f = c.read()
        if not k: break
        X.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32))
    X = np.array(X); e = 57
    for n, (x, y, w, h) in dict(neck_bones=(1400, 440, 60, 560), hard_palate=(890 + e, 318, 180, 12), upper_tooth=(812 + e, 385, 12, 36), nape=(1560, 60, 240, 900)).items(): B = X[:, y:y + h, x:x + w]; q = np.abs(B - np.median(B, 0)); print("still:", n, "mean change %.2f of 255" % q.mean())
    q = np.abs(np.diff(X[:, ::2, ::2], axis=0)).mean((1, 2)); print("biggest change between two frames %.2f at %.2f s, usual %.2f" % (q.max(), (q.argmax() + 1) / FPS, np.median(q)))
TAB = [("rest", "Riposo", None, ["Labbra chiuse, denti appena staccati", "La lingua riempie la bocca", "Palato molle giù: si respira dal naso", "Corde socchiuse, nessuna voce"]), ("breath", "Respiro", None, ["Come a riposo", "Corde spalancate a V", "L'aria entra dal naso, passa dietro", "il palato molle e va giù"]),
 ("alif", "ا", "a", ["Libro p. 89: bocca aperta, lingua a riposo", "La mandibola gira e scende", "Palato molle su: naso chiuso", "La voce esce dalla bocca"]), ("waw", "و", "w", ["Libro p. 90: labbra a cerchio in avanti,", "si alza la parte più interna della lingua", "Palato molle su", "Tra lingua e palato resta una via aperta"]),
 ("ya", "ي", "y", ["Libro p. 91: mandibola un poco giù,", "si alza la metà della lingua", "Palato molle su", "Tra lingua e palato resta una via aperta"]), ("meem", "م", "m", ["Libro p. 87: le labbra si toccano", "Palato molle giù", "Bocca chiusa: la voce esce", "solo dal naso (ghunna)"]),
 ("noon", "ن", "n", ["Libro p. 112: la punta tocca la gengiva", "dei denti di sopra, labbra aperte", "Palato molle giù", "La voce esce dal naso (ghunna)"])]
def cell(a):
    n, tit, g, _ = a; cv2.setNumThreads(1); o = bg() * np.ones((H, W, 3), F); p = O.pose(n); x, y, S = 660, 441, 5.5; P.head(o, x, y, S, p, .3, lit=dict(nose=.85 * (n in ("meem", "noon"))))
    for l, q in P.way(p): (q > .02 and n != "rest") and O.stream(o, l, x, y, S, .9, voice=p["voice"], k=q, back=n == "breath", fold=P.FOLD, amp=.5, wide=.8)
    P.folds_top(o, 265, 850, 170, p, .35); g and glyph(o, g, 265, 350, 1., .74); return np.uint8(o.clip(0, 1) * 255)[:, 60:1300]
def tavola():
    from PIL import Image, ImageDraw, ImageFont
    with Pool(4) as P: I = P.map(cell, TAB, 1)
    w, h, e, g = 620, 540, 150, 18; f1, f2 = [ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf", z) for b, z in (("-Bold", 26), ("", 21))]; o = Image.new("RGB", (4 * w + 5 * g, 2 * (h + e + g) + g), (9, 33, 30)); d = ImageDraw.Draw(o)
    for i, (a, im) in enumerate(zip(TAB, I)):
        x, y = g + i % 4 * (w + g), g + i // 4 * (h + e + g); o.paste(Image.fromarray(im[..., ::-1]).resize((w, h), Image.LANCZOS), (x, y)); a[2] or d.text((x + 16, y + 14), a[1], font=f1, fill=(240, 192, 96)); [d.text((x + 6, y + h + 8 + 33 * k), l, font=f2, fill=(246, 235, 203)) for k, l in enumerate(a[3])]
    x, y = g + 3 * (w + g), 2 * g + h + e; [d.text((x + 10, y + 20 + 44 * k), l, font=f2, fill=(246, 235, 203)) for k, l in enumerate(["Chiaro = solo fiato", "Oro tremante = voce, dopo le corde", "Naso acceso = la voce passa di lì", "Tondo in basso = le corde viste dall'alto", "(la punta della V è davanti)", "", "Fermi sempre: denti di sopra, gengiva,", "palato duro, naso, parete della gola"])]
    o.save("story/tavola-bocca.jpg", quality=91)
if __name__ == "__main__":
    if "text" in sys.argv: os.makedirs("txt", exist_ok=True); json.dump([dict(id=i, html=h, size=s, lh=1.6, color="#ffffff") for i, h, s in J], open("txt/jobs.json", "w")); subprocess.run(["node", "../tools/text6.js", "txt/jobs.json", "txt", "../fonts/hafs.woff2"], check=True)
    for n in ("check", "tavola", "film", "paint"): n in sys.argv and globals()[n]()
