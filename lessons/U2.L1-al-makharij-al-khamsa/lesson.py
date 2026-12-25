"""U2.L1, for now only the entrance and the first place: enough for the real frames of the story (the rest is written after the owner's yes)"""
import types, numpy as np
from kit import Stage, ez
from scenes import *
from entry import entry
class Way:
    def __init__(s, E, L): s.L = L; s.cam = types.SimpleNamespace(at=lambda t: (0., 0., 0.)); s.moves = [(0, 0, "room", (0, 0))]; s.stops = []; s.first = {}; s.scene = None
    def visible(s, *a): return True
    def background(s, t): o = new(); s.scene(o, t); return o
    def front(s, out, t): pass
def setup(E):
    L = Stage(E, drift=0.); V = L.world = Way(E, L); V.scene = lambda o, t: valley(o, t)
    D = entry(L, E, 2, 0, UNIT, lambda o, t, u: valley(o, t, (1 + .5 * (1 - ez(u / .98)) ** 2, 960, 540)), moon=AYN[0][:2], style="map", heart=24)
    L.nar("s01", D + .4, 6.)
    L.M.append((0, 0, L.pl(L.sh(E.constellation(AYN, AYN_WAY, D - .62))))); L.D_ = D; return L
