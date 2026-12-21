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
VH = json.load(open("verses_hafs.json"))
QW = lambda k: VH[k].replace("\xa0", " ").split(" ")[:-1]   # words of a verse (QPC Hafs text, quran.com), without the ayah number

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

SEG = json.load(open("segments.json"))
def seg_times(key, start):
    return [(start + float(a) / 1000, start + float(b) / 1000) for _, _, a, b in SEG[key]["segments"]]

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

def line_job(id, words, w, h, size, paper=False, font="HF", **kw):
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

# ---------------------------------------------------------------- limited animation (pose swaps)
def alt(period, t0=0.0, t1=1e9, xf=0.05, duty=0.5, ph=0.0):
    """Square wave between pose A (0) and pose B (1), short crossfade xf (s): anime 'on twos/threes' swaps."""
    def w(t):
        if t < t0 or t > t1: return 0.0
        u = ((t - t0) / period + ph) % 1.0
        a = duty * period
        x = u * period
        if x < a: return min(1.0, x / xf) if xf > 0 else 1.0
        return max(0.0, 1 - (x - a) / xf) if xf > 0 else 0.0
    return w

def hold(ta, tb=1e9, xf=0.12):
    def w(t):
        if t < ta or t > tb + xf: return 0.0
        return min(1.0, (t - ta) / xf, (tb + xf - t) / xf)
    return w

# ---------------------------------------------------------------- shots
# cam: list of (t_frac, cx, cy, zoom) in source px; par: parallax px (output) for depth 0..1 across the shot
SHOTS = []
def shot(id, img, d, cam, par=14, fx=(), audio=(), ov=(), **kw):
    SHOTS.append(dict(id=id, img=img, d=d, cam=cam, par=par, fx=list(fx), audio=list(audio), ov=list(ov), **kw))

def dpt(k, x, y):
    return float(load(k)[1][int(y), int(x)])

