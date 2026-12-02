#!/usr/bin/env python3
"""Storyboard page for one lesson video (look of the decision page). Usage: gen.py <data.json> <frames-dir> <out-dir>.
Writes <out>/index.html and copies the frames used to <out>/f/. Answers are saved in the artifact db doc data['doc']."""
import json, os, sys, html, shutil, glob

DATA, FRAMES, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(HERE, '..', 'stream-pages', 'style.css')).read().replace('<style>', '').replace('</style>', '')
CSS = CSS.replace('/* VOICE work, a decision sheet', '/* VOICE work, a lesson storyboard sheet')
EXTRA = """
main{display:block;max-width:1100px}
.lang{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,15em),1fr));gap:10px}
.lg{background:var(--card);border:1px solid var(--edge);border-radius:14px;overflow:hidden}
.lg img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.lg p{margin:0;padding:8px 12px 10px;font-size:14px}.lg b{display:block;color:var(--gold)}
.scenes{display:grid;gap:16px}
.sc{background:var(--card);border:1px solid var(--edge);border-radius:16px;padding:16px 18px}
.sc.fix{border-color:var(--no)}
.sc h3{margin:0 0 10px;font-size:18px;display:flex;gap:10px;flex-wrap:wrap;align-items:baseline}
.sc h3 b{color:var(--gold);font-variant-numeric:tabular-nums}.sc h3 em{font-style:normal;font-size:13px;color:var(--soft)}
.strip{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:6px;align-items:center;margin-bottom:12px}
.strip figure{position:relative}.strip img{display:block;width:100%;border-radius:8px;border:1px solid var(--edge)}
.strip figcaption{font-size:11px;margin:2px 0 0}
.arrow{color:var(--gold);font-weight:700;text-align:center;font-size:18px}
.strip.n2{grid-template-columns:minmax(0,1fr) 22px minmax(0,1fr)}.strip.n3{grid-template-columns:minmax(0,1fr) 22px minmax(0,1fr) 22px minmax(0,1fr)}
.strip.n1{grid-template-columns:minmax(0,1fr);max-width:420px}
.row{display:grid;grid-template-columns:8.5em minmax(0,1fr);gap:4px 12px;font-size:15px;margin:4px 0}
.row strong{color:var(--gold);font-weight:700}
.ar{direction:rtl;text-align:right;font-size:17px;line-height:1.8}
.warn{margin:8px 0 0;padding:8px 12px;border-radius:10px;background:var(--nobg);color:var(--ink);font-size:14px}
.brk{border:2px dashed var(--gold);border-radius:14px;padding:12px 16px;display:grid;gap:2px;font-size:15px}.brk b{color:var(--gold)}.brk.end{border-style:solid}
.miss{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.miss li{background:var(--card);border:1px solid var(--edge);border-radius:12px;padding:10px 14px;font-size:15px}.miss b{color:var(--gold)}
.unused{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:6px}.unused img{width:100%;border-radius:6px;opacity:.85}
.unused figcaption{font-size:11px}
section.blk{padding-block:26px 0}
@media(max-width:620px){.row{grid-template-columns:minmax(0,1fr)}.strip.n3,.strip.n2{grid-template-columns:minmax(0,1fr)}.arrow{transform:rotate(90deg)}}
"""
d = json.load(open(DATA))
e = html.escape
os.makedirs(os.path.join(OUT, 'f'), exist_ok=True)
used = set()
def img(name):
    used.add(name)
    return f'f/{name}.webp'

