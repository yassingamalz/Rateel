// used by cover.py: emblem and two lines over the scene
const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');
const s=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});
await p.setContent(`<style>@font-face{font-family:F;src:url(data:font/woff2;base64,${b64(s.font)})}body{margin:0}</style><svg id=s width=1920 height=1080 xmlns="http://www.w3.org/2000/svg"><image href="data:image/png;base64,${b64(s.bg)}" width=1920 height=1080 /></svg>`);
await p.evaluate(async({t,ratio,em,big,unit})=>{await document.fonts.load('100px F','جزر');if(![...document.fonts].every(f=>f.status=='loaded'))throw 'font';
 const c=document.createElement('canvas').getContext('2d');c.direction='rtl';c.textAlign='center';
 const m=(t,z)=>{c.font=z+'px F';const q=c.measureText(t);return{w:q.actualBoundingBoxLeft+q.actualBoundingBoxRight,a:q.actualBoundingBoxAscent,d:q.actualBoundingBoxDescent,o:(q.actualBoundingBoxRight-q.actualBoundingBoxLeft)/2}};
 const [W,X,EH,G1,G2,TOP]=big?[1120,618,270,34,32,1030]:[900,572,215,40,34,985],svg=document.getElementById('s'),add=h=>svg.insertAdjacentHTML('beforeend',h);
 let z=Math.min(big?420:300,100*W/m(t[1],100).w),z1=Math.min(z*ratio,100*W/m(t[0],100).w),A=m(t[0],z1),B=m(t[1],z);const zu=74,U=unit?m(unit,zu):null,UH=U?U.a+U.d+44:0,free=TOP-EH-G1-G2-UH,k=Math.min(1,free/(A.a+A.d+B.a+B.d));if(k<1){z*=k;z1*=k;A=m(t[0],z1);B=m(t[1],z)}
 let y=(1080-(EH+G1+A.a+A.d+G2+B.a+B.d+UH))/2;const im=new Image();im.src='data:image/png;base64,'+em;await im.decode();const w=EH*im.width/im.height;
 add(`<image href="${im.src}" x=${X-w/2} y=${y} width=${w} height=${EH} />`);y+=EH+G1;
 const line=(t,z,M,col,f)=>{add(`<text x=${X-M.o} y=${y+M.a} direction=rtl text-anchor=middle font-family=F font-size=${z} fill="${col}" style="filter:${f}">${t}</text>`);y+=M.a+M.d+G2};
 line(t[0],z1,A,'#FFF3D6','drop-shadow(0 0 14px #FFC44D55)');line(t[1],z,B,'#FFDA78','drop-shadow(0 0 10px #FFC44D90) drop-shadow(0 0 34px #FFC44D55)');
 if(U){y+=44-G2;const yb=y+U.a*.62,g=U.w/2+34,L=Math.min(150,W/2-g);line(unit,zu,U,'#FFF3D6','drop-shadow(0 0 12px #FFC44D55)');for(const k of[-1,1])add(`<line x1=${X+k*g} x2=${X+k*(g+L)} y1=${yb} y2=${yb} stroke="#E3BE6A" stroke-width=5 stroke-linecap=round /><circle cx=${X+k*(g+L)} cy=${yb} r=8 fill="#E3BE6A" />`)}
},{t:s.t,ratio:s.ratio,em:b64(s.em),big:s.big,unit:s.unit});
await p.screenshot({path:s.out,type:'jpeg',quality:93});await b.close()})();
