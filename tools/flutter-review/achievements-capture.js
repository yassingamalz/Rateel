// Screen 13 captures (redesign 2026-11-28): node tools/flutter-review/achievements-capture.js <outdir> [tag] [extra-query]
// Web build on :8765. Tabs a (achievements), b (points), c (collection), d (level page 3), dark and light,
// reference size 1844x853 and phone 915x412 (dpr 2.625). The saved profile skips the onboarding (30).
const {chromium}=require('playwright');(async()=>{const d=process.argv[2],tag=process.argv[3]||'v2',extra=process.argv[4]||'';
const only=process.env.ONLY||'';const phone=process.env.PHONE!=='0';
const b=await chromium.launch();
const states={a:'section=4',b:'section=4&achTab=points',c:'section=4&achTab=collection',d:'section=4&level=3'};
for (const [st,q] of Object.entries(states)) { if (only && !only.includes(st)) continue;
for (const theme of ['dark','light'])
for (const [W,H,dpr,suf] of phone?[[1844,853,1,''],[915,412,2.625,'-phone']]:[[1844,853,1,'']]) {
 const ctx=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:dpr});
 await ctx.addInitScript(()=>{localStorage.setItem('flutter.profile.v1',JSON.stringify(JSON.stringify({onboarded:true,name:'أحمد',avatar:6,level:0,goal:10})));});
 const p=await ctx.newPage();
 await p.goto(`http://localhost:8765/?${q}${theme==='light'?'&theme=light':''}${extra}`,{waitUntil:'networkidle'});
 await p.waitForTimeout(7000);
 await p.screenshot({path:`${d}/capture-${tag}-${st}-${theme}${suf}.png`});
 await ctx.close();}}
await b.close()})();