def build():
    global F06, F12, F14a, F14b
    F06 = dpt("k06", 1100, 400); F12 = dpt("k12", 1130, 420); F14a = dpt("k14", 1300, 250); F14b = dpt("k14", 700, 560)
    JOBS.clear(); SHOTS.clear()
    C = (SW / 2, SH / 2)
    # 1 alley morning
    a = NARR("s01-intro"); d = dur(a) + 1.6
    shot("01", "k01", d, [(0, 832, 470, 1.18), (1, 832, 440, 1.0)], par=26, fx=["dust", "breath"], audio=[(0.6, a)],
         poses=[("k01b", alt(0.32, xf=0.03))], sprites=[("birds", 4, (0.93, 0.95, 0.97))], rays=(520, 60, 1.05), whip_out=0.28)
    # 2 carpenter (no voice)
    shot("02", "k02", 4.6, [(0, 760, 468, 1.0), (1, 900, 468, 1.12)], par=18, fx=["dust", "shavings"],
         poses=[("k02b", alt(1.2, xf=0.22))], rays=(1150, 0, 2.1), whip_in=0.28)
    # 3 tablet: jawwada -> hassana
    a = NARR("s02-lugha"); d = dur(a) + 1.4
    for jid, word, y in (("t1a", "جَوَّدَ", 0.32), ("t1b", "حَسَّنَ", 0.32), ("t2a", "يُجَوِّدُ", 0.62), ("t2b", "يُحَسِّنُ", 0.62)):
        job(jid, 600, 760, f"<w>{word}</w>", 120, font="HF", paper=True, css=f"justify-content:flex-start;padding-top:{int(760*y)-110}px;box-sizing:border-box")
    q = [(400, 80), (990, 50), (1160, 720), (570, 840)]
    ev = [(0.9, "t1a", "u", 1.3, "write"), (4.3, "t1a", "r", 0.2), (5.4, "t2a", "u", 1.4, "write"),
          (6.2, "t1a", "x", 0.9, "noise"), (6.2, "t1b", "r", 0.9, "noise"), (7.3, "t2a", "x", 0.9, "noise"), (7.3, "t2b", "r", 0.9, "noise"),
          (8.6, "t1b", "d", 0.3), (8.8, "t2b", "d", 0.3)]
    shot("03", "k03", d, [(0, 780, 470, 1.0), (1, 780, 450, 1.1)], par=8, fx=["dust"], audio=[(0.5, a)], ov=[dict(quad=q, cw=600, ch=760, ev=ev)])
    # 4 cutaway: letters born at their points
    a = NARR("s03-istilah"); d = dur(a) + 1.2
    for jid, ch in (("l1", "ح"), ("l2", "ق"), ("l3", "ب")):
        job(jid, 240, 300, f"<w>{ch}</w>", 190, font="HF")
    ev = [(4.2, "l1", "r", 0.5, "rise"), (5.4, "l1", "d", 0.4), (5.2, "l2", "r", 0.5, "rise"), (6.4, "l2", "d", 0.4), (6.2, "l3", "r", 0.5, "rise"), (8.5, "l3", "d", 0.5)]
    ovs = [dict(rect=(700, 300, 240, 300), cw=240, ch=300, ev=[e for e in ev if e[1] == "l1"]),
           dict(rect=(450, 300, 240, 300), cw=240, ch=300, ev=[e for e in ev if e[1] == "l2"]),
           dict(rect=(200, 300, 240, 300), cw=240, ch=300, ev=[e for e in ev if e[1] == "l3"])]
    pts = [(1190, 550, 4.2), (1304, 430, 5.2), (1430, 430, 6.2)]
    shot("04", "k04", d, [(0, 1000, 470, 1.12), (1, 900, 470, 1.0)], par=16, fx=["motes"], audio=[(0.4, a)], ov=ovs, pulses=pts)
    # 5 three fingers: three lights
    a = NARR("s04-mabahith"); d = dur(a) + 1.0
    l1, l2, l3 = 0.4 + dur(a) * 0.45, 0.4 + dur(a) * 0.62, 0.4 + dur(a) * 0.8
    shot("05", "k05", d, [(0, 832, 468, 1.0), (1, 900, 430, 1.12)], par=24, fx=["dust", "flicker"], audio=[(0.4, a)],
         lights=[(150, 170, l1), (270, 170, l2), (390, 170, l3)],
         poses=[("k05b", hold(l1 - 0.1, l2 - 0.18, 0.08)), ("k05c", hold(l2 - 0.1, l3 - 0.18, 0.08))], rays=(1560, 200, 2.5))
    # 6 Fatiha pages
    a = NARR("s05-aradiyya"); d = dur(a) + 1.5
    PG = json.load(open("pages_hafs.json"))
    NUM = "class=n"
    def page_html(p, hdr, basm=False):
        toks = []; html = [f"<div class=h>{hdr}</div>"]
        if basm:
            html.append(f"<div class=l style='text-align:center'><w>{' '.join(QW('1:1'))}</w></div>"); toks.append(("b", 0))
        lines = PG[str(p)]; last = max(int(k) for k in lines)
        for ln in sorted(lines, key=int):
            parts = []
            for x in lines[ln]:
                toks.append((x["key"], x["pos"]))
                parts.append(f"<w data-n>{x['t']}</w>" if x["type"] == "end" else f"<w>{x['t']}</w>")
            al = "center" if (p == 1 or int(ln) == last) else "justify"
            html.append(f"<div class=l style='text-align:{al};text-align-last:{al}'>" + " ".join(parts) + "</div>")
        return "".join(html), toks
    def PCSS(extra=""):
        return ("padding:30px 40px;box-sizing:border-box;line-height:1.9;justify-content:flex-start;" + extra +
                "} .h{font-family:HF;font-size:.6em;color:#5a4318;border:2px solid #b08a3a;outline:1px solid #b08a3a;outline-offset:3px;border-radius:12px;"
                "margin:4px 34px 12px;line-height:1.65;background:rgba(176,138,58,.12)} .l{white-space:nowrap}"
                " w[data-n]{margin:0 .06em} #x{")
    h1, tok1 = page_html(1, "سُورَةُ ٱلْفَاتِحَةِ")
    h2, tok2 = page_html(2, "سُورَةُ ٱلْبَقَرَةِ", basm=True)
    tg = [("1:2", 1, 4.6), ("1:3", 1, 6.0), ("1:7", 4, 8.4), ("1:7", 3, 10.0), ("1:7", 9, 12.6)]
    targets = {f"t{k}": t for k, (v, p, t) in enumerate(tg)}
    idx = {f"t{k}": tok1.index((v, p)) for k, (v, p, t) in enumerate(tg)}
    st = {"base": {}}
    for w, i in idx.items(): st[w] = {i: "r"}
    JOBS["fat"] = dict(id="fat", w=700, h=980, html=h1, size=52, font="HF", paper=True, states=st, css=PCSS())
    JOBS["baq"] = dict(id="baq", w=700, h=980, html=h2, size=40, font="HF", paper=True, states={"base": {}}, css=PCSS("opacity:.62;"))
    evf = [(0.0, "fat", "base", 0.01)]
    for w, t in targets.items():
        evf += [(t, "fat", w, 0.25), (t + 1.25, "fat", "base", 0.3)]
    shot("06", "k06", d, [(0, 832, 420, 1.0), (0.35, 1080, 380, 1.32), (1, 1100, 430, 1.42)], par=10, fx=["dust", "flicker"], audio=[(0.5, a)],
         poses=[("k06b", hold(7.9, xf=0.3))], focus=[(0, F06, 0.0), (0.3, F06, 0.7), (1, F06, 0.7)],
         ov=[dict(quad=[(928, 140), (1278, 140), (1272, 630), (924, 645)], cw=700, ch=980, ev=evf),
             dict(quad=[(425, 190), (738, 168), (738, 632), (398, 600)], cw=700, ch=980, ev=[(0, "baq", "base", 0.01)])])
    # 7 quiz bubbles
    q1, x1 = NARR("s06-quiz-lugha"), NARR("s06-quiz-lugha", "x")
    t_ans = 0.4 + dur(q1) + 3.0
    d = t_ans + 0.6 + dur(x1) + 1.0
    bub = [(886, 244, 36, "التَّكْرَارُ"), (986, 170, 50, "التَّحْسِينُ"), (1132, 108, 60, "السُّرْعَةُ")]
    ovs = []
    for i, (x, y, r, w) in enumerate(bub):
        jid = f"b{i}"; job(jid, 360, 140, f"<w>{w}</w>", 64, font="HF")
        ww = 190; hh = ww * 140 / 360
        ev = [(0.4 + dur(q1) * 0.5, jid, "u", 0.5)]
        ev += [(t_ans, jid, "r" if i == 1 else "x", 0.5)]
        if i == 1: ev += [(t_ans + 2.5, jid, "d", 0.6)]
        ev[0] = ev[0] + ("rise",)
        ovs.append(dict(rect=(x - ww / 2, y - hh / 2, ww, hh), cw=360, ch=140, ev=ev, bob=4))
    shot("07", "k07", d, [(0, 832, 468, 1.0), (0.3, 1010, 250, 1.9), (0.8, 1010, 250, 2.05), (1, 900, 330, 1.5)], par=14, fx=["dust", "flicker"],
         audio=[(0.4, q1), (t_ans + 0.6, x1)], ov=ovs, poses=[("k07b", alt(1.8, 0.4 + dur(q1) * 0.6, t_ans, xf=0.1))])
    # 8 teacher recites 1:2 (Husary Mu'allim), boy listens
    rec = A("Husary_Muallim_128kbps-001002.mp3"); d = dur(rec) + 1.5
    w12 = QW("1:2")
    line_job("v12a", w12, 760, 150, 60, paper=True)
    shot("08", "k08", d, [(0, 832, 468, 1.06), (1, 800, 440, 1.16)], par=14, fx=["dust", "wind_robe", "flicker"], audio=[(0.5, rec)],
         poses=[("k08b", alt(2.6, 0.5, d, xf=0.1))], rays=(832, 80, 1.57), sprites=[("birds", 3, (0.55, 0.62, 0.7))],
         ov=[dict(rect=(420, 250, 760, 150), cw=760, ch=150, ev=line_events("v12a", seg_times("12-1:2", 0.5)))])
    # 9 training montage (camera visits the 4 panels) under Ibn al-Jazari
    a = NARR("s07-ibn-jazari"); d = dur(a) + 1.0
    shot("09", "k09", d, [(0, 832, 468, 1.0), (0.12, 416, 234, 1.9), (0.34, 416, 234, 2.0), (0.42, 1248, 234, 1.9), (0.6, 1248, 234, 2.0),
                          (0.68, 416, 702, 1.9), (0.84, 416, 702, 2.0), (0.92, 1248, 702, 1.9), (1, 1248, 702, 2.0)], par=8, fx=["flicker"], audio=[(0.3, a)])
    # 10 chibi gags
    a = NARR("s08-laysa"); d = dur(a) + 1.0
    shot("10", "k10", d, [(0, 416, 234, 1.95), (0.24, 416, 234, 2.0), (0.27, 1248, 234, 1.95), (0.5, 1248, 234, 2.0), (0.53, 416, 702, 1.95),
                          (0.76, 416, 702, 2.0), (0.79, 1248, 702, 1.95), (1, 1248, 702, 2.0)], par=6, fx=["bounce"], audio=[(0.4, a)], hand=0,
         poses=[("k10b", alt(0.5, xf=0.03))], whip_out=0.28)
    # 11 river at sunset
    a = NARR("s09-sahla"); d = dur(a) + 1.4
    shot("11", "k11", d, [(0, 700, 468, 1.15), (1, 900, 468, 1.0)], par=30, fx=["water", "wind_grass", "wind_robe", "breath"], audio=[(0.6, a)],
         water=(560, 520, 1664, 820), grass=(0, 0, 560, 936), whip_in=0.28,
         poses=[("k11b", hold(d * 0.5, xf=0.12))], clouds=(0, 0, 1664, 330), bird_h=0.22, sprites=[("birds", 5, (0.1, 0.08, 0.14)), ("leaves", 7, (0.3, 0.65, 0.85))])
    # 12 mushaf at sunset: Husary murattal 1:2
    a = NARR("s10-listen-fatiha"); rec = A("Husary_128kbps-001002.mp3")
    t_rec = 0.4 + dur(a) + 0.6; d = t_rec + dur(rec) + 1.2
    line_job("v12b", w12, 620, 140, 56, paper=True)
    shot("12", "k12", d, [(0, 832, 468, 1.0), (1, 1060, 470, 1.22)], par=10, fx=["sweep", "water", "wind_grass"], audio=[(0.4, a), (t_rec, rec)],
         water=(700, 0, 1664, 300), grass=(1350, 500, 1664, 936), focus=[(0, F12, 0.6), (1, F12, 0.6)],
         poses=[("k12b", alt(2.2, xf=0.6))], sprites=[("leaves", 5, (0.3, 0.65, 0.85))],
         ov=[dict(quad=[(950, 330), (1330, 395), (1310, 515), (930, 450)], cw=620, ch=140, ev=line_events("v12b", seg_times("6-1:2", t_rec)))])
    # 13 alley evening: three speeds
    a = NARR("s11-speeds")
    r1, r2, r3 = A("Husary_Muallim_128kbps-001002.mp3"), A("Husary_128kbps-001002.mp3"), A("Abdurrahmaan_As-Sudais_192kbps-001002.mp3")
    t1 = 0.4 + dur(a) + 0.8; t2 = t1 + dur(r1) + 1.0; t3 = t2 + dur(r2) + 1.0; d = t3 + dur(r3) + 1.4
    for k, (t, r) in enumerate(((t1, r1), (t2, r2), (t3, r3))):
        line_job(f"v13{k}", w12, 640, 130, 58)
    labs = ["التَّحْقِيقُ", "التَّدْوِيرُ", "الْحَدْرُ"]
    job("labs", 640, 90, " ".join(f"<w>{x}</w>" for x in labs), 40, font="HF",
        states={"u": {0: "u", 1: "u", 2: "u"}, "a0": {0: "r", 1: "u", 2: "u"}, "a1": {0: "d", 1: "r", 2: "u"}, "a2": {0: "d", 1: "d", 2: "r"}, "d": {0: "d", 1: "d", 2: "d"}},
        css="word-spacing:40px")
    ovs = []
    for k, (t, r) in enumerate(((t1, r1), (t2, r2), (t3, r3))):
        ev = line_events(f"v13{k}", seg_times(["12-1:2", "6-1:2", "3-1:2"][k], t))
        ev = ev[:-1] + [(ev[-1][0], f"v13{k}", "post", 0.2), (ev[-1][0] + 0.7, f"v13{k}", "x", 0.4)]
        ovs.append(dict(rect=(980, 150, 640, 130), cw=640, ch=130, ev=ev))
    ovs.append(dict(rect=(980, 290, 640, 90), cw=640, ch=90, ev=[(dur(a) * 0.35, "labs", "u", 0.6), (t1, "labs", "a0", 0.3), (t2, "labs", "a1", 0.3), (t3, "labs", "a2", 0.3), (d - 1.0, "labs", "d", 0.4)]))
    shot("13", "k13", d, [(0, 900, 450, 1.15), (t1 / d, 950, 440, 1.12), (t2 / d, 980, 440, 1.08), (t3 / d, 1100, 420, 1.03), (1, 1250, 400, 1.0)],
         par=28, fx=["flicker", "motes"], audio=[(0.4, a), (t1, r1), (t2, r2), (t3, r3)], ov=ovs,
         poses=[("k13b", alt(0.56, xf=0.04))], sprites=[("fireflies", 10, (0.5, 0.9, 1.0))])
    # 14 rooftop: tartil + 73:4
    a = NARR("s12-tartil"); rec = A("Husary_128kbps-073004.mp3")
    t_rec = 0.4 + dur(a) + 0.8; d = t_rec + dur(rec) + 1.2
    job("tartil", 520, 150, "<w>التَّرْتِيلُ</w>", 96, font="HF")
    w734 = QW("73:4")
    line_job("v734", w734, 900, 120, 52)
    shot("14", "k14", d, [(0, 800, 430, 1.15), (1, 832, 450, 1.03)], par=24, fx=["stars", "flicker"], audio=[(0.4, a), (t_rec, rec)],
         poses=[("k14b", hold(t_rec - 0.4, xf=0.15))], sprites=[("fireflies", 10, (0.5, 0.9, 1.0))], shooting=[(t_rec - 2.2, 980, 40, 760, 150)],
         focus=[(0, F14a, 0.0), (0.45, F14a, 0.0), (0.6, F14b, 0.55), (1, F14b, 0.55)],
         ov=[dict(rect=(560, 70, 520, 150), cw=520, ch=150, ev=[(0.4 + dur(a) * 0.12, "tartil", "r", 0.9, "rise"), (t_rec - 0.5, "tartil", "d", 0.6)]),
             dict(rect=(380, 200, 900, 120), cw=900, ch=120, ev=line_events("v734", seg_times("6-73:4", t_rec)))])
    # 15 quiz lanterns
    q1, x1, q2, x2 = NARR("s13-quiz-tadwir"), NARR("s13-quiz-tadwir", "x"), NARR("s14-quiz-tartil"), NARR("s14-quiz-tartil", "x")
    ta = 0.4 + dur(q1) + 3.0; tb = ta + 0.5 + dur(x1) + 0.8; tc = tb + dur(q2) + 3.0; d = tc + 0.5 + dur(x2) + 1.0
    job("lab3", 300, 250, "<w>الْحَدْرُ</w><br><w>التَّدْوِيرُ</w><br><w>التَّحْقِيقُ</w>", 46, font="HF", paper=True,
        states={"u": {}, "m": {0: "u", 1: "r", 2: "u"}, "all": {0: "r", 1: "r", 2: "r"}, "d": {0: "d", 1: "d", 2: "d"}}, css="line-height:1.55")
    shot("15", "k15", d, [(0, 832, 470, 1.0), (0.4, 836, 520, 1.25), (1, 836, 520, 1.3)], par=14, fx=["stars"], audio=[(0.4, q1), (ta + 0.5, x1), (tb, q2), (tc + 0.5, x2)],
         ov=[dict(quad=[(690, 392), (982, 392), (982, 614), (690, 614)], cw=300, ch=250, ev=[(0.3, "lab3", "u", 0.6), (ta, "lab3", "m", 0.4), (tb, "lab3", "u", 0.4), (tc, "lab3", "all", 0.4), (d - 1.2, "lab3", "d", 0.5)])],
         sprites=[("fireflies", 8, (0.5, 0.9, 1.0))],
         lanterns=[(1126, 728, ta, tb), (808, 728, ta, d), (516, 728, tc, d), (1126, 728, tc, d)])
    # 16 well at night: words dissolve in the water
    a = NARR("s15-summary"); d = dur(a) + 2.0
    sw = [("hs", "حَسَّنَ"), ("tq", "التَّحْقِيقُ"), ("td", "التَّدْوِيرُ"), ("hd", "الْحَدْرُ"), ("tr", "التَّرْتِيلُ")]
    ovs = []
    da = dur(a)
    times = [0.18, 0.40, 0.47, 0.54, 0.72]
    for (jid, w), f in zip(sw, times):
        job(jid, 420, 120, f"<w>{w}</w>", 74, font="HF")
        t = 0.6 + da * f
        x = {"hs": 560, "tq": 640, "td": 520, "hd": 420, "tr": 540}[jid]; y = {"hs": 770, "tq": 800, "td": 800, "hd": 800, "tr": 780}[jid]
        ovs.append(dict(rect=(x - 210, y - 60, 420, 120), cw=420, ch=120, ripple=True, ev=[(t, jid, "r", 0.7, "rise"), (t + 2.2, jid, "x", 2.2, "ink")]))
    shot("16", "k16", d, [(0, 860, 560, 1.15), (1, 880, 600, 1.38)], par=18, fx=["water", "flicker", "stars"], audio=[(0.6, a)], water=(150, 560, 1664, 936), ov=ovs,
         poses=[("k16b", alt(1.3, 0.3, xf=0.1))], sprites=[("fireflies", 12, (0.5, 0.9, 1.0))], swirl=(640, 860, 260))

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
    """For one overlay: list of (jid, state, alpha, blur, mode, p) to draw on its canvas.
    kinds: '' crossfade | 'blur' | 'ink' (dissolve out) | 'write' (right-to-left pen reveal) | 'noise' (ink morph) | 'rise'."""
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
            if a < 1: out.append((jid, prev, 1 - a, 1 + 8 * a, "", 0))
            continue
        if kind == "write":
            if prev != "x" and a < 1: out.append((jid, prev, 1.0, 0, "", 0))
            if s != "x": out.append((jid, s, 1.0, 0, "write", a))
            continue
        if kind == "noise":
            if a < 1 and prev != "x": out.append((jid, prev, 1.0, 0, "nout", a))
            if s != "x": out.append((jid, s, 1.0, 0, "nin", a))
            continue
        if kind == "rise":
            if a < 1 and prev != "x": out.append((jid, prev, 1 - a, 0, "", 0))
            if s != "x": out.append((jid, s, ease(a), 0, "rise", a))
            continue
        if a < 1 and prev != "x": out.append((jid, prev, 1 - a, bl, "", 0))
        if s != "x": out.append((jid, s, a, bl, "", 0))
    return out

