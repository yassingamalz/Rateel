// Screen 09 captures: node tools/flutter-review/recitation-capture.js <outdir> [tag] [ref|phone|all] [states]; web build on :8765.
// Recitation lesson (course 1, unit 3 «noon-meem-practical», lesson 0) opened directly; states through the review aids
// (fake microphone). The help of 28 is marked as seen, except for the `help*` states.
const { chromium } = require('playwright');
(async () => {
  const d = process.argv[2], tag = process.argv[3] || 'v1', mode = process.argv[4] || 'all';
  const all = {
    idle: '', lit: 'reciteAt=0.55', recording: 'reciteState=recording', recorded: 'reciteState=recorded',
    playing: 'reciteState=playing', denied: 'reciteState=denied', last: 'reciteState=all', a4: 'reciteVerse=3&reciteAt=0.6',
    'idle-light': 'readTheme=light', 'recorded-light': 'reciteState=recorded&readTheme=light',
    'recording-light': 'reciteState=recording&readTheme=light',
    help0: 'help=1&helpPage=0', help1: 'help=1&helpPage=1', help2: 'help=1&helpPage=2', 'help0-light': 'help=1&readTheme=light',
    text110: 'reciteState=recorded&textScale=1.1',
  };
  const pick = process.argv[5] ? process.argv[5].split(',') : Object.keys(all);
  const sizes = mode === 'phone' ? [[915, 412, 2.625, '-phone']] : mode === 'ref' ? [[1844, 853, 1, '']] : [[1844, 853, 1, ''], [915, 412, 2.625, '-phone']];
  const b = await chromium.launch();
  for (const [W, H, dpr, suf] of sizes) for (const name of pick) {
    const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: dpr });
    await ctx.addInitScript(() => {
      localStorage.setItem('flutter.profile.v1', JSON.stringify(JSON.stringify({ onboarded: true, name: 'أحمد', avatar: 6, level: 0, goal: 10 })));
      localStorage.setItem('flutter.help.seen.v1', JSON.stringify(['recite', 'reading']));
    });
    const p = await ctx.newPage();
    const q = all[name] ? '&' + all[name] : '';
    await p.goto(`http://localhost:8765/?lessons=1,3&openLesson=0${q}`, { waitUntil: 'networkidle' });
    await p.waitForTimeout(6000);
    await p.screenshot({ path: `${d}/capture-${tag}-${name}${suf}.png` });
    await ctx.close();
  }
  await b.close();
})();
