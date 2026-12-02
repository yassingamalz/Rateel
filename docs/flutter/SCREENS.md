# Screens of the Flutter app: what is done and what is missing (2026-11-26)

Numbers come from the ChatGPT references (branch `lesson-production`, `docs/design/glassy-gamified/screens/`).
One branch per screen (`flutter/<nn>-<slug>`), owner approval before the next one (`README.md`).

| N° | Screen | Reference | State |
|---|---|---|---|
| 01 | **Splash / start-up** (owner, 2026-11-26; Angular `splash-screen`, `initialization`) | `screens/01-splash/01-avvio.webp` + motion `01-avvio-square.gif` (owner); plan `screens/01-splash.md` | **merged into `master`** (2026-11-26, owner's request); phone review of the native launch still open (`BACKLOG.md`) |
| 02 | **Shared top bar of every lesson** (progress bar, pause, back). Uses the free number 02 (owner, 2026-11-24) | none: Angular original `src/app/features/lessons/lesson-details` | **approved** (APK 1.0.330), merged into `master`; menu motion as Simply Piano and capsule left → right merged with 07 |
| 03 | Courses (المسارات التعليمية) | `03-corsi.webp` | done, approved, in `master` |
| 04 | Side navigation (rail + open menu) | `04-menu-laterale-aperto.webp` | done, approved, in `master` |
| 05 | Units of the course | `05-unita-del-corso.webp` | done, approved, in `master` |
| 06 | Lessons of the unit | `06-lezioni-dell-unita.webp` | done, approved, in `master` |
| 07 | Video lesson | `07-lezione-video.webp` (not available); playing: full screen as Simply Piano (owner) | **approved** (APK 1.0.366), merged into `master`; sections are mock |
| 08 | Reading lesson (dark / light) | `07-lezione-video-{dark,light}.webp` (they show the reading lesson, owner 2026-11-24) | **approved** (v12, APK 1.0.393), merged into `master` (PR #49) |
| 09 | Practice lesson, recitation (dark / light) | `09-lezione-pratica-recitazione-*.webp` (copies in `screens/09-recitation/`) | **v1 built** on `flutter/09-recitation` (2026-11-28, plan approved in advance): microphone, replay, reciter and compare, no automatic evaluation (🟡), end card 24; mock lesson `practical-lesson-1` = سورة الناس 1–6; owner's phone test pending |
| 10, 10b | Test lesson, and answer feedback | `10-lezione-test.webp`, `10b-…-risposta.webp` | **approved** (v13, 2026-11-26), merged into `master`: dark + light, feedback A, partly correct answers, streak, results, CC0 sounds; a failed test keeps the next lesson locked |
| 11 | Leaderboard (classifica) | `11-classifica.webp` | **approved** (APK 1.0.346), merged into `master`; runs on mock data; **header as the 13 level page approved 2026-11-30** (`PageHeader`) |
| 12 | Daily challenges | `12-sfide-giornaliere.webp` | **approved** (2026-11-26), merged into `master`; opened from the streak chip D2 of 03; mock data; leftovers in `BACKLOG.md` |
| 13 | Achievements (traguardi) | `13-traguardi.webp`; redesign references `screens/13-achievements/redesign-*-{dark,light}.webp` (owner, 2026-11-28) | **redesign v2 built** (2026-11-28, dark + light, `flutter/13-achievements`), critics v1–v5, **merged into `master` 2026-11-29** with the light theme (owner), phone verdict pending; has the **levels**; **27 badges is reached from it** (tab «الأوسمة») |
| 14 | Coming soon | `14-in-arrivo.webp` | **approved** (APK 1.0.375), merged into `master`; shown for القرآن / التدريب / الشهادات; font Cairo (S4) |
| 15–21 | Guided lesson: start, concept, definition, quiz, comparison, verse listening, summary | `15…21-lezione-guidata-*.webp` | **postponed to the future** (owner, 2026-11-27): a mixed lesson (video in sections + activities), today covered by 07/08/10/22; owner's preview on `flutter/15-21-guided-lesson` (APK 1.0.445, not in `master`) |
| 22 | **Listening lesson** (owner, 2026-11-25): an audio plays (verse / words), then questions on what was heard, Simply Piano style (e.g. «what was in the word X: a ghunna?», «this one: a ghunna?»). Own lesson type `listen` (already in the data and in the 06 icons, headphones). Confirmed: separate lesson (owner). Build it **after 10/10b** and reuse their question + answer-feedback widgets; the same audio question can later also appear as one question type inside tests | `screens/22-listening-lesson/22-lezione-ascolto.webp` (from the app screenshots); plan `screens/22-listening-lesson.md` | **approved** (v13, 2026-11-27), merged into `master`: rule lesson (one rule, several ayat, rule letters in the tajweed colour, glowing words, «find the word, then the letter» questions, guided voice Orus) + the quiz kept as a second lesson; headphones asset H1 still a placeholder |
| 23 | **Settings** (owner, 2026-11-25; **v1 built** on `flutter/23-settings`, 2026-11-26): theme dark/light, text size (already promised in `main.dart`), sound effects, vibration, reciter, daily reminder, about, reset progress. Gear at the bottom of the rail; list full width, «about» and «reset» are rows of the list (owner) | `screens/23-settings/23-impostazioni.webp`; plan `screens/23-settings.md` | **approved** (v1, APK 1.0.402), merged into `master` (PR #50) |

Remaining screens in the tracker: 09, 13, 15–21, 22 and 24–30. Screen 25 (test results) is already built inside screen 10; review its coverage before building a separate screen.

## Screen 02: shared lesson top bar (owner, 2026-11-24)
- Appears in **every type of lesson** (video, reading, practice, listening, test, guided).
- Source of truth: the Angular original, `src/app/features/lessons/lesson-details/lesson-details.component.{html,scss,ts}`:
  progress bar with fill and «n/100» text, pause button (pause ↔ play) that opens a small menu with «back» and «restart»; the interactive lesson
  has its own bar (`interactive-lesson.component.html`, % inside the bar).
- Same behaviour and structure as the original, with a **small restyle in the classy glass style** of the other screens
  (tokens in `DESIGN-SYSTEM.md`, glass back button as on screen 06, gold progress as `progressFill`/`amberPill`).
- It is a reusable widget: it takes the progress (0–1), a pause/back callback and returns control to the lesson page.

## Screens running on mock data (no real data yet)
Remember to connect these to real data (backend or app progress) before release.

| Screen | What is mock | Where |
|---|---|---|
| 11 Leaderboard | the whole list: 15 demo players (Angular names and avatars), scores, lessons, friends, regions; the user «أحمد عبدالرحمن» at rank 15; rewards 10K/5K/2K. All values are demo, the user's lesson count too. | `app_flutter/lib/leaderboard/leaderboard_data.dart` |
| 07 Video lesson | the **sections** of every video: 3 equal parts (`videoSectionCount`) until the lesson data has `sections: [{start, end}]` (read since 2026-12-01, `Lesson.sections`; no video has them yet) | `app_flutter/lib/lessons/video_lesson_page.dart` |
| 12 Daily challenges | the 7 challenges (Angular list), completed count and streak live in memory only; completion only by the review long press; no midnight reset; the 03 streak chip shows the same mock streak. To wire: completion on return from the activity, reset, saving (plan Q3) | `app_flutter/lib/challenges/challenge_data.dart` |
| 22 Listening lesson | two mock lessons: the rule lesson «الاستماع: الغنة» (سورة الناس 1–6 + الكوثر 1, then 3 questions) and the quiz «اختبار الاستماع» (الكوثر, 5 questions); Husary, 9 ayat bundled, word times by hand, placed in the unit «النون المشددة» (no lessons in the data) | `app_flutter/assets/data/listening/`, `lib/lessons/lesson_data.dart` (`_mockLessons`) |
| 27 Badges | names, requirements, rewards chosen by Claude; progress real and saved since 2026-11-30 (M07 / M10 since 2026-12-01); M09 (recordings) counted by 09 since 2026-12-02; review aids `?earn=5`, `?demo=1` | `app_flutter/lib/badges/badge_data.dart` |
| 09 Recitation | the only recitation content: `practical-lesson-1` «تطبيقات عملية» reads سورة الناس 1–6 (ayat, Husary audio, word times, ghunna letters from the 22 data); the other practice lessons (مخارج الحروف…) still open the placeholder lesson; points not saved | `app_flutter/assets/data/recitation/`, `lib/lessons/recitation_data.dart` |
| 13 Achievements | points (511), the 5 achievements' progress, the points ledger, rarity of the badges, the level reward (1K × level) live in memory only | `app_flutter/lib/gamification/points.dart`, `lib/achievements/achievement_data.dart` |
| 04 Side nav | ~~the counts in the rail/menu (30, 114, 2, 15, 5, 3) are the reference's demo values~~ since 2026-11-30 only real counts (practice of today, earned badges) | `app_flutter/lib/nav/nav_items.dart` |

## Data problems found (fix in the lesson data before release)
| Where | Problem |
|---|---|
| `src/assets/data/lessons/01-tajweed-fundamentals/intro-tajweed.json` | `intro-lesson-2` (c9N4j8IF8mM) and `intro-lesson-3` (_nMiT7QFpIc): YouTube links dead (404) → "video not available". `intro-lesson-1` (BqFxf-WspTc) is an episode about «الإقلاب», not «مقدمة في علم التجويد». |
| `src/assets/data/content/reading/*.json` + Angular `reading-lesson.service.ts` | Tajweed marks use rule ids (adab-taharah, ikhfa, makharij-huruf…) that mostly have **no definition/colour**: only 6 rules exist in the Angular service, and `adab-general` (#1F4037) is invisible on dark green. |
| `src/assets/data/content/reading/*.json` | **38 of the 45 marks have wrong startIndex/endIndex** (Angular coloured cut words, e.g. «لاوة الط» for «الطهارة»); the app looks up the mark's text instead. Only 4 marks are tajweed rules (idgham, ikhfa, izhar, shaddah); the others are topics (adab-*, intention…). |

## Screens added on 2026-11-26 (owner: «all of them, in the suggested order»)
Found by comparing the Angular original (`src/app`) with this list. Built in this order, after the screens above;
each one gets its reference from the app screenshots (`docs/flutter/app-references/`) before building.
| N° | Screen | Comes from | Note |
|---|---|---|---|
| 01 | Splash / start-up (loading) | Angular `splash-screen`, `initialization` | uses the free number 01 |
| 24 | End of lesson (points, stars, continue) | Angular `completion-screen`, `completion-modal` | shared by every lesson type, like 02; postponed, then **kept** by the owner (2026-11-27, references 24-A/24-B); built on `flutter/24-end-of-lesson`, **merged into `master`** 2026-11-28 (PR #68) |
| 25 | Test results (score, correct / wrong, retry) | Angular `assessment-results` | **built inside 10** (results in the card, approved 2026-11-26) |
| 26 | Points history | Angular `points-history`, `points-card` | **inside 13** (owner, 2026-11-27): the tab «النقاط» of 13 (earned / bonus / spent totals + activity cards, shared `userPoints`); no separate screen |
| 27 | Badge collection and achievement detail | Angular `badges-collection`, `achievement-details-modal` | may be part of 13; reference from the owner `screens/27-badges/reference.webp`; **approved 2026-11-27** (APK 1.0.504), merged into `master`; header as the 13 level page approved 2026-11-30; mock data, placeholders in `BACKLOG.md`; **part of 13 (reached from it)** |
| 28 | Help / tips overlay | Angular `help-tips` | first use of each lesson type; reference from the owner `screens/28-help-overlay/reference.webp` (2026-11-27); **v1 built** on `flutter/28-help-overlay` (2026-11-28, owner: «build it as the reference»): reading lesson 08, dark + light, «؟» in the 02 pause menu; owner's phone check pending; **07 / 10 / 22 / 31 built 2026-12-01** (owner r5) |
| 29 | Profile (name, avatar, level, streak) | owner's references `screens/29-profile/reference-{dark,light}.webp`; plan `screens/29-profile.md` | **approved on the review page 2026-11-30** (real points, flat icons); **v1 built** on `flutter/29-profile-v2` (2026-11-27), opened from the settings; **merged into `master`** 2026-11-28 (PR #70); critic code items still open (BACKLOG) |
| 30 | Onboarding (first start: name, level, goal) | not in Angular; owner's references `screens/30-onboarding/reference-{a-welcome,b-level,c-goal}-{dark,light}.webp` (2026-11-28), branch `flutter/30-onboarding` | **v5 built** on `flutter/30-onboarding` (2026-11-28): no account, `UserProfile` saved on the device, name/avatar to 29 and 11, goal in 23; reference values (STYLE-CONFLICTS O1–O5); **merged into `master`** 2026-11-28 (PR #72) |
| 31 | **Daily practice** (owner, 2026-11-26: «ci siamo dimenticati»): a short daily session mixing what was learnt; the listening quiz of 22 (v5) is one of its exercises | owner's references `screens/31-daily-practice/reference-{a-practice,b-reminder}-{dark,light}.webp` (2026-11-28), branch `flutter/31-daily-practice` | **own screen of the rail item «التدريب»** (owner, 2026-11-27; today it opens 14), with a phone reminder and an in-app popup after 1 day away (details in `DECISIONS.md` / `BACKLOG.md`); also a **practice edition** after several rules; v2 built, **merged into `master`** 2026-11-28 (PR #74), owner's phone test pending |
Not a new screen: unit / course completion celebrations, already inside 03/05.

## Missing screens built from the existing pieces (owner, 2026-12-02)
| Screen | Where | State |
|---|---|---|
| Offline / load error | 07 (video) | approved 2026-12-02 |
| About, sources and credits | 23 → «عن التطبيق» | approved 2026-12-02 (contact / rate rows placeholders) |
| Rate the app | 24 end card, 3rd finished lesson | approved 2026-12-02 (button placeholder) |
| Mistakes review | 31, tile «أخطاء» + part «مراجعة الأخطاء» | approved 2026-12-02 (tests only; listening later) |
| Certificates | rail «الشهادات» | page approved 2026-12-02; certificate = owner's ChatGPT template |
| Placement test | 30 (after the goal, «متوسط / متقدم») | built 2026-12-02, owner's verdict pending |
| Rules glossary «أحكام التجويد» | 08 panel → «كل الأحكام» | built 2026-12-02 (branch `flutter/glossary`), owner's verdict pending |

