"""texts -> outlines (shapes.json), so that any text can flow into any other"""
import json,subprocess,cv2,numpy as np,os
T=['تشابه المضلعات','شروط التشابه','1','2','~','=','F:4.5/3','F:6/4','F:3.6/2.4','F:3/2','F:2/3','؟']
os.makedirs('shp',exist_ok=True); json.dump(T,open('shp/t.json','w'),ensure_ascii=False)
open('shp/s.js','w').write('''const{chromium}=require('playwright'),fs=require('fs');(async()=>{const T=JSON.parse(fs.readFileSync('shp/t.json'));const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage();fs.writeFileSync('shp/p.html',`<style>@font-face{font-family:C;src:url(../f/node_modules/@fontsource/cairo/files/cairo-arabic-700-normal.woff2);unicode-range:U+600-6FF}@font-face{font-family:C;src:url(../f/node_modules/@fontsource/cairo/files/cairo-latin-700-normal.woff2);unicode-range:U+0-FF}</style><canvas id=c width=3600 height=1200></canvas>`);await p.goto('file://'+process.cwd()+'/shp/p.html');await p.evaluate(()=>document.fonts.load('700 40px C','ABكل'));
for(let i=0;i<T.length;i++){const d=await p.evaluate(s=>{const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,3600,1200);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='700 400px C';if(s.startsWith('F:')){const[a,b]=s.slice(2).split('/');g.fillText(a,1800,600-270);g.fillText(b,1800,600+290);const w=Math.max(g.measureText(a).width,g.measureText(b).width)+100;g.fillRect(1800-w/2,600-14,w,28)}else g.fillText(s,1800,600);return c.toDataURL()},T[i]);fs.writeFileSync('shp/'+i+'.png',Buffer.from(d.split(',')[1],'base64'))}await b.close()})()''')
subprocess.run(['node','shp/s.js'],check=True); O={}
for i,s in enumerate(T):
    a=cv2.imread(f'shp/{i}.png',0); cs,h=cv2.findContours(np.uint8(a>127),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); L=[]
    for c,k in zip(cs,h[0]):
        if len(c)<30: continue
        q=c[:,0].astype(float); n=len(q); d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[q,q[:1]],axis=0).T))]; u=np.linspace(0,d[-1],121)[:-1]; z=np.r_[q,q[:1]]
        r=np.stack([np.interp(u,d,z[:,j]) for j in (0,1)],1); r=(r-[1800,600])/4      # font size 100
        L.append(dict(hole=bool(k[3]>=0),p=np.round(r,2).tolist()))
    O[s]=L; print(s,len(L))
json.dump(O,open('shapes.json','w')); open('shapes.js','w').write('window.SH='+json.dumps(O))
