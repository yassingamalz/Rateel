const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');
const S=JSON.parse(fs.readFileSync(process.argv[2])),out=process.argv[3];
(async()=>{const b=await chromium.launch();const bg=b64('bg.png'),em=b64('emb.png');
await Promise.all(S.map(async s=>{const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.setContent(`<style>@font-face{font-family:F;src:url(data:font/woff2;base64,${b64(s.font)})}body{margin:0}</style><svg id=s width=1920 height=1080 xmlns="http://www.w3.org/2000/svg"><defs>${s.defs||''}</defs><image href="data:image/png;base64,${bg}" width=1920 height=1080 /></svg>`);
await p.evaluate(async({s,em})=>{await document.fonts.load('100px F','جزر');if(!document.fonts.check('100px F','جزر'))throw 'font';
 const c=document.createElement('canvas').getContext('2d');c.direction='rtl';c.textAlign='center';
 const m=(t,z)=>{c.font=z+'px F';const q=c.measureText(t);return{w:q.actualBoundingBoxLeft+q.actualBoundingBoxRight,a:q.actualBoundingBoxAscent,d:q.actualBoundingBoxDescent,o:(q.actualBoundingBoxRight-q.actualBoundingBoxLeft)/2}};
 const W=s.w||900,X=s.x||560,svg=document.getElementById('s'),R=s.ratio||.7;let z=100*W/m(s.t[1],100).w;let z1=z*R;
 let A=m(s.t[0],z1),B=m(s.t[1],z);const gap=s.gap??34,EH=s.eh||205;let tot=EH+40+A.a+A.d+gap+B.a+B.d;if(tot>985){const k=(985-EH-40-gap)/(A.a+A.d+B.a+B.d);z*=k;z1*=k;A=m(s.t[0],z1);B=m(s.t[1],z);tot=EH+40+A.a+A.d+gap+B.a+B.d}
 let y=(1080-tot)/2;const add=h=>svg.insertAdjacentHTML('beforeend',h);const ew=EH*1.0;
 const im=new Image();im.src='data:image/png;base64,'+em;await im.decode();const w=EH*im.width/im.height;add(`<image href="${im.src}" x=${X-w/2} y=${y} width=${w} height=${EH} />`);y+=EH+40;
 const line=(t,z,M,i)=>{const base=y+M.a;(s.under||[]).filter(u=>u.l===undefined||u.l==i).forEach(u=>add(`<text x=${X-M.o} y=${base+u.y} direction=rtl text-anchor=middle font-family=F font-size=${z} fill="${u.c}">${t}</text>`));
  add(`<text x=${X-M.o} y=${base} direction=rtl text-anchor=middle font-family=F font-size=${z} fill="${s.c[i]}" style="filter:${s.f?.[i]||'none'}">${t}</text>`);y+=M.a+M.d+gap};
 line(s.t[0],z1,A,0);line(s.t[1],z,B,1);
},{s,em});
await p.screenshot({path:`${out}${s.id}.jpg`,type:'jpeg',quality:93});await p.close()}));await b.close()})();
