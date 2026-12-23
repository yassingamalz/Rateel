"""The smallest lesson: one letter, one verse, one quiz, the closing. It shows how the pieces are used, NOT a story to copy."""
import math, numpy as np
from kit import Stage, ez, cl
def setup(E):
    L = Stage(E); at, tx, pl, S, M, B = L.at, L.tx, L.pl, L.S, L.M, L.B
    # 1. the clock: voice, recitation, quiz, voice
    L.nar("s01", 1.6); L.nar("s02", .8, .5); r = L.recite("s02", "114006", 0., 6., .8); a, b = L.quiz("s03"); L.nar("s04", .7, 4.2)
    # 2. the way: where each part happens, and the hour
    c1, c2, c3 = S["s02"] - .1, S["s03"] - .1, S["s04"] - .1
    L.route(("city", 0, dict(hour="dusk")), ("hall", c1), ("garden", c2, dict(hour="deep")), ("city", c3, dict(hour="night")))
    # 3. the letters: (second, how long the change takes, what it becomes). B is born from M, and flows back into it
    M += [(0, 0, pl(L.moon())), (at("s01", "مَوْضُوعُنَا") - .5, 1.2, pl(tx("ن", 440, 1210, 400, L.GOLD))), (at("s01", "الْغُنَّةُ") - .6, 1.3, pl(tx("الْغُنَّةُ", 300, 960, 400, L.GOLD)))]
    B += [(at("s01", "الْيَوْمَ") - .5, 1.1, pl(tx("م", 440, 720, 400)), L.MM), (at("s01", "الْغُنَّةُ") - .6, 1.3, None, L.MM)]
    # 4. the shaykh and the verse (words from quran.com: curriculum/tools/quran.py words 114:6)
    x, y = L.shaykh("hall", 440, 690, flip=True, page=(c1 + 1.6, c2)); w = ["مِنَ", "ٱلْجِنَّةِ", "وَٱلنَّاسِ"]
    V = L.verse(w, 170, 1260, 400, r, 0., L.even(w, .2, 5.5), [("<w><i>مِنَ</i></w> <w><i>ٱلْجِ</i>نَّ<i>ةِ</i></w> <w><i>وَٱلنَّاسِ</i></w>", 2., 3.)]); M += [(c1 + .5, 1.8, pl(L.stars([(x, y, 30)]))), (at("s02", "سُورَةِ") - .5, 1.5, pl(V))]; L.quiet(at("s02", "سُورَةِ"), c2, 1260, 410)
    # 5. the quiz: three drops; the right one lights up
    q = L.n0["s03"] - .2; M += [(q, 1.6, pl(tx("أَيْنَ الْمِيمُ<q>؟</q>", 115, 960, 132))), (at("s03", 1, "x") - .4, 1.3, pl(tx("م", 400, 960, 400, L.GOLD)))]
    P = [(1450, 460), (960, 460), (470, 460)]; L.answers("s03", [(x, y, 150, 170) for x, y in P])
    for k, h in zip("abc", ("ن", "م", "ل")): L.label(k, h, 190)
    def drop(x, y, R): th = np.linspace(0, 2 * np.pi, 80); return np.stack([x + R * np.sin(th) * (1 - .35 * np.cos(th / 2) ** 8), y + 20 - R * np.cos(th) * (1 + .45 * np.exp(-(np.minimum(th, 2 * np.pi - th) / .35) ** 2))], 1)
    def behind(out, fg, t):
        for i, (x, y) in enumerate(P):
            k = ez((t - q - .8 - .25 * i) / .8) * (1 - ez((t - at("s03", 1, "x") + .4) / .7)); hot = ez((t - b) / .4) * (i == 1); dim = ez((t - b) / .5) * (i != 1)
            if k > .01: L.frame(out, drop(x, y, 150), drop(x, y, 156), k, hot, dim); L.say(out, "abc"[i], x, y + 20, k * (1 - .65 * dim), L.GOLD if i == 1 and t > b else L.CREAM)
        L.ghunna(out, t, (1080, 420), (840, 420), ez((t - at("s01", "الْيَوْمَ") - .7) / .4) * (1 - ez((t - at("s01", "الْغُنَّةُ") + .7) / .3)))
    L.behind.append(behind); L.over.append(lambda fg, t: L.think(fg, "s03", 740, t))
    # 6. the closing, the same for every lesson
    L.closing("s04", [("الْغُنَّةُ صَوْتٌ مِنَ الْخَيْشُومِ", at("s04", "الْغُنَّةُ")), ("تَكُونُ فِي النُّونِ وَالْمِيمِ", at("s04", "تَكُونُ"))], at("s04", "بَارَكَ") - .3, praise=at("s04", "أَحْسَنْتَ"))
    return L
