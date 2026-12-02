#!/usr/bin/env python3
"""Render a lesson script (content/<id>.json) into a linear "morph" video.

  render.py U5.L3 [--probe 3,12.5,40] [--fps 30] [--out path.mp4]

Needs: audio from tools/audio.py, ffmpeg, pip uharfbuzz fonttools brotli playwright.
The page (engine/template.html) is a pure function of time: seek(t). Python computes the timeline
(narration word times, recitation segments, passive quiz pauses), shapes the glyphs that morph
(HarfBuzz outlines of Amiri Quran), films the page frame by frame and mixes the audio.
"""
import argparse, asyncio, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(BASE, 'tools'))
import quran

W, H = 1280, 720


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


# ------------------------------------------------------------------ glyph outlines
_font = {}


def shaper():
    if not _font:
        import uharfbuzz as hb
        from fontTools.ttLib import TTFont
        ttf = os.path.join(BASE, 'build', 'aq.ttf')
        if not os.path.exists(ttf):
            os.makedirs(os.path.dirname(ttf), exist_ok=True)
            f = TTFont(os.path.join(HERE, 'fonts', 'amiri-quran-arabic.woff2')); f.flavor = None; f.save(ttf)
        _font['hb'] = hb.Font(hb.Face(hb.Blob.from_file_path(ttf)))
        tt = TTFont(ttf)
        _font['gs'] = tt.getGlyphSet(); _font['order'] = tt.getGlyphOrder(); _font['upm'] = tt['head'].unitsPerEm
    return _font


def outline(s, size=200):
    """Subpaths of the string s, centred on x=0, baseline y=0, font size `size` (SVG units)."""
    import uharfbuzz as hb
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    F = shaper()
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(F['hb'], buf, {})
    k = size / F['upm']; w = sum(p.x_advance for p in buf.glyph_positions); x0 = -w * k / 2; x = 0; subs = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = SVGPathPen(F['gs'], ntos=lambda v: '%.1f' % v)
        F['gs'][F['order'][info.codepoint]].draw(TransformPen(pen, (k, 0, 0, -k, x0 + (x + pos.x_offset) * k, -pos.y_offset * k)))
        d = pen.getCommands()
        if d:
            subs += [m.strip() for m in re.split(r'(?=M)', d) if m.strip()]
        x += pos.x_advance
    return {'subs': subs, 'w': round(w * k, 1)}


# ------------------------------------------------------------------ timeline
LEAD = {'intro': 1.0, 'summary': 1.3}


def timeline(lid):
    d = json.load(open(os.path.join(BASE, 'content', f'{lid}.json')))
    adir = os.path.join(BASE, 'audio', lid)
    t = 0.0; TL = []; audio = []; glyphs = {}
    need = set(d.get('motif', []))
    for s in d['steps']:
        sid = s['id']; typ = s['type']
        wj = json.load(open(os.path.join(adir, sid + '.words.json')))
        toks = s['narration'].split()
        assert len(toks) == len(wj['t']), (sid, len(toks), len(wj['t']))
        start = t; na = start + LEAD.get(typ, 0.9)
        audio.append([os.path.join(adir, sid + '.mp3'), round(na, 3)])
        wt = [round(na + x / 1000, 3) for x in wj['t']]
        nend = na + wj['d'] / 1000
        it = dict(s); it.update({'start': round(start, 3), 'na': round(na, 3), 'words': toks, 'wt': wt, 'nend': round(nend, 3)})
        # reveal times
        rv = {}
        for k, w in (s.get('reveal') or {}).items():
            rv[k] = wt[toks.index(w)] if w in toks else na
        it['rv'] = rv
        end = nend + 0.7
        if typ == 'listen':
            v = s['verse']; ws, meta = quran.words(v['key']); pos = dict(ws)
            a = v.get('from', 1); b = v.get('to', max(pos))
            segs, _ = quran.segments(v['key']); sd = {p: (x, y) for p, x, y in segs}
            c0 = max(0, sd[a][0] - 120) if a > 1 else 0
            c1 = sd[b][1] + 350
            va = end + 0.3
            sfile = os.path.join(BASE, 'quran', '%03d%03d.mp3' % tuple(map(int, v['key'].split(':'))))
            audio.append([sfile, round(va, 3), c0 / 1000, c1 / 1000])
            it['verseData'] = {
                'words': [pos[p] for p in range(a, b + 1)], 'positions': list(range(a, b + 1)),
                'focus': v.get('focus', []), 'marks': v.get('marks', {}),
                'seg': [[p, round(va + (sd[p][0] - c0) / 1000, 3), round(va + (sd[p][1] - c0) / 1000, 3)] for p in range(a, b + 1) if p in sd],
                'start': round(va, 3), 'end': round(va + (c1 - c0) / 1000, 3),
                'sura': meta.get('verse_key'), 'partial': a > 1 or b < max(pos)}
            end = va + (c1 - c0) / 1000 + 1.1
        if typ == 'quiz':
            it['think'] = round(end, 3); it['answer'] = round(end + 3.2, 3)
            end += 3.2 + 4.6
        if typ == 'summary':
            end += 2.8
        if typ == 'split':
            need |= {s['whole'], *s['parts']}
        if typ == 'transform':
            need |= {s['from'], s['to']}
        if typ == 'compare':
            need |= {c['glyph'] for c in s['cards'] if c.get('glyph')}
        it['end'] = round(end, 3); TL.append(it); t = end
    for g in need:
        glyphs[g] = outline(g)
    return d, {'TL': TL, 'total': round(t, 3), 'glyphs': glyphs, 'title': d['title'], 'badge': d['badge'],
               'motif': d.get('motif', [])}, audio


