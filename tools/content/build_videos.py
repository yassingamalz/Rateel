#!/usr/bin/env python3
"""Lesson videos on YouTube -> app_flutter/lib/lessons/lesson_data_video.dart.

Reads the branch `lessons` (never merged here: about 590 MB): `lessons/youtube.json` (video id, publication time of the
scheduled ones) and `lessons/<lesson>/youtube.md` (length, chapters). Only lessons that are public or scheduled are taken.
Chapters shorter than MIN_PART are joined with the next ones: the app stops at the end of every part (screen 07).

Run after every published or scheduled video: git fetch origin lessons && python3 tools/content/build_videos.py [ref]
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REF = sys.argv[1] if len(sys.argv) > 1 else 'origin/lessons'
OUT = os.path.join(ROOT, 'app_flutter', 'lib', 'lessons', 'lesson_data_video.dart')
MIN_PART = 55  # seconds
SAFE_CROP = 2.5  # percent; lessons not measured yet in video_crop.json
CROP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video_crop.json'), encoding='utf-8'))


def show(path):
    return subprocess.run(['git', 'show', f'{REF}:{path}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def sec(t):
    m, s = t.split(':')
    return int(m) * 60 + int(s)


def parts(chapters, length):
    out = [0]
    for c in chapters:
        if c - out[-1] >= MIN_PART and length - c >= MIN_PART / 2:
            out.append(c)
    return out


def main():
    rows = []
    for name, v in json.loads(show('lessons/youtube.json')).items():
        # A comment is written only once the video is public.
        if not v.get('comment') and not v.get('scheduled'):
            print('skipped (private):', name)
            continue
        md = show(f'lessons/{name}/youtube.md')
        length = sec(re.search(r'final video[^\n]*?(\d+:\d\d)', md).group(1))
        chapters = [sec(t) for t in re.findall(r'^(\d+:\d\d) ', md, re.M)]
        assert chapters and chapters[0] == 0 and chapters == sorted(chapters) and chapters[-1] < length, name
        topic = re.match(r'U\d+\.L\d+', name).group(0)
        at = f"'{v['scheduled']}'" if v.get('scheduled') else 'null'
        rows.append(f"  '{topic}': LessonVideo('{v['video']}', {length}, {parts(chapters, length)}, {at}, crop: {CROP.get(topic, SAFE_CROP)}),")
        print(topic, length, parts(chapters, length), at)
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write('// Generated from the branch `lessons` (lessons/youtube.json, youtube.md).\n'
                 '// Do not edit by hand: python3 tools/content/build_videos.py\n\n'
                 "part of 'lesson_data.dart';\n\n"
                 '/// Videos of the book lessons by topic; `U0.L0` is the introduction of the\n/// whole course.\n'
                 'const _videos = <String, LessonVideo>{\n' + '\n'.join(rows) + '\n};\n')
    dart = '/opt/flutter/bin/dart'
    if os.path.exists(dart):
        subprocess.run([dart, 'format', OUT], stdout=subprocess.DEVNULL)


if __name__ == '__main__':
    main()
