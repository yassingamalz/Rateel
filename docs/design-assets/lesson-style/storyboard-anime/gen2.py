#!/usr/bin/env python3
"""Storyboard v2 (anime episodes): python3 gen2.py page <out> (owner page, db answers/sb3) | lesson <u0l2|u0l3> <out>."""
import html, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episodes import CHARS, PLACES, E2, E3, QUESTIONS2
import gen  # reuse head(), CSS

e = lambda s: html.escape(s, quote=True)
CSS2 = """
.shots{display:grid;gap:12px}
.shot{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;background:var(--bg2);border-radius:14px;padding:16px}
.shot .num{margin:0}
.shot dl{gap:6px}
.txt{font-family:"Amiri Quran",serif;color:var(--gold)}
@media(max-width:760px){.shot{grid-template-columns:1fr}}
"""

def ep_html(E):
    o = [f'<section class="band" id="{E["id"]}"><div class="wrap"><h2>{e(E["it"])} · <span class="ar">{e(E["code"])} {e(E["title"])}</span></h2>',
         f'<p class="lead">{e(E["plot"])}</p><div class="shots">']
    for s in E["shots"]:
        o.append(f'''<article class="shot"><div><div class="num">Inquadratura {e(s["n"])}</div><h3>{e(s["t"])}</h3><p class="voice">{e(s["voice"])}</p></div>
<dl><dt>Fotogramma chiave (Codex, anime, senza testo)</dt><dd>{e(s["key"])}</dd><dt>Cosa si anima</dt><dd>{e(s["motion"])}</dd>
<dt>Arabo disegnato dal motore</dt><dd class="morph">{e(s["text"])}</dd></dl></article>''')
    o.append('</div></div></section>')
    return "\n".join(o)

def chars_html():
    return ('<section class="band" id="personaggi" style="background:var(--bg2)"><div class="wrap"><h2>Personaggi fissi e luoghi</h2><div class="grid">' +
            "".join(f'<div class="card" style="background:#0b3f2e"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in CHARS) +
            f'</div><p class="note">{e(PLACES)}</p></div></section>')

def page(out):
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    shutil.copy(os.path.join(gen.LS, "direction-anime/sample-anime.jpg"), os.path.join(out, "img/anime.jpg"))
    hero = ('<header class="band" style="background:#021a13 url(img/anime.jpg) center/cover"><div class="wrap">'
            '<h1>Video lezioni anime · <span class="ar">U0.L2 · U0.L3</span></h1>'
            '<p class="lead">Deciso: anime vero, animato, nella resa che hai scelto; personaggi che tornano da una puntata all\'altra. '
            'Qui la versione 2 degli storyboard, inquadratura per inquadratura. Dopo il tuo ok: schede dei personaggi con Codex (2–3 campioni), poi i fotogrammi chiave.</p></div></header>')
    nav = '<nav><div class="scroll"><a href="#personaggi">Personaggi</a><a href="#u0l2">Puntata 2 · U0.L2</a><a href="#u0l3">Puntata 3 · U0.L3</a><a href="#domande">Domande</a></div></nav>'
    def qhtml(q):
        opts = "".join(f'<label class="opt"><input type="radio" name="{q["id"]}" id="{q["id"]}-{v}" value="{v}"><span>{e(t)}{"<small>consiglio</small>" if rec else ""}</span></label>' for v, t, rec in q["opts"])
        return (f'<div class="qcard"><h3>{e(q["t"])}</h3><p><b>Cosa succede</b>: {e(q["what"])}</p><p><b>Perché conta</b>: {e(q["why"])}</p>'
                f'<fieldset><legend class="note">Scegli</legend>{opts}</fieldset><textarea id="{q["id"]}-note" aria-label="Nota" placeholder="Nota (facoltativa)"></textarea></div>')
    qs = "".join(qhtml(q) for q in QUESTIONS2) + '<div class="qcard"><h3>Note sulle puntate</h3><textarea id="general-note" aria-label="Note generali" placeholder="Inquadrature da cambiare, idee, cose che non ti convincono"></textarea></div>'
    script = gen.owner_script(json.dumps([q["id"] for q in QUESTIONS2]), "answers/sb3")
    html_ = (gen.head("Storyboard anime U0.L2 e U0.L3").replace("</style>", CSS2 + "</style>") + hero + nav + chars_html() + ep_html(E2) + ep_html(E3) +
             '<section class="band" id="domande" style="background:var(--bg2)"><div class="wrap"><h2>Domande prima dei campioni</h2>' + qs +
             '<button id="save" type="button">Salva le risposte</button><span id="status" role="status"></span></div></section>' + script + '</body></html>')
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html_)

if __name__ == "__main__":
    page(sys.argv[2] if sys.argv[1] == "page" else sys.argv[3])
