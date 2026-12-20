const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [mode,ts,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('PAGE',m.text()));
await p.goto('http://127.0.0.1:8769/'+process.env.PAGE);await p.waitForSelector('body[data-ok]',{state:'attached',timeout:60000});const {dur}=await p.evaluate(()=>window.ready);console.log('dur',dur);
if(mode==='probe'){for(const t of ts.split(',').map(Number)){await p.evaluate(t=>draw(t),t);await p.screenshot({path:`pr_${process.env.PAGE.split("?")[1]}_${t}.png`})}}
else{const fps=25,n=Math.round(dur*fps);const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',''+fps,'-c:v','png','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',out||('clip_'+process.env.PAGE.split('?')[1]+'.mp4')]);
 for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/fps);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close()})();
