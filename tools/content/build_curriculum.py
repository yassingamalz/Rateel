#!/usr/bin/env python3
"""The 66 book lessons (lessons-video/content/*.json) -> app units and lessons.

Owner, 2026-12-02: «prepara la mappa dei contenuti e collegali; le domande sono
da approvare, ma per il momento collegale».

Map: docs/content/crosswalk.json (topic -> app course, by `Course.data`, owner
approved 2026-11-30). Inside a course the topics follow the book order (unit,
then lesson number). Each topic becomes one unit of the course with two lessons:
  - `book-<topic>`       reading lesson (08): the narration of the script, one
                         card per short passage (quiz steps left out);
  - `book-quiz-<topic>`  test lesson (10): the script's own questions, then up
                         to 7 questions of the bank for that topic (drafts too).
Writes:
  app_flutter/assets/data/reading/book-<topic>.json
  app_flutter/assets/data/test/book-<topic>.json      (the script questions)
  app_flutter/lib/units/unit_data_book.dart            (units per course)
  app_flutter/lib/lessons/lesson_data_book.dart        (lessons per unit)
  docs/content/CURRICULUM-MAP.md                       (the map, for people)

Run: python3 tools/content/build_curriculum.py
"""
import glob
import json
import math
import os
import re
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS = os.path.join(ROOT, 'lessons-video', 'content')
CROSSWALK = os.path.join(ROOT, 'docs', 'content', 'crosswalk.json')
APP = os.path.join(ROOT, 'app_flutter')
CARD_MAX = 170  # characters of a reading card (with harakat)

TASHKEEL = re.compile('[ؐ-ًؚ-ٰٟۖ-ۭـ]')


def bare(s):
    return TASHKEEL.sub('', s).strip()


def topic_key(t):
    m = re.match(r'U(\d+)\.L(\d+)$', t)
    return (int(m.group(1)), int(m.group(2))) if m else (99, 99)


def split_long(sentence):
    """A sentence over CARD_MAX is cut at its commas."""
    if len(sentence) <= CARD_MAX:
        return [sentence]
    out, cur = [], ''
    for part in re.split(r'(?<=،)\s+', sentence):
        if cur and len(cur) + 1 + len(part) > CARD_MAX:
            out.append(cur)
            cur = part
        else:
            cur = f'{cur} {part}'.strip()
    if cur:
        out.append(cur)
    # No short tail card («وَتَبْقَى الْغُنَّةُ.» alone): it joins the one before.
    if len(out) > 1 and len(out[-1]) < 40:
        tail = out.pop()
        out[-1] = f'{out[-1]} {tail}'
    return out


def cards_of(narration):
    """Sentences (. ؟ !) merged into cards of at most CARD_MAX characters."""
    sentences = [s.strip() for s in re.split(r'(?<=[.؟!])\s+', narration) if s.strip()]
    pieces = [p for s in sentences for p in split_long(s)]
    cards, cur = [], ''
    for p in pieces:
        if cur and len(cur) + 1 + len(p) > CARD_MAX:
            cards.append(cur)
            cur = p
        else:
            cur = f'{cur} {p}'.strip()
    if cur:
        cards.append(cur)
    return cards


