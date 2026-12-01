const { chromium } = require('playwright');
const fs = require('fs');
const src = fs.readFileSync('/home/user/Rateel/tools/flutter-review/capture-review.js', 'utf8');
const L = '&lessons=0,1&openLesson=0', T = 'lessons=0,4&openLesson=0';
const shots = eval(src.slice(src.indexOf('const shots = [') + 'const shots = '.length, src.indexOf('];', src.indexOf('const shots = [')) + 1));
const profile = JSON.stringify({ onboarded: true, name: 'Yassin', avatar: 5, level: 0, goal: 10 });
const W = +process.argv[2], N = +process.argv[3];
const devices = [['phone', 884, 411, 2.625], ['tablet', 1366, 1024, 2]];
const out = fs.createWriteStream(process.argv[4]);
(async () => {
  const browser = await chromium.launch();
  let k = 0;
  for (const [dev, w, h, dpr] of devices) for (const [id, , , q, o = {}] of shots) {
    if ((k++) % N !== W) continue;
    for (const theme of ['dark', 'light']) {
      const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dpr, hasTouch: true });
      if (!o.fresh) await ctx.addInitScript((p) => { try { localStorage.setItem('flutter.profile.v1', JSON.stringify(p)); localStorage.setItem('flutter.help.seen.v1', '["reading","video","test","listen","practice"]'); } catch (e) {} }, profile);
      const page = await ctx.newPage();
      page.on('console', m => { const t = m.text(); if (t.startsWith('IMG|')) out.write(`${dev}|${id}|${theme}|${t}\n`); });
      const qs = [q, 'imgLog=1', theme === 'light' ? 'theme=light' : ''].filter(Boolean).join('&');
      await page.goto('http://127.0.0.1:8766/?' + qs, { waitUntil: 'load' });
      await page.waitForTimeout(o.frames ? 9000 : 7000);
      for (const [x, y, wt] of o.taps || []) { await page.mouse.click(x * w / 884, y * h / 411); await page.waitForTimeout(wt); }
      await ctx.close();
    }
  }
  await browser.close(); out.end(); console.log('done');
})();
