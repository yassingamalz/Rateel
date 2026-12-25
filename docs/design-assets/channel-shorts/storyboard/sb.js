const {chromium}=require('playwright'),fs=require('fs');const S='/tmp/claude-0/s/436457008190/scratchpad/',L=S+'lessons/lessons/',u=(f,t)=>`data:${t};base64,`+fs.readFileSync(f).toString('base64'),v=JSON.parse(fs.readFileSync('v.json'));
const im=n=>u(S+'img/'+n,n.endsWith('png')?'image/png':'image/jpeg');
const css=`<!DOCTYPE html><style>@font-face{font-family:C;src:url(${u(L+'fonts/cover.woff2','font/woff2')})}@font-face{font-family:H;src:url(${u(L+'fonts/hafs.woff2','font/woff2')})}*{box-sizing:border-box}html{overflow:hidden;width:1080px;height:1920px}.w{position:absolute;inset:0;overflow:hidden}body{margin:0;width:1080px;height:1920px;background:#05231f;direction:rtl;font-family:C;text-align:center;position:relative;overflow:hidden;color:#FFF3D6}img{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}.t{position:absolute;left:40px;right:40px;line-height:1.45;text-shadow:0 0 26px #0008,0 4px 18px #000a}.g{color:#FFD15C}.h{font-family:H;line-height:1.75}.f{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(#05231f 58%,#05231f00)}.b{position:absolute;padding:10px 40px 24px;border-radius:40px;font-size:92px;line-height:1.4}</style>`;
const W=x=>`<div class=w>${x}</div>`;const t=(y,z,x,c='')=>`<div class="t ${c}" style="top:${y}px;font-size:${z}px">${x}</div>`,I=(n,s='')=>`<img src="${im(n)}" style="${s}">`,dk=(a)=>`<div style="position:absolute;inset:0;background:rgba(3,24,21,${a})"></div>`,fd='<div class=f></div>',g=x=>`<span class=g>${x}</span>`;
const [iy,na,wa,ns]=v['1:5'],qf=v['113:1'],tw=v['9:1'].slice(0,4).join(' ');
const badge=(x,c)=>`<div class=b style="background:${c};${x}">`;
const P={
a1:I('rug.png')+t(150,120,'تَقْرَؤُهَا')+t(290,330,'17','g').replace('17','<span style="font-family:Noto Sans Arabic,DejaVu Sans,sans-serif;font-weight:800">١٧</span>')+t(800,120,'مَرَّةً كُلَّ يَوْمٍ'),
a2:I('rug.png')+dk(.45)+t(380,190,`${g(iy)} ${na}`,'h')+t(740,170,`${wa} ${ns}`,'h'),
a3:I('rug.png')+dk(.72)+t(330,430,iy,'h g')+t(1130,96,'هَذِهِ الْعَلَامَةُ الصَّغِيرَةُ')+t(1290,124,'تَحْفَظُ الْمَعْنَى','g'),
a4:dk(1)+t(330,300,'يْ + يَ')+t(860,380,'يَّ','g')+t(1500,110,'حَرْفَانِ فِي حَرْفٍ'),
a5:I('rug.png')+dk(.4)+t(230,120,'كَمْ شَدَّةً')+t(400,170,'فِي الْفَاتِحَةِ؟','g')+t(760,84,'اكْتُبِ الْعَدَدَ قَبْلَ الْجَوَابِ'),
b1:I('h-rest.jpg')+fd+t(60,270,qf[1],'h g')+t(540,120,'أَيْنَ لِسَانُكَ؟'),
b2:I('h-rest.jpg')+fd+t(120,136,`${qf[0]} ${g(qf[1])} ${qf[2]} ${qf[3]}`,'h'),
b3:I('h-rest.jpg')+fd+t(110,190,'قُلْهَا الْآنَ')+t(430,100,'وَانْتَبِهْ لِطَرَفِ لِسَانِكَ','g'),
b4:I('h-tha2.jpg')+'<div style="position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(#05231f00,#05231fee 45%)"></div>'+`<div style="position:absolute;left:320px;top:1080px;width:300px;height:300px;border:12px solid #FFD15C;border-radius:50%;box-shadow:0 0 60px #FFD15C"></div>`+'<div style="position:absolute;right:50px;top:60px;width:300px;height:330px;border-radius:50px;background:#05231fdd"></div><div class="t g" style="left:auto;right:50px;width:300px;top:60px;font-size:210px">ذ</div>'+t(1480,92,'طَرَفُ اللِّسَانِ مَعَ أَطْرَافِ الثَّنَايَا الْعُلْيَا'),
b5:I('h-tha.jpg')+fd+t(40,260,'ذ &nbsp; ظ','g')+t(420,96,'الْمَكَانُ نَفْسُهُ<br>فَمَا الْفَرْقُ؟'),
c1:I('fork.png')+t(60,130,'سُورَةُ التَّوْبَةِ')+t(240,130,'تُبَسْمِلُ أَمْ لَا؟','g'),
c2:I('fork.png')+t(110,230,'3','g').replace('>3<','><span style="font-family:Noto Sans Arabic,DejaVu Sans,sans-serif;font-weight:800">٣</span><')+badge('left:40px;top:830px','#0d5a52')+'أُبَسْمِلُ</div>'+badge('right:40px;top:830px','#0d5a52')+'لَا أُبَسْمِلُ</div>',
c3:W(I('fork.png','transform:scale(1.55);transform-origin:86% 34%'))+t(110,190,'لَا بَسْمَلَةَ')+t(400,110,'فِي أَوَّلِهَا','g'),
c4:W(I('fork.png','transform:scale(1.55);transform-origin:86% 34%'))+dk(.55)+t(330,150,tw,'h g'),
c5:I('fork.png')+dk(.35)+t(70,100,'وَإِنْ بَدَأْتَ')+t(200,120,'مِنْ وَسَطِ سُورَةٍ؟','g')};
(async()=>{const b=await chromium.launch();const K=Object.keys(P);await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});for(let i=w;i<K.length;i+=4){await p.setContent(css+P[K[i]]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:K[i]+'.jpg',type:'jpeg',quality:88})}}));await b.close()})();