def dart_str(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'").replace('$', '\\$') + "'"


def main():
    cw = json.load(open(CROSSWALK, encoding='utf-8'))
    scripts = {}
    for f in glob.glob(os.path.join(SCRIPTS, '*.json')):
        d = json.load(open(f, encoding='utf-8'))
        scripts[d['lessonId']] = d

    by_course = {}
    unmapped = []
    for tid in scripts:
        c = cw['topics'].get(tid)
        if c is None:
            unmapped.append(tid)
            continue
        by_course.setdefault(c, []).append(tid)
    for c in by_course:
        by_course[c].sort(key=topic_key)

    os.makedirs(os.path.join(APP, 'assets', 'data', 'reading'), exist_ok=True)
    lessons_dart, units_dart, md = [], [], []
    for c in sorted(by_course):
        units_dart.append(f'  {c}: [')
        md.append(f'\n## {cw["courses"][c]} (course data {c})\n')
        md.append('| Unit | Topic | Book | Cards | Script questions |')
        md.append('|---|---|---|---|---|')
        for tid in by_course[c]:
            d = scripts[tid]
            title = bare(d['title'])
            cards = []
            quiz = []
            for st in d['steps']:
                if st['type'] == 'quiz':
                    quiz.append({
                        'id': f'{tid}.{st["id"]}',
                        'type': 'singleChoice',
                        'text': st['question'],
                        'options': st['options'],
                        'correctAnswer': st['correctId'],
                        'explanation': st.get('explanation'),
                        # Options are Quranic words: their tashkeel stays (owner 2026-12-02).
                        'quran': bool(st.get('quran')),
                    })
                    continue
                cards.extend(cards_of(st.get('narration', '')))
            reading = {
                'lessonId': f'book-{tid}',
                'title': d['title'],
                'source': d.get('source'),
                'verses': [{'id': f'{tid}.{i + 1}', 'text': t, 'marks': []} for i, t in enumerate(cards)],
            }
            with open(os.path.join(APP, 'assets', 'data', 'reading', f'book-{tid}.json'), 'w', encoding='utf-8') as fh:
                json.dump(reading, fh, ensure_ascii=False, indent=1)
            test = {
                'lessonId': f'book-{tid}',
                'title': f'أسئلة: {title}',
                'description': 'أسئلة الدرس ثم أسئلة من بنك الأسئلة',
                'passingScore': 70,
                'topic': tid,
                'courseData': c,
                'questions': quiz,
            }
            with open(os.path.join(APP, 'assets', 'data', 'test', f'book-{tid}.json'), 'w', encoding='utf-8') as fh:
                json.dump(test, fh, ensure_ascii=False, indent=1)

            uid = f'book-{tid}'
            units_dart.append(f'    Unit(id: {dart_str(uid)}, title: {dart_str(title)}, type: UnitType.reading),')
            intro = next((s for s in d['steps'] if s['type'] == 'intro'), {})
            desc = bare(intro.get('subtitle') or d.get('badge') or '')
            lessons_dart += [
                f'  {dart_str(uid)}: [',
                '    Lesson(',
                f'      id: {dart_str(uid)},',
                f'      title: {dart_str(title)},',
                f'      description: {dart_str(desc)},',
                '      type: LessonType.read,',
                f'      minutes: {max(3, math.ceil(len(cards) * 0.4))},',
                '    ),',
                '    Lesson(',
                f"      id: {dart_str('book-quiz-' + tid)},",
                f"      title: {dart_str('أسئلة: ' + title)},",
                "      description: 'أسئلة الدرس ثم أسئلة من بنك الأسئلة',",
                '      type: LessonType.test,',
                '      minutes: 5,',
                '    ),',
                '  ],',
            ]
            md.append(f'| `{uid}` | {title} | {d.get("source", "")} | {len(cards)} | {len(quiz)} |')
        units_dart.append('  ],')

    head = ('// Generated from lessons-video/content/*.json and docs/content/crosswalk.json.\n'
            '// Do not edit by hand: python3 tools/content/build_curriculum.py\n\n')
    with open(os.path.join(APP, 'lib', 'units', 'unit_data_book.dart'), 'w', encoding='utf-8') as fh:
        fh.write(head + "part of 'unit_data.dart';\n\n"
                 '/// Units of the book lessons per course (`Course.data`), in book order.\n'
                 'const _bookUnitsByCourse = <int, List<Unit>>{\n' + '\n'.join(units_dart) + '\n};\n')
    with open(os.path.join(APP, 'lib', 'lessons', 'lesson_data_book.dart'), 'w', encoding='utf-8') as fh:
        fh.write(head + "part of 'lesson_data.dart';\n\n"
                 '/// Lessons of the book units: the reading lesson and its questions.\n'
                 'const _bookLessonsByUnit = <String, List<Lesson>>{\n' + '\n'.join(lessons_dart) + '\n};\n')
    with open(os.path.join(ROOT, 'docs', 'content', 'CURRICULUM-MAP.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Curriculum map: book lessons -> app courses and units (generated)\n\n'
                 'Generated by `tools/content/build_curriculum.py` from `lessons-video/content/*.json` (66 lesson scripts) and\n'
                 '`docs/content/crosswalk.json` (topic -> course, owner approved 2026-11-30). Each topic is one unit with a reading\n'
                 'lesson (`book-<topic>`, screen 08) and a question lesson (`book-quiz-<topic>`, screen 10: the script questions, then\n'
                 'up to 7 bank questions of the topic, drafts included until the approvals). The Angular units that have lessons stay\n'
                 'first; empty Angular units are replaced; the course test unit stays last (bank test of the course).\n')
        fh.write('\n'.join(md) + '\n')
        if unmapped:
            fh.write('\nNot mapped to a course: ' + ', '.join(sorted(unmapped)) + '\n')
    dart = shutil.which('dart') or '/opt/flutter/bin/dart'
    if os.path.exists(dart) or shutil.which('dart'):
        subprocess.run([dart, 'format', 'lib/units/unit_data_book.dart', 'lib/lessons/lesson_data_book.dart'],
                       cwd=APP, stdout=subprocess.DEVNULL)
    print(f'{len(scripts)} scripts, {sum(len(v) for v in by_course.values())} mapped, unmapped: {unmapped}')


if __name__ == '__main__':
    main()
