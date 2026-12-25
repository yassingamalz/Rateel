const {chromium}=require('playwright'),fs=require('fs');const L='/tmp/claude-0/s/436457008190/scratchpad/lessons/lessons/',b=f=>fs.readFileSync(f).toString('base64'),im=n=>'data:image/png;base64,'+b(n+'.png');
const IV='#FFF3D6',GO='#FFDA78',INK='#0E3D29',AM='#B8741A';
// T = lines centred by their real ink: [text, font, size, colour, y of the middle of the ink, x]
const V=['إِيَّاكَ','نَعۡبُدُ','وَإِيَّاكَ','نَسۡتَعِينُ'],Q=['قُلۡ','أَعُوذُ','بِرَبِّ','ٱلۡفَلَقِ'],W=['بَرَآءَةٞ','مِّنَ','ٱللَّهِ','وَرَسُولِهِۦٓ'];
const two=(a,c,A=104,C=150)=>[[a,'C',A,IV,410],[c,'C',C,GO,600]];
const boat=(x,yw,w,o=1)=>({boat:[x,yw,w,o]});
const F={
a1:['rug',two('تَقْرَؤُهَا كُلَّ يَوْمٍ','١٧ مَرَّةً',104,190)],
a2:['slab',[['اسْتَمِعْ','C',130,IV,500],[[[V[0],AM],[' '+V[1],INK]],'H',150,INK,1035,540],[[[V[2]+' '+V[3],INK]],'H',132,INK,1235,540]]],
a3:['slab',[...two('عَلَامَةٌ صَغِيرَةٌ','تَحْفَظُ الْمَعْنَى'),[V[0],'H',390,INK,1100,540,'shadda']]],
a4:['slab',[...two('الشَّدَّةُ','حَرْفَانِ فِي حَرْفٍ'),['يَّ','C',215,AM,1110,330],['=','C',90,INK,1110,465],['يَ','C',165,INK,1110,575],['+','C',90,INK,1110,680],['يْ','C',165,INK,1110,775]]],
a5:['rug',two('كَمْ شَدَّةً','فِي الْفَاتِحَةِ؟')],
b1:['rest',[[Q[1],'H',190,IV,440],['أَيْنَ لِسَانُكَ؟','C',128,GO,660]]],
b2:['rest',[[[[Q[0]+' ',IV],[Q[1],GO],[' '+Q[2]+' '+Q[3],IV]],'H',150,IV,520]]],
b3:['rest',two('انْتَبِهْ لِلِسَانِكَ','قُلْهَا الْآنَ')],
b4:['zoom',[['طَرَفُ اللِّسَانِ','C',130,GO,410],['مَعَ أَطْرَافِ الثَّنَايَا الْعُلْيَا','C',96,IV,600]]],
b5:['slab',[...two('الْمَكَانُ نَفْسُهُ','فَمَا الْفَرْقُ؟'),['ذ','C',300,INK,1120,720],['ظ','C',300,INK,1120,360]]],
c1:['tawba',two('سُورَةُ التَّوْبَةِ','تُبَسْمِلُ أَمْ لَا؟'),boat(540,1650,560)],
c2:['tawba',[['٣','C',210,GO,390],['أُبَسْمِلُ','C',84,IV,644,290],['لَا أُبَسْمِلُ','C',84,IV,644,790]],{...boat(540,1650,560),cloth:1}],
c3:['tawba',two('فِي أَوَّلِهَا','لَا بَسْمَلَةَ',104,170),boat(235,1600,330)],
c4:['slab',[['اسْتَمِعْ','C',130,IV,500],[[[W[0]+' '+W[1]+' '+W[2],INK]],'H',118,INK,1035,540],[W[3],'H',138,INK,1235,540]]],
c5:['tawba',two('وَإِنْ بَدَأْتَ','مِنْ وَسَطِ السُّورَةِ؟',104,132),boat(540,1650,560)]};
(async()=>{const br=await chromium.launch();const K=Object.keys(F);const I={};for(const n of ['s-rug','s-slab','s-rest','s-tha','s-zoom','s-tawba','hull','sail','cloth','emb'])I[n]=im(n);
await Promise.all([0,1,2,3].map(async w=>{const p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(`<style>@font-face{font-family:C;src:url(data:font/woff2;base64,${b(L+'fonts/cover.woff2')})}@font-face{font-family:H;src:url(data:font/woff2;base64,${b(L+'fonts/hafs.woff2')})}body{margin:0}</style><canvas id=c width=1080 height=1920 style="display:block"></canvas>`);
for(let i=w;i<K.length;i+=4){const k=K[i];const r=await p.evaluate(async({f,I,AM})=>{await Promise.all(['C','H'].map(x=>document.fonts.load('100px '+x,'جزر')));const c=document.getElementById('c').getContext('2d',{willReadFrequently:true});const g=async s=>{const i=new Image();i.src=s;await i.decode();return i};const [bg,T,X={}]=f;
c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.drawImage(await g(I['s-'+bg]),0,0);const e=await g(I.emb);c.drawImage(e,540-62,150,124,124*e.height/e.width);
if(X.cloth){const q=await g(I.cloth);for(const x of[290,790])c.drawImage(q,x-225,560,450,175)}
if(X.boat){const [x,yw,wd,o]=X.boat,s=wd/955;c.strokeStyle='#9FBFA8';c.lineWidth=3;for(let j=0;j<3;j++){c.globalAlpha=.35-.1*j;c.beginPath();c.ellipse(x,yw,wd*(.44+.05*j),wd*(.05+.02*j),0,0,7);c.stroke()}c.globalAlpha=1;c.drawImage(await g(I.hull),x-512*s,yw-572*s,955*s,577*s);c.drawImage(await g(I.sail),x-7*s-303*s,yw-490*s,606*s,308*s);T.push(['الْبَسْمَلَةُ','H',150*s,'#0E3D29',yw-335*s,x-7*s])}
const out=[];
for(const [t,fo,z0,col,cy,x=540,sp] of T){const seg=Array.isArray(t)?t:[[t,col]],tx=seg.map(s=>s[0]).join('');const o=document.createElement('canvas');o.width=1500;o.height=900;const d=o.getContext('2d',{willReadFrequently:true});d.direction='rtl';d.textAlign='center';d.font=z0+'px '+fo;d.fillStyle='#fff';d.fillText(tx,750,520);
 const px=d.getImageData(0,0,1500,900).data;let a=1500,b=0,u=900,v=0;for(let y=0;y<900;y++)for(let q=0;q<1500;q++)if(px[(y*1500+q)*4+3]>40){a=Math.min(a,q);b=Math.max(b,q);u=Math.min(u,y);v=Math.max(v,y)}
 // colours by segment: the whole line stays one shaped text, coloured by the measured part
 let col2=null;if(seg.length>1){const W=d.measureText(tx).width;let r=750+W/2,acc='';d.globalCompositeOperation='source-in';const e=seg.map(s=>{acc+=s[0];return r-d.measureText(acc).width});let R=1500;const src=document.createElement('canvas');src.width=1500;src.height=900;src.getContext('2d').drawImage(o,0,0);d.globalCompositeOperation='source-over';d.clearRect(0,0,1500,900);seg.forEach((s,j)=>{const l=j==seg.length-1?0:e[j];const q=document.createElement('canvas');q.width=1500;q.height=900;const h=q.getContext('2d');h.drawImage(src,0,0);h.globalCompositeOperation='source-in';h.fillStyle=s[1];h.fillRect(0,0,1500,900);d.drawImage(q,l,0,R-l,900,l,0,R-l,900);R=l})}else{d.globalCompositeOperation='source-in';d.fillStyle=seg[0][1];d.fillRect(0,0,1500,900);d.globalCompositeOperation='source-over'}
 if(sp=='shadda'){ // connected parts above the letters: list, the largest free one over the ya
  const D=d.getImageData(0,0,1500,900),P=D.data,L=new Int32Array(1350000);let n=0;const C=[];for(let s=0;s<L.length;s++)if(P[s*4+3]>40&&!L[s]){n++;const st=[s];L[s]=n;const B=[1500,900,0,0,0];while(st.length){const q=st.pop(),X=q%1500,Y=q/1500|0;B[0]=Math.min(B[0],X);B[1]=Math.min(B[1],Y);B[2]=Math.max(B[2],X);B[3]=Math.max(B[3],Y);B[4]++;for(const m of[q-1,q+1,q-1500,q+1500])if(P[m*4+3]>40&&!L[m]){L[m]=n;st.push(m)}}C.push(B)}
  out.push(JSON.stringify(C));const S=C.findIndex(q=>q[0]>a+(b-a)*.5&&q[4]/z0/z0>.0105&&q[4]/z0/z0<.0135&&q[1]>u+(v-u)*.1&&q[1]<u+(v-u)*.4);if(S>=0){const B=C[S];for(let y=B[1]-3;y<=B[3]+3;y++)for(let q=B[0]-3;q<=B[2]+3;q++){const m=(y*1500+q)*4;if(P[m+3]&&(L[m/4]==S+1||!L[m/4])){P[m]=184;P[m+1]=116;P[m+2]=26}}d.putImageData(D,0,0)}}
 const lim=cy>900?620:960,k=Math.min(1,lim/(b-a));const wd=(b-a)*k,hh=(v-u)*k;c.save();if(col=='#FFDA78'&&fo=='C'){c.shadowColor='rgba(255,196,77,.38)';c.shadowBlur=16}c.drawImage(o,a-20,u-20,b-a+40,v-u+40,x-wd/2-20*k,cy-hh/2-20*k,wd+40*k,hh+40*k);c.restore();out.push([tx,Math.round(x-wd/2),Math.round(x+wd/2),Math.round(cy-hh/2),Math.round(cy+hh/2)].join(' '))}
return out},{f:F[k],I,AM});console.log(k,r.join(' | '));await p.screenshot({path:k+'.jpg',type:'jpeg',quality:92})}}));
// the sheet for the owner: teal ground, space between, round corners
const N={a:'A · La reciti 17 volte al giorno',b:'B · Dov’è la tua lingua?',c:'C · Tu cosa fai?'};const p=await br.newPage({viewport:{width:1500,height:600}});
for(const r of 'abc'){await p.setContent(`<body style="margin:0;background:#0C2A29;padding:26px;box-sizing:border-box;display:flex;gap:22px">${[1,2,3,4,5].map(n=>`<img style="flex:1;min-width:0;border-radius:18px" src="data:image/jpeg;base64,${b(r+n+'.jpg')}">`).join('')}`);await p.waitForTimeout(300);await p.screenshot({path:'sb2-'+r+'.jpg',type:'jpeg',quality:92,fullPage:true})}
await br.close()})();
