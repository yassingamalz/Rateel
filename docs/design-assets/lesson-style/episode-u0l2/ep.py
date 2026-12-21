#!/usr/bin/env python3
"""Episode renderer (anime lesson, code animation on Codex key frames).
python ep.py jobs            -> txt/jobs.json for text.js
python ep.py still <shot> <t> -> preview frame
python ep.py render [shots]  -> clips/<shot>.mp4 + audio
python ep.py assemble        -> out/episode.mp4
Source key frames 1664x936 (kf/), depth maps (depth/), text PNGs (txt/), audio (audio/).
"""
import json, os, sys, subprocess, math, re
import numpy as np, cv2

W, H, FPS = 1280, 720, 25
SW, SH = 1664, 936
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
V = json.load(open("verses.json"))

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

def speech_span(f):
    out = subprocess.run(["ffmpeg", "-i", f, "-af", "silencedetect=n=-38dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    d = dur(f); a, b = 0.0, d
    if en and st and st[0] < 0.05: a = en[0]
    if st and st[-1] > d - 2.5 and (not en or st[-1] > en[-1]): b = st[-1]
    return a, b

def strip(w):
    return re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]", "", w)

def word_times(words, f, start):
    """Even split of the speech span of file f (placed at `start`) by letter count."""
    a, b = speech_span(f)
    L = [max(2, len(strip(w))) for w in words]; tot = sum(L)
    t = start + a; out = []
    for l in L:
        d = (b - a) * l / tot; out.append((t, t + d)); t += d
    return out

A = lambda n: f"audio/{n}"
NARR = lambda sid, k="n": A(f"orus-{sid}-{k}.wav")

# ---------------------------------------------------------------- text jobs
JOBS = {}
def job(id, w, h, html, size, font="AQ", paper=False, states=None, **kw):
    JOBS[id] = dict(id=id, w=w, h=h, html=html, size=size, font=font, paper=paper, states=states or {"u": {}, "r": {}, "d": {}}, **kw)
    if states is None:
        n = html.count("<w>")
        JOBS[id]["states"] = {s: {i: s for i in range(n)} for s in ("u", "r", "d")}
    return id

def line_job(id, words, w, h, size, paper=False, font="AQ", **kw):
    """States pre / s<i> (word i reading, before read) / post."""
    n = len(words)
    st = {"pre": {i: "u" for i in range(n)}, "post": {i: "d" for i in range(n)}}
    for k in range(n):
        st[f"s{k}"] = {i: ("d" if i < k else "r" if i == k else "u") for i in range(n)}
    html = " ".join(f"<w>{x}</w>" for x in words)
    JOBS[id] = dict(id=id, w=w, h=h, html=html, size=size, font=font, paper=paper, states=st, **kw)
    return id

def line_events(jid, times, fade=0.12):
    ev = [(times[0][0] - 0.6, "pre")]
    for k, (a, b) in enumerate(times): ev.append((a, f"s{k}"))
    ev.append((times[-1][1] + 0.1, "post"))
    return [(t, jid, s, fade) for t, s in ev]

# ---------------------------------------------------------------- shots
# cam: list of (t_frac, cx, cy, zoom) in source px; par: parallax px (output) for depth 0..1 across the shot
SHOTS = []
def shot(id, img, d, cam, par=14, fx=(), audio=(), ov=(), **kw):
    SHOTS.append(dict(id=id, img=img, d=d, cam=cam, par=par, fx=list(fx), audio=list(audio), ov=list(ov), **kw))

def build():
    JOBS.clear(); SHOTS.clear()
    C = (SW / 2, SH / 2)
    # 1 alley morning
    a = NARR("s01-intro"); d = dur(a) + 1.6
    shot("01", "k01", d, [(0, 832, 470, 1.18), (1, 832, 440, 1.0)], par=26, fx=["dust", "breath"], audio=[(0.6, a)])
    # 2 carpenter (no voice)
    shot("02", "k02", 4.6, [(0, 760, 468, 1.0), (1, 900, 468, 1.12)], par=18, fx=["dust", "shavings"])
    # 3 tablet: jawwada -> hassana
    a = NARR("s02-lugha"); d = dur(a) + 1.4
    for jid, word, y in (("t1a", "جَوَّدَ", 0.32), ("t1b", "حَسَّنَ", 0.32), ("t2a", "يُجَوِّدُ", 0.62), ("t2b", "يُحَسِّنُ", 0.62)):
        job(jid, 600, 760, f"<w>{word}</w>", 120, font="AM", paper=True, css=f"justify-content:flex-start;padding-top:{int(760*y)-110}px;box-sizing:border-box")
    q = [(400, 80), (990, 50), (1160, 720), (570, 840)]
    ev = [(0.9, "t1a", "u", 0.6), (4.3, "t1a", "r", 0.2), (5.4, "t2a", "u", 0.4),
          (6.2, "t1a", "x", 0.7, "blur"), (6.2, "t1b", "r", 0.7, "blur"), (7.3, "t2a", "x", 0.7, "blur"), (7.3, "t2b", "r", 0.7, "blur"),
          (8.6, "t1b", "d", 0.3), (8.8, "t2b", "d", 0.3)]
    shot("03", "k03", d, [(0, 780, 470, 1.0), (1, 780, 450, 1.1)], par=8, fx=["dust"], audio=[(0.5, a)], ov=[dict(quad=q, cw=600, ch=760, ev=ev)])
    # 4 cutaway: letters born at their points
    a = NARR("s03-istilah"); d = dur(a) + 1.2
    for jid, ch in (("l1", "ح"), ("l2", "ق"), ("l3", "ب")):
        job(jid, 240, 300, f"<w>{ch}</w>", 190, font="AM")
    ev = [(4.2, "l1", "r", 0.4), (5.4, "l1", "d", 0.4), (5.2, "l2", "r", 0.4), (6.4, "l2", "d", 0.4), (6.2, "l3", "r", 0.4), (8.5, "l3", "d", 0.5)]
    ovs = [dict(rect=(700, 300, 240, 300), cw=240, ch=300, ev=[e for e in ev if e[1] == "l1"]),
           dict(rect=(450, 300, 240, 300), cw=240, ch=300, ev=[e for e in ev if e[1] == "l2"]),
           dict(rect=(200, 300, 240, 300), cw=240, ch=300, ev=[e for e in ev if e[1] == "l3"])]
    pts = [(1190, 550, 4.2), (1304, 430, 5.2), (1430, 430, 6.2)]
    shot("04", "k04", d, [(0, 1000, 470, 1.12), (1, 900, 470, 1.0)], par=16, fx=["motes"], audio=[(0.4, a)], ov=ovs, pulses=pts)
    # 5 three fingers: three lights
    a = NARR("s04-mabahith"); d = dur(a) + 1.0
    shot("05", "k05", d, [(0, 832, 468, 1.0), (1, 900, 430, 1.12)], par=24, fx=["dust", "flicker"], audio=[(0.4, a)],
         lights=[(150, 170, 0.4 + dur(a) * 0.45), (270, 170, 0.4 + dur(a) * 0.62), (390, 170, 0.4 + dur(a) * 0.8)])
    # 6 Fatiha pages
    a = NARR("s05-aradiyya"); d = dur(a) + 1.5
    fat = [V[f"1:{i}"][0] + f" \u06dd{'١٢٣٤٥٦٧'[i-1]}" for i in range(1, 8)]
    words = " ".join(fat).split(" ")
    # targets from quran.com tokens: (verse, word index, time)
    offs = {}; n = 0
    for i in range(1, 8):
        offs[i] = n; n += len(V[f"1:{i}"][0].split(" ")) + 1
    tg = [(2, 0, 4.6), (3, 0, 6.0), (7, 3, 8.4), (7, 2, 10.0), (7, len(V["1:7"][0].split(" ")) - 1, 12.6)]
    targets = {f"t{k}": t for k, (v, wi, t) in enumerate(tg)}
    idx = {f"t{k}": offs[v] + wi for k, (v, wi, t) in enumerate(tg)}
    st = {"base": {}}
    for w, i in idx.items(): st[w] = {i: "r"}
    JOBS["fat"] = dict(id="fat", w=700, h=980, html=" ".join((f"<w>\ufd3f{x[1:]}\ufd3e</w>" if x.startswith("\u06dd") else f"<w>{x}</w>") for x in words), size=50, font="AQ", paper=True, states=st,
                       css="padding:40px 46px;box-sizing:border-box;text-align:justify;text-align-last:center;line-height:2.05")
    p2 = " ".join(V[f"2:{i}"][0].strip() + f" \u06dd{'١٢٣٤٥'[i-1]}" for i in range(1, 6))
    job("baq", 700, 980, " ".join((f"<w>\ufd3f{x[1:]}\ufd3e</w>" if x.startswith("\u06dd") else f"<w>{x}</w>") for x in p2.split(" ")), 46, paper=True, states={"base": {}},
        css="padding:40px 46px;box-sizing:border-box;text-align:justify;text-align-last:center;line-height:2.1;opacity:.55")
    evf = [(0.0, "fat", "base", 0.01)]
    for w, t in targets.items():
        evf += [(t, "fat", w, 0.25), (t + 1.25, "fat", "base", 0.3)]
    shot("06", "k06", d, [(0, 832, 420, 1.0), (0.35, 1080, 380, 1.32), (1, 1100, 430, 1.42)], par=10, fx=["dust", "flicker"], audio=[(0.5, a)],
         ov=[dict(quad=[(928, 140), (1278, 140), (1272, 630), (924, 645)], cw=700, ch=980, ev=evf),
             dict(quad=[(425, 190), (738, 168), (738, 632), (398, 600)], cw=700, ch=980, ev=[(0, "baq", "base", 0.01)])])
    # 7 quiz bubbles
    q1, x1 = NARR("s06-quiz-lugha"), NARR("s06-quiz-lugha", "x")
    t_ans = 0.4 + dur(q1) + 3.0
    d = t_ans + 0.6 + dur(x1) + 1.0
    bub = [(886, 244, 36, "التَّكْرَارُ"), (986, 170, 50, "التَّحْسِينُ"), (1132, 108, 60, "السُّرْعَةُ")]
    ovs = []
    for i, (x, y, r, w) in enumerate(bub):
        jid = f"b{i}"; job(jid, 360, 140, f"<w>{w}</w>", 64, font="AM")
        ww = 2.4 * r; hh = ww * 140 / 360
        ev = [(0.4 + dur(q1) * 0.5, jid, "u", 0.5)]
        ev += [(t_ans, jid, "r" if i == 1 else "x", 0.5)]
        if i == 1: ev += [(t_ans + 2.5, jid, "d", 0.6)]
        ovs.append(dict(rect=(x - ww / 2, y - hh / 2, ww, hh), cw=360, ch=140, ev=ev))
    shot("07", "k07", d, [(0, 832, 468, 1.0), (0.3, 1010, 250, 1.9), (0.8, 1010, 250, 2.05), (1, 900, 330, 1.5)], par=14, fx=["dust", "flicker"],
         audio=[(0.4, q1), (t_ans + 0.6, x1)], ov=ovs)
    # 8 teacher recites 1:2 (Husary Mu'allim), boy listens
    rec = A("Husary_Muallim_128kbps-001002.mp3"); d = dur(rec) + 1.5
    w12 = V["1:2"][0].split(" ")
    line_job("v12a", w12, 760, 150, 60, paper=True)
    shot("08", "k08", d, [(0, 832, 468, 1.06), (1, 800, 440, 1.16)], par=14, fx=["dust", "wind_robe", "flicker"], audio=[(0.5, rec)],
         ov=[dict(rect=(420, 250, 760, 150), cw=760, ch=150, ev=line_events("v12a", word_times(w12, rec, 0.5)))])
    # 9 training montage (camera visits the 4 panels) under Ibn al-Jazari
    a = NARR("s07-ibn-jazari"); d = dur(a) + 1.0
    shot("09", "k09", d, [(0, 832, 468, 1.0), (0.12, 416, 234, 1.9), (0.34, 416, 234, 2.0), (0.42, 1248, 234, 1.9), (0.6, 1248, 234, 2.0),
                          (0.68, 416, 702, 1.9), (0.84, 416, 702, 2.0), (0.92, 1248, 702, 1.9), (1, 1248, 702, 2.0)], par=8, fx=["flicker"], audio=[(0.3, a)])
    # 10 chibi gags
    a = NARR("s08-laysa"); d = dur(a) + 1.0
    shot("10", "k10", d, [(0, 416, 234, 1.95), (0.24, 416, 234, 2.0), (0.27, 1248, 234, 1.95), (0.5, 1248, 234, 2.0), (0.53, 416, 702, 1.95),
                          (0.76, 416, 702, 2.0), (0.79, 1248, 702, 1.95), (1, 1248, 702, 2.0)], par=6, fx=["bounce"], audio=[(0.4, a)])
    # 11 river at sunset
    a = NARR("s09-sahla"); d = dur(a) + 1.4
    shot("11", "k11", d, [(0, 700, 468, 1.15), (1, 900, 468, 1.0)], par=30, fx=["water", "wind_grass", "wind_robe", "breath"], audio=[(0.6, a)],
         water=(560, 520, 1664, 820), grass=(0, 0, 560, 936))
    # 12 mushaf at sunset: Husary murattal 1:2
    a = NARR("s10-listen-fatiha"); rec = A("Husary_128kbps-001002.mp3")
    t_rec = 0.4 + dur(a) + 0.6; d = t_rec + dur(rec) + 1.2
    line_job("v12b", w12, 620, 140, 56, paper=True)
    shot("12", "k12", d, [(0, 832, 468, 1.0), (1, 1060, 470, 1.22)], par=10, fx=["sweep", "water", "wind_grass"], audio=[(0.4, a), (t_rec, rec)],
         water=(700, 0, 1664, 300), grass=(1350, 500, 1664, 936),
         ov=[dict(quad=[(950, 330), (1330, 395), (1310, 515), (930, 450)], cw=620, ch=140, ev=line_events("v12b", word_times(w12, rec, t_rec)))])
    # 13 alley evening: three speeds
    a = NARR("s11-speeds")
    r1, r2, r3 = A("Husary_Muallim_128kbps-001002.mp3"), A("Husary_128kbps-001002.mp3"), A("Abdurrahmaan_As-Sudais_192kbps-001002.mp3")
    t1 = 0.4 + dur(a) + 0.8; t2 = t1 + dur(r1) + 1.0; t3 = t2 + dur(r2) + 1.0; d = t3 + dur(r3) + 1.4
    for k, (t, r) in enumerate(((t1, r1), (t2, r2), (t3, r3))):
        line_job(f"v13{k}", w12, 640, 130, 58)
    labs = ["التَّحْقِيقُ", "التَّدْوِيرُ", "الْحَدْرُ"]
    job("labs", 640, 90, " ".join(f"<w>{x}</w>" for x in labs), 40, font="AM",
        states={"u": {0: "u", 1: "u", 2: "u"}, "a0": {0: "r", 1: "u", 2: "u"}, "a1": {0: "d", 1: "r", 2: "u"}, "a2": {0: "d", 1: "d", 2: "r"}, "d": {0: "d", 1: "d", 2: "d"}},
        css="word-spacing:40px")
    ovs = []
    for k, (t, r) in enumerate(((t1, r1), (t2, r2), (t3, r3))):
        ev = line_events(f"v13{k}", word_times(w12, r, t))
        ev = ev[:-1] + [(ev[-1][0], f"v13{k}", "post", 0.2), (ev[-1][0] + 0.7, f"v13{k}", "x", 0.4)]
        ovs.append(dict(rect=(980, 150, 640, 130), cw=640, ch=130, ev=ev))
    ovs.append(dict(rect=(980, 290, 640, 90), cw=640, ch=90, ev=[(dur(a) * 0.35, "labs", "u", 0.6), (t1, "labs", "a0", 0.3), (t2, "labs", "a1", 0.3), (t3, "labs", "a2", 0.3), (d - 1.0, "labs", "d", 0.4)]))
    shot("13", "k13", d, [(0, 900, 450, 1.15), (t1 / d, 950, 440, 1.12), (t2 / d, 980, 440, 1.08), (t3 / d, 1100, 420, 1.03), (1, 1250, 400, 1.0)],
         par=28, fx=["flicker", "motes"], audio=[(0.4, a), (t1, r1), (t2, r2), (t3, r3)], ov=ovs)
    # 14 rooftop: tartil + 73:4
    a = NARR("s12-tartil"); rec = A("Husary_128kbps-073004.mp3")
    t_rec = 0.4 + dur(a) + 0.8; d = t_rec + dur(rec) + 1.2
    job("tartil", 520, 150, "<w>التَّرْتِيلُ</w>", 96, font="AM")
    w734 = V["73:4"][0].split(" ")
    line_job("v734", w734, 900, 120, 52)
    shot("14", "k14", d, [(0, 800, 430, 1.15), (1, 832, 450, 1.03)], par=24, fx=["stars", "flicker"], audio=[(0.4, a), (t_rec, rec)],
         ov=[dict(rect=(560, 70, 520, 150), cw=520, ch=150, ev=[(0.4 + dur(a) * 0.12, "tartil", "r", 0.8), (t_rec - 0.5, "tartil", "d", 0.6)]),
             dict(rect=(380, 200, 900, 120), cw=900, ch=120, ev=line_events("v734", word_times(w734, rec, t_rec)))])
    # 15 quiz lanterns
    q1, x1, q2, x2 = NARR("s13-quiz-tadwir"), NARR("s13-quiz-tadwir", "x"), NARR("s14-quiz-tartil"), NARR("s14-quiz-tartil", "x")
    ta = 0.4 + dur(q1) + 3.0; tb = ta + 0.5 + dur(x1) + 0.8; tc = tb + dur(q2) + 3.0; d = tc + 0.5 + dur(x2) + 1.0
    job("lab3", 300, 250, "<w>الْحَدْرُ</w><br><w>التَّدْوِيرُ</w><br><w>التَّحْقِيقُ</w>", 46, font="AM", paper=True,
        states={"u": {}, "m": {0: "u", 1: "r", 2: "u"}, "all": {0: "r", 1: "r", 2: "r"}, "d": {0: "d", 1: "d", 2: "d"}}, css="line-height:1.55")
    shot("15", "k15", d, [(0, 832, 470, 1.0), (0.4, 836, 520, 1.25), (1, 836, 520, 1.3)], par=14, fx=["stars"], audio=[(0.4, q1), (ta + 0.5, x1), (tb, q2), (tc + 0.5, x2)],
         ov=[dict(quad=[(690, 392), (982, 392), (982, 614), (690, 614)], cw=300, ch=250, ev=[(0.3, "lab3", "u", 0.6), (ta, "lab3", "m", 0.4), (tb, "lab3", "u", 0.4), (tc, "lab3", "all", 0.4), (d - 1.2, "lab3", "d", 0.5)])],
         lanterns=[(1126, 728, ta, tb), (808, 728, ta, d), (516, 728, tc, d), (1126, 728, tc, d)])
    # 16 well at night: words dissolve in the water
    a = NARR("s15-summary"); d = dur(a) + 2.0
    sw = [("hs", "حَسَّنَ"), ("tq", "التَّحْقِيقُ"), ("td", "التَّدْوِيرُ"), ("hd", "الْحَدْرُ"), ("tr", "التَّرْتِيلُ")]
    ovs = []
    da = dur(a)
    times = [0.18, 0.40, 0.47, 0.54, 0.72]
    for (jid, w), f in zip(sw, times):
        job(jid, 420, 120, f"<w>{w}</w>", 74, font="AM")
        t = 0.6 + da * f
        x = {"hs": 560, "tq": 640, "td": 520, "hd": 420, "tr": 540}[jid]; y = {"hs": 770, "tq": 800, "td": 800, "hd": 800, "tr": 780}[jid]
        ovs.append(dict(rect=(x - 210, y - 60, 420, 120), cw=420, ch=120, ripple=True, ev=[(t, jid, "r", 0.6), (t + 2.2, jid, "x", 2.2, "ink")]))
    shot("16", "k16", d, [(0, 860, 560, 1.15), (1, 880, 600, 1.38)], par=18, fx=["water", "flicker", "stars"], audio=[(0.6, a)], water=(150, 560, 1664, 936), ov=ovs)

# ---------------------------------------------------------------- rendering
def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)