lang = ''.join(f'<div class="lg"><img src="{img(f)}" alt="" loading="lazy"><p><b>{e(a)}</b>{e(b)}</p></div>' for a, b, f in d['lang'])
scenes = []
for s in d['scenes']:
    if s.get('break'):
        if s.get('end'):
            scenes.append(f'<div class="brk end"><b>Fine sezione {s["sec"]} · fine del video</b><span>L\'app completa la lezione.</span></div>')
        else:
            scenes.append(f'<div class="brk"><b>Fine sezione {s["sec"]} · il video si ferma</b><span>L\'app mostra il suo quiz (passo {e(s["quiz"])}), poi «ripeti» o «continua» riprende il video:</span><span class="ar" lang="ar" dir="rtl">{e(s["q"])}</span></div>')
        continue
    fr = s['frames']
    parts = []
    for i, f in enumerate(fr):
        if i: parts.append('<span class="arrow">→</span>')
        parts.append(f'<figure><a href="{img(f)}" target="_blank" rel="noopener"><img src="{img(f)}" alt="" loading="lazy"></a><figcaption>{e(f)}</figcaption></figure>')
    warn = f'<p class="warn">⚠ {e(s["note"])}</p>' if s.get('note') else ''
    scenes.append(f'''<article class="sc {s["st"]}"><h3><b>{e(s["n"])}</b><span>{e(s["t"])}</span><em>sezione {s.get("sec","")} · {e(s["steps"])}</em></h3>
<div class="strip n{len(fr)}" dir="ltr">{''.join(parts)}</div>
<div class="row"><strong>Voce</strong><span class="ar" lang="ar">{e(s["nar"])}</span></div>
<div class="row"><strong>Sullo schermo</strong><span>{e(s["txt"])}</span></div>
<div class="row"><strong>Movimento</strong><span>{e(s["mov"])}</span></div>{warn}</article>''')
miss = ''.join(f'<li><b>{e(a)}</b>: {e(b)}</li>' for a, b in d['missing'])
allf = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(FRAMES, '*.webp')))
unused_names = [f for f in allf if f not in used]
unused = ''.join(f'<figure><img src="{img(f)}" alt="" loading="lazy"><figcaption>{e(f)}</figcaption></figure>' for f in unused_names)
for f in used:
    shutil.copy(os.path.join(FRAMES, f + '.webp'), os.path.join(OUT, 'f', f + '.webp'))

SCRIPT = open(os.path.join(HERE, 'save.js')).read().replace('__DATA__', json.dumps({'qs': d['qs'], 'doc': d['doc']}, ensure_ascii=False))
page = f"""<meta charset="utf-8">
<title>{e(d['title'])}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}{EXTRA}</style>
<header class="top"><div class="in">
  <div><h1>Rateel<span>{e(d['h1'])}</span></h1>{''.join(f'<p>{x}</p>' for x in d['intro'])}</div>
  <div class="savebox"><button class="btn" id="save" type="button">Salva</button><span id="status" aria-live="polite">Caricamento…</span></div>
</div></header>
<section class="wrap blk"><h2>Il linguaggio visivo</h2><p class="lead">Ogni immagine ha sempre lo stesso significato, in tutte le lezioni.</p><div class="lang">{lang}</div></section>
<section class="wrap blk"><h2>Le scene</h2><p class="lead">10 scene in 4 sezioni. I 3 quiz dello script non sono nel video: tra una sezione e l'altra il video si ferma e l'app mostra il quiz (riquadri tratteggiati). Bordo rosso = serve un fotogramma nuovo. I nomi (b3-1c…) sono tavola 3, riga 1, colonna c, da sinistra.</p><div class="scenes">{''.join(scenes)}</div></section>
<section class="wrap blk"><h2>Cosa manca</h2><ul class="miss">{miss}</ul>
<h2 style="margin-top:22px">Fotogrammi non usati</h2><p class="lead">Restano per altre lezioni (madd, sukūn, waqf…).</p><div class="unused">{unused}</div></section>
<main>
  <h2>Domande per te</h2>
  <p class="count" id="qcount"></p>
  <div id="questions"></div>
  <div class="general"><h2>Note per Claude</h2><textarea id="general" rows="3" placeholder="Altro sullo storyboard (facoltativo)"></textarea></div>
  <p class="mdfile">Documento nel repository: <code>{e(d['md'])}</code>. Le risposte si salvano in questa pagina (<code>{e(d['doc'])}</code>).</p>
</main>
<script>{SCRIPT}</script>
"""
open(os.path.join(OUT, 'index.html'), 'w').write(page)
print('index.html', len(page), 'frames', len(used))
