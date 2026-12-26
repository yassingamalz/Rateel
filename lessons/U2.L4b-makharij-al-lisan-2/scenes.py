"""Places and pieces of U2.L4 part 2: those of part 1 (its scenes.py holds both parts), and what only this part has."""
import importlib.util as _u, os, sys
_d = os.path.dirname(os.path.abspath(__file__)); _p1 = os.path.join(_d, "../U2.L4-makharij-al-lisan"); _s = _u.spec_from_file_location("l12scenes", os.path.join(_p1, "scenes.py")); L12 = _u.module_from_spec(_s); _s.loader.exec_module(L12)
globals().update({k: v for k, v in vars(L12).items() if not k.startswith("__") and k not in ("_d", "_s")}); _p1 in sys.path or sys.path.append(_p1)   # moto.py (the approved movement test) stays in part 1