def cam_at(cam, f):
    for (f0, *p0), (f1, *p1) in zip(cam, cam[1:]):
        if f <= f1:
            u = ease((f - f0) / max(1e-6, f1 - f0)); return [a + (b - a) * u for a, b in zip(p0, p1)]
    return cam[-1][1:]

_img = {}
def load(k):
    if k not in _img:
        im = cv2.imread(f"kf/{k}.png").astype(np.float32) / 255
        im = cv2.resize(im, (SW, SH), interpolation=cv2.INTER_AREA)
        dp = cv2.imread(f"depth/{k}.png", cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535
        dp = cv2.resize(cv2.GaussianBlur(dp, (0, 0), 3), (SW, SH))
        _img[k] = (im, dp)
    return _img[k]

_txt = {}
def tpng(jid, st):
    key = (jid, st)
    if key not in _txt:
        p = f"txt/{jid}-{st}.png"
        im = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_UNCHANGED) if os.path.exists(p) else None
        _txt[key] = None if im is None else im.astype(np.float32) / 255
    return _txt[key]

def layer_state(ev, t):
    """For one overlay: list of (jid, state, alpha, blur) to draw on its canvas."""
    by = {}
    for e in sorted(ev, key=lambda e: e[0]): by.setdefault(e[1], []).append(e)
    out = []
    for jid, es in by.items():
        past = [e for e in es if e[0] <= t]
        if not past: continue
        cur = past[-1]; prev = past[-2][2] if len(past) > 1 else "x"
        te, _, s, fd = cur[:4]; kind = cur[4] if len(cur) > 4 else ""
        a = min(1.0, (t - te) / max(1e-3, fd))
        bl = math.sin(math.pi * a) * 7 if kind == "blur" and a < 1 else 0
        if kind == "ink" and s == "x":
            if a < 1: out.append((jid, prev, 1 - a, 1 + 8 * a))
            continue
        if a < 1 and prev != "x": out.append((jid, prev, 1 - a, bl))
        if s != "x": out.append((jid, s, a, bl))
    return out

