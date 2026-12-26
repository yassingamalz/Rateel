#!/usr/bin/env python3
"""Generate one work page per stream (same look as the decision page). Data below; output <out>/<slug>/index.html."""
import json, os, sys, html

OUT = sys.argv[1]
CSS = open(os.path.join(os.path.dirname(__file__), 'style.css')).read()
CSS = CSS.replace('/* VOICE work, a decision sheet', '/* VOICE work, one stream page').replace('</style>', '')
CSS = CSS.replace('<style>', '')
EXTRA = """
main{display:block;max-width:980px}
.gal{display:grid;grid-auto-flow:column;grid-auto-columns:min(78%,420px);gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px;margin-bottom:12px}
.gal figure{scroll-snap-align:start}
.links{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}
.links a{color:#e2b75a;font-size:14px;border:1px solid #2c5a46;border-radius:16px;padding:4px 12px;text-decoration:none}
.links a.me{background:#e2b75a;color:#14261c;font-weight:700}
.mdfile{font-size:14px;color:var(--soft);margin:18px 0 0}
code{font-size:.92em;overflow-wrap:anywhere}
.cmpsec{padding-block:30px 0}
.cmp{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,30em),1fr));gap:14px}
.cmp .c{background:var(--card);border:1px solid var(--edge);border-radius:16px;padding:12px 14px}
.cmp .c.gap{border-color:var(--gold)}.cmp .c.miss{border-color:var(--no)}
.cmp h3{margin:0 0 8px;font-size:16px;display:flex;gap:8px;align-items:baseline;justify-content:space-between}
.chip{font-size:12px;font-weight:700;border-radius:8px;padding:1px 8px;white-space:nowrap}
.chip.ok{background:var(--gobg);color:var(--go)}.chip.gap{background:var(--goldbg);color:var(--gold)}.chip.miss{background:var(--nobg);color:var(--no)}
.cmp p{margin:8px 0 0;font-size:14px;color:var(--soft)}
.cmp .wide{grid-column:1/-1}
.prsec{padding-block:30px 0}
.pm{background:var(--card);border:1px solid var(--edge);border-radius:16px;padding:14px 16px;margin-bottom:14px}
.pm h3{margin:0 0 6px;font-size:17px;display:flex;justify-content:space-between;gap:10px;align-items:center}
.pm pre{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--bg);border:1px solid var(--edge);border-radius:10px;padding:10px 12px;font:13px/1.5 ui-monospace,Menlo,monospace;margin:8px 0 0;max-height:22em;overflow:auto}
.att{display:flex;flex-wrap:wrap;gap:8px}
.att a{display:block;width:150px;font-size:12px;color:var(--soft);text-decoration:none}
.att img{display:block;width:150px;height:72px;object-fit:cover;border-radius:8px;border:1px solid var(--edge);background:#000}
.cp{min-height:34px;padding:0 14px;border-radius:17px;border:1.5px solid var(--gold);background:transparent;color:var(--gold);font-weight:700;font-size:14px}
"""
PAGES = json.load(open(os.path.join(os.path.dirname(__file__), 'pages.json')))

