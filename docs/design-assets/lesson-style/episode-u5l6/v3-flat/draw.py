"""Elements drawn as vectors in code (flat base, anime light): sea, garden, hall, shell, boat. python draw.py -> img/*.png"""
import math, random, json, subprocess
random.seed(5); C = dict(g0="#0B3D30", g1="#12614A", g2="#1F7A5C", g3="#2F9470", g4="#57B58E", cr="#F6EBCB", c2="#DCCBA0", c3="#B7A57C", go="#FFD77A", g_="#E0A848", am="#FFF1C2", w1="#6B3F22", w2="#8E5A30", w3="#B97E46", w4="#DDA868", ro="#E39A86", r2="#C46F62", r3="#F4C3AE", te="#1C8A80", t2="#0F625E")
P = lambda d, f, e="": f'<path d="{d}" fill="{f}" {e}/>'
S = lambda d, c, w, e="": f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
E = lambda x, y, a, b, f, e="": f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {e}/>'
G = lambda x, y, s, *b: f'<g transform="translate({x},{y}) scale({s})">' + "".join(b) + "</g>"
def coral(col, lit, n=5, seed=1):
    r = random.Random(seed); L = []
    def br(x, y, a, l, w, d):
        x1, y1 = x + l * math.cos(a), y - l * math.sin(a); mx, my = (x + x1) / 2 + r.uniform(-.12, .12) * l, (y + y1) / 2; L.append((f"M{x:.0f},{y:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}", w))
        if d:
            for q in ((-.5, .42) if d % 2 else (-.38, .5)) + ((.03,) if d == n else ()): br(x1, y1, a + q + r.uniform(-.1, .1), l * r.uniform(.70, .86), w * .82, d - 1)
    br(0, 0, math.pi / 2, 95, 38, n); return "".join(S(d, col, f"{w:.0f}") for d, w in L) + "".join(S(d, lit, f"{w*.28:.0f}", f'transform="translate({-w*.2:.0f},{-w*.12:.0f})"') for d, w in L)
def fan(a, b, c):
    o = ""
    for i, (x, y, R) in enumerate(((-95, -120, 105), (100, -150, 120), (0, -235, 130), (-10, -80, 95))):
        o += P(f"M{x*.3:.0f},0 Q{x-R*.5:.0f},{y*.5:.0f} {x-R},{y} Q{x-R*.5:.0f},{y-34} {x},{y-6} T{x+R},{y-14} Q{x+R*.45:.0f},{y*.5:.0f} {x*.3+22:.0f},0Z", (a, b, a, b)[i]) + "".join(S(f"M{x*.3+10:.0f},-8 Q{x+q*R*.4:.0f},{y*.5:.0f} {x+q*R*.8:.0f},{y+16}", c, 5) for q in (-.8, -.3, .2, .7)) + S(f"M{x-R},{y} Q{x-R*.5:.0f},{y-34} {x},{y-6} T{x+R},{y-14}", C["r3"], 9)
    return o
def weed(cols):
    o = ""
    for i, (x, h, s) in enumerate(((-90, 330, 1), (-45, 450, -1), (0, 520, 1), (50, 400, -1), (95, 290, 1))):
        w = 21; o += P(f"M{x-w},0 C{x-w+70*s},{-h*.35} {x-w-70*s},{-h*.65} {x+26*s},{-h} C{x+w-40*s},{-h*.65} {x+w+80*s},{-h*.35} {x+w},0Z", cols[i % 3]) + S(f"M{x},-10 C{x+72*s},{-h*.35} {x-60*s},{-h*.62} {x+22*s},{-h*.93}", C["g4"], 4)
    return o
