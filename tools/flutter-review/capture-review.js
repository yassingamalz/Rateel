// Review captures v2: every screen and its states, dark + light, at the owner's phone size.
// Phone screenshots are 2400x1080 (DPR 2.625) with an 80 px black camera cut-out on the left:
// the app area is 884x411 logical; the cut-out is added afterwards (compose.py).
// Usage: node capture-review.js OUT [worker] [workers] [ids,comma]
// Build: flutter build web --release --no-web-resources-cdn --dart-define=RATEEL_REVIEW=true
// (review links work only in review builds, E3). 13 / 27 use `demo=1` (the old mock: 511 points,
// 4 badges) so that they stay comparable with the owner's verdicts; a new learner starts at 0.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const OUT = process.argv[2];
const W = +(process.argv[3] || 0), N = +(process.argv[4] || 1);
const ONLY = process.argv[5] ? process.argv[5].split(',') : null;
const BASE = 'http://127.0.0.1:8765/';
const DPR = 2.625;
// [id, screen, state title, query, {fresh, taps:[[x,y,waitMs]], type:[x,y,text], wait, frames:[ms...]}]
const L = '&lessons=0,1&openLesson=0';
const T = 'lessons=0,4&openLesson=0';
const shots = [
  ['30a', '30', 'Benvenuto (vuoto)', 'onboarding=1&step=a', { fresh: 1 }],
  ['30a2', '30', 'Benvenuto: nome scritto e avatar scelto', 'onboarding=1&step=a', { fresh: 1, type: [450, 214, 'Yassin'], taps: [[338, 287, 900]] }],
  ['30b', '30', 'Livello', 'onboarding=1&step=b', { fresh: 1 }],
  ['30b2', '30', 'Livello: «متوسط» scelto', 'onboarding=1&step=b', { fresh: 1, taps: [[442, 210, 900]] }],
  ['30c', '30', 'Obiettivo', 'onboarding=1&step=c', { fresh: 1 }],
  ['03', '03', 'Corsi', ''],
  ['03t', '03', 'Corsi: testo al 110% (E4)', 'textScale=1.1'],
  ['03s', '03', 'Corsi: streak di 4 giorni', 'streak=4'],
  ['03c', '03', 'Corso completato (animazione)', 'complete=0', { frames: [1800, 3200, 5000] }],
  ['04', '04', 'Menu laterale aperto', '', { taps: [[840, 27, 1500]] }],
  ['05', '05', 'Unità', 'units=0'],
  ['05u', '05', 'Unità: la terza in corso', 'units=0&unit=2'],
  ['05c', '05', 'Unità completata (animazione)', 'units=0&completeUnit=0', { frames: [1800, 3200, 5000] }],
  ['06', '06', 'Lezioni', 'lessons=0,1'],
  ['06d', '06', 'Lezioni: 2 fatte', 'lessons=0,1&lessonDone=2'],
  ['06c', '06', 'Lezione completata (animazione)', 'lessons=0,1&completeLesson=2', { frames: [1800, 3200, 5000] }],
  ['02p', '02', 'Barra lezione: menu di pausa aperto', L.slice(1), { taps: [[838, 44, 1200]] }],
  ['07', '07', 'Lezione video: in riproduzione', 'lessons=0,0&openLesson=0&video=demo&videoAt=0.37'],
  ['07n', '07', 'Lezione video: video non disponibile', 'lessons=0,0&openLesson=0&video=none'],
  ['08', '08', 'Lezione di lettura', L.slice(1)],
  ['08v', '08', 'Lettura: versetto 4', L.slice(1) + '&verse=3'],
  ['08r', '08', 'Lettura: regole aperte', L.slice(1) + '&rules=1'],
  ['08f', '08', 'Lettura: menu carattere', L.slice(1) + '&fontMenu=1'],
  ['28', '28', 'Aiuto: pagina 1', L.slice(1) + '&help=1'],
  ['28b', '28', 'Aiuto: pagina 2', L.slice(1) + '&help=1&helpPage=1'],
  ['28c', '28', 'Aiuto: pagina 3', L.slice(1) + '&help=1&helpPage=2'],
  ['31r', '31', 'Promemoria pratica prima della lezione', L.slice(1) + '&remind=1'],
  ['10q', '10', 'Test: domanda', T + '&testQ=3&testPick=1'],
  ['10ok', '10', 'Test: risposta giusta', T + '&testQ=3&testPick=1&testState=ok'],
  ['10ko', '10', 'Test: risposta sbagliata', T + '&testQ=3&testPick=1&testState=ko'],
  ['10pa', '10', 'Test: risposta in parte giusta', T + '&testQ=3&testPick=1&testState=partial'],
  ['10st', '10', 'Test: serie di risposte giuste', T + '&testQ=3&testPick=1&testState=streak'],
  ['25', '25', 'Test: risultati (superato)', T + '&testState=results'],
  ['25f', '25', 'Test: non superato', T + '&testState=fail'],
  ['25d', '25', 'Test: dettagli delle risposte', T + '&testState=details'],
  ['22', '22', 'Ascolto: ascolto del versetto', 'lessons=2,1&openLesson=0&listenAt=0.6'],
  ['22q', '22', 'Ascolto: domanda', 'lessons=2,1&openLesson=1&listenQ=0'],
  ['22ok', '22', 'Ascolto: risposta giusta', 'lessons=2,1&openLesson=1&listenQ=0&listenPick=0&listenState=ok'],
  ['22ko', '22', 'Ascolto: risposta sbagliata', 'lessons=2,1&openLesson=1&listenQ=0&listenPick=1&listenState=ko'],
  ['24', '24', 'Fine lezione: 3 stelle', T + '&end=3'],
  ['24b', '24', 'Fine lezione: 2 stelle', T + '&end=2'],
  ['24c', '24', 'Fine lezione: 1 stella', T + '&end=1'],
  ['11', '11', 'Classifica', 'section=3'],
  ['11f', '11', 'Classifica: amici', 'section=3', { taps: [[767, 206, 1200]] }],
  ['11r', '11', 'Classifica: regione', 'section=3', { taps: [[767, 288, 1200]] }],
  ['12', '12', 'Sfide giornaliere', 'challenges=1'],
  ['12d', '12', 'Sfide: 3 fatte, streak 4', 'challenges=1&chalDone=3&streak=4'],
  ['13', '13', 'Traguardi', 'demo=1&section=4'],
  ['13n', '13', 'Traguardi: utente nuovo (0 punti, E2)', 'section=4'],
  ['13pn', '13', 'Punti (26): utente nuovo, nessuna attività (E2)', 'section=4&achTab=points'],
  ['13d', '13', 'Traguardi: dettaglio di una card', 'demo=1&section=4', { taps: [[720, 276, 1500]] }],
  ['13p', '13', 'Traguardi: punti (26)', 'demo=1&section=4&achTab=points'],
  ['13c', '13', 'Traguardi: collezione', 'demo=1&section=4&achTab=collection'],
  ['13l', '13', 'Pagina livello 1', 'demo=1&section=4&level=1'],
  ['13l3', '13', 'Pagina livello 3', 'demo=1&section=4&level=3'],
  ['13up', '13', 'Salita di livello (animazione)', 'demo=1&section=4&points=900&pointsTo=1200', { frames: [1500, 3000, 4500] }],
  ['27', '27', 'Badge', 'demo=1&section=4&achTab=badges'],
  ['27n', '27', 'Badge: utente nuovo, nessuna bolla sulla barra (E1, E2)', 'section=4&achTab=badges'],
  ['27t', '27', 'Badge: altro badge selezionato', 'demo=1&section=4&achTab=badges', { taps: [[328, 309, 1200]] }],
  ['27e', '27', 'Badge ottenuto (animazione)', 'demo=1&section=4&achTab=badges&earn=5', { frames: [1500, 3000, 4500] }],
  ['14', '14', 'In arrivo', 'section=1'],
  ['14t', '14', 'In arrivo: testo al 110% (E4)', 'section=1&textScale=1.1'],
  ['31', '31', 'Pratica quotidiana', 'section=2'],
  ['31t', '31', 'Pratica: fatta oggi, 3 giorni di fila', 'section=2&practiceDays=0,1,2&practiceToday=1'],
  ['31s', '31', 'Sessione: ascolto', 'section=2&practiceSession=1'],
  ['31s2', '31', 'Sessione: regole', 'section=2&practiceSession=1&practicePart=1'],
  ['31s3', '31', 'Sessione: versetti', 'section=2&practiceSession=1&practicePart=2'],
  ['23', '23', 'Impostazioni', 'section=6'],
  ['23t', '23', 'Impostazioni: testo al 110%', 'section=6&textScale=1.1'],
  ['29', '29', 'Profilo', 'profile=1'],
];
const profile = JSON.stringify({ onboarded: true, name: 'Yassin', avatar: 5, level: 0, goal: 10 });
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const mine = shots.filter((s, i) => i % N === W && (!ONLY || ONLY.includes(s[0])));
  for (const theme of ['dark', 'light']) {
    for (const [id, , , q, o = {}] of mine) {
      const ctx = await browser.newContext({ viewport: { width: 884, height: 411 }, deviceScaleFactor: DPR, hasTouch: true });
      if (!o.fresh) {
        await ctx.addInitScript((p) => {
          try { localStorage.setItem('flutter.profile.v1', JSON.stringify(p)); localStorage.setItem('flutter.help.seen.v1', '["reading","video","test","listen","practice"]'); } catch (e) {}
        }, profile);
      }
      const page = await ctx.newPage();
      const qs = [q, theme === 'light' ? 'theme=light' : ''].filter(Boolean).join('&');
      const t0 = Date.now();
      await page.goto(BASE + (qs ? '?' + qs : ''), { waitUntil: 'load' });
      if (!o.frames) await page.waitForTimeout(6500);
      if (o.type) { await page.mouse.click(o.type[0], o.type[1]); await page.waitForTimeout(500); await page.keyboard.type(o.type[2]); await page.waitForTimeout(600); }
      for (const [x, y, w] of o.taps || []) { await page.mouse.click(x, y); await page.waitForTimeout(w); }
      if (o.frames) {
        // Animations that start after the splash: frames at fixed times after the page load.
        const loadAt = 4200;
        for (let k = 0; k < o.frames.length; k++) {
          const target = loadAt + o.frames[k] - (Date.now() - t0);
          if (target > 0) await page.waitForTimeout(target);
          await page.screenshot({ path: path.join(OUT, `raw-${id}${k + 1}-${theme}.png`) });
        }
      } else {
        await page.screenshot({ path: path.join(OUT, `raw-${id}-${theme}.png`) });
      }
      await ctx.close();
      process.stdout.write(`${id}-${theme} `);
    }
  }
  await browser.close();
})();
module.exports = { shots };
