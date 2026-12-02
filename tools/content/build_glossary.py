#!/usr/bin/env python3
"""Rules glossary of the app (owner 2026-12-02, missing screens) from the 66 lesson scripts.

Reads `lessons-video/content/U*.L*.json` from a git ref (default the scripts branch
`origin/ccr-8113d18b-mk2r5u`) and writes `app_flutter/assets/data/glossary.json`: one entry per
lesson of the tajweed units U1–U10 with its title, unit, definition (term, sentence, note), letters,
Quranic examples (from the compare cards) and summary points. Same texts as the videos.

Usage: python3 tools/content/build_glossary.py [git-ref]
"""
import json
import re
import subprocess
import sys

REF = sys.argv[1] if len(sys.argv) > 1 else 'origin/ccr-8113d18b-mk2r5u'
OUT = 'app_flutter/assets/data/glossary.json'

# Tajweed colour (key of TajweedColors) of the rule lessons; others: gold.
COLOUR = {
    'U5.L1': 'ghunna', 'U5.L4': 'ghunna', 'U5.L6': 'ghunna', 'U5.L7': 'ghunna', 'U5.L9': 'ghunna',
    'U5.L10': 'ghunna', 'U3.L10': 'ghunna', 'U5.L5': 'silent', 'U10.L2': 'silent',
    'U3.L8': 'qalqala', 'U6.L2': 'maddWajib', 'U6.L3': 'maddWajib', 'U6.L4': 'maddArid',
    'U6.L7': 'maddArid', 'U6.L5': 'maddLazim', 'U6.L8': 'maddSila',
}


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout


def key(lesson_id):
    u, l = re.match(r'U(\d+)\.L(\d+)', lesson_id).groups()
    return int(u), int(l)


def main():
    files = [f for f in git('ls-tree', '-r', '--name-only', REF, 'lessons-video/content').split()
             if f.endswith('.json')]
    entries = []
    for f in files:
        d = json.loads(git('show', f'{REF}:{f}'))
        lid = d['lessonId']
        unit, _ = key(lid)
        if not 1 <= unit <= 10:
            continue
        steps = d['steps']
        definition = next((s for s in steps if s['type'] == 'definition'), None)
        letters = next((s for s in steps if s['type'] == 'letters'), None)
        summary = next((s for s in steps if s['type'] == 'summary'), None)
        examples = []
        for s in steps:
            if s['type'] == 'compare':
                for c in s.get('cards', []):
                    for e in c.get('examples', []):
                        if e not in examples:
                            examples.append(e)
        entries.append({
            'id': lid,
            'unit': unit,
            'title': d['title'],
            'section': d.get('badge', ''),
            'colour': COLOUR.get(lid),
            'term': definition.get('term') if definition else None,
            'sentence': definition.get('sentence') if definition else None,
            'note': definition.get('note') if definition else None,
            'letters': letters.get('letters', []) if letters else [],
            'examples': examples[:6],
            'points': summary.get('points', []) if summary else [],
            'source': d.get('source', ''),
        })
    entries.sort(key=lambda e: key(e['id']))
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump({'source': REF, 'rules': entries}, fh, ensure_ascii=False, indent=1)
    print(len(entries), 'entries ->', OUT)


if __name__ == '__main__':
    main()