def scallop(R, a, b, rim, g=.08):
    o = ""; N = 9; p = [(R * math.cos(math.pi * (1 - i / N)) * 1., -R * .92 * math.sin(math.pi * (g + (1 - 2 * g) * i / N)) - (10 if g else 0)) for i in range(N + 1)]
    for i in range(N): (x0, y0), (x1, y1) = p[i], p[i + 1]; m = ((x0 + x1) / 2 * 1.13, (y0 + y1) / 2 * 1.13); o += P(f"M0,0 L{x0:.0f},{y0:.0f} Q{m[0]:.0f},{m[1]:.0f} {x1:.0f},{y1:.0f}Z", (a, b)[i % 2])
    o += S("M%.0f,%.0f " % p[0] + " ".join(f"Q{(p[i][0]+p[i+1][0])/2*1.13:.0f},{(p[i][1]+p[i+1][1])/2*1.13:.0f} {p[i+1][0]:.0f},{p[i+1][1]:.0f}" for i in range(N)), rim, R * .05); return o
def rocks(): return P("M-210,0 Q-200,-90 -120,-100 Q-70,-150 -10,-100 Q60,-120 90,-60 Q190,-70 215,0Z", C["g1"]) + P("M-120,-100 Q-70,-150 -10,-100 Q-40,-86 -60,-52 Q-96,-66 -120,-100Z", C["g3"]) + P("M90,-60 Q190,-70 215,0 L120,0 Q120,-36 90,-60Z", C["g0"]) + G(40, 0, .62, scallop(110, C["cr"], C["c2"], C["go"])) + "".join(E(x, y, 15, 9, C["g4"]) for x, y in ((-160, -40), (-130, -28), (-30, -24)))
def star5(): 
    q = [((130 if i % 2 == 0 else 58) * math.sin(i * math.pi / 5), -118 - (130 if i % 2 == 0 else 58) * math.cos(i * math.pi / 5)) for i in range(10)]; d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in q) + "Z"; return P(d, C["ro"], f'stroke="{C["ro"]}" stroke-width="34" stroke-linejoin="round"') + "".join(S(f"M0,-118 L{x*.72:.0f},{-118+(y+118)*.72:.0f}", C["r3"], 9, 'stroke-dasharray="1 20"') for x, y in q[::2])
