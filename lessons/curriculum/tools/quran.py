#!/usr/bin/env python3
"""Quran helper (quran.com API v4, cached in lessons-video/quran/cache.json).

  quran.py words <surah:ayah>     -> "pos<TAB>uthmani word" lines
  quran.py screen <surah:ayah>    -> the same words in the encoding of lessons/fonts/hafs.woff2 (quran.com text_qpc_hafs): USE THIS for every picture
  quran.py segments <surah:ayah>  -> al-Husary Muallim (recitation 12) word segments [pos, start_ms, end_ms]
"""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, '..', 'quran', 'cache.json')
API = 'https://api.quran.com/api/v4'


def _load():
    try:
        return json.load(open(CACHE))
    except Exception:
        return {}


def _get(url):
    c = _load()
    if url in c:
        return c[url]
    req = urllib.request.Request(url, headers={'User-Agent': 'rateel-lessons'})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    c = _load()
    c[url] = data
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    tmp = CACHE + f'.{os.getpid()}'
    json.dump(c, open(tmp, 'w'), ensure_ascii=False)
    os.replace(tmp, CACHE)
    return data


def screen(key):
    d = _get(f'{API}/verses/by_key/{key}?words=true&word_fields=text_qpc_hafs')
    return [(w['position'], w['text_qpc_hafs']) for w in d['verse']['words'] if w['char_type_name'] == 'word']


def words(key):
    d = _get(f'{API}/verses/by_key/{key}?words=true&word_fields=text_uthmani&fields=text_uthmani')
    v = d['verse']
    return [(w['position'], w['text_uthmani']) for w in v['words'] if w['char_type_name'] == 'word'], v


def segments(key):
    d = _get(f'{API}/recitations/12/by_ayah/{key}?fields=segments')
    af = d['audio_files'][0]
    # quran.com segment rows: [word_index0, position, start, end]
    return [[s[1], s[2], s[3]] for s in af['segments'] if len(s) >= 4], af['url']


if __name__ == '__main__':
    cmd, key = sys.argv[1], sys.argv[2]
    if cmd == 'words':
        ws, v = words(key)
        for p, w in ws:
            print(f'{p}\t{w}')
    elif cmd == 'screen':
        for p, w in screen(key):
            print(f'{p}\t{w}')
    elif cmd == 'segments':
        segs, url = segments(key)
        print(url)
        for s in segs:
            print(*s, sep='\t')
