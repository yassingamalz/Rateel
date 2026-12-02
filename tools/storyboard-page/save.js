{
const P=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $=id=>document.getElementById(id);
let st={answers:{},notes:{},general:""},dirty=false,ref=null;
function mark(){dirty=true;$("status").textContent="Modifiche non salvate";}
const answered=q=>!!st.answers[q.id];
const countTxt=()=>`${P.qs.filter(answered).length} di ${P.qs.length} con risposta. «consiglio» = la mia proposta.`;
function renderQ(){
 $("questions").innerHTML=P.qs.map((q,n)=>`<div class="q${answered(q)?" done":""}"><h3><b>${n+1}</b><span>${esc(q.t)}</span></h3><div class="ex"><p><strong>Cosa succede:</strong> ${esc(q.cosa)}</p><p><strong>Perché conta:</strong> ${esc(q.perche)}</p></div><div class="opts">${q.o.map(o=>`<label class="opt"><input type="radio" name="${q.id}" value="${o[0]}"${st.answers[q.id]===o[0]?" checked":""}><span><span>${esc(o[1])}</span>${o[3]?'<span class="rec">consiglio</span>':""}${o[2]?`<small>${esc(o[2])}</small>`:""}</span></label>`).join("")}</div><textarea id="note-${q.id}" rows="1" placeholder="Nota (facoltativa)">${esc(st.notes[q.id]||"")}</textarea></div>`).join("");
 $("qcount").textContent=countTxt();
}
function render(){renderQ();$("general").value=st.general||"";}
$("questions").addEventListener("change",e=>{const t=e.target;if(t.type!=="radio")return;st.answers[t.name]=t.value;mark();const q=P.qs.find(x=>x.id===t.name);const box=t.closest(".q");if(box&&q)box.classList.toggle("done",answered(q));$("qcount").textContent=countTxt();});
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
