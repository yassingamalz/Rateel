// Captures every screen of the web build at the owner's phone size, dark + light.
// Phone: 2000x900 px screenshots, ~30 logical px camera cut-out on the left (black),
// so the app area is 885x412 logical at DPR 2000/915.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const OUT = process.argv[2];
const BASE = process.argv[3] || 'http://127.0.0.1:8765/';
const DPR = 2.625; // owner's phone: 2400x1080 screenshots, 80 px cut-out (compose to 2400x1080)
const shots = [
  ['30a', '30 Primo avvio: benvenuto', 'onboarding=1&step=a', 'fresh'],
  ['30b', '30 Primo avvio: livello', 'onboarding=1&step=b', 'fresh'],
  ['30c', '30 Primo avvio: obiettivo', 'onboarding=1&step=c', 'fresh'],
  ['03', '03 Corsi', ''],
  ['04', '04 Menu laterale aperto', '', 'menu'],
  ['05', '05 Unità', 'units=0'],
  ['06', '06 Lezioni', 'lessons=0,1'],
  ['07', '07 Lezione video', 'lessons=0,0&openLesson=0&video=demo&videoAt=0.37'],
  ['08', '08 Lezione di lettura', 'lessons=0,1&openLesson=0'],
  ['28', '28 Aiuto (lettura)', 'lessons=0,1&openLesson=0&help=1'],
  ['10q', '10 Test: domanda', 'lessons=0,4&openLesson=0&testQ=3&testPick=1'],
  ['10ok', '10b Test: risposta giusta', 'lessons=0,4&openLesson=0&testQ=3&testPick=1&testState=ok'],
  ['10ko', '10b Test: risposta sbagliata', 'lessons=0,4&openLesson=0&testQ=3&testPick=1&testState=ko'],
  ['25', '25 Test: risultati', 'lessons=0,4&openLesson=0&testState=results'],
  ['22', '22 Lezione di ascolto', 'lessons=1,1&openLesson=0&listenAt=0.6'],
  ['22q', '22 Ascolto: domanda', 'lessons=1,1&openLesson=1&listenQ=0'],
  ['24', '24 Fine lezione', 'lessons=0,4&openLesson=0&end=3'],
  ['11', '11 Classifica', 'section=3'],
  ['12', '12 Sfide giornaliere', 'challenges=1'],
  ['13', '13 Traguardi', 'section=4'],
  ['13p', '13 Traguardi: punti (26)', 'section=4&achTab=points'],
  ['13c', '13 Traguardi: collezione', 'section=4&achTab=collection'],
  ['13l', '13 Pagina livello', 'section=4&level=1'],
  ['27', '27 Badge', 'section=4&achTab=badges'],
  ['14', '14 In arrivo', 'section=1'],
  ['31', '31 Pratica quotidiana', 'section=2'],
  ['31s', '31 Sessione di pratica', 'section=2&practiceSession=1'],
  ['23', '23 Impostazioni', 'section=6'],
  ['29', '29 Profilo', 'profile=1'],
];
const profile = JSON.stringify({ onboarded: true, name: 'Yassin', avatar: 5, level: 0, goal: 10 });
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const list = [];
  for (const theme of ['dark', 'light']) {
    for (const [id, title, q, mode] of shots) {
      const ctx = await browser.newContext({ viewport: { width: 885, height: 412 }, deviceScaleFactor: DPR, hasTouch: true });
      if (mode !== 'fresh') {
        await ctx.addInitScript((p) => {
          try { localStorage.setItem('flutter.profile.v1', JSON.stringify(p)); localStorage.setItem('flutter.help.seen.v1', '["reading"]'); } catch (e) {}
        }, profile);
      }
      const page = await ctx.newPage();
      const qs = [q, theme === 'light' ? 'theme=light' : ''].filter(Boolean).join('&');
      await page.goto(BASE + (qs ? '?' + qs : ''), { waitUntil: 'load' });
      await page.waitForTimeout(7000);
      if (mode === 'menu') {
        await page.mouse.click(848, 27);
        await page.waitForTimeout(1500);
      }
      const file = path.join(OUT, `raw-${id}-${theme}.png`);
      await page.screenshot({ path: file });
      list.push({ id, title, theme, file });
      await ctx.close();
      process.stdout.write(`${id}-${theme} `);
    }
  }
  fs.writeFileSync(path.join(OUT, 'list.json'), JSON.stringify(list, null, 1));
  await browser.close();
})();
