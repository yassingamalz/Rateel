"""trial of the new positions ayn, qaf, ba on the painted head"""
import sys; sys.path[:0] = ["../engine", "."]; import cv2, numpy as np, organs as O, headpaint as P
from scipy.spatial import cKDTree as K_

G = O.curve(np.array([(836, 411), (850, 404), (866, 396), (890, 366), (922, 345), (978, 337), (1040, 337), (1098, 344)], float), n=20); S = []
for n in ("alif", "ayn", "qaf", "ba", "noon", "waw", "wawl", "rest"):
    p = O.pose(n); q = P.place(p); T = O.curve(q["T"], True, 12); E_ = O.curve(q["e1"], True, 8); k = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:k], q["v1"][k:][::-1]]), True, 8); d = lambda a, b: K_(b).query(a)[0].min() / 5.5; wl = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281)); w = lambda z: (wl(z[:, 1]) - z[:, 0])[(z[:, 1] > 300) & (z[:, 1] < 790)].min() / 5.5
    print("%-6s palate %.1f | soft palate %.1f | soft-wall %.1f | tongue-wall %.1f | epiglottis-wall %.1f | lips %.1f | ways" % (n, d(T, G), d(T, v[v[:, 1] > 335]), w(v), w(T), w(E_), (q["s1"][len(P.FLOORP) + 1][1] - q["u1"][1][1] - 1) / 5.5), [round(float(a), 2) for _, a in P.way(p)])
    o = np.zeros((1080, 1920, 3), np.float32) + np.float32((.16, .18, .02)); P.head(o, 700, 441, 5.5, p, 0.); [O.stream(o, l, 700, 441, 5.5, 1., grow=1.06, voice=1., k=k_, fold=P.FOLD, amp=.5, wide=.7) for l, k_ in P.way(p) if k_ > .02 and n != "rest"]; S.append(cv2.resize(np.uint8(o.clip(0, 1) * 255)[60:1060, 480:1300], (492, 600), interpolation=cv2.INTER_AREA)); cv2.putText(S[-1], n, (20, 580), 0, 1, (255, 255, 255), 2)
cv2.imwrite("out/pose.jpg", np.vstack([np.hstack(S[:4]), np.hstack(S[4:])]))
