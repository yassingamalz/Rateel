"""what tongue, palate and lips touch in every position of this lesson (mm on the painted head), and which way is open; with the still sheet story/tavola-bocca.jpg: poses.py"""
import sys; sys.path[:0] = ["../engine", "."]; import cv2, numpy as np, organs as O, headpaint as P
from scipy.spatial import cKDTree as K_
G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); S = []
for n in ("rest", "dal", "meem", "fatha", "alif", "waw", "ya"):
    q = P.place(O.pose(n)); T = O.curve(q["T"], True, 12); k = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:k], q["v1"][k:][::-1]]), True, 8); d = lambda a, b: K_(b).query(a)[0].min() / 5.5; w = np.interp(v[:, 1], (300, 425, 507), (1318, 1324, 1306)) - v[:, 0]; i = T[:, 0].argmin()
    print("%-6s tongue-hard palate %.1f | tongue-soft palate %.1f | soft palate-back wall %.1f | lips apart %.1f | tip at %s | ways nose, mouth" % (n, d(T, G), d(T, v[v[:, 1] > 335]), w.min() / 5.5, (q["s1"][len(P.FLOORP) + 1][1] - q["u1"][1][1] - 1) / 5.5, T[i].round()), [round(float(w), 2) for _, w in P.way(O.pose(n))])
    o = np.zeros((1080, 1920, 3), np.float32) + np.float32((.16, .18, .02)); P.head(o, 700, 441, 5.5, O.pose(n), 0.); [O.stream(o, l, 700, 441, 5.5, 1., grow=1.06, voice=1., k=k_, fold=P.FOLD, amp=.5, wide=.7) for l, k_ in P.way(O.pose(n)) if k_ > .02 and n not in ("rest", "dal")]; S.append(cv2.resize(np.uint8(o.clip(0, 1) * 255)[60:1060, 480:1300], (492, 600), interpolation=cv2.INTER_AREA)); cv2.putText(S[-1], n, (20, 580), 0, 1, (255, 255, 255), 2)
S.append(S[0] * 0); cv2.imwrite("story/tavola-bocca.jpg", np.vstack([np.hstack(S[:4]), np.hstack(S[4:])]))
