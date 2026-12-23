"""Rule: nothing touches the text. For a grid of moments it measures the distance in pixels between every text that stands still
and every other text, frame, line, bubble, cloud and person. check_gaps.py k n [step] ; prints what is nearer than MIN."""
import sys; k, n = int(sys.argv[1]), int(sys.argv[2]); step = float(sys.argv[3]) if len(sys.argv) > 3 else .5; sys.argv = ['x']
import importlib, os, cv2, numpy as np
sys.path.insert(0, os.getcwd())   # run it from the folder of the video
E = importlib.import_module('mF' if os.path.exists('mF.py') else 'mA'); import part2 as P2
MIN = 14; cv2.setNumThreads(1); W, H = E.W, E.H; lf = {}
f_ = E.FXB[0].__closure__; cells = dict(zip(E.FXB[0].__code__.co_freevars, [c.cell_contents for c in f_])); bgc = dict(zip(E.BGF.__code__.co_freevars, [c.cell_contents for c in E.BGF.__closure__]))
u1, u2 = E.FXS; c1 = dict(zip(u1.__code__.co_freevars, [c.cell_contents for c in u1.__closure__])); c2 = dict(zip(u2.__code__.co_freevars, [c.cell_contents for c in u2.__closure__])); g = c2['g']; S, r = g.S, g.r
VS = [(c1['V'], r['s05'], S['s06'] + .6), (g.V6, r['s06'], S['s07']), (g.V7, r['s07'], S['s08']), (g.V13, r['s13'], S['s14'])]
half = lambda m: cv2.resize(m, (W // 2, H // 2), interpolation=cv2.INTER_AREA) > .3
def full(al, x, y): cv = np.zeros((H, W, 4), np.float32); E.put(cv, np.dstack([al[..., None]] * 4), x, y); return cv[..., 3]
res = {}
for t in np.arange(1, E.TOTAL - 1.5, step)[k::n]:
    t = float(t); P2.PROBE = []; E.frame(t); pr, P2.PROBE = P2.PROBE, None; T, O = [], []
    for tr in E.TR:
        for j, key in enumerate(tr.k):
            e = tr.k[j + 1][0] if j + 1 < len(tr.k) else 1e6
            if key[2] is not None and key[0] + key[1] + .05 < t < e - .02: tx = any(hasattr(i, 'id') for i in key[2].it); (T if tx else O).append((f"{'text' if tx else 'shape'}@{key[0]:.1f}", half(key[2].draw(t)[..., 3])))
    for V, a, b in VS:
        if a < t < b: q = np.zeros((H, W, 4), np.float32); V.under(q, t); O.append(('verse line', half(q[..., 3])))
    if g.c8 + 2.4 < t < g.c9: q = np.zeros((H, W, 4), np.float32); g.REC2.draw(q, t); O.append(('shaykh', half(q[..., 3])))
    REC = cells.get('REC')
    if REC is not None and g.c5_ + 2.4 < t < g.c6: q = np.zeros((H, W, 4), np.float32); REC.draw(q, t); O.append(('shaykh', half(q[..., 3])))
    for kind, name, v in pr:
        if kind == 'text': T.append((name, half(full(*v))))
        elif kind == 'mask': O.append((name, half(v)))
        else:
            q = np.zeros((H // 2, W // 2), np.uint8)
            if kind == 'box': cv2.rectangle(q, (int(v[0] / 2), int(v[1] / 2)), (int(v[2] / 2), int(v[3] / 2)), 1, -1)
            else: cv2.ellipse(q, (int(v[0] / 2), int(v[1] / 2)), (int(v[2] / 2), int(v[3] / 2)), 0, 0, 360, 1, 2)
            O.append((name, q > 0))
    T = [(a, m) for a, m in T if m.any()]
    for i, (a, m) in enumerate(T):
        ys = np.where(m.any(1))[0]; xs = np.where(m.any(0))[0]; edge = min(ys[0], xs[0], H // 2 - 1 - ys[-1], W // 2 - 1 - xs[-1]) * 2
        d = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) * 2; L = [('screen edge', edge - 16)]
        for b, o in T[i + 1:] + O:
            if o.any(): L.append((b, float(d[o].min())))
        for b, v in L:
            if {b[:4], a[:4]} == {'text', 'fb'} or {b[:4], a[:4]} == {'text', 'fn'} or {a, b} == {'fn', 'fb'}: continue   # the same word, only its colour
            if v < MIN: q = res.setdefault((a, b), [t, t, v]); q[0] = min(q[0], t); q[1] = max(q[1], t); q[2] = min(q[2], v)
for (a, b), (t0, t1, v) in sorted(res.items(), key=lambda z: z[1][0]): print(f"{t0:7.1f}-{t1:6.1f}  {a} | {b}  {v:.0f}px")