def fish(a, b): return P("M150,-60 Q60,-150 -60,-92 Q-110,-66 -150,-124 Q-132,-60 -150,2 Q-110,-54 -60,-28 Q60,30 150,-60Z", a) + P("M150,-60 Q60,-150 -60,-92 Q30,-104 60,-60 Q100,-52 150,-60Z", b) + P("M20,-118 Q0,-170 -52,-150 Q-40,-120 -40,-102Z", C["g_"]) + S("M70,-96 Q48,-60 70,-26", C["cr"], 8) + E(104, -70, 9, 9, C["g0"])
sea = G(330, 520, 1.15, coral(C["r2"], C["r3"], 4, 3)) + G(800, 500, 1.05, fan(C["g_"], C["c3"], "#B07A34")) + G(1210, 530, .85, weed((C["g2"], C["g1"], C["g3"]))) + G(1600, 480, 1, rocks()) + G(430, 960, 1.05, star5()) + G(950, 930, 1.05, fish(C["cr"], "#FFFFFF")) + G(1480, 930, 1.05, fish(C["go"], C["am"]))
def rose(x, y, r, a, b, c): return E(x, y, r, r * .95, a) + "".join(E(x + r * .42 * math.cos(q), y + r * .42 * math.sin(q), r * .56, r * .5, b if i % 2 else a, f'transform="rotate({math.degrees(q):.0f} {x+r*.42*math.cos(q):.0f} {y+r*.42*math.sin(q):.0f})"') for i, q in enumerate(k * 1.256 for k in range(5))) + E(x - r * .05, y - r * .05, r * .46, r * .42, c) + S(f"M{x-r*.22:.0f},{y:.0f} q{r*.1:.0f},{-r*.32:.0f} {r*.36:.0f},{-r*.1:.0f} q0,{r*.26:.0f} {-r*.22:.0f},{r*.18:.0f}", a, r * .09)
leaf = lambda x, y, l, a, f, g: f'<g transform="translate({x},{y}) rotate({a})">' + P(f"M0,0 Q{l*.45},{-l*.36} {l},0 Q{l*.45},{l*.30} 0,0Z", f) + P(f"M0,0 Q{l*.45},{-l*.36} {l},0Z", g) + "</g>"
def bush(): return "".join(leaf(x, y, l, a, C["g1"], C["g3"]) for x, y, l, a in ((-60, -20, 190, 200), (60, -20, 190, -20), (-60, -60, 180, 235), (60, -60, 180, -55), (0, -80, 200, -90), (-20, -20, 170, 180), (20, -20, 170, 0), (-90, -70, 140, 215), (90, -70, 140, -35))) + rose(-105, -120, 68, C["ro"], C["r2"], C["r3"]) + rose(100, -130, 72, C["cr"], C["c2"], "#FFFFFF") + rose(0, -70, 80, C["r3"], C["ro"], C["cr"]) + rose(-5, -205, 58, C["cr"], C["c2"], C["go"])
def fountain():
    s = lambda d, a, b: P(d, a) + b
    return P("M-250,0 L-230,-70 L230,-70 L250,0Z", C["c2"]) + P("M60,-70 L230,-70 L250,0 L90,0Z", C["c3"]) + P("M-262,-92 h524 v26 h-524Z", C["cr"]) + "".join(P(f"M{x-24},-8 v-26 q24,-34 48,0 v26Z", C["c3"]) for x in range(-180, 200, 72)) + P("M-22,-92 L-16,-230 H16 L22,-92Z", C["c2"]) + P("M-140,-250 Q0,-170 140,-250Z", C["c2"]) + P("M-150,-262 h300 v16 h-300Z", C["cr"]) + P("M-10,-262 v-80 h20 v80Z", C["c2"]) + P("M-68,-352 Q0,-306 68,-352Z", C["cr"]) + "".join(S(f"M{4*q},-356 q{50*q},-90 {84*q},100", "#9FDCC8", 8) + S(f"M{136*q},-256 q{44*q},10 {56*q},160", "#9FDCC8", 10) + S(f"M{96*q},-240 q{26*q},14 {30*q},146", "#CDEFE2", 6) for q in (-1, 1)) + S("M0,-352 v-62", "#CDEFE2", 9)
def urn(): return P("M-70,0 L-100,-130 Q-110,-160 -90,-170 H90 Q110,-160 100,-130 L70,0Z", C["c2"]) + P("M20,-170 H90 Q110,-160 100,-130 L70,0 H26Z", C["c3"]) + P("M-104,-186 h208 v22 h-208Z", C["cr"]) + "".join(leaf(0, -180, 170, a, C["g1"], C["g3"]) for a in (-160, -130, -100, -70, -40, -20)) + rose(0, -260, 50, C["ro"], C["r2"], C["r3"])
def low(): return "".join(P(f"M{x-14},0 Q{x+s*20},{-h*.6} {x+s*70},{-h} Q{x+s*46},{-h*.4} {x+14},0Z", (C["g1"], C["g2"], C["g3"])[i % 3]) for i, (x, h, s) in enumerate(((-150, 100, -1), (-110, 150, -1), (-70, 180, -.4), (-30, 150, .4), (10, 190, -.3), (50, 160, .6), (90, 180, .5), (130, 120, 1), (160, 90, 1)))) + "".join(E(x, y, 17, 17, C["cr"]) + E(x, y, 7, 7, C["go"]) for x, y in ((-86, -96), (4, -120), (92, -90)))
def arch():
    o = P("M-190,0 V-430 H190 V0 H120 V-220 C120,-300 40,-330 0,-376 C-40,-330 -120,-300 -120,-220 V0Z", C["cr"]) + P("M120,0 V-220 C120,-300 40,-330 0,-376 V-430 H190 V0Z", C["c2"]) + P("M-206,-452 h412 v28 h-412Z", C["cr"]) + S("M-120,0 V-220 C-120,-300 -40,-330 0,-376 C40,-330 120,-300 120,-220 V0", C["g_"], 9) + "".join(P(f"M{x},-20 v-150 q17,-26 34,0 v150Z", C["c3"]) for x in (-172, 138)) + "".join(P(f"M{x},-410 l16,16 l-16,16 l-16,-16Z", C["g_"]) for x in (-150, -96, 96, 150))
    return o + S("M0,-376 v60", C["g_"], 5) + G(0, -230, .34, lamp()) + "".join(leaf(x, y, 60, a, C["g1"], C["g3"]) for x, y, a in ((-190, -430, -40), (-176, -436, 60), (-196, -380, 110), (-190, -330, 80), (-196, -280, 110), (-150, -446, 10)))
