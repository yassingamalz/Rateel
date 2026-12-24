"""The history of U0.L1 on the real map (land.py): where the Qur'an came down, the lands, why Uthman had it copied, the caravans, Kufa. Every thing comes when its word is heard."""
import cv2, math, numpy as np, world as WD
from kit import ez, cl, CORAL
from things import *
from land import Land, CITY, dots
def trim(p, r0, r1):
    """a road begins and ends outside the buildings, so that it never runs over a name"""
    a, b = np.hypot(*(p - p[0]).T), np.hypot(*(p - p[-1]).T); q = p[(a >= r0) & (b >= r1)]; return q if len(q) > 3 else p
SOFTG = hx("#A9D3BF"); EL = dict(madina=0, sham=3, kufa=4, basra=4, bahrayn=2); ARM, ADH = (43.6, 40.), (47.4, 38.)
class History:
    def __init__(s, L, E):
        s.L, s.M = L, Land(E); at, S = L.at, L.S; A = lambda st, w, d=-.3: at(st, w) + d
        for k, h, z in (("makka", "مَكَّةُ", 62), ("madina", "الْمَدِينَةُ", 62), ("sham", "الشَّامُ", 62), ("kufa", "الْكُوفَةُ", 62), ("basra", "الْبَصْرَةُ", 62), ("yaman", "الْيَمَنُ", 62), ("bahrayn", "الْبَحْرَيْنِ", 62), ("rum", "بِلَادُ الرُّومِ", 84), ("fars", "فَارِسُ", 80), ("misr", "مِصْرُ", 80), ("iraq", "الْعِرَاقُ", 80), ("shamr", "الشَّامُ", 80), ("arab", "جَزِيرَةُ الْعَرَبِ", 84), ("armin", "أَرْمِينِيَةُ", 66), ("adhar", "أَذْرَبِيجَانُ", 66), ("h", "أَدْرِكْ هٰذِهِ الأُمَّةَ", 88), ("b", "رَوَاهُ الْبُخَارِيُّ", 54), ("hudh", "حُذَيْفَةُ", 58), ("zayd", "زَيْدُ بْنُ ثَابِتٍ<br>وَثَلَاثَةٌ مِنْ قُرَيْشٍ", 66), ("sulami", "أَبُو عَبْدِ الرَّحْمٰنِ<br>السُّلَمِيُّ", 66), ("asim", "عَاصِمٌ", 76), ("hafs", "حَفْصٌ", 76), ("you", "نَقْرَأُ الْيَوْمَ", 72)): L.label("m_" + k, h, z)
        s.w1 = [A("m01", "مَكَّةَ"), A("m01", "الْمَدِينَةِ")]; s.w2 = {k: A("m02", w) for k, w in (("shamr", "الشَّامُ"), ("iraq", "وَالْعِرَاقُ"), ("misr", "وَمِصْرُ"), ("fars", "وَفَارِسُ"), ("rum", "بِلَادُ"))}; s.w2["rum"] = A("m02", "الرُّومِ", -.8)
        s.w3 = [A("m03", w) for w in ("أَرْمِينِيَةَ", "وَأَذْرَبِيجَانَ", "اخْتَلَفَ", "الشَّامِ", "الْعِرَاقِ", "فَرَجَعَ", "أَدْرِكْ")]; s.w4 = [A("m04", "زَيْدَ"), A("m04", "فَنَسَخُوا"), A("m04", "الْمَصَاحِفِ")]
        s.w5 = [A("m05", "أَرْسَلَ"), A("m05", "قَارِئٍ")]; s.g5 = {k: at("m05", w) for k, w in (("makka", "مَكَّةَ"), ("sham", "وَالشَّامِ"), ("kufa", "وَالْكُوفَةِ"), ("basra", "وَالْبَصْرَةِ"), ("madina", "الْمَدِينَةِ"), ("yaman", "الْيَمَنِ"), ("bahrayn", "وَالْبَحْرَيْنِ"))}
        z = at("m05", "مِصْرٍ") + .2; s.go5 = dict(sham=z - .4, kufa=z + 2.4, basra=z + 4.4)   # they set out together, each arrives when its town is named
        s.w6 = [A("m06", w) for w in ("الْكُوفَةِ", "أَبُو", "عَاصِمٌ", "حَفْصٌ", "الْيَوْمَ")]
        s.win = [(S["m01"] + .1, S["s07"] - .25), (S["m02"] + .1, L.n0["s10"] - .8), (S["m06"] + .1, S["s12"] - .1)]
        s.bq = {}; s.K = [(-1, .1, (41.2, 23.4, 104)), (S["m01"], 6., (41.5, 23.6, 92)), (S["m02"] - 1.5, .1, (41, 25, 62)), (S["m02"] + .1, 3.2, (42, 31, 36)), (S["m03"] - .3, 2.4, (43, 33.4, 40)), (S["m04"] - .3, 2.4, (39.9, 24.9, 150)), (S["m05"] - .3, 2.4, (43.2, 28.8, 46)), (S["m06"] - 1.5, .1, (44.6, 30.8, 70)), (S["m06"] + .1, 2.6, (45.8, 32.05, 100))]
        for q in s.w1 + list(s.w2.values()) + s.w3[:2] + [s.w3[6]] + list(s.g5.values()) + s.w6[1:]: L.sound(q, "chime", "0.2")
        for q in [S["m02"] + .1, S["m03"] - .3, S["m04"] - .3, S["m05"] - .3, s.w3[5], s.w4[1]]: L.sound(q, "swish", "0.5")
    def cam(s, t):
        c = s.K[0][2]
        for a, d, q in s.K[1:]:
            e = ez((t - a) / d)
            if e > 0:
                z = math.exp(math.log(c[2]) * (1 - e) + math.log(q[2]) * e); w = e if abs(q[2] / c[2] - 1) < .3 else (1 / z - 1 / c[2]) / (1 / q[2] - 1 / c[2]); c = (c[0] * (1 - w) + q[0] * w, c[1] * (1 - w) + q[1] * w, z)
        return c
    def say(s, o, k, x, y, a, col=None, dark=.42):
        if a < .01: return
        w, h = s.L.label_size("m_" + k); m = np.exp(-((WD.X[None] - x) / (w * .62)) ** 2 - ((WD.Y - y) / (h * .6)) ** 2)[..., None] * dark * a; o[..., :3] = o[..., :3] * (1 - m) + hx("#06211C") * m; s.put(o, "m_" + k, x, y, a, CREAM if col is None else col)
    def put(s, o, key, x, y, a, col):
        """like L.say, but it glides with the map, without steps of a pixel"""
        A = s.L.E.tp(s.L.LAB[key])[0]
        if key not in s.bq: s.bq[key] = np.clip(cv2.resize(A, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), 0, 1)
        al = s.bq[key]; h, w = al.shape; al = al * a
        if s.L.PROBE is not None and a > .4: s.L.PROBE.append(("text", key, (al, x - w / 2, y - h / 2)))
        WD.put(o, np.dstack([al[..., None] * F(col), al]).astype(F), x - w / 2, y - h / 2)
    def town(s, o, k, size, a=1., dy=None, lit=1., name="under", an=None):
        """name = where its name stands: under, right, over (where no road passes); an = how much of the name is seen"""
        if a < .01: return
        s.M.town(o, k, EL.get(k, 1), size, a, lit, s.t); x, y = s.M.at(k); an = a if an is None else an; s.say(o, k, x, y + (dy or 20 + size * .28), an) if name == "under" else s.name(o, k, size, an, name)
    def name(s, o, k, size, a, name="right"):
        x, y = s.M.at(k); w = s.L.label_size("m_" + k)[0]; s.say(o, k, *((x + size * .66 + w / 2, y + 14) if name == "right" else (x, y - size * (.98 if k != "sham" else .72) - 20) if name == "over" else (x, y + 20 + size * .28)), a)
    def draw(s, out, t):
        for i, (a, b) in enumerate(s.win):
            k = ez((t - a) / .8) * (1 - ez((t - b) / .6))
            if k > .01: o = np.zeros_like(out); s.t = t; s.M.draw(o, s.cam(t), t, 1 + .0032 * cl((t - a) / 1.) * (t - a) / (1 + .02 * (t - a))); (s.one, s.two, s.six)[i](o, t); m = np.exp(-((WD.X[None] - 960) / 900) ** 4 - ((WD.Y - 70) / 120) ** 2)[..., None] * .7; o[..., :3] = o[..., :3] * (1 - m) + hx("#04201B") * m; out[..., :3] = out[..., :3] * (1 - k) + o[..., :3] * k
    def seen(s, t): return max(ez((t - a) / .8) * (1 - ez((t - b) / .6)) for a, b in s.win)
    def one(s, o, t):
        M = s.M; e = [ez((t - q) / .8) for q in s.w1]; dots(o, trim(M.road(CITY["makka"], CITY["madina"], 0) + F((-34, 0)) * np.sin(np.linspace(0, np.pi, 140))[:, None], 88, 52), ez((t - s.w1[0] - .5) / max(.6, s.w1[1] - s.w1[0] - .4)), t, .9)
        for q, k in zip(e, ("makka", "madina")): x, y = M.at(k); q > .01 and WD.lit_(o, np.exp(-((WD.X[None] - x) / 70) ** 2) * np.clip((y - WD.Y) / 80, 0, 1) * .45 * q)
        s.town(o, "madina", 130, .45 * ez((t - s.w1[0]) / .8) + .55 * e[1], name="right"); s.town(o, "makka", 130, e[0], name="right"); s.say(o, "arab", *M.p(46, 22.6), ez((t - s.L.S["m01"] - .8) / .8), SOFTG)
    def two(s, o, t):
        M, S = s.M, s.L.S; f = lambda a, b, d=.6: ez((t - a) / d) * (1 - ez((t - b) / .5)); e3, e4, e5 = S["m03"] - .4, S["m04"] - .4, S["m05"] - .4; z = M.cam[2]
        # the lands
        for k, q in (("shamr", (37.6, 33.9)), ("iraq", (43, 31.6)), ("misr", (27.8, 27.6)), ("fars", (54.5, 32.6)), ("rum", (32.4, 38.6))):
            a = f(s.w2[k], e3); x, y = M.p(*q); a > .01 and glow(o, x, y, 120, .4 * a * (k != "rum") * (1 - .6 * ez((t - s.w2[k] - .6) / 1.))); s.say(o, k, x, y, a, hx("#E9A08B") if k == "rum" else CREAM)
        s.say(o, "arab", *M.p(50.6, 22.4), f(S["m02"] + .8, e3), SOFTG)
        # why
        a = f(e3 + .6, e4)
        if a > .01:
            u = [ez((t - q) / 1.1) for q in (s.w3[3] - .5, s.w3[4] - .5)]; b = f(s.w3[5] - .2, e4)
            for q, c_, up, k in ((u[0], "sham", 60, ARM), (u[1], "kufa", -50, ADH)): q > .01 and dots(o, trim(M.road(CITY[c_], k, up), 66 if c_ == "sham" else 90, 78), q, t, a)
            for (q, i, k, col) in ((ARM, 0, "armin", GOLD), (ADH, 1, "adhar", CORAL)):
                x, y = M.p(*q); g = f(s.w3[i], e4); lx, ly = M.p(*((39.4, 40.2) if i == 0 else (51.6, 38.4))); s.say(o, k, lx, ly, g); v = ez((t - s.w3[3 + i]) / .6) * a
                if v > .01: opened(o, x, y, 124, v, .6, 3, wide=ez((t - s.w3[3 + i]) / .9), t=t + i); path(o, voice(curve((x - 70, y + 66), (x + 70, y + 66), 0), t + i, 14 * (1 + i), 30), col, 5, v)
            if b > .01: a_, b_ = M.p(43.4, 35.6), M.at("madina"); v = np.linspace(0, 1, 140); p = trim(np.stack([a_[0] + (b_[0] - a_[0]) * (1 - (1 - v) ** 3.2), a_[1] + (b_[1] - a_[1]) * v], 1), 0, 112); wy = Way(p, s.w3[5] - .1, s.w3[6] + .5); q = wy.u(t); dots(o, p, max(.02, q), t, b, col=CREAM); X, gone, sl, rt, go = wy.at(t); camel(o, X[0], X[1] + 12, 126, t, b * (1 - ez((t - s.w3[6] - 1.8) / .8)), rt, False, gone, sl, go); s.say(o, "hudh", X[0] - 34, X[1] + 52, b * (1 - ez((q - .74) / .12)))
            g = f(s.w3[6], e4); s.say(o, "h", 1480, 850, g); s.say(o, "b", 1480, 935, f(s.w3[6] + .5, e4), GOLD, .2)
        # the towns stand as long as they are needed
        five = ez((t - e5 - 1.4) / .8); [(s.town(o, c_, 94, max(a, five), an=a), five > .01 and s.name(o, c_, 94, five, "over" if c_ == "kufa" else "right")) for c_ in ("sham", "kufa")]; four = f(e4 + 1., e5, 1.); big = f(e4, e5); s.town(o, "madina", 74 + 24 * ez((t - e3) / 2) + 150 * ez((t - e4) / 2.4) * (1 - ez((t - e5) / 2.4)), 1., an=big); s.name(o, "madina", 74 + 24 * ez((t - e3) / 2), 1 - big); m2 = ez((t - S["m02"] - .1) / .6) * (1 - ez((t - e3) / .6)); s.town(o, "makka", 74 + 22 * five, m2 + five, name="right")
        if four > .01:   # the copying
            x, y = M.at("madina"); g = four * ez((t - s.w4[0] + .6) / .7); pile(o, 1500, 470 + 14 * (1 - g), 270, g); s.say(o, "zayd", 1500, 760, four * ez((t - s.w4[0]) / .6)); u = ez((t - s.w4[0] - .4) / 1.); u > 0 and light(o, curve((1355, 480), (x + 150, y - 90), 50, 120, u), four, 5)
            for i, (X, Y) in enumerate(((620, 330), (430, 480), (430, 680), (620, 850))):
                u = ez((t - s.w4[1] - .3 * i) / .8); g = ez((u - .7) / .3) * four
                if u > 0: light(o, curve((x - 140, y - 80), (X + 85, Y), 20, 120, u), .8 * four, 4, head=u < .98); opened(o, X, Y, 180, ez((u - .62) / .2) * four, .5, 4, wide=ez((t - s.w4[1] - .3 * i - .55) / .9), t=t + i)
        if five > .01:   # the caravans
            s.town(o, "basra", 94, five, name="over"); y = ez((t - s.g5["bahrayn"] + .4) / .5) * .75; s.town(o, "bahrayn", 88, y * five); mx, my = M.at("madina"); r0 = ez((t - s.w5[1]) / .5)
            for on, (k, up, dx, dy) in [(i, q) for i in (0, 1) for q in (("yaman", -110, 0, 0), ("bahrayn", 50, 0, 0), ("makka", -40, -84, 0), ("basra", 30, 92, -4), ("kufa", 80, -84, 4), ("sham", 50, -96, 0))]:
                g = s.g5[k]; old = k in ("yaman", "bahrayn"); go0 = s.go5.get(k, g - 2.4); u = ez((t - g + 1.5) / 1.7)
                if (t <= go0) if k != "makka" else (u <= .005): continue
                p = trim(M.road(CITY["madina"], CITY[k], up), 236 if k == "yaman" else 74, 0 if k == "yaman" else 168 if k == "sham" else 122 if k == "kufa" else 134 if k == "basra" else 78 if k != "makka" else 60); v = ez((t - g - .1) / .7)
                if k != "makka": wy = Way(p, go0, g + .2); u = wy.u(t); q, gone, sl, rt, go = wy.at(t)
                if not on: dots(o, p, u, t, (.55 if old else 1.) * five); continue
                if k == "makka": x, yy = M.at(k); a_, b_ = F((mx - 98, my - 6)), F((x + dx, yy + dy)); c_ = a_ + (b_ - a_) * u; opened(o, *c_, 82, min(1, u * 9) * five, .6, 3); lamp(o, c_[0] - 62, c_[1] - 14, 40, 1., min(1, u * 9) * five, t); continue   # near: the Mushaf and its reader's lamp go by themselves
                camel(o, q[0], q[1] + 10, 112, t, five * ez((t - go0) / .6) * (1 - v) * (.7 if old else 1.), rt, True, gone, sl, go)
                if k == "yaman": s.say(o, "yaman", 1056, 1012, .8 * ez((t - g + .3) / .5) * five)
                elif not old: x, yy = M.at(k); opened(o, x + dx, yy + dy, 82, v * five, .6, 3, wide=ez((t - g - .1) / .9), t=t); lamp(o, x + dx + (62 if dx > 0 else -62), yy + dy - 14, 40, v, v * five, t)
            g = ez((t - s.w5[0]) / .6) * five; opened(o, mx - 98, my - 6, 86, g, .6, 3, wide=ez((t - s.w5[0]) / 1.), t=t); lamp(o, mx - 166, my - 20, 44, r0, g * r0, t); v = cl((t - s.g5["madina"] + .3) / 1.2); 0 < v < 1 and glow(o, mx - 98, my - 6, 90, .8 * math.sin(math.pi * v))
    def six(s, o, t):
        M = s.M; o[..., :3] *= .82; w = s.w6; s.town(o, "kufa", 230, 1., 84); x, y = M.at("kufa"); g = ez((t - w[0]) / .6); opened(o, x - 200, y - 6, 140, g, .7, 4, wide=ez((t - w[0]) / 1.1), t=t); P = [(x + 130, y - 60), (1230, 360), (1310, 520), (1390, 680), (1470, 840)]
        for i, (k, dx) in enumerate((("sulami", 250), ("asim", 170), ("hafs", 170), ("you", 230))):
            u = ez((t - w[i + 1] + .3) / .9); a, b = P[i], P[i + 1]
            if u > 0: path(o, voice(curve(a, b, 12, 120, u), t, 9, 30), GOLD, 5, .95); q = ez((t - w[i + 1]) / .5); lamp(o, *b, 100, q, min(1, u * 2), t); s.say(o, k, b[0] + dx, b[1], q, GOLD if k == "you" else CREAM)
def hide_front(L, HI):
    """the bushes near the lens belong to the places, not to the map: they would cover its names"""
    front = L.world.front
    def f(out, t):
        k = HI.seen(t)
        if k > .99: return
        o = out.copy() if k > .01 else None; front(out, t)
        if o is not None: out[..., :3] = out[..., :3] * (1 - k) + o[..., :3] * k
    L.world.front = f