SURAS = None


def sura_names():
    global SURAS
    if SURAS is None:
        SURAS = json.load(open(os.path.join(HERE, 'suras.json')))
    return SURAS


# ------------------------------------------------------------------ film + mix
async def film(html, D, out_silent, fps, probe=None, probe_dir=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME_BIN', '/opt/pw-browsers/chromium'), args=['--allow-file-access-from-files', '--no-sandbox'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://' + html)
        await pg.wait_for_function('window.READY === true', timeout=60000)
        if errs:
            sys.exit('page error: ' + errs[0])
        if probe:
            for t in probe:
                await pg.evaluate(f'seek({t})')
                await pg.screenshot(path=os.path.join(probe_dir, f'probe-{t:07.2f}.jpg'), type='jpeg', quality=88)
            await b.close(); return
        n = int(D['total'] * fps)
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out_silent],
                              stdin=subprocess.PIPE)
        for i in range(n):
            await pg.evaluate(f'seek({i / fps})')
            ff.stdin.write(await pg.screenshot(type='jpeg', quality=90))
            if i % (fps * 20) == 0:
                print(f'   frame {i}/{n}', flush=True)
        ff.stdin.close()
        if ff.wait():
            sys.exit('ffmpeg failed')
        if errs:
            print('page errors:', errs[:3])
        await b.close()


def mix(silent, audio, out, total):
    inp = []; fl = []; lab = []
    for i, a in enumerate(audio):
        ms = int(a[1] * 1000)
        if len(a) > 2:
            inp += ['-i', a[0]]
            tr = f"atrim={a[2]}:{a[3]},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={max(0, a[3] - a[2] - 0.2)}:d=0.2,"
        else:
            inp += ['-i', a[0]]; tr = ''
        fl.append(f"[{i + 1}:a]{tr}aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]"); lab.append(f"[a{i}]")
    fc = ';'.join(fl) + ';' + ''.join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{total}[a]"
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent] + inp +
                          ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                           '-movflags', '+faststart', out])


def chapters(D, path):
    with open(path, 'w', encoding='utf-8') as f:
        for s in D['TL']:
            t = int(s['start']); name = s.get('label') or ('سُؤَالٌ' if s['type'] == 'quiz' else D['title'])
            f.write(f"{t // 60}:{t % 60:02d} {name}\n")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('lesson'); ap.add_argument('--probe'); ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--out'); ap.add_argument('--template', default='template', help='template (morph) or flat'); a = ap.parse_args()
    lid = a.lesson
    work = os.path.join(BASE, 'build', lid); os.makedirs(work, exist_ok=True)
    d, D, audio = timeline(lid)
    D['suras'] = sura_names()
    tpl = open(os.path.join(HERE, a.template + '.html'), encoding='utf-8').read()
    html = os.path.join(HERE, f'.page-{lid}-{a.template}.html')
    open(html, 'w', encoding='utf-8').write(tpl.replace('__DATA__', json.dumps(D, ensure_ascii=False)))
    if a.probe:
        asyncio.run(film(html, D, None, a.fps, [float(x) for x in a.probe.split(',')], work)); print('probes in', work); return
    out = a.out or os.path.join(BASE, 'videos', f'{lid}.mp4' if a.template == 'template' else f'{lid}-{a.template}.mp4'); os.makedirs(os.path.dirname(out), exist_ok=True)
    silent = os.path.join(work, 'silent.mp4')
    asyncio.run(film(html, D, silent, a.fps))
    mix(silent, audio, out, D['total'])
    chapters(D, out[:-4] + '-chapters.txt')
    if os.path.exists(html):
        os.remove(html)
    print('done', out, round(dur(out), 1), 's')


if __name__ == '__main__':
    main()