def lamp(): return P("M-46,-150 Q0,-250 46,-150Z", C["g_"]) + P("M0,-206 Q34,-190 46,-150 H8Z", C["w3"]) + E(0, -222, 12, 14, C["go"]) + P("M-62,-150 H62 V-132 H-62Z", C["go"]) + P("M-56,-132 H56 L84,-20 L50,70 H-50 L-84,-20Z", C["w2"]) + P("M-46,-122 H-6 V-28 H-70Z M6,-122 H46 L70,-28 H6Z M-70,-14 H-6 V58 H-42Z M6,-14 H70 L42,58 H6Z", C["go"]) + P("M-34,-112 H-14 V-40 H-50Z M14,-112 H34 L50,-40 H14Z M-48,-4 H-14 V46 H-34Z M14,-4 H48 L34,46 H14Z", C["am"]) + "".join(P(f"M{x},{y} l12,14 l-12,14 l-12,-14Z", C["w3"]) for x, y in ((-30, -90), (30, -90), (-30, 6), (30, 6))) + P("M-58,70 H58 V86 H-58Z", C["go"]) + P("M-34,86 H34 L0,124Z", C["g_"])
garden = G(330, 520, .9, fountain()) + G(980, 500, .95, urn()) + G(1580, 520, 1.05, bush()) + G(500, 980, 1.2, low()) + G(1350, 1010, .95, arch())
hall = "".join(G(x, 760, k, S("M0,-232 V-700", C["g_"], 7, 'stroke-dasharray="16 11"'), lamp()) for x, k in ((400, .9), (960, .95), (1500, 1.)))
def shell(open_):
    low_ = lambda: G(0, 0, 1, f'<g transform="scale(1,-.62)">' + scallop(430, C["g2"], C["cr"], C["g_"], 0) + "</g>")
    if open_: return G(960, 640, 1, low_(), G(0, -10, 1, scallop(430, C["cr"], C["c2"], C["g_"], 0), G(0, 0, .93, "".join(S(f"M0,-20 L{360*math.cos(a):.0f},{-370*math.sin(a):.0f}", C["c3"], 5) for a in (.5, .9, 1.3, 1.84, 2.24, 2.64)))), E(0, 10, 420, 62, C["c2"]), E(0, 4, 380, 42, C["c3"]), E(0, -96, 132, 132, C["go"]), P("M-20,34 A132,132 0 0 0 128,-128 A150,150 0 0 1 -20,34Z", C["g_"]), E(-46, -146, 36, 28, "#FFFFFF"))
    return G(960, 560, 1, low_(), f'<g transform="scale(1,.72)">' + scallop(430, C["cr"], C["g2"], C["g_"], 0) + "</g>", S("M-428,-4 Q-300,-26 -200,0 T0,0 T200,0 T428,-4", C["go"], 24), S("M-400,-2 Q-300,-20 -200,2 T0,2 T200,2 T400,-2", C["am"], 7))
