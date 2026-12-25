"""Places and pieces of U2.L2. The helpers of the unit come from U2.L1 (valley, head, doves, slab, ribbon, hollow ...)."""
import importlib.util as _u, os
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l9scenes", os.path.join(_d, "../U2.L1-al-makharij-al-khamsa/scenes.py")); L9 = _u.module_from_spec(_s); _s.loader.exec_module(L9)
globals().update({k: v for k, v in vars(L9).items() if not k.startswith("_")}); _rec = L9._rec