_noise = {}
def noise(cw, ch):
    if (cw, ch) not in _noise:
        r = np.random.default_rng(7).random((ch // 6 + 2, cw // 6 + 2)).astype(np.float32)
        n = cv2.resize(cv2.GaussianBlur(r, (0, 0), 1.6), (cw, ch), interpolation=cv2.INTER_CUBIC)
        n = (n - n.min()) / (n.max() - n.min() + 1e-6)
        _noise[(cw, ch)] = n[..., None]
    return _noise[(cw, ch)]

def draw_overlay(base, o, t, depthsrc):
    cw, ch = o["cw"], o["ch"]
    canv = np.zeros((ch, cw, 4), np.float32)
    any_ = False
    groups = {}
    for jid, st, a, bl, mode, pp in layer_state(o["ev"], t): groups.setdefault(jid, []).append((st, a, bl, mode, pp))
    for jid, items in groups.items():
        mix = None; amax = 0
        for st, a, bl, mode, pp in items:
            im = tpng(jid, st)
            if im is None: continue
            im = im[:ch, :cw]
            if im.shape[0] < ch or im.shape[1] < cw:
                im = cv2.copyMakeBorder(im, 0, ch - im.shape[0], 0, cw - im.shape[1], cv2.BORDER_CONSTANT, value=0)
            if bl > 0.3: im = cv2.GaussianBlur(im, (0, 0), bl)
            m = 1.0
            if mode == "write":     # pen reveal from the right edge of the inked area (RTL)
                al = im[..., 3]; cols = np.where(al.max(axis=0) > 0.05)[0]
                x0, x1 = (cols.min(), cols.max()) if len(cols) else (0, cw)
                edge = x1 + 30 - ease(pp) * (x1 - x0 + 60)
                xs = np.arange(cw, dtype=np.float32)[None, :, None]
                m = np.clip((xs - edge) / 26.0, 0, 1)
            elif mode in ("nin", "nout"):
                n = noise(cw, ch); q = np.clip((pp * 1.25 - n) / 0.25, 0, 1)
                m = q if mode == "nin" else 1 - q
                if 0 < pp < 1: im = cv2.GaussianBlur(im, (0, 0), 1 + 3 * math.sin(math.pi * pp))
            elif mode == "rise":
                dy = (1 - ease(pp)) * ch * 0.18
                im = cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, dy]]), (cw, ch))
            pm = np.concatenate([im[..., :3] * im[..., 3:4], im[..., 3:4]], axis=2) * a * m
            mix = pm if mix is None else mix + pm
        if mix is None: continue
        al = np.clip(mix[..., 3:4], 0, 1)
        rgb = mix[..., :3] / np.maximum(mix[..., 3:4], 1e-4)
        canv[..., :3] = canv[..., :3] * (1 - al) + rgb * al
        canv[..., 3:4] = canv[..., 3:4] + al * (1 - canv[..., 3:4]); any_ = True
    if not any_: return None
    if o.get("ripple"):
        yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
        canv = cv2.remap(canv, xx + 3 * np.sin(yy / 9 + t * 3), yy + 2 * np.sin(xx / 14 + t * 2), cv2.INTER_LINEAR)
    if "quad" in o:
        dst = np.float32(o["quad"])
    else:
        x, y, w, h = o["rect"]; dst = np.float32([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
        if o.get("bob"): dst[:, 1] += o["bob"] * math.sin(t * 1.6 + x * 0.01)
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (cw, 0), (cw, ch), (0, ch)]), dst)
    wl = cv2.warpPerspective(canv, M, (SW, SH), flags=cv2.INTER_LINEAR)
    al = wl[..., 3:4]
    base[:] = base * (1 - al) + wl[..., :3] * al
    return al[..., 0]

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

