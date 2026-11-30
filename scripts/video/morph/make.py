#!/usr/bin/env python3
"""Build the linear "morph" video of lesson 10.1 (direction B) from the repository.

    python3 scripts/video/morph/make.py            # full render (about 5 minutes)
    python3 scripts/video/morph/make.py --probe 12.5,44,140   # only still frames at those seconds

Steps: shape the Arabic letters into SVG outlines (HarfBuzz + the app's Amiri Quran font),
compute the timeline from the approved script and the word timings, fill the HTML template,
film it frame by frame in headless Chrome, encode one file per scene, join, then mix the
narration (free voice) and al-Husary's recitation. See docs/production/motion/README.md.
Requires: ffmpeg, Google Chrome, pip: uharfbuzz fonttools brotli playwright.
"""
import argparse, asyncio, json, os, re, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, 'build', 'morph', 'lesson-10-1')
OUT = os.path.join(ROOT, 'docs', 'production', 'videos', 'lesson-10-1-v4-morph.mp4')
AUDIO = os.path.join(ROOT, 'src', 'assets', 'audio', 'guided', 'lesson-10-1')
QURAN = os.path.join(ROOT, 'src', 'assets', 'audio', 'quran', 'husary-muallim')
FONTS = os.path.join(ROOT, 'src', 'assets', 'fonts')
BGS = os.path.join(ROOT, 'docs', 'production', 'motion', 'lesson-10-1', 'backgrounds')
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
FPS = 30

# ---------------------------------------------------------------- 1. work folder
def prepare():
    os.makedirs(os.path.join(WORK, 'fonts'), exist_ok=True)
    os.makedirs(os.path.join(WORK, 'img'), exist_ok=True)
    for f in ['amiri-quran-arabic.woff2', 'noto-kufi-arabic-400.woff2', 'noto-kufi-arabic-600.woff2']:
        shutil.copy(os.path.join(FONTS, f), os.path.join(WORK, 'fonts', f))
    for f in os.listdir(BGS):
        shutil.copy(os.path.join(BGS, f), os.path.join(WORK, 'img', f))
    shutil.copy(os.path.join(HERE, 'vendor', 'flubber.min.js'), WORK)
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(FONTS, 'amiri-quran-arabic.woff2')); f.flavor = None
    f.save(os.path.join(WORK, 'fonts', 'aq.ttf'))

# ---------------------------------------------------------------- 2. letter outlines
def layouts():
    import uharfbuzz as hb
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    fp = os.path.join(WORK, 'fonts', 'aq.ttf')
    font = hb.Font(hb.Face(hb.Blob.from_file_path(fp)))
    tt = TTFont(fp); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt['head'].unitsPerEm

    def place(s, cx, by, size):
        buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(font, buf, {})
        k = size / upm; w = sum(p.x_advance for p in buf.glyph_positions); x0 = cx - w * k / 2
        x = 0; out = []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            name = order[info.codepoint]; pen = SVGPathPen(gs, ntos=lambda v: '%.1f' % v)
            gs[name].draw(TransformPen(pen, (k, 0, 0, -k, x0 + (x + pos.x_offset) * k, by - pos.y_offset * k)))
            d = pen.getCommands()
            if d:
                out.append({'n': name, 'c': info.cluster, 'd': d, 'subs': [m for m in re.split(r'(?=M)', d) if m.strip()]})
            x += pos.x_advance
        return out

    # key: (text, centre x, baseline y, size px) on a 1280x720 frame
    spec = {
        'title': ('النُّونُ وَالْمِيمُ الْمُشَدَّدَتَانِ', 640, 210, 76),
        'nunSh_pair': ('نَّ', 830, 420, 230), 'meemSh_pair': ('مَّ', 450, 420, 230),
        'nunSuk': ('نْ', 900, 420, 230), 'nunFat': ('نَ', 560, 420, 230),
        'meemSh_small': ('مَّ', 190, 230, 110),
        'nunSuk_small': ('نْ', 1150, 230, 110), 'nunFat_small': ('نَ', 1010, 230, 110),
        'meemSh_center': ('مَّ', 730, 420, 230),
        'meemSuk': ('مْ', 900, 420, 230), 'meemFat': ('مَ', 560, 420, 230),
        'sakin': ('سَاكِنٌ', 900, 560, 46), 'mutaharrik': ('مُتَحَرِّكٌ', 560, 560, 46),
        'nunSh_s02': ('نَّ', 790, 170, 90), 'meemSh_s02': ('مَّ', 690, 170, 90),
        'nunSh_top': ('نَّ', 760, 240, 150), 'meemSh_top': ('مَّ', 520, 240, 150),
        'nunSh_badge': ('نَّ', 1190, 118, 62), 'meemSh_badge': ('مَّ', 1115, 118, 62),
        'nunSh_cmp': ('نَّ', 880, 395, 170), 'meemSh_cmp': ('مَّ', 400, 395, 170),
        'nunSh_sum': ('نَّ', 1150, 330, 120), 'meemSh_sum': ('مَّ', 1010, 330, 120),
    }
    return {k: place(*v) for k, v in spec.items()}

