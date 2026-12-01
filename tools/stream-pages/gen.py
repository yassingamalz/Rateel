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
"""
PAGES = json.load(open(os.path.join(os.path.dirname(__file__), 'pages.json')))

SCRIPT = r"""
{
const P=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $=id=>document.getElementById(id);
const SYM={d:"✓",y:"○",w:"◌",l:"–"};
let st={answers:{},notes:{},general:""},dirty=false,ref=null;
function mark(){dirty=true;$("status").textContent="Modifiche non salvate";}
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
$("save").addEventListener("click",async()=>{
 if(!ref){$("status").textContent="Salvataggio non disponibile qui";return;}
 $("save").disabled=true;$("status").textContent="Salvataggio…";
 try{await ref.set({answers:st.answers,notes:st.notes,general:st.general,savedAt:new Date().toISOString()});dirty=false;$("status").textContent="Salvato "+new Date().toLocaleTimeString("it-IT",{hour:"2-digit",minute:"2-digit"});}
 catch(err){$("status").textContent="Non salvato: "+(err&&err.code||"errore");}
 $("save").disabled=false;});
render();
const timer=setTimeout(()=>{if(!ref)$("status").textContent="Salvataggio non disponibile";},10000);
(async()=>{let db=null;try{db=await window.claude?.use?.("db");}catch(_){db=null}
 if(!db){clearTimeout(timer);$("status").textContent="Salvataggio non disponibile";return;}
 ref=db.doc(P.doc);
 ref.onSnapshot(snap=>{clearTimeout(timer);if(snap.exists&&!dirty){const d=snap.data()||{};st={answers:d.answers||{},notes:d.notes||{},general:d.general||""};render();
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
    data = json.dumps({'tasks': p['tasks'], 'qs': p['qs'], 'doc': p['doc']}, ensure_ascii=False)
    page = f"""<meta charset="utf-8">
<title>{html.escape(p['title'])}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}{EXTRA}</style>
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
<main>
  <h2>Domande per te</h2>
  <p class="count" id="qcount"></p>
  <div id="questions"></div>
  <div class="general"><h2>Note per Claude</h2><textarea id="general" rows="3" placeholder="Altro da dire su questo filone (facoltativo)"></textarea></div>
  <p class="mdfile">Documento nel repository: <code>{html.escape(p['md'])}</code>. Le risposte si salvano in questa pagina (<code>{html.escape(p['doc'])}</code>).</p>
</main>
<script>{SCRIPT.replace('__DATA__', data)}</script>
"""
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    open(os.path.join(OUT, slug, 'index.html'), 'w').write(page)
    print(slug, len(page))
