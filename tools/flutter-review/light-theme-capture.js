// Light-theme study: every screen dark and light (?theme=light), 1844x853, onboarding skipped.
const {chromium}=require('playwright');(async()=>{const d=process.argv[2];
const all={
 '01-splash':['',1500],
 '03-courses':['',7000],'04-menu-open':['',7000,'menu'],
 '05-units':['units=0',7000],'06-lessons':['lessons=0,1',7000],
 '07-video':['lessons=0,0&openLesson=0&video=none',7000],
 '08-reading':['lessons=0,1&openLesson=0',7000],
 '10-test':['lessons=0,4&openLesson=0&testQ=3&testPick=1',7000],
 '11-leaderboard':['section=3',7000],'12-challenges':['challenges=1&chalDone=3&streak=4',7000],
 '14-coming-soon':['section=1',7000],
 '22-listening':['lessons=1,1&openLesson=0&listenAt=0.6',8000],
 '23-settings':['section=6',7000],'24-end':['lessons=1,1&openLesson=0&listenAt=0.6&end=3',9000],
 '27-badges':['section=4',7000],'28-help':['lessons=0,1&openLesson=0&help=1',8000],
 '29-profile':['profile=1',7000],'30-onboarding':['onboarding=1',8000],
 '31-practice':['section=2',7000],'31-reminder':['lessons=1,1&lessonDone=2&openLesson=1&remind=1',9000],
};
const pick=process.argv[3]?process.argv[3].split(','):Object.keys(all);
const b=await chromium.launch();
for(const name of pick)for(const theme of ['dark','light']){const [q,wait,act]=all[name];
 const ctx=await b.newContext({viewport:{width:1844,height:853},deviceScaleFactor:1});
 await ctx.addInitScript(()=>{localStorage.setItem('flutter.profile.v1',JSON.stringify(JSON.stringify({onboarded:true,name:'أحمد',avatar:6,level:0,goal:10})));});
 const p=await ctx.newPage();
 await p.goto(`http://localhost:8765/?${q}${theme==='light'?'&theme=light':''}`,{waitUntil:'networkidle'});
 await p.waitForTimeout(wait);
 if(act==='menu'){await p.mouse.click(1844-9.2*8.53,6.4*8.53);await p.waitForTimeout(1500);}
 await p.screenshot({path:`${d}/${name}-${theme}.png`});await ctx.close();}
await b.close()})();
