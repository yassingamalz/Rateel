// Renders Arabic text blocks to transparent PNGs with real fonts. jobs.json: [{id,w,h,font,size,lh,align,paper,html,states:{name:{i:state}}}]
// html: words wrapped as <w>..</w> (indexed in order). state: u (unread) | r (reading) | d (read) | x (hidden)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const dir=path.resolve(process.argv[3]||'txt');
const F=(f,t)=>`url(data:font/${t};base64,${fs.readFileSync(path.join(dir,f)).toString('base64')}) format('${t}')`;
const FONTS=`@font-face{font-family:AQ;src:${F('AmiriQuran.ttf','truetype')}}@font-face{font-family:AM;src:${F('Amiri-Regular.ttf','truetype')}}@font-face{font-family:AB;src:${F('Amiri-Bold.ttf','truetype')}}@font-face{font-family:HF;src:${F('hafs.woff2','woff2')}}`;
(async()=>{
 const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
 const b=await chromium.launch();const p=await b.newPage();
 for(const j of jobs){
  const states=j.states||{base:{}};
  for(const [name,st] of Object.entries(states)){
   const out=path.join(dir,`${j.id}-${name}.png`);
   if(fs.existsSync(out)&&!j.force)continue;
   await p.setViewportSize({width:j.w,height:j.h});
   const col=j.paper?{u:'#2c2418',r:'#a8781a',d:'#6b5320',g:'rgba(214,160,40,.55)'}:{u:'rgba(246,235,203,.66)',r:'#ffd77a',d:'rgba(255,215,122,.80)',g:'rgba(240,196,90,.85)'};
   if(j.colors)Object.assign(col,j.colors);
   const def=j.def||'u';
   const H=j.paper?'':(j.halo||`0 0 ${Math.max(3,Math.round(j.size*.08))}px rgba(14,10,4,.95),0 ${Math.round(j.size*.04)}px ${Math.round(j.size*.3)}px rgba(14,10,4,.8)`);
   await p.setContent(`<!DOCTYPE html><html><head><style>
${FONTS}
html,body{margin:0;background:transparent;width:${j.w}px;height:${j.h}px;overflow:hidden}
#b{direction:rtl;width:${j.w}px;height:${j.h}px;display:flex;flex-direction:column;justify-content:center;font-family:${j.font||'AQ'};font-size:${j.size}px;line-height:${j.lh||1.9};text-align:${j.align||'center'};${j.css||''}}
w{color:${col.u};text-shadow:${H}} w.r{color:${col.r};text-shadow:${H?H+',':''}0 0 ${Math.round(j.size*.25)}px ${col.g},0 0 ${Math.round(j.size*.6)}px ${col.g}} w.x{text-shadow:none}${j.paper?` w.r{background:rgba(222,170,60,.22);border-radius:.25em}`:''} w.d{color:${col.d}} w.x{color:transparent} w.u{color:${col.u}}
</style></head><body><div id="b"><div id="i">${j.html}</div></div></body></html>`);
   await p.evaluate(([st,def])=>{document.querySelectorAll('w').forEach((e,i)=>{e.className=st[i]||def})},[st,def]);
   await p.evaluate(async()=>{await document.fonts.ready;for(const f of document.fonts){if(f.status!=='loaded')await f.load().catch(()=>0)};await document.fonts.ready;const bad=[...document.fonts].filter(f=>f.status!=='loaded').map(f=>f.family);if(bad.length)throw new Error('font '+bad)});
   await p.evaluate(()=>{const b=document.getElementById('b');let r=1;
     document.querySelectorAll('.l').forEach(l=>{if(l.scrollWidth>l.clientWidth)r=Math.min(r,l.clientWidth/l.scrollWidth)});
     const i=document.getElementById('i');if(i.scrollWidth>b.clientWidth)r=Math.min(r,b.clientWidth/i.scrollWidth);
     if(i.scrollHeight>b.clientHeight)r=Math.min(r,b.clientHeight/i.scrollHeight);
     if(r<1)b.style.fontSize=(parseFloat(getComputedStyle(b).fontSize)*r*0.97)+'px'});
   await p.screenshot({path:out,omitBackground:true});
  }
 }
 await b.close();
})();
