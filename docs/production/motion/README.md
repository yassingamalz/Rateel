# Lesson videos in the "morph" style (direction B)

Status: **prototype v4 of lesson 10.1, waiting for the owner's review** (2026-11-30).
Video: `docs/production/videos/lesson-10-1-v4-morph.mp4` (3:23), chapters in
`lesson-10-1-v4-morph-chapters.txt`. Storyboard (12 scenes + review of the ChatGPT assets):
https://claude.ai/artifact/E3vFi9GYNV13V3cRr62suM

## The idea

A linear video, no taps or buttons (rule 6). Nothing on screen disappears to make room for the next
thing: the element that is there **turns into** the next one (shared-element morphing, rule 12).

In 10.1 the two letters are the thread of the whole lesson:

1. The title «النُّونُ وَالْمِيمُ الْمُشَدَّدَتَانِ» writes itself; the nūn of «النُّونُ» and the mīm of
   «الْمِيمُ» lift out of their words (medial form → isolated form). The mīm receives the shadda that
   flies out of «الْمُشَدَّدَتَانِ».
2. They step aside during the ghunna definition (profile → glowing nose).
3. On «حَرْفَانِ» the نَّ splits into نْ + نَ: the shadda becomes the sukūn of the first, the fatḥa slides
   to the second. Same for the mīm on «مِيمَانِ».
4. They recombine for the ruling; a gold bar (the length of the ghunna) grows on «تَطْوِيلُ».
5. During the four listening steps they sit as a small badge (the letter of the verse is lit). The
   recited word lights up from the quran.com segments; under the rule word a gold line grows while
   the ghunna lasts.
6. They enter two arches for the comparison («حُكْمُهُمَا وَاحِدٌ»).
7. The four ghunna levels are bars; in «تَنْبِيهٌ» they shrink together (×1, ×0.75, ×0.5) to show that
   the proportion stays.
8. Summary, then «بَارَكَ اللَّهُ فِيكَ» over the opening skyline.

Quizzes are **passive** in the video: question, «تَوَقَّفْ وَفَكِّرْ» with a 3 s ring, then the right
answer lights up with the explanation. In the app the player pauses there and shows the real quiz.
Step s15 («دَوْرُكَ الآنَ», recording) is app-only and is left out of the video.

## Who makes what

| Layer | Made by | Why |
|---|---|---|
| Arabic text, letters, diacritics, morphs | code (HarfBuzz outlines + flubber) | AI image/video models write Arabic letters wrongly |
| Bars, arches, crown, timing, captions | code | must be exact and in sync with the voice |
| Backgrounds and illustrations | ChatGPT (zip `rateel-lesson-motion-assets`), text-free | rules 4 and 9 |
| Organic motion (air through the nose, light from the mushaf) | Google Flow, frames-to-video (start + end frame) | **not done yet**: v4 uses slow zoom and cross-fades |
| Narration | free voice F1 ar-SA-HamedNeural until the style is approved (rule 3) | |
| Quran | al-Ḥuṣarī Muʿallim, clipped at the quran.com segments | rule 1.2 |

Everything in code can be changed and re-rendered for free; only the Flow clips cost credits, so
they are generated once per scene after the storyboard is approved.

## ChatGPT assets: what was kept

Backgrounds used (copied, resized to 1440×810, in `lesson-10-1/backgrounds/`, numbered as on the
storyboard's review board): i03 skyline (opening/closing), i09 profile + Quran, i11 nose icon +
airflow, i17/i04 waves (neutral), i18 wave over the mosque, i07 and i13 listening, i16 mushaf under an
arch, i19 glowing arch (summary).

Discarded: #01 and #12 (faces). Reference only: every image with Arabic letters drawn by the AI
(#00, #02, #05, #06, #08, #10, #14, #15). The ChatGPT 10.1 storyboard defines the shadda as
«تكرار سريع + إدغام» in panel 8: wrong for this lesson, the script (from the book) says
«حَرْفَانِ: الأَوَّلُ سَاكِنٌ، وَالثَّانِي مُتَحَرِّكٌ».

## Decisions waiting for the owner

1. Flat 2D motion style for the videos instead of glassy (rule 10 still says "lessons: glassy dark").
2. The faceless reciter figure as a recurring element: yes or no.
3. 16:9 only, or also 9:16 for Shorts.
4. This pipeline (`scripts/video/morph/`) instead of recording the app (`scripts/video/record2.js`).
5. Passive quizzes in the YouTube version (the "da valutare dopo" point of `STATO-E-DIREZIONI.md`).

Known limits of v4: backgrounds are stills (zoom + fades); Amiri Quran places the marks high over
the large letters; the clips from Flow are still to be generated.

## How to rebuild

```
pip install --break-system-packages uharfbuzz fonttools brotli playwright
python3 scripts/video/morph/make.py --probe 12.5,44,140   # stills only, in build/morph/lesson-10-1/
python3 scripts/video/morph/make.py                       # full render, about 5 minutes
```

Files: `make.py` (shaping, timeline from `scripts/lessons/build-10-1.py` + the `words.json` timings,
filming in headless Chrome at 30 fps, one file per scene, join, audio mix), `lesson-10-1.tpl.html`
(all the animation, driven by `setT(seconds)`, deterministic), `vendor/flubber.min.js` (MIT, v0.4.2).

Note: the "toon" guide the owner found (Claude Code drawing SVG cartoons with Python, rsvg-convert,
FFmpeg) was useful for the method (approve text → characters → scenes → video, a new shot about
every 2.3 s, Whisper timing) but not for drawing the illustrations (rule 9).
