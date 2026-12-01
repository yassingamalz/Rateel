#!/usr/bin/env python3
"""Content bank -> app question banks (plan docs/content/APP-INTEGRATION-PLAN.md, owner r3).

Reads every docs/content/*/*.json, finds the questions (any object with id, type and text),
inherits topicId / status from the enclosing topic or file, normalises them to the app's test
schema (lib/lessons/test_data.dart: id, type, text, options, correctAnswer, explanation) plus
topicId, objective, difficulty, variantFamily, status, source file; maps topics to app courses
with docs/content/crosswalk.json.

  python3 tools/content/build_bank.py            # report only (docs/content/BANK-REPORT.md)
  python3 tools/content/build_bank.py --assets   # also app_flutter/assets/data/bank/course-<n>.json

Never edits the source files. v1 keeps singleChoice / multipleChoice / trueFalse (owner r3 C5).
"""
import collections
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTENT = os.path.join(ROOT, 'docs', 'content')
V1_TYPES = {'singleChoice', 'multipleChoice', 'trueFalse'}


def collect():
    out = []

    def walk(o, f, topic, status):
        if isinstance(o, dict):
            topic = o.get('topicId', topic) if 'topicId' in o else topic
            status = o.get('status', status) if isinstance(o.get('status'), str) else status
            if 'id' in o and 'type' in o and ('text' in o or 'question' in o) and o['type'] != 'example':
                out.append((f, topic, status, o))
                return
            for v in o.values():
                walk(v, f, topic, status)
        elif isinstance(o, list):
            for v in o:
                walk(v, f, topic, status)

    for f in sorted(glob.glob(os.path.join(CONTENT, '*', '*.json'))):
        rel = os.path.relpath(f, ROOT)
        data = json.load(open(f, encoding='utf-8'))
        walk(data, rel, None, data.get('status') if isinstance(data, dict) else None)
    return out


def normalise(f, topic, status, q):
    t = q['type']
    if t == 'quiz':
        t = 'singleChoice'
    ca = q.get('correctAnswer', q.get('correctId'))
    item = {
        'id': q['id'],
        'type': t,
        'text': (q.get('text') or q.get('question') or '').strip(),
        'correctAnswer': ca if t != 'trueFalse' else ('true' if ca in (True, 'true') else 'false'),
        'explanation': q.get('explanation') or q.get('feedbackAr'),
        'topicId': q.get('topicId', topic),
        'objective': q.get('objective'),
        'difficulty': q.get('difficulty'),
        'variantFamily': q.get('variantFamily'),
        'status': q.get('status', status) or 'editorial_draft',
        'source': f,
    }
    item['needsContext'] = any(k in q for k in NEEDS_CONTEXT) or None
    if t != 'trueFalse':
        item['options'] = [{'id': str(o['id']), 'text': o['text']} for o in q.get('options', [])]
    return {k: v for k, v in item.items() if v is not None}


# Fields that point outside the question (an example verse, a picture, a recording): v1 cannot
# show them, so such questions stay out of the app banks (they would be unanswerable).
NEEDS_CONTEXT = ('exampleId', 'stimulus', 'mediaRequest', 'targetId', 'targetIds', 'correctRegionCandidate')


def problems(item):
    p = []
    if not item.get('topicId'):
        p.append('no topicId')
    if item['type'] in ('singleChoice', 'multipleChoice'):
        ids = [o['id'] for o in item.get('options', [])]
        ca = item.get('correctAnswer')
        want = ca if isinstance(ca, list) else [ca]
        if len(ids) < 2:
            p.append('fewer than 2 options')
        if any(str(c) not in ids for c in want):
            p.append('answer not among the options')
        if item['type'] == 'singleChoice' and isinstance(ca, list):
            p.append('single choice with several answers')
    return p


def course_of(topic, table):
    """Course of a topic; a sub-topic (U3.L4.RA) falls back to its topic (U3.L4)."""
    t = topic or ''
    while t:
        if t in table:
            return table[t]
        t = t.rpartition('.')[0]
    return 'unmapped'


