#!/usr/bin/env python3
"""Narration (free voice, Microsoft Edge neural TTS) + Quran recitation files for a lesson script.

  audio.py U5.L3 [U5.L4 ...] [--voice ar-SA-HamedNeural] [--force]

Writes lessons-video/audio/<id>/<stepId>.mp3 and <stepId>.words.json ({"d": ms, "t": [start ms per token]})
and downloads al-Husary Muallim ayah files to lessons-video/quran/<sss><aaa>.mp3.
A manifest (text hash) avoids regenerating unchanged lines.
"""
import asyncio, hashlib, json, os, re, subprocess, sys, urllib.request
import edge_tts

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import quran

args = sys.argv[1:]
VOICE = 'ar-SA-HamedNeural'
if '--voice' in args:
    i = args.index('--voice'); VOICE = args[i + 1]; del args[i:i + 2]
FORCE = '--force' in args
ids = [a for a in args if not a.startswith('--')]
PROXY = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')

HAR = re.compile(r'[ً-ٰٟـ]')
norm = lambda w: re.sub(r'[^ء-ي]', '', HAR.sub('', w))


def dur_ms(f):
    return round(1000 * float(subprocess.check_output(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])))


async def synth(text, out):
    for attempt in range(5):
        try:
            c = edge_tts.Communicate(text, VOICE, boundary='WordBoundary', proxy=PROXY)
            bounds = []
            with open(out, 'wb') as f:
                async for ch in c.stream():
                    if ch['type'] == 'audio':
                        f.write(ch['data'])
                    elif ch['type'] == 'WordBoundary':
                        bounds.append((ch['text'], ch['offset'] / 10_000))
            if os.path.getsize(out) < 2000:
                raise RuntimeError('empty audio')
            break
        except Exception as e:
            print('   retry', attempt + 1, e)
            await asyncio.sleep(3 * (attempt + 1))
    else:
        raise SystemExit(f'TTS failed: {out}')
    tmp = out + '.tmp.mp3'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-af',
                    'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse',
                    '-b:a', '64k', tmp], check=True)
    os.replace(tmp, out)
    toks = text.split(); starts = []; j = 0
    for tok in toks:
        n = norm(tok); k = j
        while k < len(bounds):
            b = norm(bounds[k][0])
            if b == n or (n and b and (n.startswith(b) or b.startswith(n))):
                break
            k += 1
        if k < len(bounds):
            starts.append(round(bounds[k][1])); j = k + 1
        else:
            starts.append(starts[-1] if starts else 0)
    miss = sum(1 for i in range(1, len(starts)) if starts[i] == starts[i - 1])
    return {'d': dur_ms(out), 't': starts, 'miss': miss}


def ayah_file(key):
    s, a = map(int, key.split(':'))
    f = os.path.join(BASE, 'quran', f'{s:03d}{a:03d}.mp3')
    if not os.path.exists(f) or os.path.getsize(f) < 1000:
        url = f'https://everyayah.com/data/Husary_Muallim_128kbps/{s:03d}{a:03d}.mp3'
        req = urllib.request.Request(url, headers={'User-Agent': 'rateel-lessons'})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(f, 'wb').write(data)
    return f


async def lesson(lid):
    d = json.load(open(os.path.join(BASE, 'content', f'{lid}.json')))
    out = os.path.join(BASE, 'audio', lid); os.makedirs(out, exist_ok=True)
    mpath = os.path.join(out, 'manifest.json')
    man = json.load(open(mpath)) if os.path.exists(mpath) else {}
    for s in d['steps']:
        text = s.get('narration', '').strip()
        if not text:
            continue
        h = hashlib.sha1((VOICE + text).encode()).hexdigest()[:12]
        mp3 = os.path.join(out, s['id'] + '.mp3'); wj = os.path.join(out, s['id'] + '.words.json')
        if not FORCE and man.get(s['id']) == h and os.path.exists(mp3) and os.path.exists(wj):
            continue
        w = await synth(text, mp3)
        json.dump(w, open(wj, 'w'))
        man[s['id']] = h
        json.dump(man, open(mpath, 'w'), indent=1)
        print(f"  {lid} {s['id']}: {w['d'] / 1000:.1f}s" + (f"  ({w['miss']} unmatched words)" if w['miss'] else ''))
        if 'verse' in s:
            ayah_file(s['verse']['key'])
    for s in d['steps']:
        if 'verse' in s:
            ayah_file(s['verse']['key'])
    print('ok', lid)


async def main():
    for lid in ids:
        await lesson(lid)

asyncio.run(main())