SCRIPT = r"""
{
const P=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $=id=>document.getElementById(id);
const SYM={d:"✓",y:"○",w:"◌",l:"–"};
let st={answers:{},notes:{},general:""},dirty=false,ref=null;
let rev=0,saving=false,autoT=0;
function mark(){dirty=true;rev++;$("status").textContent="Modifiche non salvate";clearTimeout(autoT);autoT=setTimeout(save,900);}
$("tasks").innerHTML=P.tasks.map(a=>{const n=a[1].filter(x=>x[0]==="d").length;return `<div class="tk"><h3><span>${esc(a[0])}</span><em>${n} / ${a[1].length}</em></h3><ul>${a[1].map(x=>`<li class="${x[0]}"><i>${SYM[x[0]]}</i><span>${esc(x[1])}</span>${x[2]?`<small>${esc(x[2])}</small>`:""}</li>`).join("")}</ul></div>`}).join("");
const shotHtml=s=>`<figure><a class="shot" href="${s.src}" target="_blank" rel="noopener"><img src="${s.src}" alt="" loading="lazy">${(s.box||[]).map(b=>`<span class="box" style="left:${b[0]}%;top:${b[1]}%;width:${b[2]}%;height:${b[3]}%"></span>`).join("")}</a><figcaption>${esc(s.cap)}</figcaption></figure>`;
const videoHtml=v=>`<figure style="margin-bottom:8px"><span class="shot"><video controls preload="none" playsinline poster="${v.poster}" src="${v.src}"></video></span><figcaption>${esc(v.cap)}</figcaption></figure>`;
const isOn=(q,v)=>q.multi?(st.answers[q.id]||[]).includes(v):st.answers[q.id]===v;
const answered=q=>q.multi?(st.answers[q.id]||[]).length>0:!!st.answers[q.id];
const countTxt=()=>`${P.qs.filter(answered).length} di ${P.qs.length} con risposta. «consiglio» = la mia proposta.`;
function renderQ(){
 let last="";
 $("questions").innerHTML=P.qs.map((q,n)=>{const head=q.sec&&q.sec!==last?`<p class="sec">${esc(q.sec)}</p>`:"";last=q.sec||last;
  const shots=q.gallery?`<div class="gal">${q.shots.map(shotHtml).join("")}</div>`:(q.shots&&q.shots.length?`<div class="shots${q.shots.length>1?" two":""}">${q.shots.map(shotHtml).join("")}</div>`:"");
  return `${head}<div class="q${answered(q)?" done":""}"><h3><b>${n+1}</b><span>${esc(q.t)}</span></h3>${q.video?videoHtml(q.video):""}${shots}<div class="ex"><p><strong>Cosa succede:</strong> ${esc(q.cosa)}</p><p><strong>Perché conta:</strong> ${esc(q.perche)}</p></div><div class="opts">${q.o.map(o=>`<label class="opt"><input type="${q.multi?"checkbox":"radio"}" name="${q.id}" value="${o[0]}"${isOn(q,o[0])?" checked":""}><span><span>${esc(o[1])}</span>${o[3]?'<span class="rec">consiglio</span>':""}${o[2]?`<small>${esc(o[2])}</small>`:""}</span></label>`).join("")}</div><textarea id="note-${q.id}" rows="1" placeholder="Nota (facoltativa)">${esc(st.notes[q.id]||"")}</textarea></div>`}).join("");
 $("qcount").textContent=countTxt();
}
function render(){renderQ();$("general").value=st.general||"";}
$("questions").addEventListener("change",e=>{const t=e.target;if(t.type==="radio"){st.answers[t.name]=t.value;}else if(t.type==="checkbox"){const a=new Set(st.answers[t.name]||[]);t.checked?a.add(t.value):a.delete(t.value);st.answers[t.name]=[...a];}else return;mark();const q=P.qs.find(x=>x.id===t.name);const box=t.closest(".q");if(box&&q)box.classList.toggle("done",answered(q));$("qcount").textContent=countTxt();});
$("questions").addEventListener("input",e=>{const t=e.target;if(t.tagName==="TEXTAREA"){st.notes[t.id.slice(5)]=t.value;mark();}});
$("general").addEventListener("input",e=>{st.general=e.target.value;mark();});
async function save(){
 clearTimeout(autoT);
 if(!ref){$("status").textContent="Salvataggio non disponibile qui";return;}
 if(saving){autoT=setTimeout(save,400);return;}
 saving=true;$("status").textContent="Salvataggio…";const r=rev;
 try{await ref.set({answers:st.answers,notes:st.notes,general:st.general,savedAt:new Date().toISOString()});if(r===rev)dirty=false;const n=P.qs.filter(answered).length;$("status").textContent=`Salvato ${new Date().toLocaleTimeString("it-IT",{hour:"2-digit",minute:"2-digit"})}: ${n} risposte su ${P.qs.length}`;}
 catch(err){$("status").textContent="Non salvato: "+(err&&err.code||"errore");}
 saving=false;}
$("save").addEventListener("click",save);
document.querySelectorAll(".cp").forEach(b=>b.addEventListener("click",async()=>{const t=document.getElementById(b.dataset.p).textContent;try{await navigator.clipboard.writeText(t);b.textContent="Copiato";}catch(_){const r=document.createRange();r.selectNodeContents(document.getElementById(b.dataset.p));const sel=getSelection();sel.removeAllRanges();sel.addRange(r);b.textContent="Selezionato: copia";}setTimeout(()=>b.textContent="Copia",2000);}));
window.claude?.hot?.snapshot?.(()=>dirty?st:null);
window.claude?.hot?.ready?.(d=>{if(d&&d.answers){st=JSON.parse(JSON.stringify(d));render();mark();}});
render();
const timer=setTimeout(()=>{if(!ref)$("status").textContent="Salvataggio non disponibile";},10000);
(async()=>{let db=null;try{db=await window.claude?.use?.("db");}catch(_){db=null}
 if(!db){clearTimeout(timer);$("status").textContent="Salvataggio non disponibile";return;}
 ref=db.doc(P.doc);
 ref.onSnapshot(snap=>{clearTimeout(timer);if(snap.exists&&!dirty){const d=JSON.parse(JSON.stringify(snap.data()||{}));st={answers:d.answers||{},notes:d.notes||{},general:d.general||""};render();
   $("status").textContent=d.savedAt?"Ultimo salvataggio "+new Date(d.savedAt).toLocaleString("it-IT",{day:"numeric",month:"short",hour:"2-digit",minute:"2-digit"}):"Pronto";}
  else if(!snap.exists&&!dirty){$("status").textContent="Pronto, nulla ancora salvato";}},
  err=>{clearTimeout(timer);$("status").textContent="Errore di lettura: "+(err&&err.code||"");});
})();
}
"""