def main():
    write_assets = '--assets' in sys.argv
    walk = json.load(open(os.path.join(CONTENT, 'crosswalk.json'), encoding='utf-8'))
    courses, topic_course = walk['courses'], walk['topics']
    raw = collect()
    items = [normalise(*r) for r in raw]
    # Owner's verdicts from the approval page (https://claude.ai/artifact/YRv6PM5ir9raEKUYsp4dNV, db `verdicts`),
    # exported by Claude to docs/content/approvals.json: {id: {status: ok|fix, note}}. Only «ok» reaches the store build.
    ap_path = os.path.join(CONTENT, 'approvals.json')
    approvals = json.load(open(ap_path, encoding='utf-8')) if os.path.exists(ap_path) else {}
    for i in items:
        v = approvals.get(i['id'], {}).get('status')
        if v == 'ok':
            i['status'] = 'owner_approved'
        elif v == 'fix':
            i['status'] = 'owner_to_fix'
            i['ownerNote'] = approvals[i['id']].get('note', '')
    seen = collections.Counter(i['id'] for i in items)
    by_course = collections.defaultdict(list)
    issues = []
    for i in items:
        pr = problems(i)
        if seen[i['id']] > 1:
            pr.append('duplicate id')
        if pr:
            issues.append((i['id'], i['source'], ', '.join(pr)))
        c = course_of(i.get('topicId'), topic_course)
        by_course[c].append(i)

    types = collections.Counter(i['type'] for i in items)
    statuses = collections.Counter(i['status'] for i in items)
    lines = ['# Content bank report (generated by `tools/content/build_bank.py`, do not edit)', '',
             f'Questions found: **{len(items)}**. Types: ' + ', '.join(f'{k} {v}' for k, v in types.most_common()) + '.',
             'Statuses: ' + ', '.join(f'{k} {v}' for k, v in statuses.most_common()) + '. **None approved yet.**', '',
             '## Per app course (crosswalk draft, `docs/content/crosswalk.json`)', '',
             '| Course | Topics | Questions (all) | In the app v1 (single / multiple / true-false, no example / media needed) |', '|---|---|---|---|']
    lines.insert(4, f'Owner approvals: {sum(1 for i in items if i["status"] == "owner_approved")} ok, '
                    f'{sum(1 for i in items if i["status"] == "owner_to_fix")} to fix (`docs/content/approvals.json`).')
    for c in list(range(len(courses))) + [None, 'unmapped']:
        qs = by_course.get(c, [])
        name = courses[c] if isinstance(c, int) else ('no course yet' if c is None else 'topic not in the crosswalk')
        tops = sorted({q.get('topicId') or '?' for q in qs})
        v1 = sum(1 for q in qs if q['type'] in V1_TYPES and not q.get('needsContext'))
        lines.append(f'| {c if isinstance(c, int) else "—"} {name} | {len(tops)} | {len(qs)} | {v1} |')
    lines += ['', f'## Problems ({len(issues)})', '']
    lines += [f'- `{i}` ({s}): {p}' for i, s, p in issues[:200]]
    if len(issues) > 200:
        lines.append(f'- … {len(issues) - 200} more')
    with open(os.path.join(CONTENT, 'BANK-REPORT.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')

    if write_assets:
        out = os.path.join(ROOT, 'app_flutter', 'assets', 'data', 'bank')
        os.makedirs(out, exist_ok=True)
        bad = {i for i, _, _ in issues}
        for c in range(len(courses)):
            qs = [{k: v for k, v in q.items() if k not in ('source', 'needsContext')}
                  for q in by_course.get(c, [])
                  if q['type'] in V1_TYPES and q['id'] not in bad and not q.get('needsContext')
                  and q['status'] != 'owner_to_fix']
            with open(os.path.join(out, f'course-{c}.json'), 'w', encoding='utf-8') as fh:
                json.dump({'course': c, 'title': courses[c], 'questions': qs}, fh, ensure_ascii=False, indent=0)
    print('\n'.join(lines[:24]))


if __name__ == '__main__':
    main()
