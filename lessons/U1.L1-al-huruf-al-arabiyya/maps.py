"""The map of U1.L1: from al-Andalus to Iraq (land.py of U0.L1 with a wider coast, coast.json: tools/coast.py). East and West have the same light: they are two orders, neither is wrong."""
import importlib.util as _u, json, os, sys
_d = os.path.dirname(os.path.abspath(__file__)); _o = os.path.join(_d, "../U0.L1-al-quran"); sys.path.append(_o)
_s = _u.spec_from_file_location("land_l1", os.path.join(_o, "land.py")); LA = _u.module_from_spec(_s); _s.loader.exec_module(LA)
LA.J = json.load(open(os.path.join(_d, "coast.json")))
LA.CITY.update(shatiba=(-.52, 38.99), misr=(31.24, 30.05), dimashq=(36.29, 33.51), basra=(47.8, 30.5))
LA.HILLS += [(-3.4, 37.1), (-5.2, 40.3), (.6, 42.6), (3.5, 35.6), (8.0, 46.3), (11.5, 46.9), (13.6, 42.3), (21.5, 41.6)]
LA.PALMS += [(5.4, 33.0), (10.0, 33.2), (21.6, 30.6)]
class Wide(LA.Land): area = ((-13, 62), (17, 53), 700)
CAM = dict(all=(19.5, 39.2, 31), west=(7.4, 39.6, 74), east=(32.0, 34.1, 74))
