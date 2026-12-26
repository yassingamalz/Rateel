"""The picture of the first question: one video or two (questions/questions.json, r1). -> story/r1-*.jpg"""
import sys; sys.path[:0] = ["../engine"]
import cv2, numpy as np, organs as O, headpaint as P, base64, subprocess, json
F = np.float32; p = O.pose("rest"); o = np.full((1080, 1920, 3), (.27, .27, .05), F); P.head(o, 803, 441, 5.5, p, 0.); T = O.curve(P.place(p)["T"][3:11], False, 10); c = np.uint8(o.clip(0, 1) * 255)
def img(groups):
    a = c.copy().astype(F)
    for i, j, col in groups:
        m = np.zeros(a.shape[:2], np.uint8); cv2.polylines(m, [np.int32(T[i:j] + (0, 11))], False, 255, 20, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 3).astype(F)[..., None] / 255 * .92; a = a * (1 - m) + F(col) * m
    return "data:image/jpeg;base64," + base64.b64encode(cv2.imencode(".jpg", np.uint8(a[150:760, 690:1330]))[1]).decode()
G, M, C, R = (96, 198, 255), (150, 226, 150), (235, 246, 246), (120, 150, 255)   # bgr
Z = dict(aqsa=(48, 70, G), wasat=(27, 46, M), taraf=(0, 12, C)); css = lambda b: "rgb(%d,%d,%d)" % b[::-1]
row = lambda col, n, l: f"<p><i style='background:{css(col)}'></i><b>{l}</b><span>{n}</span></p>"
A1 = row(G, "أَقْصَى اللِّسَانِ (fondo)", "ق ك") + row(M, "وَسَطُ اللِّسَانِ (centro)", "ج ش ي") + row(R, "حَافَّةُ اللِّسَانِ (bordo, di lato non si vede)", "ض ل"); A2 = row(C, "طَرَفُ اللِّسَانِ (punta)", "ن ر · ط د ت · ص س ز · ظ ذ ث")
card = lambda t, s, g, rows: f"<div class=c><h2>{t}</h2><h3>{s}</h3><img src='{img(g)}'>{rows}</div>"
H = {"r1-uno": card("Un video solo", "10 luoghi, 18 lettere: circa 10 minuti", [Z["aqsa"], Z["wasat"], Z["taraf"]], A1 + A2), "r1-due": card("Parte 1: fondo, centro, bordo", "5 luoghi, 7 lettere: circa 6 minuti e mezzo", [Z["aqsa"], Z["wasat"]], A1) + card("Parte 2: la punta", "5 luoghi, 11 lettere: circa 7 minuti", [Z["taraf"]], A2)}
css_ = "@font-face{font-family:K;src:url(file:///home/user/Rateel/lessons/fonts/cover.woff2)}body{margin:0;width:1440px;height:830px;background:#0B2E2A;display:flex;gap:36px;justify-content:center;align-items:flex-start;padding-top:20px;box-sizing:border-box;font-family:sans-serif;color:#F6EBCB}.c{width:640px;background:#0F4A42;border-radius:26px;padding:24px 26px;box-sizing:border-box}h2{margin:0;font-size:34px;color:#FFC65C}h3{margin:6px 0 14px;font-size:22px;font-weight:400}img{width:100%;height:420px;object-fit:cover;border-radius:14px}p{display:flex;align-items:center;gap:11px;margin:10px 0 0;font-size:22px}i{flex:none;width:18px;height:20px;border-radius:50%}b{white-space:nowrap;font:30px K,serif;color:#FFC65C;direction:rtl}span{font-size:20px;white-space:nowrap}"
json.dump({k: f"<meta charset=utf8><style>{css_}</style>{v}" for k, v in H.items()}, open("out/r1.json", "w"))
subprocess.run(["node", "-e", "const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1440,height:830}});for(const[k,h]of Object.entries(JSON.parse(fs.readFileSync('out/r1.json')))){fs.writeFileSync('out/r1.html',h);await p.goto('file://'+process.cwd()+'/out/r1.html');await p.waitForTimeout(500);await p.screenshot({path:'story/'+k+'.jpg',quality:90})}await b.close()})()"], check=True)
