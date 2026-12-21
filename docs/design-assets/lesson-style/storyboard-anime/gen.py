#!/usr/bin/env python3
"""Storyboard pages for lesson videos (LESSON-STYLE §8 step 1).

python3 gen.py lesson <u0l2|u0l3> <outdir>   -> static storyboard (index.html + img/) for the repo
python3 gen.py page <outdir>                  -> combined owner page (both lessons + questions, answers in db answers/sb1)
Reuses the look of storyboard-u0l4. Images are existing approved frames used as references; scenes that need a new
Codex image say so in a dashed note.
"""
import html, json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lessons import L2, L3, QUESTIONS, DIRECTION

LS = os.environ.get("LS", "/home/user/Rateel/docs/design-assets/lesson-style")
SRC = {
 "moschea-notte": "storyboard-u0l4/img/moschea-notte.jpg", "moschea-alba": "storyboard-u0l4/img/moschea-alba.jpg",
 "fatiha": "storyboard-u0l4/img/fatiha.jpg", "spalla": "storyboard-u0l4/img/spalla.jpg",
 "lettere": "storyboard-u0l4/img/lettere.jpg", "pagina-nahl": "storyboard-u0l4/img/pagina-nahl.jpg",
 "modi-20": "storyboard-u0l4/img/modi-20.jpg", "modi-42": "storyboard-u0l4/img/modi-42.jpg",
 "modi-28.6": "storyboard-u0l4/img/modi-28.6.jpg", "e": "layout-grid/e.jpg", "page": "layout-grid/page.jpg",
 "bg2": "prototype-four-ways-v3/bg2.jpg", "water-confluence": "samples/water-confluence.jpg",
}
e = lambda s: html.escape(s, quote=True)

