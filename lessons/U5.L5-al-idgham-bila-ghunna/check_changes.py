"""every change of every letter can be drawn: no letter is taken from an empty screen (run from this folder)"""
import os, sys; sys.path[:0] = [os.getcwd(), os.path.abspath("../engine")]
import core as E
L = E.load(); bad = 0
for tr in E.TR:
    for i, k in enumerate(tr.k):
        if k[1] <= 0: continue
        t0, d, p, o = (tuple(k) + (None,))[:4]
        for w, f in (("from", (lambda: o.snap(t0)) if o and p else lambda: tr.k[i - 1][2].draw(t0)), ("to", (lambda: p.draw(t0 + d)) if p else lambda: o.snap(t0 + d))):
            try: n = int((f()[..., 3] > .35).sum())
            except Exception as e: n = repr(e)[:90]
            if not isinstance(n, int) or n < 300: bad += 1; print(tr.name, round(t0, 2), w, n)
print("changes to look at:", bad)