# ---------------------------------------------------------------- 3. timeline
ORDER = ['s01-intro', 's02-ghunna', 's03-split', 's04-hukm', 's05-listen-nas', 's06-listen-anfal', 's07-quiz-hukm',
         's08-listen-masad', 's09-listen-qasas', 's10-compare', 's11-quiz-meem', 's12-levels', 's13-tanbih',
         's14-quiz-level', 's16-summary']          # s15 (record your voice) exists only in the app
LEAD = {'s01-intro': 0.8, 's02-ghunna': 1.4, 's03-split': 1.4, 's04-hukm': 1.4, 's05-listen-nas': 1.3,
        's10-compare': 1.4, 's12-levels': 1.3, 's16-summary': 1.4}

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def timeline():
    src = open(os.path.join(ROOT, 'scripts', 'lessons', 'build-10-1.py'), encoding='utf-8').read()
    ns = {}; exec(src.split('lesson = {')[0], ns)
    steps = {s['id']: s for s in ns['steps']}
    t = 0; TL = []; audio = []
    for sid in ORDER:
        s = steps[sid]; w = json.load(open(os.path.join(AUDIO, sid + '.words.json')))
        words = s['narration'].split(); assert len(words) == len(w['t']), sid
        start = t; na = start + LEAD.get(sid, 0.9)
        audio.append([os.path.join(AUDIO, sid + '.mp3'), round(na, 3)])
        it = {'id': sid, 'type': s['type'], 'start': round(start, 3), 'na': round(na, 3), 'words': words,
              'wt': [round(na + x / 1000, 3) for x in w['t']], 'nend': round(na + w['d'] / 1000, 3)}
        end = na + w['d'] / 1000 + 0.6
        if 'verse' in s:
            v = s['verse']; va = end + 0.2; clip = v.get('clip'); segs = v['segments']
            vend = clip[1] / 1000 if clip else segs[-1][2] / 1000 + 0.35
            audio.append([os.path.join(QURAN, v['audio'].split('/')[-1]), round(va, 3), round(vend, 3)])
            it['verse'] = {'words': v['words'], 'focus': v['focusWords'], 'sura': v['surah'], 'ayah': v['ayah'],
                           'seg': [[a, round(va + b / 1000, 3), round(va + c / 1000, 3)] for a, b, c in segs],
                           'start': round(va, 3), 'end': round(va + vend, 3)}
            end = va + vend + 1.0
        if s['type'] == 'quiz':   # passive question in the video: pause 3 s, then the answer
            it.update({'q': s['question'], 'opts': s['options'], 'correct': s['correctId'], 'expl': s['explanation'],
                       'think': round(end, 3), 'reveal': round(end + 3.2, 3)})
            end += 3.2 + 4.2
        if sid == 's16-summary':
            end += 2.5
        it['end'] = round(end, 3); TL.append(it); t = end
    return {'TL': TL, 'audio': audio, 'total': round(t, 3)}

