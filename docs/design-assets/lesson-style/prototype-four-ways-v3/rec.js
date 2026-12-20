const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const mode=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
p.on('console',m=>console.log('PAGE',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8765/'+(process.env.PAGE||'scene.html')+'');const info=await p.evaluate(()=>window.ready);console.log(JSON.stringify(info));
require('fs').writeFileSync('schedule.json',JSON.stringify(info));
const c=await p.$('canvas');
if(mode==='probe'){for(const t of process.argv[3].split(',').map(Number)){await p.evaluate(t=>draw(t),t);await c.screenshot({path:`p_${t.toFixed(2)}.png`})}}
else{const fps=25,n=Math.round(info.dur*fps);const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',''+fps,'-c:v','png','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','video.mp4']);
 for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/fps);const buf=await c.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close()})();