def draw_overlay(base, o, t, depthsrc):
    cw, ch = o["cw"], o["ch"]
    canv = np.zeros((ch, cw, 4), np.float32)
    any_ = False
    groups = {}
    for jid, st, a, bl in layer_state(o["ev"], t): groups.setdefault(jid, []).append((st, a, bl))
    for jid, items in groups.items():
        mix = None; amax = 0
        for st, a, bl in items:
            im = tpng(jid, st)
            if im is None: continue
            im = im[:ch, :cw]
            if bl > 0.3: im = cv2.GaussianBlur(im, (0, 0), bl)
            pm = np.concatenate([im[..., :3] * im[..., 3:4], im[..., 3:4]], axis=2) * a
            mix = pm if mix is None else mix + pm
        if mix is None: continue
        al = np.clip(mix[..., 3:4], 0, 1)
        rgb = mix[..., :3] / np.maximum(mix[..., 3:4], 1e-4)
        canv[..., :3] = canv[..., :3] * (1 - al) + rgb * al
        canv[..., 3:4] = canv[..., 3:4] + al * (1 - canv[..., 3:4]); any_ = True
    if not any_: return
    if o.get("ripple"):
        yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
        canv = cv2.remap(canv, xx + 3 * np.sin(yy / 9 + t * 3), yy + 2 * np.sin(xx / 14 + t * 2), cv2.INTER_LINEAR)
    if "quad" in o:
        dst = np.float32(o["quad"])
    else:
        x, y, w, h = o["rect"]; dst = np.float32([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (cw, 0), (cw, ch), (0, ch)]), dst)
    wl = cv2.warpPerspective(canv, M, (SW, SH), flags=cv2.INTER_LINEAR)
    al = wl[..., 3:4]
    base[:] = base * (1 - al) + wl[..., :3] * al