CSS = open(os.path.join(LS, "storyboard-u0l4/index.html"), encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
CSS += """
.new{border:1px dashed var(--gold);border-radius:10px;padding:10px 12px;font-size:14px;color:var(--soft)}
.new b{color:var(--gold);font-weight:600}
.lesson-h{padding-top:48px}
.verses{color:var(--soft);font-size:14px}
fieldset{border:0;padding:0;margin:10px 0 0;display:grid;gap:6px}
label.opt{display:flex;gap:10px;align-items:flex-start;background:#0b3f2e;border-radius:10px;padding:10px 12px;min-height:44px;cursor:pointer}
label.opt input{margin-top:5px;width:18px;height:18px;accent-color:var(--gold)}
label.opt small{color:var(--gold);margin-inline-start:6px}
textarea{width:100%;min-height:64px;margin-top:8px;background:#021a13;color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:10px;font:16px/1.4 inherit}
.qcard{background:var(--bg2);border-radius:14px;padding:18px;margin-bottom:16px}
.qcard p{color:var(--soft);font-size:15px}
#save{background:var(--gold);color:#04261c;border:0;border-radius:24px;padding:12px 22px;font:600 16px inherit;min-height:44px;cursor:pointer}
#status{margin-inline-start:12px;color:var(--soft)}
"""

def head(title):
    return f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Storyboard of two illustrated Tajweed lesson videos, scene by scene: what the narrator says, what is seen and the morph to the next scene, with reference frames. The reader answers a few production questions with radio choices and a note. Dark green and gold, like a film storyboard.">
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@300;400;600&family=Amiri+Quran&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>"""

def lesson_html(L, imgdir="img"):
    out = [f'<section class="band lesson-h" id="{L["id"]}"><div class="wrap">',
           f'<h2>Storyboard {e(L["code"])} · <span class="ar">{e(L["title"])}</span></h2>',
           f'<p class="lead">{e(L["lead"])}</p><div class="grid">']
    out += [f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in L["ideas"]]
    out.append('</div><div class="thread" aria-label="Percorso della camera">' +
               '<i>→</i>'.join(f'<span>{e(t)}</span>' for t in L["thread"]) + '</div>')
    out.append(f'<p class="verses">Testo coranico da quran.com: {e(", ".join(L["verses"]))}.</p></div></section>')
    out.append('<main class="band"><div class="wrap">')
    for i, s in enumerate(L["scenes"], 1):
        pics = "".join(f'<img src="{imgdir}/{p}.jpg" alt="{e(s["t"])}" loading="lazy">' for p in s["img"])
        new = f'<p class="new"><b>Immagine nuova</b> (Codex, dopo il tuo ok sui campioni): {e(s["new"])} L\'immagine qui accanto è solo un riferimento già approvato.</p>' if s.get("new") else '<p class="note">Immagine: riferimento già approvato (U0.L4).</p>'
        out.append(f'''<article class="scene" id="{L["id"]}-{i}"><div class="pics{' two' if len(s['img'])>1 else ''}">{pics}{new}</div>
<div><div class="num">{e(s["n"])}</div><h3>{e(s["t"])}</h3><p class="voice">{e(s["v"])}</p>
<dl><dt>Cosa si vede</dt><dd>{e(s["see"])}</dd><dt>Morph verso la scena dopo</dt><dd class="morph">{e(s["m"])}</dd></dl></div></article>''')
    out.append('</div></main>')
    return "\n".join(out)

def copy_imgs(names, dst):
    os.makedirs(dst, exist_ok=True)
    for n in sorted(names):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(LS, SRC[n]), "-vf", "scale='min(960,iw)':-2", "-q:v", "4", os.path.join(dst, n + ".jpg")], check=True)

def lesson(key, outdir):
    L = {"u0l2": L2, "u0l3": L3}[key]
    os.makedirs(outdir, exist_ok=True)
    copy_imgs({p for s in L["scenes"] for p in s["img"]}, os.path.join(outdir, "img"))
    body = lesson_html(L)
    qs = "".join(f'<li><b>{e(q["t"])}</b>: {e(q["what"])} Proposta: {e(next(o[1] for o in q["opts"] if o[2]))}.</li>' for q in QUESTIONS)
    page = head(f'Storyboard {L["code"]}') + body + f'<section class="band" style="background:var(--bg2)"><div class="wrap"><h2>Da decidere</h2><ol class="q">{qs}</ol></div></section></body></html>'
    open(os.path.join(outdir, "index.html"), "w", encoding="utf-8").write(page)

def owner_script(ids, doc):
    return """<script>
{
const IDS=%s,DOC="%s",st=document.getElementById("status");
const read=()=>{const a={};for(const q of IDS){const c=document.querySelector(`input[name="${q}"]:checked`);a[q]={pick:c?c.value:null,note:document.getElementById(q+"-note").value}}a.general=document.getElementById("general-note").value;a.saved=new Date().toString();return a};
const fill=a=>{for(const q of IDS){const x=a[q];if(!x)continue;if(x.pick){const r=document.getElementById(q+"-"+x.pick);if(r)r.checked=true}document.getElementById(q+"-note").value=x.note||""}document.getElementById("general-note").value=a.general||"";if(a.saved)st.textContent="Ultimo salvataggio: "+a.saved};
let db=null;
document.getElementById("save").addEventListener("click",async()=>{if(!db){st.textContent="Salvataggio non disponibile qui: scrivimi le risposte in chat.";return}st.textContent="Salvo…";try{await db.doc(DOC).set(read());st.textContent="Salvato."}catch(err){st.textContent="Non salvato: "+String(err&&err.message||err)}});
(async()=>{try{db=await window.claude?.use?.("db")}catch(_){db=null}if(!db)return;const t=setTimeout(()=>{st.textContent="Le risposte salvate non si caricano ora."},10000);try{const s=await db.doc(DOC).get();clearTimeout(t);if(s.exists)fill(s.data())}catch(_){clearTimeout(t)}})();
}
</script>""" % (ids, doc)

def owner_page(outdir):
    os.makedirs(outdir, exist_ok=True)
    copy_imgs({p for L in (L2, L3) for s in L["scenes"] for p in s["img"]}, os.path.join(outdir, "img"))
    nav = '<nav><div class="scroll"><a href="#direzione">Nuova direzione</a><a href="#u0l2">U0.L2 · ما هو علم التجويد؟</a><a href="#u0l3">U0.L3 · حكم التجويد</a><a href="#domande">Domande</a></div></nav>'
    hero = ('<header class="band"><div class="wrap"><h1>Video lezioni · storyboard <span class="ar">U0.L2 · U0.L3</span></h1>'
            '<p class="lead">Stile di U0.L4: una camera continua, morph tra le scene, spiegazioni solo parlate, a schermo solo l\'arabo insegnato dentro la scena. '
            'Aggiornata dopo la tua nota: prima la nuova direzione (anime), poi gli storyboard versione 1 in sospeso. Rispondi e premi «Salva» in fondo.</p></div></header>')
    def qhtml(q):
        opts = "".join(f'<label class="opt"><input type="radio" name="{q["id"]}" id="{q["id"]}-{v}" value="{v}"><span>{e(t)}{"<small>consiglio</small>" if rec else ""}</span></label>' for v, t, rec in q["opts"])
        return (f'<div class="qcard"><h3>{e(q["t"])}</h3><p><b>Cosa succede</b>: {e(q["what"])}</p><p><b>Perché conta</b>: {e(q["why"])}</p>'
                  f'<fieldset><legend class="note">Scegli</legend>{opts}</fieldset><textarea id="{q["id"]}-note" aria-label="Nota" placeholder="Nota (facoltativa)"></textarea></div>')
    qs = [qhtml(q) for q in QUESTIONS]
    direction = ('<section class="band" id="direzione"><div class="wrap"><h2>Nuova direzione: un cartone animato vero</h2>'
        '<p class="lead">Hai chiesto un video animato in stile anime, non una storia raccontata con illustrazioni ferme e movimenti di camera, e non una ripetizione di U0.L4. '
        'Prima di rifare gli storyboard: queste tre scelte. Gli storyboard qui sotto sono la versione 1, in sospeso.</p>'
        '<div class="pics two"><img src="img/dir-flat.jpg" alt="Stile piatto di U0.L4"><img src="img/dir-anime.jpg" alt="Resa anime"></div>'
        '<p class="note">Sinistra: stile piatto di U0.L4. Destra: resa anime. Campioni Codex, senza testo.</p>'
        + "".join(qhtml(q) for q in DIRECTION) + '</div></section>')
    qs.append('<div class="qcard"><h3>Note sugli storyboard</h3><textarea id="general-note" aria-label="Note generali" placeholder="Scene da cambiare, idee, cose che non ti convincono"></textarea></div>')
    ids = json.dumps([q["id"] for q in DIRECTION + QUESTIONS])
    script = owner_script(ids, "answers/sb2")
    page = (head("Storyboard U0.L2 e U0.L3") + hero + nav + direction + lesson_html(L2) + lesson_html(L3) +
            '<section class="band" id="domande" style="background:var(--bg2)"><div class="wrap"><h2>Domande sugli storyboard (versione 1)</h2>' +
            "".join(qs) + '<p class="note">Le risposte di questa pagina (direzione e domande) si salvano insieme.</p><button id="save" type="button">Salva le risposte</button><span id="status" role="status"></span></div></section>' + script + "</body></html>")
    page = page.replace("header{position:relative;min-height:62vh;display:flex;align-items:flex-end;background:#021a13 url(img/moschea-alba.jpg) center/cover}",
                        "header{position:relative;min-height:56vh;display:flex;align-items:flex-end;background:#021a13 url(img/moschea-notte.jpg) center/cover}")
    open(os.path.join(outdir, "index.html"), "w", encoding="utf-8").write(page)

if __name__ == "__main__":
    if sys.argv[1] == "lesson": lesson(sys.argv[2], sys.argv[3])
    else: owner_page(sys.argv[2])
