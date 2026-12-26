"""U2.L3 «مَخَارِجُ الْحَلْقِ». Story in NOTES.md. FIRST PIECE ONLY (sample for the owner, without voice): the entrance, the well after sunrise, down the shaft floor by floor. The whole lesson takes its place after the owner's yes."""
import cv2, math, types, numpy as np
from kit import Stage, ez
from scenes import *
from scenes import F
from entry import entry
import art as A
cl = lambda x, a=0., b=1.: max(a, min(b, x)); win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
DV, STOP = 3.6, 1.3   # seconds between two places (owner); seconds on each floor in this sample
class Way:
    def __init__(s, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
MOUTH = (960, 826)   # the mouth of the well in the picture l11b_topcut
def arrive(o, t, u): well_top(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540))
def setup(E):
    L = Stage(E, drift=0.); V = L.world = Way(L)
    D = entry(L, E, 2, 2, UNIT, arrive, moon=HEART, style="map", heart=20, spaced=True); T0 = D - .45; T1 = D + 4.2
    DOWN = [(T1, 0, 0), (T1 + DV + STOP, 0, PITCH), (T1 + 2 * (DV + STOP), PITCH, 2 * PITCH + 60)]   # start, from, to
    def cam_y(t): y = 0.; [y := a + (b - a) * ez((t - q) / DV) for q, a, b in DOWN[1:] if t > q]; return y
    def shaft_at(o, t):
        y = cam_y(t); inside_well(o, y)
        for i, (f, fy) in enumerate(FLOORY.items()):
            at = T1 + DV + i * (DV + STOP) - .5; k = ez((t - at) / .7)
            if k > .01 and abs(fy - y) < 1100: A.tx(o, f, 960, 975 + fy - y, 0, CREAM, k * (1 - ez(max(0., y - fy - 70) / 200)), q=.34); [A.tx(o, n, x, 285 + fy - y, 0, k=ez((t - at - .25 - .25 * j) / .6), q=.62) for j, (n, x) in enumerate(zip(A.LET[f], NX))]
        v = ez((t - T1 - 1.6) / 2.2); bucket(o, 960 + 5 * math.sin(t * 1.3), -120 + 700 * v + 5 * math.sin(t * .9), 230, -20)
    def land(o, t):
        well_top(o, t); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); doves(o, t, T0, T0 + 3.4)
    def near(o, fn, z, x, y):
        a = new(); fn(a); o[:] = cv2.warpAffine(a, F([[z, 0, x - z * x], [0, z, y - z * y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def scene(o, t):
        if t < D - .7: return
        if t < T1: return land(o, t)
        if t >= T1 + DV: return shaft_at(o, t)
        p = (t - T1) / DV; q = ez((p - .42) / .22)   # into the mouth of the well, then the wall comes nearer to its true size
        if q < 1: near(o, lambda c: land(c, t), math.exp(math.log(7.) * min(1., p / .64) ** 2), *MOUTH)
        if q > 0: c = new(); near(c, lambda b: shaft_at(b, t), 1 + 1.2 * max(0., 1 - (p - .40) / .60) ** 2, 960, 540); o += (c - o) * q
    V.scene = scene; L.D, L.T1 = D, T1; L.t = DOWN[-1][0] + DV + 2.2; return L