class FX:
    def __init__(s, S):
        s.S = S; rng = np.random.default_rng(int(S["id"]))
        s.motes = rng.random((70, 4))
        im, dp = load(S["img"])
        lum = im.max(axis=2)
        warm = ((im[..., 2] > 0.75) & (im[..., 1] > 0.55) & (im[..., 0] < 0.6) & (lum > 0.8)).astype(np.float32)
        s.glow = cv2.GaussianBlur(warm[..., None] * im, (0, 0), 18)
        s.near = np.clip((dp - np.percentile(dp, 55)) * 4, 0, 1)
        sky = ((dp < 0.12) & (lum < 0.45)).astype(np.float32)
        s.sky = cv2.GaussianBlur(sky, (0, 0), 5)
        s.stars = rng.random((160, 3))

def render_shot(S, t, fx):
    im, dp = load(S["img"])
    src = im.copy()
    for o in S["ov"]: draw_overlay(src, o, t, dp)
    f = t / S["d"]
    cx, cy, z = cam_at(S["cam"], f)
    # output pixel -> source
    sc = (SW / W) / z
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    mx = cx + (xx - W / 2) * sc; my = cy + (yy - H / 2) * sc
    d0 = cv2.remap(dp, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    p = (f - 0.5) * S["par"] * (SW / W)
    mx = mx - p * (d0 - 0.4)
    my = my - p * 0.25 * (d0 - 0.4)
    near = cv2.remap(fx.near, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if "breath" in S["fx"]:
        my = my + near * 2.2 * math.sin(t * 2 * math.pi / 3.6) * ((my - SH * 0.9) / SH)
    if "wind_robe" in S["fx"]:
        mx = mx + near * 2.5 * np.sin(my / 23 + t * 3.1) * np.clip((my - SH * 0.45) / (SH * 0.5), 0, 1)
    if "wind_grass" in S["fx"] and "grass" in S:
        x0, y0, x1, y1 = S["grass"]; m = ((mx > x0) & (mx < x1) & (my > y0) & (my < y1)).astype(np.float32)
        mx = mx + m * 6 * np.sin(mx / 40 + t * 2.3) * np.clip((SH - my) / SH, 0.2, 1)
    if "water" in S["fx"] and "water" in S:
        x0, y0, x1, y1 = S["water"]; m = ((mx > x0) & (mx < x1) & (my > y0) & (my < y1)).astype(np.float32) * (1 - near)
        mx = mx + m * 2.2 * np.sin(my / 5 + t * 4.0); my = my + m * 1.2 * np.sin(mx / 31 + t * 2.5)
    if "bounce" in S["fx"]:
        k = (f * 4) % 1; j = 5 * math.exp(-k * 6) * math.sin(k * 40)
        my = my + j
    out = cv2.remap(src, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    g = cv2.remap(fx.glow, mx, my, cv2.INTER_LINEAR)
    if "flicker" in S["fx"]:
        out += g * (0.35 + 0.25 * math.sin(t * 7.3) * math.sin(t * 3.1 + 1))
    if "sweep" in S["fx"]:
        band = np.exp(-((xx - W * (f * 1.6 - 0.3) - (yy - H / 2) * 0.6) / 140) ** 2)[..., None]
        out += band * np.array([0.10, 0.18, 0.28], np.float32)
    if "stars" in S["fx"]:
        skym = cv2.remap(fx.sky, mx, my, cv2.INTER_LINEAR)
        for sx, sy, ph in fx.stars:
            x, y = int(sx * W), int(sy * H * 0.6)
            a = float(skym[y, x]) * max(0, math.sin(t * (1 + ph * 2) + ph * 9)) ** 6
            if a > 0.05: cv2.circle(out, (x, y), 1, (a * 0.8, a * 0.95, a), -1, cv2.LINE_AA)
    glay = np.zeros_like(out)
    for xs, ys, tm in S.get("pulses", []):
        if t > tm:
            a = min(1, (t - tm) / 0.4) * (0.7 + 0.3 * math.sin((t - tm) * 4))
            ox = (xs - cx) / sc + W / 2; oy = (ys - cy) / sc + H / 2
            cv2.circle(glay, (int(ox), int(oy)), 10, (0.35 * a, 0.75 * a, 1.0 * a), -1, cv2.LINE_AA)
    for xs, ys, tm in S.get("lights", []):
        a = 0.2 + (0.8 * min(1, max(0, (t - tm) / 0.4)))
        ox = (xs - cx) / sc + W / 2; oy = (ys - cy) / sc + H / 2
        cv2.circle(glay, (int(ox), int(oy)), 8, (0.35 * a, 0.77 * a, 1.0 * a), -1, cv2.LINE_AA)
    if glay.any():
        out += cv2.GaussianBlur(glay, (0, 0), 6) * 2.5 + glay * 0.8
    for xs, ys, ta, tb in S.get("lanterns", []):
        if ta < t < tb:
            a = min(1, (t - ta) / 0.5) * (0.85 + 0.15 * math.sin(t * 9))
            ox = (xs - cx) / sc + W / 2; oy = (ys - cy) / sc + H / 2
            lay = np.zeros_like(out); cv2.circle(lay, (int(ox), int(oy - 8)), 22, (0.3 * a, 0.7 * a, 1.0 * a), -1, cv2.LINE_AA)
            out += cv2.GaussianBlur(lay, (0, 0), 14) * 2.2
    if "dust" in S["fx"] or "motes" in S["fx"]:
        lay = np.zeros((H, W), np.float32)
        for px, py, ph, sz in fx.motes:
            x = (px * W + t * 9 * (0.5 + ph) + 30 * math.sin(t * 0.6 + ph * 6)) % W
            y = (py * H - t * 6 * (0.3 + sz) + 20 * math.cos(t * 0.5 + ph * 4)) % H
            a = 0.5 + 0.5 * math.sin(t * 1.3 + ph * 7)
            cv2.circle(lay, (int(x), int(y)), 1 + int(sz * 2.4), a, -1, cv2.LINE_AA)
        lay = cv2.GaussianBlur(lay, (0, 0), 1.6)[..., None]
        out += lay * np.array([0.35, 0.72, 0.95], np.float32) * 0.55
    if "shavings" in S["fx"]:
        for i in range(10):
            ph = i * 0.37; k = (t * 0.7 + ph) % 1
            x = int(W * (0.36 + 0.1 * math.sin(ph * 5) + k * 0.12)); y = int(H * (0.55 - k * 0.25 + 0.05 * math.sin(k * 9)))
            cv2.ellipse(out, (x, y), (7, 3), (t * 200 + i * 40) % 360, 0, 300, (0.45, 0.72, 0.9), 2, cv2.LINE_AA)
    # grade: vignette + grain
    vig = 1 - 0.28 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)[..., None] * 0.5
    out = out * vig
    out += (np.random.default_rng(int(t * FPS)).random((H, W, 1)).astype(np.float32) - 0.5) * 0.025
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)

def render(ids=None):
    build(); os.makedirs("clips", exist_ok=True)
    for S in SHOTS:
        if ids and S["id"] not in ids: continue
        fx = FX(S); n = int(round(S["d"] * FPS))
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", f"clips/{S['id']}.mp4"], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(render_shot(S, i / FPS, fx).tobytes())
        p.stdin.close(); p.wait(); print("shot", S["id"], round(S["d"], 2), flush=True)

def assemble():
    build(); os.makedirs("out", exist_ok=True)
    with open("clips/list.txt", "w") as f:
        for S in SHOTS: f.write(f"file '{S['id']}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "clips/list.txt", "-c", "copy", "out/video.mp4"], check=True)
    ins, fl, t0, k = [], [], 0.0, 0
    for S in SHOTS:
        for (t, a) in S["audio"]:
            ins += ["-i", a]; ms = int((t0 + t) * 1000)
            fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]"); k += 1
        t0 += round(S["d"] * FPS) / FPS
    fl.append("".join(f"[a{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0,alimiter=limit=0.95[aout]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl), "-map", "[aout]", "-t", str(t0), "-c:a", "pcm_s16le", "out/audio.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "out/video.mp4", "-i", "out/audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "out/U0.L2-anime-v1.mp4"], check=True)
    print("total", round(t0, 1))

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "jobs":
        build(); json.dump(list(JOBS.values()), open("txt/jobs.json", "w"), ensure_ascii=False)
        print(len(JOBS), "jobs", round(sum(S["d"] for S in SHOTS), 1), "s")
    elif cmd == "still":
        build(); S = [s for s in SHOTS if s["id"] == sys.argv[2]][0]
        for t in sys.argv[3:]:
            cv2.imwrite(f"stills/{S['id']}-{t}.jpg", render_shot(S, float(t), FX(S)))
    elif cmd == "render": render(sys.argv[2:] or None)
    elif cmd == "assemble": assemble()