HULL = "M-620,-170 Q-560,-150 -500,-138 Q0,-60 500,-138 Q560,-150 620,-170 Q600,40 400,110 Q0,190 -400,110 Q-600,40 -620,-170Z"
def boat(paint):
    clip = f'<clipPath id="h"><path d="{HULL}"/></clipPath>'; df = clip
    if paint: df += '<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9713C"/><stop offset=".45" stop-color="#70431F"/><stop offset="1" stop-color="#2C1A0D"/></linearGradient><radialGradient id="l" cx=".5" cy="0" r=".62"><stop offset="0" stop-color="#FFCF70" stop-opacity=".75"/><stop offset="1" stop-color="#FFCF70" stop-opacity="0"/></radialGradient><radialGradient id="f" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#FFFBE0"/><stop offset=".5" stop-color="#FFD471"/><stop offset="1" stop-color="#D98A2C"/></radialGradient><filter id="gr" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".006 .11" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 .1  0 0 0 0 .05  0 0 0 0 .02  1.7 0 0 0 -.62"/></filter><filter id="s"><feGaussianBlur stdDeviation="7"/></filter>'
    w = "url(#w)" if paint else C["w2"]; o = P(HULL, w)
    inner = "".join(S(f"M-640,{-170+y} Q0,{-10+y*1.05:.0f} 640,{-170+y}", "#2A170B" if paint else C["w1"], 7, 'opacity=".8"' if paint else "") + (S(f"M-640,{-162+y} Q0,{-2+y*1.05:.0f} 640,{-162+y}", "#D9A05A", 4, 'opacity=".45"') if paint else "") for y in (62, 124, 186))
    if paint: inner += f'<rect x="-640" y="-200" width="1280" height="420" filter="url(#gr)" opacity=".75"/>' + f'<ellipse cx="0" cy="-110" rx="420" ry="150" fill="url(#l)"/>' + S("M-560,60 Q0,250 560,60", "#120A05", 60, 'filter="url(#s)" opacity=".6"')
    else: inner += P("M-600,40 Q0,190 600,40 V260 H-600Z", C["w1"]) + P("M180,-90 H640 V200 H330Z", C["w1"], 'opacity=".45"')
    o += f'<g clip-path="url(#h)">{inner}</g>' + S("M-622,-172 Q-560,-150 -500,-138 Q0,-60 500,-138 Q560,-150 622,-172", "#C48A48" if paint else C["w4"], 34) + S("M-622,-181 Q-560,-159 -500,-147 Q0,-69 500,-147 Q560,-159 622,-181", "#F3CD8B" if paint else C["cr"], 8, 'opacity=".8"')
    L = lamp()
    if paint: L = L.replace(C["am"], "url(#f)").replace(C["w2"], "#5B3618").replace(C["g_"], "#C08B3B")
    return df, G(960, 700, 1, P("M-26,-110 L-20,-196 H20 L26,-110Z", "#5B3618" if paint else C["w1"]), G(0, -290, 1.2, L), o)
def sheet(body, df=""): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><defs>{df}</defs><rect width="1920" height="1080" fill="#FF00FF"/>{body}</svg>'
if __name__ == "__main__":
    out = dict(sea=sheet(sea), garden=sheet(garden), hall=sheet(hall), shell=sheet(shell(1)), shellc=sheet(shell(0)))
    for n, p in (("boat", 0), ("boatp", 1)): d, b = boat(p); out[n] = sheet(b, d)
    json.dump(out, open("w/svg.json", "w"))
    js = "const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});for(const [k,v] of Object.entries(JSON.parse(fs.readFileSync('w/svg.json')))){await p.setContent('<style>*{margin:0}</style>'+v);await p.screenshot({path:'w/d_'+k+'.png'})}await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
    import shutil
    for n in ("sea", "garden", "hall", "shell", "shellc", "boat"): p = f"img/{n}.png"; __import__("os").path.lexists(p) and __import__("os").remove(p); shutil.copy(f"w/d_{n}.png", p)
    shutil.copy("w/d_boatp.png", "../ep9/img/boat.png")
