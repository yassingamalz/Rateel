// Renders Arabic text blocks to transparent PNGs with real fonts. jobs.json: [{id,w,h,font,size,lh,align,paper,html,states:{name:{i:state}}}]
// html: words wrapped as <w>..</w> (indexed in order). state: u (unread) | r (reading) | d (read) | x (hidden)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const dir=path.resolve(process.argv[3]||'txt');
(async()=>{
 const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
 const b=await chromium.launch();const p=await b.newPage();
 for(const j of jobs){
  const states=j.states||{base:{}};
  for(const [name,st] of Object.entries(states)){
   const out=path.join(dir,`${j.id}-${name}.png`);
   if(fs.existsSync(out)&&!j.force)continue;
   await p.setViewportSize({width:j.w,height:j.h});
   const col=j.paper?{u:'#2c2418',r:'#a8781a',d:'#6b5320',g:'rgba(214,160,40,.55)'}:{u:'rgba(246,235,203,.42)',r:'#ffd77a',d:'rgba(255,215,122,.80)',g:'rgba(240,196,90,.85)'};
   if(j.colors)Object.assign(col,j.colors);
   const def=j.def||'u';
   await p.setContent(`<!DOCTYPE html><html><head><style>
@font-face{font-family:AQ;src:url(file://${dir}/AmiriQuran.ttf)}@font-face{font-family:AM;src:url(file://${dir}/Amiri-Regular.ttf)}@font-face{font-family:AB;src:url(file://${dir}/Amiri-Bold.ttf)}
html,body{margin:0;background:transparent;width:${j.w}px;height:${j.h}px;overflow:hidden}
#b{direction:rtl;width:${j.w}px;height:${j.h}px;display:flex;flex-direction:column;justify-content:center;font-family:${j.font||'AQ'};font-size:${j.size}px;line-height:${j.lh||1.9};text-align:${j.align||'center'};${j.css||''}}
w{color:${col.u}} w.r{color:${col.r};text-shadow:0 0 ${Math.round(j.size*.25)}px ${col.g},0 0 ${Math.round(j.size*.6)}px ${col.g}} w.d{color:${col.d}} w.x{color:transparent} w.u{color:${col.u}}
</style></head><body><div id="b"><div id="i">${j.html}</div></div></body></html>`);
   await p.evaluate(([st,def])=>{document.querySelectorAll('w').forEach((e,i)=>{e.className=st[i]||def})},[st,def]);
   await p.evaluate(()=>document.fonts.ready);
   await p.screenshot({path:out,omitBackground:true});
  }
 }
 await b.close();
})();
