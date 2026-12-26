// node text6.js jobs.json outdir : each job {id,html,size,color,lh,align} -> tight transparent PNG @2x + boxes of <w>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const dir=process.argv[3];const f=fs.readFileSync(process.argv[4]||path.join(dir,'hafs.woff2')).toString('base64');  // <y>ى</y>: the final ya with its two dots, which the Qur'an font leaves out
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000},deviceScaleFactor:2});const meta={};
for(const j of JSON.parse(fs.readFileSync(process.argv[2]))){
 await p.setContent(`<style>@font-face{font-family:HF;src:url(data:font/woff2;base64,${f}) format('woff2')}y{position:relative;display:inline-block}y:after{content:'';position:absolute;width:.075em;height:.075em;background:currentColor;border-radius:.012em;left:.17em;top:1.32em;transform:rotate(45deg);box-shadow:.092em -.092em 0 0 currentColor}html,body{margin:0;background:transparent}
 #b{display:inline-block;direction:rtl;font:${j.size}px/${j.lh||1.75} HF;color:${j.color||'#fff'};text-align:${j.align||'center'};padding:${Math.round(j.size*.45)}px;white-space:nowrap}w{display:inline-block}i{font-style:normal;color:transparent}q{font-family:FreeSerif;quotes:none;font-size:.8em;padding-right:.12em}q:before,q:after{content:none}</style><div id=b>${j.html}</div>`);
 await p.evaluate(async()=>{await document.fonts.load('40px HF');await document.fonts.ready;if(![...document.fonts].every(f=>f.status=='loaded'))throw 'font'});
 const el=await p.$('#b');await el.screenshot({path:path.join(dir,j.id+'.png'),omitBackground:true});
 meta[j.id]=await p.evaluate(()=>{const r=document.querySelector('#b').getBoundingClientRect();return{w:r.width,h:r.height,words:[...document.querySelectorAll('w')].map(e=>{const q=e.getBoundingClientRect();return[q.left-r.left,q.top-r.top,q.width,q.height]})}});
}fs.writeFileSync(path.join(dir,'meta.json'),JSON.stringify(meta));await b.close()})();
