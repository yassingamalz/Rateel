#!/usr/bin/env python3
"""Owner page of the U6.L1 anime storyboard: python3 gen.py <out>  (db answers/u6l1-sb1). Reuses ../storyboard-anime (gen2 / gen)."""
import html, json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../storyboard-anime"))
import gen as g1, gen2
from episode import E, QUESTIONS, LEARNED
e = lambda s: html.escape(s, quote=True)
KF = os.path.join(HERE, "../episode-u0l2/kf")

def page(out):
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    used = sorted({s["img"] for s in E["shots"] if s["img"]})
    for k in used:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(KF, k + ".jpg"), "-vf", "scale=640:-1", "-q:v", "4", os.path.join(out, "img", k + ".jpg")], check=True)
    shutil.copy(os.path.join(KF, "k11.jpg"), os.path.join(out, "img/hero.jpg"))
    o = [f'<section class="band" id="ep"><div class="wrap"><h2>{e(E["it"])} · <span class="ar">{e(E["code"])} {e(E["title"])}</span></h2><p class="lead">{e(E["plot"])}</p><div class="shots">']
    for s in E["shots"]:
        im = (f'<img src="img/{s["img"]}.jpg" alt="Luogo già disegnato per U0.L2" style="width:100%;border-radius:10px"><p class="note">Luogo già disegnato (U0.L2), da rifare per questa scena</p>'
              if s["img"] else '<div style="aspect-ratio:16/9;border:1px dashed #6b8f7f;border-radius:10px;display:grid;place-items:center" class="note">Fotogramma nuovo (Codex)</div>')
        o.append(f'''<article class="shot"><div><div class="num">Inquadratura {e(s["n"])}</div><h3>{e(s["t"])}</h3>{im}<p class="voice">{e(s["voice"])}</p></div>
<dl><dt>Fotogramma chiave (Codex, anime, senza testo)</dt><dd>{e(s["key"])}</dd><dt>Cosa si anima</dt><dd>{e(s["motion"])}</dd>
<dt>Arabo disegnato dal motore</dt><dd class="txt">{e(s["text"])}</dd></dl></article>''')
    o.append('</div></div></section>')
    learned = ('<section class="band" id="lezioni" style="background:var(--bg2)"><div class="wrap"><h2>Cosa cambia rispetto alle prove precedenti</h2><div class="grid">' +
               "".join(f'<div class="card" style="background:#0b3f2e"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in LEARNED) + '</div></div></section>')
    def qhtml(q):
        opts = "".join(f'<label class="opt"><input type="radio" name="{q["id"]}" id="{q["id"]}-{v}" value="{v}"><span>{e(t)}{"<small>consiglio</small>" if rec else ""}</span></label>' for v, t, rec in q["opts"])
        return (f'<div class="qcard"><h3>{e(q["t"])}</h3><p><b>Cosa succede</b>: {e(q["what"])}</p><p><b>Perché conta</b>: {e(q["why"])}</p>'
                f'<fieldset><legend class="note">Scegli</legend>{opts}</fieldset><textarea id="{q["id"]}-note" aria-label="Nota" placeholder="Nota (facoltativa)"></textarea></div>')
    qs = "".join(qhtml(q) for q in QUESTIONS) + '<div class="qcard"><h3>Note sulla puntata</h3><textarea id="general-note" aria-label="Note generali" placeholder="Inquadrature da cambiare, idee, cose che non ti convincono"></textarea></div>'
    hero = ('<header class="band" style="background:#021a13 url(img/hero.jpg) center/cover"><div class="wrap">'
            '<h1>Lezione animata · <span class="ar">U6.L1 الْمَدُّ الطَّبِيعِيُّ</span></h1>'
            '<p class="lead">Storyboard dalla sceneggiatura della lezione, stessi personaggi delle puntate U0.L2 / U0.L3. Dopo il tuo ok: 2–3 campioni con Codex, poi il resto, poi il video.</p></div></header>')
    nav = '<nav><div class="scroll"><a href="#lezioni">Cosa cambia</a><a href="#ep">Inquadrature</a><a href="#domande">Domande</a></div></nav>'
    script = g1.owner_script(json.dumps([q["id"] for q in QUESTIONS]), "answers/u6l1-sb1")
    doc = (g1.head("Lezione animata U6.L1 · madd naturale").replace("</style>", gen2.CSS2 + "</style>") + hero + nav + learned + "\n".join(o) +
           '<section class="band" id="domande" style="background:var(--bg2)"><div class="wrap"><h2>Domande prima dei campioni</h2>' + qs +
           '<button id="save" type="button">Salva le risposte</button><span id="status" role="status"></span></div></section>' + script + '</body></html>')
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(doc)

if __name__ == "__main__":
    page(sys.argv[1])
