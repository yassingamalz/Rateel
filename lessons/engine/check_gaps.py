"""Rule: nothing touches the text. From the folder of the lesson: check_gaps.py <k> <n> [step] [min px]   (run k = 0..n-1 together)
For a grid of moments it measures the distance in pixels between every text that stands still and every other text, frame, line, bubble,
cloud, shaykh and the screen edge; what is nearer than 14 px is printed. The scenery (trees, domes) is not measured: look at the stills.
Shapes drawn by the lesson itself are seen only if it calls L.probe(name, mask= | box= | ring=)."""
import os, sys
k, n = int(sys.argv[1]), int(sys.argv[2]); step = float(sys.argv[3]) if len(sys.argv) > 3 else .5; MIN = float(sys.argv[4]) if len(sys.argv) > 4 else 14
sys.path[:0] = [os.getcwd(), os.path.dirname(os.path.abspath(__file__))]
import cv2, numpy as np, core as E
L = E.load(); cv2.setNumThreads(1); W, H = E.W, E.H; half = lambda m: cv2.resize(m, (W // 2, H // 2), interpolation=cv2.INTER_AREA) > .3
def full(al, x, y): cv = np.zeros((H, W, 4), np.float32); E.put(cv, np.dstack([al[..., None]] * 4), x, y); return cv[..., 3]
res, bad = {}, 0
for t in np.arange(1, E.TOTAL - 1.5, step)[k::n]:
    t = float(t); L.PROBE = []; E.frame(t); pr, L.PROBE = L.PROBE, None; T, O = [], []
    for tr in E.TR:
        for j, key in enumerate(tr.k):
            e = tr.k[j + 1][0] if j + 1 < len(tr.k) else 1e6
            if key[2] is not None and key[0] + key[1] + .05 < t < e - .02: tx = any(hasattr(i, "id") for i in key[2].it); (T if tx else O).append((f"{'text' if tx else 'shape'}@{key[0]:.1f}", half(key[2].draw(t)[..., 3])))
    for V, a, b in L.verses:
        if a < t < b: q = np.zeros((H, W, 4), np.float32); V.under(q, t); O.append(("verse line", half(q[..., 3])))
    for q in L.shaykhs:
        z = q["ly"](q, t); moving = any(t0 < t < t0 + d for t0, d, *_ in L.world.moves[1:])
        if z and not moving: O.append(("shaykh", half(z[0][..., 3])))
    for kind, name, v in pr:
        if kind == "text": T.append((name, half(full(*v))))
        elif kind == "mask": O.append((name, half(v)))
        else:
            q = np.zeros((H // 2, W // 2), np.uint8); a = [int(c / 2) for c in v]
            cv2.rectangle(q, (a[0], a[1]), (a[2], a[3]), 1, -1) if kind == "box" else cv2.ellipse(q, (a[0], a[1]), (a[2], a[3]), 0, 0, 360, 1, 2); O.append((name, q > 0))
    T = [(a, m) for a, m in T if m.any()]
    for i, (a, m) in enumerate(T):
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]; Q = [("screen edge", min(ys[0], xs[0], H // 2 - 1 - ys[-1], W // 2 - 1 - xs[-1]) * 2 - 16)]; d = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) * 2
        for b, o in T[i + 1:] + O:
            if o.any() and not (b, a) == (a, b) and (m & o).sum() < .6 * min(m.sum(), o.sum()): Q.append((b, float(d[o].min())))   # the same word in another colour is not a neighbour
        for b, v in Q:
            if v < MIN: q = res.setdefault((a, b), [t, t, v]); q[0] = min(q[0], t); q[1] = max(q[1], t); q[2] = min(q[2], v)
for (a, b), (t0, t1, v) in sorted(res.items(), key=lambda z: z[1][0]): print(f"{t0:7.1f}-{t1:6.1f}  {a} | {b}  {v:.0f}px")
print(f"part {k}/{n}: {len(res)} to look at")
