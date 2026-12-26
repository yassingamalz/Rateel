# Next steps: learning path (videos in the app, short path)

Page for the owner: https://claude.ai/artifact/T697J1n4dcdnkPh8ASSBAN (answers in its db, `answers/r1`). State 2026-12-26: **answered; steps 1, 2 and 6 built**, test APK
to the owner, who does the round on the phone. Owner's change to the proposal: the short path (4, 5) opens **only when its
13 lessons have their videos**; note on 7: the video must be seen whole.

## Found on 2026-12-26
- First unit `intro-tajweed`: `BqFxf-WspTc` is an iqlab lesson by another teacher; `c9N4j8IF8mM` and `_nMiT7QFpIc` no longer
  exist (oEmbed 404). `XfDdA9UgOVQ` (`intro-noon-meem`) is also by another teacher.
- The new videos are on the branch `lessons` (`lessons/youtube.json`, chapters in each `lessons/<lesson>/youtube.md`): 7 public
  (intro, U0.L1-L5, U1.L1), 3 scheduled (U1.L2 2026-12-28, U1.L3 2026-12-31, U2.L1 2027-01-04). That branch is about 590 MB
  and does not touch `app_flutter`: take only the video ids, chapters and dates, do not merge it for this.
- Every one of the 66 topics already has a reading and a question lesson in the app (drafts).
- App order today: basics, lam, doubled noon / meem, makharij (18 topics), noon sakina: neither the book nor the short path.

## Plan (owner's answers in `DECISIONS.md`, 2026-12-26)
1. Old videos out; intro + U0.L1-L5 first; the other old units at the end of the course.
2. Lesson = video (real chapters as `sections`) -> optional reading -> questions.
3. Test APK; the owner does lessons 1-6 as a learner and sends notes.
4. Two paths chosen at the first start, short one preselected, shared progress. Short = U5.L2-L7, U3.L10, U5.L1, U5.L8-L11,
   U6.L1 (13 topics); complete = book order (66).
5. Short path opens when its 13 videos are public.
6. Scheduled videos appear by themselves on their date.
7. Before release: controls beside the YouTube player, not over it. Taps on the quizzes inside the video: after the first round.

Saved progress follows unit and lesson ids since 2026-12-26 (`ProgressStore`): units and lessons can be moved or added.

## Rounds 2 and 3 (2026-12-26): map of the paths, levels, full-screen video
Owner in chat: the two paths that meet are fine; show **levels** (beginner / intermediate / advanced) so the path has a sense of
progress; maybe split units; the video must **fill the container** (no bands). Questions on the page, answers in `answers/r3`
(`answers/r2` was never answered). Nothing is built before his answers.
- `levels`: beginner 1–26, intermediate 27–46, advanced 47–66; a level bar on top (tap = jump), a gate between levels, the level in
  the card's pill (today every open card says «مستوى مبتدئ»). Teacher to confirm the division.
- `units`: 17 units of 1–6 lessons in the order of the book (list in `map_proto.dart.txt`); 4–5 new emblems with Codex (samples first).
- `base`: lessons 1–5 common, choice at the fork (would replace the choice at the first start of r1).
- `video`: 16:9 scaled to the full width, ≈ 9% cut above and below at 2.16:1. Checked on 75 stills of lessons 2–6: only
  background there, except at least 6 with text (U0.L3 three arches ×2, U0.L5 captions at the bottom ×3, U1.L1 fork). Proposed: the app eases
  back to the whole video in those scenes (time ranges per video). New videos: text inside the middle 82% of the height.
  YouTube does not allow its player to be covered or cut: decide before the store (or host the videos).
Prototype and captures: `docs/flutter/proposals/course-map/`. «لام التعريف» out of the map until it has lessons; progress by id.

## Built on 2026-12-26 (map of the paths, video fill)
- [x] Map with fork, meeting point, levels, flags, skipped lessons, scenery; 17 courses; migration of the saved progress.
- [x] Video: zoom per lesson, coloured sides, controls at rest after 3 s.
- [x] Background «oasis» (owner's choice) dark + light, level medallions, flags: Codex, `assets/ui/course_map/`.
- [x] Card drawings: glowing gold lines for the 17 courses, large on the left, fading before the name (owner, 2026-12-26).
- No margin rule for the lesson videos (owner, 2026-12-26: not if it costs room for the picture).
- [ ] After each new video: `git fetch origin lessons && python3 tools/content/build_videos.py`; measure its stills and add it to
      `tools/content/video_crop.json` (without a value it is zoomed very little, 2.5%).
- [ ] Owner's round on the phone; critic on the new map (ask first).
- Review links: `?coursesDone=0,15` (course keys), `?short=1` (short path without its videos).
- [x] Round 5 answered (`answers/r5`): book order for the next videos; skipped lessons after 60 as built; old units of course 0 out;
      certificates keep the filled emblems; critic after the phone notes.
- [ ] Round 6 (`answers/r6`): video for the store (two examples shown), final test of course 0.
