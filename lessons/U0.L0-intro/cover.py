"""The YouTube cover of the intro. run: PYTHONPATH=../engine python cover.py [out.jpg]"""
import sys, numpy as np
import painted as P
def pave(s, w, sand=False, seed=0, d=None):   # on the cover the path is one clean, continuous way
    for c, k, a in (("#14523A", 46, .5), ("#8E7B55", 38, 1), ("#E9D9A8", 27, 1)): P.line(s.now, w + ((0, 4) if k == 46 else (0, 0)), P.hx(c), k, a)
P.Painted.pave = pave
import story as s
from importlib.util import spec_from_file_location as sp, module_from_spec as mo; q = sp("yt", "../tools/cover.py"); yt = mo(q); q.loader.exec_module(yt)
o = np.zeros((s.H, s.W, 3), s.F); s.M.draw(o, s.on(0, .95, -515, -374), 20, 12.3)
yt.cover(o, [("تَعَلَّمِ التَّجْوِيدَ", 196, "gold"), ("مِنَ الصِّفْرِ", 196, "cream")], sys.argv[1] if len(sys.argv) > 1 else "cover.jpg", x=600, y=325, gap=-36, emblem=(1450, 200, 290))
