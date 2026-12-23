"""lesson of video A = same story as video B (epG/lessonF.py), in the painted world"""
import re
L9=open('../ep9/lesson9.py').read(); LF=open('../epG/lessonF.py').read()
head=L9[:L9.index('    nar("s01", 1.6)')]
tl=LF[LF.index('    nar("s01", 1.6)'):LF.index('    def bubble(out, *a): flatbub')]
bub=L9[L9.index('    def bubble(out, cx, cy, a, b, k):'):L9.index('    def light(out, fg, t):')]
li=LF[LF.index('    def light(out, fg, t):'):LF.index('    import world as WD, focus as FO')]
au=L9[L9.index('    AU.append((0, "audio/night.wav"'):]
s=head+tl+bub+li
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('Im("chrys", 950, 430, 470, sway=2.2)','Im("chrys", 930, 415, 900, sway=2.2)'); r('Im("butterfly", fx, fy, 760,','Im("butterfly", fx, fy, 900,')
s+='''    import world as WD, focus as FO
    LY, LX = E.SH - E.OV, E.SW - E.OV; sway = lambda t: (17 * math.sin(t * .21), 8 * math.sin(t * .27 + 1))
    def off(n, t):   # how far screen n is from its place, in pixels, vertically
        a, b, p, (dx, dy) = E.travel(t); return (0. if a == n else 1.2 * LY) if a == b else (-dy * p * LY if a == n else dy * (1 - p) * LY)
    class WL:   # same questions as the drawn world of video B
        @staticmethod
        def at(t): x, y = E.camera_px(t); return x, y, 1500. if "E" in E.travel(t)[:2] else 0.
    def offx(n, t):
        a, b, p, (dx, dy) = E.travel(t); return 0. if a == b else (-dx * p * LX if a == n else dx * (1 - p) * LX)
    SW["b"] = lambda t: (offx("B", t), off("B", t))
    SW["f"] = lambda t: (1070 + .75 * sway(t)[0], 1016 + .4 * sway(t)[1] + 1.1 * off("D", t))
    def drift(out, t):
        a, b, p, _ = E.travel(t); wet = (a == "D") * (1 - p) + (b == "D") * p if a != b else float(a == "D")
        if b != "E" or p < .7: FO.drift(out, lambda v: (*E.camera_px(v), 0.), t, wet > .5)
    def soft(out, t):   # while the shell is the subject only the far painted planes go soft
        q = 11 * ez((t - h4 + .2) / .7) * (1 - ez((t - e4 - .8) / .8))
        if q > .8: d = E.scr("D")[1]; y0, x0 = (E.SH - E.H) // 2, (E.SW - E.W) // 2; m = np.clip((.52 - d[y0:y0 + E.H, x0:x0 + E.W]) / .16, 0, 1)[..., None]; out[:] = out * (1 - m) + FO.lens(out, q) * m
    E.DRIFT = drift; E.SOFT = soft
    def under(fg, t):
        if hit - .3 < t < hit + 2.2: hinge.burst(fg, SH_, t, bubble)
        if r["s05"] < t < S["s06"] + .6: V.under(fg, t)
'''
r('REC.y = 690 - (1500 - hh_)','REC.y = 700 + off("E", t)'); r('REC.draw(ly, t)','REC.draw(ly, t); ly *= E.fade_("E", t)')
s+=au[:0] + au.replace('[under]','[under, U2]').replace('    return TRS, [light]','    AU.append((hit - .03, "audio/shut.wav", "0.8", None))\n    def bed(f, v, a, b):\n        while a < b - 1: d = min(40, b - a); AU.append((a, f, v, (0, d))); a += d\n    bed("audio/water.wav", "0.7", c6 + .3, c7 + 1); bed("audio/night.wav", "0.8", c7 + .6, TOTAL - .2)\n    return TRS, [light, L2]')
open('lessonA.py','w').write(s)
m=open('../ep9/m9.py').read()
def q(a,b,n=1):
    global m; assert m.count(a)==n,(m.count(a),a[:80]); m=m.replace(a,b)
q('from lesson9 import setup','from lessonA import setup'); q("    for f in FXB: f(out, fg, t)\n","    SOFT(out, t)\n    for f in FXB: f(out, fg, t)\n")
q("curtain(out, t); out +=","curtain(out, t); DRIFT(out, t); out +=")
q("    x, y = int(x), int(y); h, w = spr.shape[:2]; hh, ww = cv.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(ww, x + w), min(hh, y + h); s = spr[","    x, y = int(x), int(y); h, w = spr.shape[:2]; hh, ww = cv.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(ww, x + w), min(hh, y + h)\n    if x1 <= x0 or y1 <= y0: return\n    s = spr[")
g=open('../epG/mF.py').read(); i=g.index('    elif c == "part":'); j=g.index('    elif c == "assemble"',i); q('    elif c == "assemble"',g[i:j]+'    elif c == "assemble"'); open('mA.py','w').write(m)

