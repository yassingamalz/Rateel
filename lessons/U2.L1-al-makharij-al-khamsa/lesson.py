"""U2.L1, for now only the entrance and the first place: enough for the real frames of the story (the rest is written after the owner's yes)"""
import types, numpy as np
from kit import Stage, ez
from scenes import *
from entry import entry
class Way:
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None; s.t0 = 1e6
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
def setup(E):
    L = Stage(E, drift=0.); V = L.world = Way(E, L)
    def scene(o, t): valley(o, t); u = t - V.t0; 0 < u < .9 and I.glow(o, *HEART, 200 + 260 * u, GOLD, .55 * (1 - u / .9)); doves(o, t, V.t0, V.t0 + 3.6)
    V.scene = scene
    D = entry(L, E, 2, 0, UNIT, lambda o, t, u: valley(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=HEART, style="map", heart=20)
    V.t0 = D - .45; L.AU.append((V.t0, "audio/sfx/wings.wav", "0.35", None)); L.AU.append((V.t0 + 3.6, "audio/sfx/wings.wav", "0.25", None))   # the light opens while the entrance hands over
    L.nar("s01", D + .4, 6.); L.D_ = D; return L
