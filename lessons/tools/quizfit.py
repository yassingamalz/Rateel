"""the answers of the quizzes stay INSIDE their containers (owner, 2026-12-25: «le scelte non devono essere mai sovrapposti con i loro contenitori»).
    python ../tools/quizfit.py        from the folder of the lesson, after `run.py text`
It draws the frame just before the time to think and measures the ink of the words (vowel signs too) against the free panel of the container, the part inside its border.
The panel comes from L.answers and from `L.QUIZ_IN = (left, top, right, bottom)`: how much of the container is border, as parts of its width and height (look at the painted container; without it .06, .12, .06, .12).
The words need free room inside the panel: 4% of the width at the sides, 10% of the height above and below. LOOK = larger container or smaller words, never a letter on the border."""
import os, sys; sys.path[:0] = [os.getcwd(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../engine")]
import core as E, numpy as np; L = E.load(); I = getattr(L, "QUIZ_IN", (.06, .12, .06, .12)); bad = 0
for st, R in L.rects.items():
    I = getattr(L, "QUIZ_IN", (.06, .12, .06, .12)); I = I[st] if isinstance(I, dict) else I
    t = L.quizzes[st][0] - .1; L.PROBE = []; E.frame(t); P, L.PROBE = L.PROBE, None; got = {}
    for kind, key, v in P:
        if kind == "text" and key in [st + r["id"] for r in R]: al, x, y = v; ys, xs = np.where(al > .3); got[key[-1]] = (x + xs.min(), y + ys.min(), x + xs.max(), y + ys.max())
    for r in R:
        b = got.get(r["id"])
        if not b: print("LOOK", st, r["id"], "words not found at", round(t, 1)); bad += 1; continue
        w, h = 2 * r["rx"], 2 * r["ry"]; m = ((b[0] - r["x"] + r["rx"]) / w - I[0], (b[1] - r["y"] + r["ry"]) / h - I[1], (r["x"] + r["rx"] - b[2]) / w - I[2], (r["y"] + r["ry"] - b[3]) / h - I[3]); ok = min(m[0], m[2]) >= .04 and min(m[1], m[3]) >= .10; bad += not ok
        print("ok  " if ok else "LOOK", st, r["id"], "free inside the panel: left %.0f%% above %.0f%% right %.0f%% below %.0f%%" % tuple(100 * q for q in m))
print(bad, "to look at")
