#!/usr/bin/env python3
"""Validate lesson scripts against SPEC.md.  validate.py file.json [...]  (exit 1 on errors)"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quran

AR = re.compile(r'[ء-ي]')
HARAKA = re.compile(r'[ً-ْٰ]')
TYPES = {
    'intro': (['title', 'subtitle'], {'title'}),
    'definition': (['term', 'sentence'], {'term', 'sentence', 'note'}),
    'points': (['items'], {f'item{i}' for i in range(5)}),
    'letters': (['letters'], {'letters', 'caption'}),
    'split': (['whole', 'parts', 'partLabels'], {'parts', 'label0', 'label1'}),
    'transform': (['from', 'to'], {'to', 'caption'}),
    'compare': (['link', 'cards'], {'card0', 'card1', 'card2', 'link'}),
    'levels': (['sentence', 'levels'], {f'level{i}' for i in range(5)} | {'highlight'}),
    'listen': (['verse'], set()),
    'quiz': (['question', 'options', 'correctId', 'explanation'], set()),
    'summary': (['title', 'points'], {f'point{i}' for i in range(4)}),
}
ORD = ['أَوَّلًا،', 'ثَانِيًا،', 'ثَالِثًا،', 'رَابِعًا،']


def norm(s):
    """canonical mark order: base letter followed by its marks sorted (shadda/haraka order differs between sources)."""
    out, cur = [], ''
    for ch in s:
        if re.match(r'[\u064B-\u065F\u0670\u06D6-\u06ED]', ch):
            cur += ch
        else:
            out.append(''.join(sorted(cur))); cur = ''; out.append(ch)
    out.append(''.join(sorted(cur)))
    return ''.join(out)


def strip(s):
    return re.sub(r'[^ء-ي]', '', s)


def voc_ratio(s):
    """share of Arabic letters followed by a mark (rough tashkil check; letters that are normally bare are excused)."""
    letters = marked = 0
    chars = list(s)
    for i, ch in enumerate(chars):
        if AR.match(ch):
            if ch in 'اىوي' and not (i + 1 < len(chars) and HARAKA.match(chars[i + 1])):
                continue  # long vowels / silent alif often carry no mark
            if ch == 'ل' and i + 1 < len(chars) and chars[i + 1] in 'ا':
                continue
            letters += 1
            if i + 1 < len(chars) and (HARAKA.match(chars[i + 1]) or chars[i + 1] == 'ّ'):
                marked += 1
    return marked / letters if letters else 1


def check(path):
    errs, warns = [], []
    d = json.load(open(path))
    for k in ['lessonId', 'title', 'badge', 'source', 'steps']:
        if k not in d:
            errs.append(f'missing top-level {k}')
    steps = d.get('steps', [])
    if not (8 <= len(steps) <= 18):
        warns.append(f'{len(steps)} steps (expected 8-16)')
    if steps and steps[0].get('type') != 'intro':
        errs.append('first step must be intro')
    if steps and steps[-1].get('type') != 'summary':
        errs.append('last step must be summary')
    ids = set()
    texts = [d.get('title', ''), d.get('badge', '')]
    total_words = 0
    for s in steps:
        sid = s.get('id', '?')
        if sid in ids:
            errs.append(f'{sid}: duplicate id')
        ids.add(sid)
        t = s.get('type')
        if t not in TYPES:
            errs.append(f'{sid}: unknown type {t}')
            continue
        req, rkeys = TYPES[t]
        for k in req + ['narration']:
            if k not in s:
                errs.append(f'{sid}: missing {k}')
        nar = s.get('narration', '')
        toks = nar.split()
        total_words += len(toks)
        if len(toks) > 45:
            warns.append(f'{sid}: narration long ({len(toks)} words)')
        if voc_ratio(nar) < 0.85:
            errs.append(f'{sid}: narration not fully vocalised ({voc_ratio(nar):.2f})')
        for k, w in (s.get('reveal') or {}).items():
            if k not in rkeys:
                errs.append(f'{sid}: reveal key {k} not valid for {t}')
            if w not in toks:
                errs.append(f'{sid}: reveal word «{w}» ({k}) not a narration token')
        for k in ['title', 'subtitle', 'label', 'term', 'sentence', 'note', 'caption', 'question', 'explanation', 'link']:
            if isinstance(s.get(k), str):
                texts.append(s[k])
        texts += [x for x in s.get('items', []) + s.get('points', []) + s.get('partLabels', [])]
        if t == 'quiz':
            ops = s.get('options', [])
            if len(ops) < 2 or s.get('correctId') not in [o['id'] for o in ops]:
                errs.append(f'{sid}: bad options/correctId')
            if not s.get('quran'):
                texts += [o['text'] for o in ops]
        if t == 'summary':
            pts = s.get('points', [])
            for i, p in enumerate(pts):
                if ORD[i] not in toks:
                    errs.append(f'{sid}: summary narration lacks «{ORD[i]}»')
            if 'أَحْسَنْتَ!' not in nar:
                warns.append(f'{sid}: summary without praise')
        if t == 'compare':
            for c in s.get('cards', []):
                texts += [c.get('title', ''), c.get('verdict', '')]
        if t == 'levels':
            for l in s.get('levels', []):
                texts += [l.get('title', ''), l.get('text', '')]
        if t == 'listen':
            v = s.get('verse', {})
            try:
                ws, _ = quran.words(v['key'])
                pos = {p: w for p, w in ws}
                a, b = v.get('from', 1), v.get('to', max(pos))
                if not (1 <= a <= b <= max(pos)):
                    errs.append(f'{sid}: from/to out of range (1..{max(pos)})')
                for f in v.get('focus', []):
                    if not a <= f <= b:
                        errs.append(f'{sid}: focus {f} outside {a}..{b}')
                for p, m in (v.get('marks') or {}).items():
                    w = pos.get(int(p), '')
                    if norm(m) not in norm(w):
                        errs.append(f'{sid}: mark «{m}» not inside word {p} «{w}»')
                segs, _ = quran.segments(v['key'])
                if not segs:
                    errs.append(f'{sid}: no recitation segments for {v["key"]}')
            except Exception as e:
                errs.append(f'{sid}: verse error {e}')
            if re.search(r'﴿|﴾', nar):
                errs.append(f'{sid}: verse text inside narration')
    for tx in texts:
        if tx and AR.search(tx) and voc_ratio(tx) < 0.7:
            warns.append(f'shown text weakly vocalised: «{tx[:40]}»')
    mins = total_words / 110
    if not 1.3 <= mins <= 5:
        warns.append(f'narration ~{mins:.1f} min ({total_words} words)')
    return errs, warns


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        e, w = check(p)
        print(('OK   ' if not e else 'FAIL ') + p)
        for x in e:
            print('  ERROR', x)
        for x in w:
            print('  warn ', x)
        bad += bool(e)
    sys.exit(1 if bad else 0)
