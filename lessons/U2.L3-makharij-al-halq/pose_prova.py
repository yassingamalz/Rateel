"""still sheet of the six positions, measured on the painting"""
import sys; sys.path[:0] = ["../engine", "../U2.L2-makhraj-al-jawf"]
import cv2, numpy as np, organs as O, headpaint as P; from scipy.spatial import cKDTree as K
F = np.float32; S = 5.5
def one(n, **k):
    p = dict(O.pose(n), **k); o = np.full((1080, 1920, 3), (.27, .27, .05), F); P.head(o, 803, 441, S, p, 0.); q = P.place(p); T = O.curve(q["T"], True, 8); m = len(P.VTOP); v = O.curve(np.vstack([q["v1"][:m], q["v1"][m:][::-1]]), True, 8); e = O.curve(q["e1"], True, 6); w = lambda y: np.interp(y, (300, 425, 507, 617, 727, 800), (1318, 1324, 1306, 1290, 1282, 1281))
    d, i = K(v[v[:, 1] > 335]).query(T); j = d.argmin(); print("%-7s tongue-soft palate %.1f mm at %s | epiglottis-wall %.1f mm | tongue-wall %.1f mm" % (n, d[j] / 5.5, T[j].round(), (w(e[:, 1]) - e[:, 0]).min() / 5.5, (w(T[:, 1]) - T[:, 0]).min() / 5.5)); return np.uint8(o[60:1060, 640:1420].clip(0, 1) * 255)
if __name__ == "__main__": cv2.imwrite("out/pose.jpg", cv2.resize(np.hstack([one(*a[:1], **a[1]) for a in (("fatha", {}), ("ayn", {}), ("haa", {}), ("ghayn", {}), ("khaa", {}), ("qaf", {}))]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
