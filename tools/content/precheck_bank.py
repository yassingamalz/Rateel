#!/usr/bin/env python3
"""Automatic pre-check of the app's question banks (decision page r7 Q3, owner's «vai»).

Runs before the owner approves questions on the approval page
(https://claude.ai/artifact/YRv6PM5ir9raEKUYsp4dNV): it marks the questions a machine can already
tell are doubtful, so the owner looks at those with care and approves the clean ones faster.
It never edits the sources nor decides anything: a flag is a reason to look, not a verdict.

  python3 tools/content/precheck_bank.py --quran DIR          # report + docs/content/precheck.json
  python3 tools/content/precheck_bank.py --quran DIR --page OUT.json --old PAGE.json  # also the page's questions.json

DIR holds `uthmani.json` and `imlaei.json` from the quran.com API v4
(`/api/v4/quran/verses/uthmani`, `/api/v4/quran/verses/imlaei`): quoted Quran text (between ﴿ ﴾)
is looked up in both after removing the diacritics, so a quote that is not in the Quran (a wrong
word, a missing word, a mixed verse) is flagged. The diacritics themselves are NOT checked: that
needs a qualified reviewer (CONTENT-HANDOFF.md).

Input: app_flutter/assets/data/bank/course-<n>.json (the 913 questions v1 can show).
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BANK = os.path.join(ROOT, 'app_flutter', 'assets', 'data', 'bank')
CONTENT = os.path.join(ROOT, 'docs', 'content')

# code: (severity, Italian label shown on the approval page, English line for the report)
FLAGS = {
    'key': ('high', 'chiave di risposta non valida', 'answer key invalid (not among the options, wrong shape)'),
    'ctx': ('high', 'rimanda a qualcosa che non si vede (versetto, esempio, immagine)',
            'refers to something the question does not show (a verse, an example, a picture, a recording)'),
    'quran': ('high', 'citazione coranica non trovata nel Corano', 'quoted Quran text not found in the Quran'),
    'app': ('high', 'domanda sull\'app, non sul tajwīd (da riscrivere o togliere)',
            'tests the app\'s policy, not tajweed (weak «app policy» question, BACKLOG)'),
    'dup': ('high', 'doppione di un\'altra domanda', 'same text as another question'),
    'optdup': ('mid', 'due opzioni uguali', 'two options with the same text'),
    'all': ('mid', 'tutte le opzioni sono giuste', 'every option is correct (multiple choice)'),
    'long': ('low', 'la risposta giusta è molto più lunga delle altre', 'the right option is much longer than the others'),
    'above': ('low', '«ما سبق» nelle opzioni: non funziona se le opzioni si mescolano',
              '«ما سبق» option: breaks once options are shuffled'),
    'noexp': ('low', 'senza spiegazione', 'no explanation'),
}

HARAKAT = re.compile('[ؐ-ًؚ-ٰٟۖ-ۭ࣓-ࣿـ]')


def norm(s):
    """Letters only: no diacritics or Quranic marks, one alef / ya / ha, single spaces."""
    s = HARAKAT.sub('', s)
    s = re.sub('[ٱأإآ]', 'ا', s)
    s = s.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    s = re.sub('[^ء-ي ]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def load_quran(d):
    texts = []
    for name, field in (('uthmani', 'text_uthmani'), ('imlaei', 'text_imlaei')):
        v = json.load(open(os.path.join(d, name + '.json'), encoding='utf-8'))['verses']
        # One string per surah so that a quote spanning two ayat is found too.
        by_surah = collections.defaultdict(list)
        for x in v:
            by_surah[x['verse_key'].split(':')[0]].append(norm(x[field]))
        texts += [' '.join(a) for a in by_surah.values()]
    return '\n'.join(' ' + t + ' ' for t in texts)


QUOTE = re.compile('﴿([^﴾]+)﴾')
# Words that point at a verse / example / picture / sound the question itself must show.
CTX = re.compile(r'(تشير إليه الآية|في الآية|هذه الآية|الآية التالية|الآيتين|المثال|الأمثلة|الكلمة التالية|'
                 r'الكلمات التالية|الصورة|الشكل التالي|ما تسمع|المسموع|أعلاه|المظلل|الملون|الحرف المحدد|'
                 r'الكلمة المحددة|المشار إليه)')
# «App policy» questions (BACKLOG: weak questions to rewrite or drop): they test the app, not tajweed.
APP = re.compile(r'(في التطبيق|بطاقة الآية|عرض الآيات|نص الآيات|تحويل الرسم تلقائي|بيانات المثال)')
SHOWN = re.compile(r'[﴿«"“(]|:\s*\S')
ABOVE = re.compile(r'(ما سبق|مما سبق|كل ما ذكر|جميع ما ذكر)')


def check(q, quran):
    f = []
    t = q['type']
    opts = q.get('options', [])
    ids = [o['id'] for o in opts]
    ca = q.get('correctAnswer')
    if t == 'trueFalse':
        if ca not in ('true', 'false'):
            f.append('key')
    else:
        want = ca if isinstance(ca, list) else [ca]
        if len(ids) < 2 or any(str(c) not in ids for c in want) \
                or (t == 'singleChoice' and isinstance(ca, list)) \
                or (t == 'multipleChoice' and len(want) < 1):
            f.append('key')
        if t == 'multipleChoice' and len(want) == len(ids) and len(ids) > 1:
            f.append('all')
        texts = [re.sub(r'\s+', ' ', o['text']).strip() for o in opts]
        if len(set(texts)) < len(texts):
            f.append('optdup')
        if any(ABOVE.search(o['text']) for o in opts):
            f.append('above')
        if t == 'singleChoice' and str(ca) in ids and len(opts) > 2:
            right = len(next(o['text'] for o in opts if o['id'] == str(ca)))
            other = max(len(o['text']) for o in opts if o['id'] != str(ca))
            if right > 15 and right > 1.6 * other:
                f.append('long')
    text = q.get('text', '')
    if CTX.search(text) and not SHOWN.search(text):
        f.append('ctx')
    if APP.search(' '.join([text] + [o['text'] for o in opts])):
        f.append('app')
    whole = ' '.join([text] + [o['text'] for o in opts])
    for m in QUOTE.finditer(whole):
        for part in re.split(r'\.\.\.|…|،\s*\.\.\.', m.group(1)):
            p = norm(part)
            if len(p.split()) >= 2 and (' ' + p + ' ') not in quran:
                f.append('quran')
                break
    if not (q.get('explanation') or '').strip():
        f.append('noexp')
    return sorted(set(f), key=list(FLAGS).index)


def main():
    args = sys.argv[1:]
    qdir = args[args.index('--quran') + 1]
    page = args[args.index('--page') + 1] if '--page' in args else None
    quran = load_quran(qdir)
    courses, items = {}, []
    for path in sorted(glob.glob(os.path.join(BANK, 'course-*.json')), key=lambda p: int(re.findall(r'\d+', p)[-1])):
        d = json.load(open(path, encoding='utf-8'))
        courses[d['course']] = d['title']
        items += [(d['course'], q) for q in d['questions']]
    flags = {q['id']: check(q, quran) for _, q in items}
    # Duplicates: same text (letters only) and same options.
    sig = collections.defaultdict(list)
    for _, q in items:
        sig[(norm(q['text']), tuple(sorted(norm(o['text']) for o in q.get('options', []))))].append(q['id'])
    dup_of = {}
    for ids in sig.values():
        for i in ids[1:]:
            flags[i] = sorted(set(flags[i]) | {'dup'}, key=list(FLAGS).index)
            dup_of[i] = ids[0]

    out = {i: {'flags': f, **({'dupOf': dup_of[i]} if i in dup_of else {})} for i, f in flags.items() if f}
    json.dump(out, open(os.path.join(CONTENT, 'precheck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1,
              sort_keys=True)

    count = collections.Counter(c for f in flags.values() for c in f)
    sev = lambda f: min((['high', 'mid', 'low'].index(FLAGS[c][0]) for c in f), default=3)
    per = collections.defaultdict(lambda: [0, 0, 0])
    for c, q in items:
        s = sev(flags[q['id']])
        per[c][0] += 1
        per[c][1] += s == 0
        per[c][2] += s == 3
    clean = sum(1 for f in flags.values() if not f)
    lines = ['# Bank pre-check (generated by `tools/content/precheck_bank.py`, do not edit)', '',
             f'Questions checked: **{len(items)}** (the app banks, v1 types). **{clean} with no flag**, '
             f'{sum(1 for f in flags.values() if sev(f) == 0)} with a high flag. Flags per question: '
             '`docs/content/precheck.json`. A flag is a reason to look, not a verdict; diacritics, rulings and '
             'answer correctness still need the owner / a qualified reviewer.', '',
             '| Flag | Severity | Questions | Meaning |', '|---|---|---|---|']
    lines += [f'| `{c}` | {FLAGS[c][0]} | {count[c]} | {FLAGS[c][2]} |' for c in FLAGS]
    lines += ['', '| Course | Questions | High flag | No flag |', '|---|---|---|---|']
    lines += [f'| {c} {courses[c]} | {v[0]} | {v[1]} | {v[2]} |' for c, v in sorted(per.items())]
    quotes = sum(1 for _, q in items for _ in QUOTE.finditer(' '.join([q['text']] + [o['text'] for o in q.get('options', [])])))
    answers = collections.Counter(str(q.get('correctAnswer')) for _, q in items if q['type'] == 'singleChoice')
    lines += ['', '## Not per question', '',
              f'- Quran quotes between ﴿ ﴾ in these questions: {quotes} (questions built on a verse need an example '
              'the v1 test cannot show, so the converter left them out; the `quran` check runs when they come in).',
              f'- Right option position (single choice): {dict(sorted(answers.items()))}. The test screen shows the '
              'options in the authored order (only the questions are shuffled, `question_bank.dart`): the first '
              'option is right more often than the others. Proposed: shuffle the options per attempt with their '
              'stable ids (CONTENT-HANDOFF.md), which also needs the `above` options rewritten.', '']
    lines += ['## High flags', '', '| Id | Course | Flags | Text |', '|---|---|---|---|']
    for c, q in items:
        f = flags[q['id']]
        if sev(f) == 0:
            extra = f' (= {dup_of[q["id"]]})' if q['id'] in dup_of else ''
            lines.append(f'| {q["id"]} | {c} | {", ".join(f)}{extra} | {q["text"].replace("|", "/")} |')
    open(os.path.join(CONTENT, 'BANK-PRECHECK.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

    if page:
        # The approval page's compact format (+ f: flags). Topic title / source come from the page's
        # previous questions.json (`--old`), as the app banks do not carry them.
        old = {}
        if '--old' in args:
            old = {x['id']: x for x in json.load(open(args[args.index('--old') + 1], encoding='utf-8'))['questions']}
        qs = []
        for c, q in items:
            e = {'id': q['id'], 'c': c, 'ty': q['type'], 'x': q['text'], 'a': q.get('correctAnswer'),
                 'e': q.get('explanation', ''), 't': q.get('topicId', ''), 'st': q.get('status', ''),
                 's': old.get(q['id'], {}).get('s', q.get('source', '')),
                 'tt': old.get(q['id'], {}).get('tt', '')}
            if q['type'] != 'trueFalse':
                e['o'] = [[o['id'], o['text']] for o in q.get('options', [])]
            if flags[q['id']]:
                e['f'] = flags[q['id']]
            if q['id'] in dup_of:
                e['dupOf'] = dup_of[q['id']]
            qs.append(e)
        json.dump({'courses': [courses[i] for i in sorted(courses)], 'flags': {k: [v[0], v[1]] for k, v in FLAGS.items()},
                   'questions': qs}, open(page, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('\n'.join(lines[:30]))


if __name__ == '__main__':
    main()
