"""The middle band (owner, 2026-12-26, whole app and all videos): what must be read or seen stays between y 130 and 950, because a phone at full screen cuts a 16:9 picture above and below. A preference, not a limit: if it costs much room or a better picture, the picture wins.
    python ../tools/safe.py                 from the folder of the lesson, after `run.py text`: every text (vowel signs too) every .6 seconds; LOOK = where it goes out (moments of travel, L.TRIP_ = [(from, seconds)], are left out)
    python ../tools/safe.py look 12 40.5 …  out/safe.jpg: the frames at those seconds with the band drawn"""
import os, sys; sys.path[:0] = [os.getcwd(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../engine")]
import core as E, cv2, numpy as np; from multiprocessing import Pool
Y0, Y1 = 130, 950
def pic(t): cv2.setNumThreads(1); L = E.load(); a = np.ascontiguousarray(E.frame(t))[..., :3]; a = np.uint8(np.clip(a, 0, 1) * 255) if a.dtype != np.uint8 else a.copy(); [cv2.line(a, (0, y), (1919, y), (0, 0, 255), 2) for y in (Y0, Y1)]; cv2.putText(a, f"{t:.1f}", (20, 60), 0, 1.6, (255, 255, 255), 3); return cv2.resize(a, (960, 540), interpolation=cv2.INTER_AREA)
def ask(ts):
    cv2.setNumThreads(1); L = E.load(); R = []
    for t in ts:
        L.PROBE = []; E.frame(t); q, L.PROBE = L.PROBE, None
        for kind, key, v in q:
            if kind == "text": al, x, y = v; ys = np.where((al > .3).any(1))[0]; len(ys) and R.append((t, key, y + ys.min(), y + ys.max()))
            elif kind == "box" and key == "time thread": R.append((t, key, v[1], v[3]))
    return R
if __name__ == "__main__":
    if sys.argv[1:2] == ["look"]:
        T = [float(x) for x in sys.argv[2:]]
        with Pool(4) as p: s = p.map(pic, T, 1)
        s += [s[0] * 0] * (-len(s) % 3); os.makedirs("out", exist_ok=True); cv2.imwrite("out/safe.jpg", np.vstack([np.hstack(s[i:i + 3]) for i in range(0, len(s), 3)]), [1, 88]); sys.exit()
    cv2.setNumThreads(0); L = E.load(); tr = getattr(L, "TRIP_", []); T = [t for t in np.arange(getattr(L, "D", 9.) + .5, E.TOTAL - .2, .6) if not any(a < t < a + d for a, d in tr)]
    from multiprocessing import get_context   # spawn: a fork after OpenCV has worked can stay locked for ever
    with get_context("spawn").Pool(4) as p: R = [r for q in p.map(ask, [T[i::16] for i in range(16)], 1) for r in q]
    B = {}
    for t, k, a, b in sorted(R):
        if a < Y0 or b > Y1: q = B.setdefault(k, [t, t, a, b]); q[1] = t; q[2] = min(q[2], a); q[3] = max(q[3], b)
    print("texts seen", len({r[1] for r in R}), "| moments", len(T)); [print("LOOK", k, "from %.1f to %.1f s: y %.0f - %.0f" % tuple(v)) for k, v in B.items()]; print(len(B), "to look at")
