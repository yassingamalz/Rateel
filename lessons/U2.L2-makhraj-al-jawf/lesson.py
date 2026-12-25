"""U2.L2 «مَخْرَجُ الْجَوْفِ». Story in NOTES.md. So far: the entrance, the name of the lesson, down to the channel and its three shapes (sample for the owner, ingresso.py)."""
import math, types, cv2, numpy as np
from kit import Stage, ez
from scenes import *
from scenes import F
from entry import entry
cl = lambda x, a=0., b=1.: max(a, min(b, x)); win = lambda t, a, b, d0=.6, d1=.5: ez((t - a) / d0) * (1 - ez((t - b) / d1))
class Way:
    """the places of this lesson in place of places.Places: the camera moves are inside scene()"""
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
DV = 3.4   # slower than U2.L1 (2.2), asked by the owner
def zoomed(c, fn, u, z1, cx, cy):
    """fn's frame, nearer round cx, cy; u 0 = as it is, 1 = z1 times"""
    if u <= .001: return fn(c)
    a = new(); fn(a); z = math.exp(math.log(z1) * min(u, 1.)); w = (1 / z - 1) / (1 / z1 - 1); X, Y = 960 + (cx - 960) * w, 540 + (cy - 540) * w; c[:] = cv2.warpAffine(a, F([[z, 0, 960 - X * z], [0, z, 540 - Y * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def over_(o, fn, q):
    if q >= 1: return fn(o)
    if q > 0: c = new(); fn(c); o += (c - o) * q
def dive(o, t, T, A, B, d=DV):
    p = cl((t - T) / d); q = ez((p - .40) / .20); q < 1 and zoomed(o, A[0], (2 * p) ** 2, *A[1:]); over_(o, lambda c: zoomed(c, B[0], (2 * (1 - p)) ** 2, *B[1:]), q)
def shape_at(t, keys):
    """keys = [(second when it is reached, name, how long it takes)]"""
    s = SHAPES[keys[0][1]]
    for a, n, d in keys[1:]: s = mixs(s, SHAPES[n], ez((t - a + d) / d))
    return s
def setup(E):
    L = Stage(E, drift=0.); V = L.world = Way(E, L)
    D = entry(L, E, 2, 1, UNIT, lambda o, t, u: valley10(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=HEART, style="map", heart=20)
    T0 = D - .45; TT = D + 1.9; T2 = D + 5.6; Y1, W1, A1 = T2 + DV + 4.4, T2 + DV + 8., T2 + DV + 11.4
    L.label("tit", "مَخْرَجُ الْجَوْفِ", 300); L.t = L.end = A1 + 2.2; V.D = L.D = D; L.sound(T0, "chime", "0.45"); L.sound(T2 + .3, "swish", "0.12")
    sh = [(0, "alif", 1), (Y1, "yaa", 1.5), (W1, "waa", 1.6), (A1, "alif", 1.5)]
    def land(o, t): valley10(o, t); u = t - T0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); doves(o, t, T0, T2 - .3); k = win(t, TT, T2 + .1, .8, .6); k > .01 and L.say(o, "tit", 960, 850, k, GOLD, .8)
    def canal(o, t): bank(o, t); duct(o, t, shape_at(t, sh))
    def scene(o, t):
        if t < D - .7: return   # the entrance hands over in the last .5 s: the place must already be there
        if t < T2: return land(o, t)
        if t < T2 + DV: return dive(o, t, T2, (lambda c: land(c, t), 8., 915, 628), (lambda c: canal(c, t), 3.3, 960, 600))
        canal(o, t)
    V.scene = scene; return L