LINKS = PAGES['_links']
for slug, p in PAGES.items():
    if slug.startswith('_'):
        continue
    links = ''.join(f'<a class="{"me" if s == slug else ""}" href="{html.escape(u)}">{html.escape(n)}</a>' for s, n, u in LINKS if u)
    stats = ''.join(f'<div class="stat"><b>{html.escape(b)}</b><span>{html.escape(t)}</span></div>' for b, t in p['stats'])
    intro = ''.join(f'<p>{x}</p>' for x in p['intro'])
    cmp = ''
    if p.get('compare'):
        lab = {'ok': 'come il riferimento', 'gap': 'manca qualcosa', 'miss': 'da fare'}
        cards = ''.join(
            f'<div class="c {c["s"]}{" wide" if c.get("wide") else ""}"><h3><span>{html.escape(c["t"])}</span><span class="chip {c["s"]}">{lab[c["s"]]}</span></h3>'
            f'<a class="shot" href="{html.escape(c["src"])}" target="_blank" rel="noopener"><img src="{html.escape(c["src"])}" alt="" loading="lazy"></a>'
            + (f'<p>{html.escape(c["n"])}</p>' if c.get('n') else '') + '</div>' for c in p['compare'])
        cmp = f'<section class="wrap cmpsec"><h2>{html.escape(p["compareTitle"])}</h2><p class="lead">{p["compareLead"]}</p><div class="cmp">{cards}</div></section>'
    prm = ''
    if p.get('prompts'):
        items = ''.join(
            f'<div class="pm"><h3><span>{html.escape(x["t"])}</span><button class="cp" type="button" data-p="pr-{i}">Copia</button></h3>'
            f'<p class="lead" style="margin:0 0 8px">Allega, in quest\'ordine:</p><div class="att">'
            + ''.join(f'<a href="{html.escape(a)}" target="_blank" rel="noopener"><img src="{html.escape(a)}" alt="" loading="lazy">{html.escape(a.split("/")[-1])}</a>' for a in x['attach'])
            + f'</div><pre id="pr-{i}">{html.escape(x["text"])}</pre></div>' for i, x in enumerate(p['prompts']))
        prm = f'<section class="wrap prsec"><h2>{html.escape(p.get("promptsTitle", "Prompt per ChatGPT"))}</h2><p class="lead">{p.get("promptsLead", "")}</p>{items}</section>'
    data = json.dumps({'tasks': p['tasks'], 'qs': p['qs'], 'doc': p['doc']}, ensure_ascii=False)
    page = f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8">
<title>{html.escape(p['title'])}</title>
<meta name="claude:search" content="{html.escape('Pagina di lavoro di Rateel, filone «' + p['h1'] + '»: stato, attività, domande con schermate, consigli e risposte salvate.')}">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}{EXTRA}</style></head><body>
<header class="top"><div class="in">
  <div><h1>Rateel<span>{html.escape(p['h1'])}</span></h1>{intro}<nav class="links" aria-label="Pagine dei filoni">{links}</nav></div>
  <div class="savebox"><button class="btn" id="save" type="button">Salva</button><span id="status" aria-live="polite">Caricamento…</span></div>
</div></header>
<div class="wrap"><div class="state">{stats}</div></div>
<section class="wrap tasksec">
  <h2>Attività</h2>
  <p class="lead">✓ fatto &nbsp;○ da fare (io) &nbsp;◌ aspetta te o l'insegnante &nbsp;– più avanti. Il conteggio è fatto / totale.</p>
  <div class="tasks" id="tasks"></div>
</section>
{cmp}
{prm}
<main>
  <h2>Domande per te</h2>
  <p class="count" id="qcount"></p>
  <div id="questions"></div>
  <div class="general"><h2>Note per Claude</h2><textarea id="general" rows="3" placeholder="Altro da dire su questo filone (facoltativo)"></textarea></div>
  <p class="mdfile">Documento nel repository: <code>{html.escape(p['md'])}</code>. Le risposte si salvano in questa pagina (<code>{html.escape(p['doc'])}</code>).</p>
</main>
<script>{SCRIPT.replace('__DATA__', data)}</script></body></html>
"""
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    open(os.path.join(OUT, slug, 'index.html'), 'w').write(page)
    print(slug, len(page))