CHAPTERS = {'s01': 'المقدمة', 's02': 'ما هي الغنة؟', 's03': 'الحرف المشدد', 's04': 'الحكم', 's05': 'استماع: الناس',
            's06': 'استماع: الأنفال', 's07': 'سؤال ١', 's08': 'استماع: المسد', 's09': 'استماع: القصص',
            's10': 'النون والميم', 's11': 'سؤال ٢', 's12': 'أزمنة الغنن', 's13': 'تنبيه', 's14': 'سؤال ٣', 's16': 'المراجعة'}

# ---------------------------------------------------------------- 4. film and encode
async def film(D, probe=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://' + os.path.join(WORK, 'lesson.html'))
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
        if errs:
            sys.exit('page error: ' + errs[0])
        if probe:
            for t in probe:
                await pg.evaluate(f'setT({t})')
                await pg.screenshot(path=os.path.join(WORK, f'probe-{t}.jpg'), type='jpeg', quality=85)
            await b.close(); return
        parts = os.path.join(WORK, 'parts'); os.makedirs(parts, exist_ok=True)
        cuts = [0] + [s['start'] for s in D['TL'][1:]] + [D['total']]; lst = []; f0 = 0
        for k in range(len(cuts) - 1):   # one file per scene
            f1 = round(cuts[k + 1] * FPS); out = os.path.join(parts, f'p{k:02d}.mp4'); tmp = out[:-4] + '.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
            for i in range(f0, f1):
                await pg.evaluate(f'setT({i / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                sys.exit('ffmpeg failed on scene %d' % k)
            os.replace(tmp, out); lst.append(f"file '{out}'"); f0 = f1
            print('scene', k + 1, '/', len(cuts) - 1, flush=True)
        open(os.path.join(parts, 'list.txt'), 'w').write('\n'.join(lst))
        await b.close()

def mux(D):
    silent = os.path.join(WORK, 'video-silent.mp4')
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i',
                           os.path.join(WORK, 'parts', 'list.txt'), '-c', 'copy', silent])
    inp = []; fl = []; lab = []
    for i, a in enumerate(D['audio']):
        inp += ['-i', a[0]]; ms = int(a[1] * 1000)
        tr = f"atrim=0:{a[2]},afade=t=out:st={max(0, a[2] - 0.15)}:d=0.15," if len(a) > 2 else ''
        fl.append(f"[{i + 1}:a]{tr}aresample=44100,adelay={ms}|{ms}[a{i}]"); lab.append(f"[a{i}]")
    fc = ';'.join(fl) + ';' + ''.join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad[a]"
    tmp = OUT[:-4] + '.tmp.mp4'
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent] + inp + ['-filter_complex', fc, '-map', '0:v',
                           '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', tmp])
    os.replace(tmp, OUT)
    with open(OUT[:-4] + '-chapters.txt', 'w', encoding='utf-8') as f:
        for s in D['TL']:
            t = int(s['start']); f.write(f"{t // 60}:{t % 60:02d} {CHAPTERS[s['id'][:3]]}\n")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--probe'); a = ap.parse_args()
    prepare(); L = layouts(); D = timeline()
    json.dump(D, open(os.path.join(WORK, 'tl.json'), 'w'), ensure_ascii=False)
    html = open(os.path.join(HERE, 'lesson-10-1.tpl.html'), encoding='utf-8').read()
    html = html.replace('__LAYOUT__', json.dumps(L, ensure_ascii=False)).replace('__TL__', json.dumps(D, ensure_ascii=False))
    open(os.path.join(WORK, 'lesson.html'), 'w', encoding='utf-8').write(html)
    if a.probe:
        asyncio.run(film(D, [float(x) for x in a.probe.split(',')])); print('probes in', WORK); return
    asyncio.run(film(D)); mux(D); print('done:', OUT, round(dur(OUT), 1), 's')

if __name__ == '__main__':
    main()
