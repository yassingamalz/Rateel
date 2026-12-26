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

## Round 2 (2026-12-26): map of the two paths and the video bands
Asked on the page, answers in `answers/r2`: `map` (drawing), `base` (lessons 1–5 common, choice at the fork; replaces the
choice at the first start of r1 if the owner says yes), `video` (bands / crop / black). Nothing is built before his answers.
Prototype: `docs/flutter/proposals/course-map/` (`map_proto.dart.txt` = the map, `video_bands.diff` = the player).
To build: courses regrouped in the book's order, «لام التعريف» out until it has lessons, progress stays by unit / lesson id.