_pose = {}
def pose(name):
    if name not in _pose:
        b = cv2.imread(f"pose/al/{name}.png").astype(np.float32) / 255
        m = cv2.imread(f"pose/al/{name}-m.png", 0).astype(np.float32)[..., None] / 255
        _pose[name] = (b, m)
    return _pose[name]

def render_shot(S, t, fx):
    im, dp = load(S["img"])
    src = im.copy()
    for name, sched in S.get("poses", []):
        w = sched(t)
        if w > 0.001:
            b, m = pose(name); k = m * w
            src = src * (1 - k) + b * k
    ovm = None
    for o in S["ov"]:
        al = draw_overlay(src, o, t, dp)
        if al is not None and "rect" in o: ovm = al if ovm is None else np.maximum(ovm, al)
    f = t / S["d"]
    cx, cy, z = cam_at(S["cam"], f)
    if S.get("hand", 1):    # handheld micro sway (source px)
        hs = S.get("hand", 1)
        cx += hs * (3.2 * math.sin(t * 0.71) + 1.4 * math.sin(t * 1.93 + 1))
        cy += hs * (2.4 * math.sin(t * 0.53 + 2) + 1.0 * math.sin(t * 2.31))
    z = max(z, 1.035)      # keep the view (plus parallax and sway) inside the key frame: no mirrored borders
    hw, hh = SW / 2 / z, SH / 2 / z
    cx = min(max(cx, hw + 18), SW - hw - 18); cy = min(max(cy, hh + 12), SH - hh - 12)
    wd = 0.0
    if S.get("whip_out") and t > S["d"] - S["whip_out"]:
        wd = ((t - (S["d"] - S["whip_out"])) / S["whip_out"]) ** 2; cx += wd * 420
    if S.get("whip_in") and t < S["whip_in"]:
        wd = (1 - t / S["whip_in"]) ** 2; cx -= wd * 420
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
    if "clouds" in S:     # far sky drifts slowly
        x0, y0, x1, y1 = S["clouds"]
        m = np.clip((my - y0) / 40, 0, 1) * np.clip((y1 - my) / 60, 0, 1) * (1 - near)
        mx = mx - m * t * S.get("cloud_speed", 5.0)
    if "swirl" in S:
        sx, sy, rr = S["swirl"]
        ddx, ddy = mx - sx, my - sy; r2 = np.sqrt(ddx * ddx + ddy * ddy)
        ang = 0.10 * math.sin(t * 0.9) * np.exp(-r2 / rr) + 0.0
        ca, sa = np.cos(ang), np.sin(ang)
        mx, my = sx + ddx * ca - ddy * sa, sy + ddx * sa + ddy * ca
    if "bounce" in S["fx"]:
        k = (f * 4) % 1; j = 5 * math.exp(-k * 6) * math.sin(k * 40)
        my = my + j
    out = cv2.remap(src, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if "focus" in S:      # rack focus: blur by distance from the animated focal depth
        fd, fs = cam_at(S["focus"], f)
        dd = cv2.remap(dp, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        k = np.clip(np.abs(dd - fd) * 3.0 - 0.4, 0, 1) * fs
        if ovm is not None:
            om = cv2.remap(cv2.dilate(ovm, np.ones((9, 9), np.uint8)), mx, my, cv2.INTER_LINEAR)
            k = k * (1 - np.clip(om * 3, 0, 1))
        k = k[..., None]
        bl = cv2.GaussianBlur(out, (0, 0), 3.2)
        out = out * (1 - k) + bl * k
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
    if "rays" in S:       # breathing god rays from a light source (output space)
        lx, ly, ang0 = S["rays"]
        ox = (lx - cx) / sc + W / 2; oy = (ly - cy) / sc + H / 2
        th = np.arctan2(yy - oy, xx - ox)
        rd = np.sqrt((xx - ox) ** 2 + (yy - oy) ** 2)
        band = sum(np.clip(np.cos((th - ang0) * 9 + k * 1.7 + t * (0.25 + 0.1 * k)), 0, 1) ** 6 * (0.6 + 0.4 * math.sin(t * 0.8 + k)) for k in range(3))
        fall = np.exp(-rd / 900) * np.clip(np.cos(th - ang0), 0, 1) ** 2
        out += (band * fall)[..., None] * np.array([0.05, 0.10, 0.14], np.float32) * (1 - cv2.remap(fx.near, mx, my, cv2.INTER_LINEAR)[..., None] * 0.6)
    for kind, n, col in S.get("sprites", []):
        rng = np.random.default_rng(len(kind) * 31 + n)
        P = rng.random((n, 5))
        if kind == "birds":
            for px, py, ph, sp, sz in P:
                x = (px * W * 1.4 - 80 + t * (60 + 70 * sp)) % (W + 160) - 80
                y = py * H * S.get("bird_h", 0.3) + 12 * math.sin(t * 0.9 + ph * 6)
                s_ = 5 + 7 * sz; fl = math.sin(t * (9 + 4 * sp) + ph * 9)
                pts = np.int32([(x - 2 * s_, y - fl * s_), (x - 0.4 * s_, y + 0.2 * s_), (x, y), (x + 0.4 * s_, y + 0.2 * s_), (x + 2 * s_, y - fl * s_)])
                cv2.polylines(out, [pts], False, col, 2, cv2.LINE_AA)
        elif kind in ("fireflies", "embers"):
            lay = np.zeros_like(out)
            for px, py, ph, sp, sz in P:
                x = px * W + 40 * math.sin(t * (0.3 + sp * 0.4) + ph * 7); y = H * (0.45 + 0.5 * py) + 25 * math.sin(t * (0.4 + sz * 0.3) + ph * 3)
                if kind == "embers": y = (py * H - t * (20 + 30 * sp)) % H
                a = max(0.0, math.sin(t * (1.2 + sp) + ph * 9)) ** 2
                cv2.circle(lay, (int(x), int(y)), 2, (col[0] * a, col[1] * a, col[2] * a), -1, cv2.LINE_AA)
            out += cv2.GaussianBlur(lay, (0, 0), 3) * 3 + lay
        elif kind == "leaves":
            for px, py, ph, sp, sz in P:
                x = (px * W + t * (90 + 80 * sp) + 30 * math.sin(t * 1.3 + ph * 5)) % (W + 60) - 30
                y = (py * H + t * (25 + 20 * sz) + 20 * math.sin(t * 2 + ph * 4)) % (H + 40) - 20
                cv2.ellipse(out, (int(x), int(y)), (int(5 + 4 * sz), int(2 + 2 * sz)), (t * 160 * (sp - 0.5) + ph * 300) % 360, 0, 360, col, -1, cv2.LINE_AA)
        elif kind == "petals":
            for px, py, ph, sp, sz in P:
                x = (px * W - t * (40 + 40 * sp) + 25 * math.sin(t * 1.1 + ph * 5)) % (W + 60) - 30
                y = (py * H + t * (30 + 20 * sz)) % (H + 40) - 20
                cv2.ellipse(out, (int(x), int(y)), (4, 2), (t * 120 + ph * 300) % 360, 0, 360, col, -1, cv2.LINE_AA)
    for ts, x0_, y0_, x1_, y1_ in S.get("shooting", []):
        if ts < t < ts + 0.7:
            u = (t - ts) / 0.7; hx = x0_ + (x1_ - x0_) * u; hy = y0_ + (y1_ - y0_) * u
            lay = np.zeros_like(out)
            cv2.line(lay, (int(hx), int(hy)), (int(hx - (x1_ - x0_) * 0.25), int(hy - (y1_ - y0_) * 0.25)), (0.9, 0.95, 1.0), 2, cv2.LINE_AA)
            out += (cv2.GaussianBlur(lay, (0, 0), 2) * 2 + lay) * math.sin(math.pi * u)
    if wd > 0.01:         # whip-pan motion blur
        L = int(3 + wd * 70) | 1; ker = np.ones((1, L), np.float32) / L
        out = cv2.filter2D(out, -1, ker)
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
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "out/video.mp4", "-i", "out/audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "out/U0.L2-anime-v2.mp4"], check=True)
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
