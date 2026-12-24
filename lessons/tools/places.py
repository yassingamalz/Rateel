"""check of the places on the painted islands: feet on the path, out of the lawn, things in front drawn behind or feet that meet.  PYTHONPATH=../engine python ../tools/places.py (from the intro)"""
import numpy as np, core as E, painted as P, islands as I
class T(P.Painted): pass
t = np.zeros((300, 200, 4), np.float32); t[20:280, 20:180] = 1
m = T(E, lambda k, h: __import__("cv2").resize(t, (int(h * .7), int(h))))
n = 0
for i in range(13):
    w = m.way[i]; L = m.log.get(i, [])
    for a, (nm, x0, x1, y, bw, bh, x) in enumerate(L):
        d = min(np.hypot(np.maximum(0, np.maximum(x0 - px, px - x1)), (y - 5 - py) * 1.4) for px, py in w); e = max((v / I.RX) ** 2 + ((y) / I.RY) ** 2 for v in (x0, x1)); B = []
        if d < 17: B.append("on the path")
        if e > .97: B.append(f"out of the lawn {e:.2f}")
        for nm2, u0, u1, v, *_ in L[:a]:
            if v > y + 3 and min(x1, u1) - max(x0, u0) > 6 and v - bh * 0 - y < 200 and (v - _[1]) < y: B.append(f"drawn over {nm2} that is nearer")
            if abs(v - y) < 16 and min(x1, u1) - max(x0, u0) > 14: B.append(f"foot meets {nm2}")
        if B: n += 1; print(i, nm, (round(x), y), "feet", round(x0), round(x1), "|", "; ".join(B))
print("to look at:", n)
