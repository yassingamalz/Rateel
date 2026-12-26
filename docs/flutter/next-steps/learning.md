# Next steps: learning path (videos in the app, short path)

Page for the owner: https://claude.ai/artifact/T697J1n4dcdnkPh8ASSBAN (answers in its db, `answers/r1`). State 2026-12-26: **proposal, waiting for the owner's answers**;
nothing changed in the app. The previews on the page came from a scratch copy of the app, not kept.

## Found on 2026-12-26
- First unit `intro-tajweed`: `BqFxf-WspTc` is an iqlab lesson by another teacher; `c9N4j8IF8mM` and `_nMiT7QFpIc` no longer
  exist (oEmbed 404). `XfDdA9UgOVQ` (`intro-noon-meem`) is also by another teacher.
- The new videos are on the branch `lessons` (`lessons/youtube.json`, chapters in each `lessons/<lesson>/youtube.md`): 7 public
  (intro, U0.L1-L5, U1.L1), 3 scheduled (U1.L2 2026-12-28, U1.L3 2026-12-31, U2.L1 2027-01-04). That branch is about 590 MB
  and does not touch `app_flutter`: take only the video ids, chapters and dates, do not merge it for this.
- Every one of the 66 topics already has a reading and a question lesson in the app (drafts).
- App order today: basics, lam, doubled noon / meem, makharij (18 topics), noon sakina: neither the book nor the short path.

## Proposal (🟡)
1. Old videos out; intro + U0.L1-L5 first; the other old units at the end of the course.
2. Lesson = video (real chapters as `sections`) -> optional reading -> questions.
3. Test APK; the owner does lessons 1-6 as a learner and sends notes.
4. Two paths chosen at the first start, short one preselected, shared progress. Short = U5.L2-L7, U3.L10, U5.L1, U5.L8-L11,
   U6.L1 (13 topics); complete = book order (66).
5. Short path opens with reading + questions; videos join when public; video work goes to U5 after U2.L2.
6. Scheduled videos appear by themselves on their date.
7. Before release: controls beside the YouTube player, not over it. Taps on the quizzes inside the video: after the first round.

Mind when building: progress is saved by unit / lesson **position** (`ProgressStore`), so new or moved units and lessons need a migration.
