"""Places and pieces of U2.L3. The helpers of the unit come from U2.L2 (and through it U2.L1: valley, head, doves, lamp, stream ...)."""
import importlib.util as _u, os
_d = os.path.dirname(os.path.abspath(__file__)); _s = _u.spec_from_file_location("l10scenes", os.path.join(_d, "../U2.L2-makhraj-al-jawf/scenes.py")); L10 = _u.module_from_spec(_s); _s.loader.exec_module(L10)
globals().update({k: v for k, v in vars(L10).items() if not k.startswith("_")}); _rec = L10._rec
# the three places of the throat on the painted head (pixels of the painting; book pp. 98-100): the folds, the tip of the epiglottis with the back wall, the back of the tongue with the end of the soft palate
AT = dict(aqsa=(1174, 849), wasat=(1272, 622), adna=(1246, 424)); FX, FY, FR = 350, 800, 178   # the folds seen from above, beside the head
def place_light(o, n, k, t=0., x=HX, y=HY, s=HS, r=100.): k > .01 and lamp(o, *px_(AT[n], x, y, s), r * s / 5.5 * (1 + .05 * math.sin(t * 3)), k)
def folds_view(o, p, t, k=1., x=FX, y=FY, r=FR):
    if k > .01: P.folds_top(o, x, y, r, p, t, k); I.ring(o, x, y, r * 1.02, r * 1.02, GOLD, .9 * k, 5)
