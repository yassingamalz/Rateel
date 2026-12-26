const {chromium}=require('playwright');const fs=require('fs');const S='/tmp/claude-0/s/777893933480/scratchpad/';
const b64=f=>'data:image/'+(f.endsWith('png')?'png':'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const font='data:font/ttf;base64,'+fs.readFileSync(process.argv[2]).toString('base64');
const img=b64(S+'fr/U0.L3_07-tre-archi.jpg');
// YouTube: the whole 16:9 picture, the app's controls in a column beside it, nothing over the player.
const html=`<style>@font-face{font-family:L;src:url(${font})}*{box-sizing:border-box}body{margin:0;width:922px;height:427px;background:linear-gradient(#01241d,#00402f);font-family:L;color:#f6efdc;display:flex;direction:ltr;overflow:hidden}
.v{width:759px;height:427px;position:relative}.v img{width:759px;height:427px;display:block}
.c{flex:1;display:flex;flex-direction:column;align-items:center;padding:16px 12px;gap:14px;direction:rtl;text-align:center}
.t{font-size:14px;font-weight:700;line-height:1.4}.n{font-size:12px;color:#d9cfae}.bar{width:120px;height:8px;border-radius:9px;background:#1c5745;overflow:hidden}.bar i{display:block;height:100%;width:40%;background:#f1b92f}
.b{border:1.6px solid #e0ab35;border-radius:99px;background:#043528;color:#f6efdc;display:flex;align-items:center;justify-content:center}
.r{width:54px;height:54px}.row{display:flex;gap:12px}.s{width:46px;height:46px}.w{width:124px;height:40px;font-size:15px;margin-top:auto}</style>
<div class=v><img src="${img}"></div><div class=c><div class=t>حكم التجويد</div><div class=n>2/5</div><div class=bar><i></i></div>
<div class="b r" style="margin-top:22px"><svg width=22 height=22 fill=#f6efdc><rect x=4 y=2 width=5 height=18 rx=1.5 /><rect x=13 y=2 width=5 height=18 rx=1.5 /></svg></div>
<div class=row><div class="b s"><svg width=18 height=18 fill=none stroke=#f6efdc stroke-width=2.4 stroke-linecap=round stroke-linejoin=round><path d="M6 3l6 6-6 6"/></svg></div><div class="b s"><svg width=18 height=18 fill=none stroke=#f6efdc stroke-width=2.4 stroke-linecap=round stroke-linejoin=round><path d="M12 3L6 9l6 6"/></svg></div></div>
<div class="b w">تخطي</div></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:922,height:427},deviceScaleFactor:2});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'B.png'});await b.close()})()
