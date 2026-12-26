# Backlog: things to do later (Flutter app)

One list of the work left for later, so nothing is forgotten. Add a line here (with date and owner/Claude) whenever
something is postponed; remove it (and log it in `DECISIONS.md`) when it is done. Details live in the linked files.

## Screen 12, daily challenges (approved 2026-11-26)
- [x] **Back gesture not intuitive** (owner, 2026-11-26; **decided 2026-11-30, decision page r2: no button, a small animated arrow shows the swipe the first 2 times**; **built 2026-11-30**, owner to see): today the finger dragged to the right closes 12 (plus Android
      back and the courses icon of the rail). Find a clearer way back, still without a button if possible.
- [ ] **Wire the challenges to real progress** (plan Q3; **2026-11-30**: saved with the day and reset at midnight (E2), practice completed by the daily practice, **lesson completed by any finished lesson, repeats included** (owner, decision page); **still open: recitation → 09**): complete a challenge when the user comes back having done
      its activity (lesson, practice, recitation); reset the path at midnight; save challenges and streak; streak +1
      per day with at least one challenge, 0 after a missed day. Today: mock, in memory, completion by long press.
- [x] Connector between the tiles: **lit only up to the open tile** (as 03/05, as built), decided by the owner 2026-11-27.
- [x] Practice / recitation challenges open screen 14 «coming soon» until screen 09 exists. **Done 2026-12-02 (E5)**: the recitation challenge opens lesson 09 and finishing it completes the challenge.
- [x] Courses icon of the rail tapped inside the learning section goes back to the courses from 05, 06 and 12 too
      (owner 2026-11-28, `flutter/24-29-fixes`).

## App-wide
- [ ] **Is the repository to be private?** (Claude, 2026-12-24; the owner decides): it is public, so texts, voices, pictures and code of the
      videos can be copied from here. Before changing it: check that the cloud sessions still reach it (mode B clones it without login).
- [ ] **Shorter learning paths, to agree with the owner** (owner, 2026-12-24, in the U0.L1 chat: in the app we thought of
      shorter paths to help people, perhaps starting from the noon rather than from the history of the Qur'an; videos go on meanwhile).
      To decide: which lessons make the short path and in which order, whether the history lesson (U0.L1) is optional in it, and
      whether the videos are then made in that order. **Proposal (Claude, 🟡):** two doors on the same 66 lessons: short path = intro →
      noon sakina and tanwin (U5.L2–L7) → ghunna and doubled noon / meem (U3.L10, U5.L1) → meem sakina (U5.L8–L11) → natural
      madd (U6.L1); complete path = the order of the book. Nothing is locked and progress is shared between the two.
      **Owner, 2026-12-24 (coordinator chat), accepted as suggestions 🟡; production: U5 right after U0:** on YouTube all the lessons go up in the order of the book; in the app the
      learner may enter from a short path (doubled noon and meem...), so the videos open on «island 5»: the app must say
      clearly that a **short path** was chosen and what it skips (letters, places, qualities), with a way back to it. Claude's
      proposal: choice at the start (short / complete), a line on the lesson page («المسار المختصر · الدرس ١»: number inside the
      path, never that of the book), a second YouTube playlist with the short path; the app can start the video after the map.
- [x] **YouTube channel of the lessons**: سراج الأحاديث, @siraajalahadith (owner, 2026-12-24; `DECISIONS.md`).
- [ ] **Stale items found at the app review of 2026-12-19**: some items are done in the code but were still open here
      (reminders 2026-11-30, points of most lessons). Before planning, check an item against the code.
- [ ] **Owner's phone check of APK 1.0.903 (2026-12-02)**, to fix:
      1. **Level up = a celebration screen** (gamification): when a new level is reached (13 levels), a full popup / screen must
         appear wherever the learner is (today the level-up animation plays only on the 13 page).
      2. **Flame of consecutive right answers** (streak chip «🔥 n إجابات متتالية» of 10 / 22 / 31): to fix in every lesson of that
         type (owner's screenshots to attach: what exactly is wrong).
      3. **Listening lesson, light theme**: the highlighter of the word being heard must be much more visible. **Built
         2026-12-02** (branch `claude/rateel-glossary-ui-fixes-we0lj6`): owner then: «la parola viene colorata», no marker → the
         recited word itself turns vivid amber (`RateelColors.listenLitLight`) with a soft halo; dark unchanged. Owner's verdict pending.
      4. **Placement test**: ~~after each answer the learner must see whether it was right or wrong~~ — owner corrected
         (2026-12-02): **no right / wrong until the test ends**. Built: `PracticePart.reveal = false` (no feedback bar, no ✓ / ✕
         on the question circles, no sounds; the next question opens after «تأكيد الإجابة»).
      5. **Daily practice (31), listening part, right answer**: the play button and the green badge touch; the same in the
         listening lesson (22) and similar screens. Leave space between them. **Built 2026-12-02**: the explanation line is
         centred with a side inset that stops 3.5u before the play button (`_explainInset`; long lines scale down). Owner's
         verdict pending.
      Item 1: **built 2026-12-02** from the owner's ChatGPT references (`gamification/level_up.dart`), only on the lessons page 06;
      **approved 2026-12-02 (r8)**. Item 2: 10 flame
      **approved 2026-12-02 (r8)**: «نور الاستمرار» = the days streak on 03 (lantern), answers in a row = icon variations of the owner's sheet.
      Also from the session (**bank stream now**, owner 2026-12-02): the bank files in the app hold only single / multiple / true-false questions (649 / 35 / 229);
      the other types (matching 88, tap the verse 23, audio, visual, text input) are dropped by `build_bank.py`: to build the
      new question types of 10, the bank build must keep them first (content stream).
- [x] **Golden 31 depends on the weekday** (fixed 2026-12-02: `PracticeStore.debugToday` = 2026-12-01 in the golden test) (Claude, 2026-12-02): the «today» disc of the week panel moves with the real date, so
      `31-practice` goldens fail on another day. Fix the date in the golden test (PracticeStore.today override).
- [x] **Selector colour in the light theme** (done 2026-12-02, r10 «vai»: copper rim + amber halo, `?selRim=gold` = old; owner's verdict on page r11) (owner 2026-12-02, to try on the phone first, then decide): on the pages with a
      selected tile (27 badges, certificates, …) the light theme's selection rim / glow should have a different colour (today the
      same gold rim as dark). APK with the certificates sent for the check.
- [ ] **Placeholders to fill before the release** (owner, 2026-12-02: «mettili per ora come placeholder»):
      - About page (23 → «عن التطبيق»): row «تواصل معنا» shows «قريبًا» → needs the contact e-mail chosen by the owner;
        row «قيّم التطبيق» shows «قريبًا» → needs the store page link.
      - Rate popup (on the 24 end card of the 3rd finished lesson, once; `core/rate_prompt.dart`): «قيّم التطبيق» only closes
        the card → open the store page (in-app review) when the app is published.
      - Certificates: **done 2026-12-02**: drawn in code after the template (vector) with the app's logo, «تحميل الشهادة» = PDF A4
        300 dpi via the share sheet; check on the phone that saving / printing works; an SVG of the app logo would sharpen it in print.
        Was: the certificate itself is a **placeholder composed in code** (owner 2026-12-02: «i certificati in sé non vanno
        bene, devono essere generati con ChatGPT… saranno stampati in PDF»): template from ChatGPT (prompt R3 in
        `prompts/missing-screens/images.txt`, cream parchment for print), the app writes name / course / date / lessons on it;
        **export as PDF** (print / save / share) needs a PDF + share plugin.
- [x] **From the 2026-12-02 comparison** (owner's r2 «fixes», done 2026-12-02): profile 29 rank «—» until a real leaderboard;
      headphones for the 12 practice challenge and the rail item «التدريب» (raster glyph; **SVG to generate**, prompt in
      `prompts/nav-headphones/`).
- [ ] **Missing screens chosen by the owner (r2, 2026-12-02)**: now = offline states, certificates, about / credits, glossary,
      mistakes review (in 31), placement test, rate popup; later = Quran reader, downloads; no = search. owner 2026-12-02: **Claude builds them from the existing pieces** (prompts in `prompts/missing-screens/` kept as a fallback); **offline state of 07 built** (style sample, verdict pending); 22 / 09 need it only when their audio streams (bundled today); **certificates built** (2026-12-02); **placement test built** (2026-12-02); **rules glossary built** (2026-12-02, branch `flutter/glossary`; audio of the examples later); **mistakes review built** (31, tests only; listening (22) quiz mistakes kept too since 2026-12-02; **still to do: the find-the-word / letter pages of rule lessons**); **about page built** (2026-12-02; contact row needs the owner's e-mail, rate row the store page); missing screens listed in `next-steps/screens.md` (certificates, Quran reader, offline states, about / credits, glossary, …).
- [x] **11 / 27 headers (owner, 2026-11-30): reuse the ribbon and header already in the 13 level page, no new asset** — **done 2026-11-30** (`PageHeader`, `DECISIONS.md`); waiting for the owner's verdict on the review page.
- [x] (done 2026-11-30 with the 13 ribbon, no new asset: `PageHeader`) **New title ribbon, dark + light, one style for 11, 27 and the 13 level page** (owner 2026-11-29; the light theme is merged: on a new branch from `master`; **the level page of 13 already has the correct reference**, the owner says which screens get it). **Not only the ribbon: the whole top part (header) of those screens moves toward the
      13 level page** (owner 2026-11-30: band, title, ornaments and spacing above the content as on the level page):
      1. crop the ribbon from `screens/13-achievements/redesign-d-level-{dark,light}.webp` (and check it against the 11 / 27
         redesigns `redesign-2026-11-28-*`); 2. ChatGPT prompt «recreate exactly, empty band», **vector SVG** (flat shapes +
         gradients, no filters); 3. owner generates; 4. key / clean, shared library `docs/design-assets/` + `ASSETS.md`;
      5. wire it in `LeaderRibbon` (asset per theme), retune the title curve / centre / size on the new band (measure band
         centre vs text centre, as on 13), check 11, 27 and 13 together in both themes; 6. comparison sheets, critic only if
         the owner says yes.
- [ ] **Build the 11 and 27 redesigns** (ChatGPT set of 2026-11-28, dark + light) on a new branch from `master`: layout, rows,
      medals, tabs, side panel as the references; 11 keeps the approved tabs «الأصدقاء / المنطقة» unless the owner chooses the
      redesign's «هذا الأسبوع / هذا الشهر» (ask). Plan first, owner's yes before code.
- [x] **Light theme for the whole app** (owner, 2026-11-28): **done and approved 2026-11-29** on `flutter/light-theme`
  (`LIGHT-THEME.md` §0). Leftovers below.
  - [ ] (owner 2026-11-29) **Flames to redesign**: the streak flames (`icons/flame_gold_*`, 03 chip, 12 capsule, other screens)
    do not fit the style well; new flame art (SVG, prompts to write). Today in light: pale gold disc + yellow flame (variant D).
  - [ ] (owner 2026-11-29) Light variants kept for the future (visual references, `screens/light-theme/owner-choices/`):
    tan panel rims (`?lightRim=tan`), course lock C cream + gold rim + brown padlock (`?courseLock=c`), green padlocks of 05 / 06
    (`?lightLock=green`).
  - [x] (done 2026-11-30 for 11 / 27 / 13 level, `PageHeader`) (owner 2026-11-29) **Title ribbon text as on 27** (curved along the ribbon, centred): standardize it on every screen with
    a ribbon title (11, 13, …).
  - [ ] (owner 2026-11-29) **Splash 01 in light** (Q6): later, not now.
  - [ ] (owner 2026-11-29) **07 arch** still dark green inside in light: fix later (asset L4 or code).
  - [x] (done 2026-11-30) (owner 2026-11-29) **Ribbon of 11 / 27** in light: 13's `ribbon_light.webp` after the merge of 13.
  - [ ] Still dark in light: lock disc of the course cards (L3), side-menu caps hidden (L2), 12's cream trophy glyph barely
    visible on the cream locked tile (brown glyph versions?). **2026-12-01: all three look solved in today's captures; owner asked
    (decision page r5) to close them.** New: the **07 lesson title over the video** uses the light brown ink on the dark video
    (hard to read); proposed cream with shadow in both themes (r5 Q3).
- [ ] **Future direction** (owner, 2026-11-28): after the app is built, (1) an **AI model that recognises the recitation
  automatically** (09), (2) **building the lessons**, the fundamental thing: real content for every lesson type.
- [ ] **Screen 28, help / tips overlay**: **v1 built on `flutter/28-help-overlay`** (2026-11-28, reading lesson 08, dark + light,
      «؟» in the 02 pause menu; `screens/28-help-overlay.md` «Build v1»). Still open: owner's phone check, texts of pages 2–3,
      conflicts H1–H4, critic (ask first). **Pages for 07 / 10 / 22 / 31 built 2026-12-01** (owner r5), texts of pages 2–3 approved (r5); phone check of all of them in the APK. Earlier notes (owner 2026-11-27: future improvement). Reference `screens/28-help-overlay/reference.webp`,
      notes `screens/28-help-overlay.md`. Owner's answers: shown the **first time** each lesson type opens, then remembered
      (saved); reopened by a small **«؟» button**, a third item «؟ كيف تستخدم الدرس» in the **02 pause menu** next to back / restart (owner 2026-11-27); which lesson first: later
      (it serves every lesson type). Fix of the reference: each tip must describe the control it points at.
- [x] **Screen 24, end of lesson** (owner 2026-11-27: kept, full version): built on `flutter/24-end-of-lesson`, **merged into
      `master` 2026-11-28** (PR #68, owner's request).
- [x] Screen 24 only after practice (test 10, listening 22), not after explanations (owner 2026-11-28).
- [ ] Screen 24 leftovers: points are counted per lesson but **not saved** (no total yet: 13 / 26);
      the streak tile reads the mock streak of 12 (always shown, at least 1, owner); light buttons vs the reference
      (`STYLE-CONFLICTS.md` E1–E4, decided at the end of the project with the other conflicts); critic not run (ask the owner).
- [ ] **Screens 15–21, guided lesson** (owner 2026-11-27: future, not now; **2026-12-02: far future**, covered by 07 / 08 / 22 / 10): a mixed lesson, video in sections with other
      activities between them (Angular prototype `guided-lesson`, references `15…21-lezione-guidata-*.webp`); today covered by
      07 + 08 + 10 + 22. Owner's preview on `flutter/15-21-guided-lesson` (APK 1.0.445, from an old `master`, outside the
      process: no plan, verification or critic).
- [ ] **Icon standardisation, whole app** (owner, 2026-11-30, after the flat icons of 13 / 29): one icon style for every screen.
      Today the app mixes several families: line SVG icons of the rail / tabs (`ui/nav/`), small `ui/glyphs/` (lock, star, play,
      check), flat one-colour PNGs (`ui/glyphs/flat/`, new), white icons on magenta (`ui/icons_white/`, 33), gold 3D-ish icons
      (`ui/icons/`, 28: flames, trophies, documents…), and per-screen icon art (13 achievements, 14 glyphs). Plan when the owner says:
      (1) inventory sheet of every icon on its screen, grouped by family; (2) the owner picks the family (likely the flat one-colour
      silhouettes, tinted per theme, for small UI icons; keep illustrated art only for big emblems: medals, course emblems, mosque);
      (3) ChatGPT prompts in batches (PNG, white on transparent, as I1 / I2), cleaned with `flat-icons.py`, into the shared library;
      (4) swap screen by screen, re-capture on the review page.
      **Step 2026-12-20 (owner: «vai procedi»): Material icons of settings (13 rows + about sheet), test 10 (lightbulb, ↻), practice
      (replay) and the startup retry replaced by 15 Codex flat white icons (`assets/ui/icons_white/ui/`, `lib/core/ui_icon.dart`,
      sources `docs/design-assets/icons-codex/`), same family as the stopwatch / headphones.** Still Material: chevrons, +/−, the
      rail's settings gear (`nav_items.dart`), and the profile location pin. Fits with the flames redesign (F1 / F2) and the image weight study.
- [ ] **Course card art (emblem set), poor quality to regenerate** — **1–12 regenerated 2026-11-30** (owner's set `course-art-2026-11-30/course-icons-bevel/`: checkerboard and grainy swooshes gone); **14 / 15 regenerated flat with Codex 2026-12-19 (`n14-codex.webp`, `n15-codex.webp`), item done** (was: 14 / 15 style, 3D, heavier, to match the new 1–12 and 13; **owner 2026-11-30: keep what we have now, maybe generate later** (prompts N13–N15 v2 ready in `prompts/03-courses/images-v2-new-courses.txt`) (owner, 2026-11-30: «quelle con qualità scarse nel backlog»;
      sheet of all 15 on the card green: `docs/design-assets/course-art-new-2026-11-30/emblem-set-15-on-green.jpg`):
      - **checkerboard baked in** (the transparency grid of the source drawn into the image): 01 open book (pages), 12 book with
        crown (pages), 03 speaking head (inside the stroke); visible at the card's 45 % opacity on the bright pages.
      - **fuzzy / checkered green swooshes** under most emblems (01, 02, 03, 06, 07, 08, 10…): grainy edges instead of a clean band.
      - **14 رسم المصحف and 15 حفظ القرآن** (new, 2026-11-30): a different style, full 3D objects with cream fills and a warm glow,
        much heavier than the flat gold line emblems; 13 لام التعريف fits the set (as 02 / 05).
      Fix: one ChatGPT set for all 15 (flat gold glyph + clean emerald / gold swoosh, magenta, one per image), keyed with
      `key-magenta.py`; or at least 01, 03, 12, 14, 15. Prompts to write when the owner says.
- [ ] **Asset standardisation** (owner, 2026-11-26): the references' header assets (mosque, crescent + star, calendar,
      arch, divider) are candidates to regenerate once for the whole app: `ASSET-STYLE-COMPARISON.md`, `ASSETS.md`.
- [ ] **Style conflicts** to decide at the end of the project, one choice for the whole app: `STYLE-CONFLICTS.md`.
- [x] **Do the images slow the app? Image weight study and fix** (**done 2026-12-01**: 58 files shrunk, decoded 83 → 18 MB, `DECISIONS.md`; still to measure on the phone with a profile APK) (owner, 2026-11-30: «tutti questi PNG… fanno rallentare?»). Measured
      2026-11-30: 245 images, 11 MB on disk, all WebP but 2 PNG (file size is fine). The cost is **decoding**: Flutter decodes each
      image at its full size, whatever its size on screen: e.g. the 13 star frames are 1024 px (4 MB of RAM each) but shown at ~100 px;
      all images decoded at full size = ~312 MB, more than the default image cache (100 MB), so screens can re-decode and stutter on
      low-end phones. Fix (same look): decode at display size (`cacheWidth` / `ResizeImage`, today used in few places), resize the
      oversized sources (icons ≤ 256 px, frames ≤ 512 px), `precacheImage` per screen, measure on the phone (DevTools, APK profile build).
      New ChatGPT images (PNG) go through the same pipeline: trimmed, WebP, sized for their use.
- [ ] **Full-screen PNG / WebP backgrounds: weight study** (owner, 2026-11-28, screen 30): screens that use a whole painted
      background (01 splash, 14 coming soon, 30 onboarding dark + light, 1844×853, 30–110 KB each, decoded ≈ 6 MB of RAM
      per image) instead of code decor. Study whether they make the app heavy (APK size, decode time, memory on low-end
      phones, `PERFORMANCE.md`) and decide: keep, resize per screen density, or replace with code / tiles.
- [ ] **Screen 30 values «as the reference»** (STYLE-CONFLICTS O1–O5): review at the end of the project with the other
      conflicts (owner, 2026-11-28).
- [ ] **Mock data** to connect before release (leaderboard, video sections, rail counts, daily challenges):
      `SCREENS.md`, «Screens running on mock data»; data problems in the same file.
- [x] **Performance fix** (`PERFORMANCE.md`, branch `flutter/perf`): done 2026-11-27 (same look). Still to do: frame times
      measured on the owner's phone (APK).
- [x] **Screen 30, onboarding**: built (v5) and **merged into `master` 2026-11-28** (PR #72): no account, first start asks name,
      level and goal, saved on the device.
- [ ] **Accounts and sync** (from 30, later): optional accounts (e.g. Google / Apple) and sync need a server; they also make the
      leaderboard (11) real and keep progress across phones.
      Plan v1 approved 2026-11-28; **v1 built** (`screens/30-onboarding.md`). Light emblem B chosen (2026-11-28). Still open: phone check
      of the keyboard lift, critic v2 (ask first). Daily goal is stored only: use it
      with 12 / 31 (daily practice) when they have real rules; level is stored only: suggest the starting course from it (**owner 2026-11-30, r2: highlight the starting course, intermediate / advanced further on, unlock nothing; later a suggested path**).
- [ ] **Stable signing key** for the APKs, kept outside the repo (owner to supply). **Owner 2026-11-30 (r2): later, before the release**; proposed: key in GitHub Secrets, APK built by GitHub Actions.
- [ ] **Public Angular keystore in `master`** (Claude, 2026-12-01; decision page r7 Q8): `rateel-key.keystore`, `android/rateel-key.keystore`, `android/keystore.properties` (passwords) are in the public repo. Remove them in a PR when the owner says; the key stays in git history, so it must not sign the Flutter app.
- [ ] Critic of screen 08 and final critic of screen 06 (phone only, ask first).
- [ ] Screen 07: YouTube link of `rateel-lezione1-v2.mp4` and the real section times (the app reads `sections` from the lesson JSON since 2026-12-01: only the times are missing).
- [ ] Screen 08: tajweed colours for the ayat (wheel in `DESIGN-SYSTEM.md`), audio example of the rules.
- [x] **Refresh the app screenshots** used as ChatGPT references (`app-references/`): done 2026-11-27 (12, 22, 23, 10 and
      light added; refresh again after each approved screen).
- [x] **Order of the remaining screens**: timeline of `NEXT-SESSION.md` confirmed by the owner (2026-11-26).
- [ ] **Daily practice (screen 31)** (owner, 2026-11-27): an **own screen, opened by the rail item «التدريب»** (today 14 «coming
      soon»); a short daily session mixing what was learnt (the listening quiz of 22 is one exercise). **Reminder, both ways:**
      the daily phone notification of 23 also invites to the practice, and an **in-app popup**: if the practice was not done
      for **1 day**, the popup appears as soon as the user opens any lesson, **skippable** («go to the practice» / «later»,
      which opens the lesson). Still to define: content and look (plan + reference), and whether 12's practice challenges open it.
      References generated by the owner 2026-11-28 on `flutter/31-daily-practice` (library `docs/design-assets/daily-practice/`): plan next, with the owner's go.
- [ ] **Screens still to build**, numbers in `SCREENS.md`: 09 (v2 on `flutter/09-recitation`, PR #78), 13 (merged 2026-11-29), 15–21, 22, and the ones
      added on 2026-11-26 in the agreed order: 24 end of lesson, 25 test results, 26 points history (= tab «النقاط» of 13, owner 2026-11-27),
      27 badges / achievement detail, 28 help overlay, 29 profile, 30 onboarding.

## Owner's phone review of APK 1.0.739 (2026-11-29, screenshots in `screens/owner-review-2026-11-29/`)
**Results of the review page (2026-11-30, https://claude.ai/artifact/TFtHCL7w9mUf1xs7wZ1E99, db `verdicts` / `marks`):**
118 of 150 captures approved / confirmed, 29 to fix, 3 without verdict (03 streak 4 dark + light, 07 video light). Every screen and
state not listed below is **approved** (dark and light), including 13 (all tabs, level pages, level-up), 28, 30 b/c light, 31
(all states), 24, 22, 10 (question, ok, ko, partial), 25 results / fail, 23, 29, 04, 05, 06, 08. To fix, grouped:
- [ ] **Flames** (one job; **2026-11-30 the owner approved 10st / 30c as they are on the review page and put flames «dopo» on the decision page**: no longer a review fix, a later redesign) — prompts F1 (dark) / F2 (light) written 2026-11-30 (`prompts/flames/images-v1.txt`, reference crops beside it); waiting for the owner's SVGs: 03 chip in dark «colour too strong in the outline and the flame»; 30c dark «flame a bit darker, the
      yellow of the logo could work»; 10 streak (dark + light) «change the flame to match the app». Together with the flames
      redesign of the light theme (one proposal, SVG).
- [x] **03 courses dark**: level pill «مستوى مبتدئ» slightly higher (chat). **Done 2026-11-30**: 1u higher.
- [x] **30 onboarding light, avatar selector** (`30a2-light`) — **done 2026-11-30**: ring #EBB248 → #DFA124 as the selected level card, gap 0.8u as dark, warm glow: same colour as the selector of the next page (level cards) and the
      same gap as in the dark theme (suggestions first).
- [x] **02 pause menu (dark + light)** — **done 2026-11-30**: «؟» drawn with the restart glyph's stroke and size. Was: the «?» icon (help, 28) has not the same size and look as the other two icons.
- [x] **07 video, light** — **done 2026-11-30**: «تخطي» and the round button cream with warm gold rim and dark ink (as the lesson bar), arch recoloured cream / gold-brown in light. Was: the buttons do not match the theme (`07-light`); the «video not available» state must match the
      light theme (`07n-light`, whole panel).
- [x] **13 card detail sheet, light** (`13d-light`) — **done 2026-11-30**: light arch panel, brown ink, light locked medal, no underline: must match the light theme (whole sheet).
- [x] **Closed 2026-11-30** (owner, decision page: the streak capsule is fine as it is). **12 daily challenges, light**: bottom selector in light colours (chat). **Question to the owner (2026-11-30)**: which element? `12d-light` (same bottom part) was approved after this note; nothing changed yet.
- [ ] **14 coming soon, light** (future; owner approved `14-light` as it is, 2026-11-30): the dark green panel on the right could be brown.
- [x] **Done 2026-11-30**: label gap 0.8u → 1.6u for every label of the answer details. **25 answer details: the label «الشرح:» is too close to the explanation box below it** (owner, 2026-11-30): more space
      between the label and the box (check «إجابتك:» / «الإجابة الصحيحة:» too), at the next layout pass of 25.
- [x] **25 answer details (dark + light)** — **done 2026-11-30**: arrows beside the card (‹ next, › previous) and swipe (left = next). Was: add a **swipe gesture and arrows** to move between the questions.
- [x] **Done 2026-11-30 (`PageHeader`), re-captured, verdicts reset.** **11 leaderboard (all tabs) and 27 badges (all states, celebration included), dark + light**: marked to fix without notes;
      **confirmed by the owner (2026-11-30): the whole top part (header + ribbon) as the 13 level page** (App-wide items above);
      that is the only reason they are not approved.
- [x] Without verdict at first: owner then **approved 03 with a 4-day streak** (dark + light) and marked **07 video light to fix** (2026-11-30).

- [x] (duplicate of the `30a2-light` fix, done 2026-11-30) **30 onboarding, light: avatar selector not clear** (`30-onboarding-light-avatars.jpg`): the selected avatar barely stands
      out (pale gold glow on gold discs). Owner's idea: a **brown ring with a gap** between the ring and the avatar, as the light
      theme. **Show the owner a few suggestions first** (e.g. brown ring + gap; brown ring + small check badge; lifted avatar
      with a gold ring), then build the chosen one.
- [x] (merged into the **Flames** item above, prompts F1 / F2) **Streak flame in the dark theme** (03 chip, 12 capsule): change its colour, or change the icons; **to study**, together
      with the flames redesign of the light theme (App-wide leftovers), one proposal for both themes.
- [x] (duplicate, done 2026-11-30: 1u higher) **03 courses: the level pill «مستوى مبتدئ»** (with its outline) **slightly higher** on the card, so it sits well on
      the card (`03-courses-dark.jpg`, card of the course in progress).
- [x] **Closed 2026-11-30** (owner: capsule fine). **12 daily challenges, light: the selector at the bottom** (the week / day selector of the streak capsule) in colours that
      match the rest of the light theme (today dark-theme colours).
- [x] **Visual review page for the owner** (owner's request; **built 2026-11-29**: https://claude.ai/artifact/TFtHCL7w9mUf1xs7wZ1E99, 29 screens × dark/light from `tools/flutter-review/capture-review.js`; the owner's marks are in its db collections `marks` (shot, kind, x/y/w/h 0–1, note) and `verdicts` (shot → ok / fix); read them with the artifact data tool, re-capture and republish after fixes): one artifact with every screen captured (dark + light, phone
      size, from the web build with the review links), where the owner circles / boxes what to change and writes a note;
      Claude reads the marks back and fixes. Makes the full check of step 1 of `NEXT-SESSION.md` fast. Owner said yes (2026-11-29): the captures must look
      exactly like the phone APK (see `LESSONS-LEARNED.md`).
- [x] **Screen-size check of the whole app** (owner, 2026-11-29; **done 2026-12-01**: phones fine, tablets get the phone frame (owner r6), 14 fixed on 16:9; `DECISIONS.md`): every screen on several screen sizes and ratios (small and
      large phones, 16:9 to 21:9, tablets 4:3, text size 90–110%), dark + light; list what overflows, is cut or badly scaled, and
      fix it. Captures for the owner as in the visual review page.
- [x] **Review captures at the phone's real resolution** (2026-11-29; **done 2026-11-30**, page v2): the first review page used 2000×900; the owner's phone gives
      2400×1080 (DPR 2.625, 80 px cut-out). Same layout, so the owner's marks (stored as 0–1 fractions) stay valid; re-capture at
      2400×1080 with `capture-review.js` at the next republish, **not while the owner is reviewing**.
- [ ] **Golden tests** (owner, 2026-11-29, plan; **27 goldens 2026-12-01**: 03 / 14 / 31 / 11 / 13 / 23 / 27 / 29 / 12, phone dark + light, tablet dark; still to add: lessons 07 / 08 / 10 / 22 (content loads unevenly in the test binding: load the JSON before pumping), 30, 24): (1) the **screen-size check**: golden images of every screen on several sizes
      (small / large phones, 21:9, tablets 4:3, text 90–110%), dark + light, with the app's real fonts and images loaded and
      plugins (audio, video, shared_preferences) faked; (2) a **golden per approved screen**, so a later change that alters an
      approved screen fails `flutter test` before the APK goes to the owner. Goldens run on the host renderer, not the phone.
- [ ] **Screenshots from the APK itself before release** (owner, 2026-11-29, plan): `integration_test` with
      `binding.takeScreenshot` on a real phone, run by the owner on his PC with the phone on USB (Claude prepares the test and one
      command), or on Firebase Test Lab (real devices; needs a Google Cloud account). Final check before the release.
- [x] **Done 2026-12-02** (66 book lessons as units: reading + questions, `docs/content/CURRICULUM-MAP.md`; the video lessons and the bank approvals stay open). Was: **Wire the real data already created on the content branches** (owner): lessons / curriculum from
      `content/curriculum-production-20261126` and `lesson-production` (owner to confirm which data and which branch) into the
      app's data instead of the mock lessons (22, 09, 08, 07 sections, 10).

## Screen 31, daily practice (plan 2026-11-28)
- [ ] **Session size variable** (owner, 2026-11-28, Q4): v1 is fixed (3 listening + 4 rule questions + 2 ayat, about 5 min);
      later the number and kind of exercises follow the user's progress and use of the app (and the daily goal of 30).
- [x] **Notifications built 2026-11-30** (r3: two a day, `reminders.dart`; owner's phone check and texts pending). Was: **One branch for all the notifications** (owner, 2026-11-28, Q8): daily reminder of 23, practice reminder of 31, 12's
      challenges; notifications package, Android permission, time from 23.
- [x] **Light side rail** (owner, 2026-11-28; **done 2026-11-29** with the light theme of the whole app, PR #84): when the theme is light the side rail (04) must become light too (31-A light
      reference: cream tiles, brown icons, gold active disc); today it stays dark on every screen.
- [x] **Rail count bubbles (owner 2026-11-30, r2): remove the mock counts, keep only real ones** — done 2026-11-30 (practice of today, earned badges).
- [ ] Rail redesign with the owner's white icons, headphones for «التدريب», no count bubbles (31 reference; owner
      2026-11-28 Q2: rail 04 kept for now).
- [ ] **Light background A1** of 31 (light version of the 14 background): today the light theme uses the light background of
      30 (`splash/background_light.webp`, other arc); prompt in `prompts/31-daily-practice/images-v1.txt`, owner to decide.
- [ ] 31 critic not run (ask the owner); phone check of the popup and of the session (APK).

## Screen 09, recitation practice (v1 2026-11-28, `flutter/09-recitation`)
- [ ] Owner's phone test of v1 (microphone permission, recording quality, replay, compare) and confirmation of the proposals
      Q1–Q10 (`screens/09-recitation.md`).
- [ ] **Automatic evaluation** of the recitation (owner's question Q4, v1 = no): study an on-device or server recogniser for
      Quranic recitation (word recognition, tajweed hints); until then the student compares with the reciter.
- [ ] **Real recitation data** for the practice lessons (today only `practical-lesson-1` = سورة الناس 1–6, mock from 22); the
      pronunciation lessons (مخارج الحروف…) still open the placeholder lesson.
- [x] Reciter of the settings (23) for the reciter card (today Husary only, bundled), with the streaming of 22. **Done 2026-12-19** (`core/reciter_audio.dart`, see «Reciter» below).
- [ ] ~~Points of 09 (+10 per ayah) not saved (with 13 / 26)~~ **points done 2026-12-19** (shared ledger, full the first time, review bonus after, as 22); recordings are not kept after the lesson (privacy: decide if they
      should be saved, e.g. to hear progress).
- [ ] Challenges of 12 «practice / recitation» can open 09 now (they open 14 until now).
- [ ] Conflicts 09-1…09-5 (`STYLE-CONFLICTS.md`) at the end of the project.

## Screen 10/10b, test lesson (approved 2026-11-26)
- [x] **Long press completes** a course / unit / lesson at once: **review builds only** since 2026-11-30 (E3, `RATEEL_REVIEW`;
      `build-apk.sh --store` builds without it). Was: review aid for testing (owner 2026-11-26: fine for
      now, **remove before release**): `courses_screen.dart` (onLongPress ≈ l. 384), `units_screen.dart` (≈ l. 452),
      `lessons_screen.dart` (≈ l. 442), and the same on the challenges of 12.
- [x] **Test sounds to improve**: done 2026-11-27, owner picked **C8 plinkfx checkpoint** (correct) and **P7 plinkfx
      level-complete** (passed) from `docs/design-assets/test-lesson/sounds/sampler-2026-11-27.mp4`.
- [ ] **End-of-test popup** (score, points, pass/fail, countdown) removed from 10 (owner: the results show the same);
      designs A/B in `screens/10-test-lesson/end-popup-variants-v6.jpg` if it comes back.
- [ ] Lightbulb (recommendations) and ↻ (not passed) are still Material icons in the lesson gold: drawn ones if wanted.
- [ ] Star coins emerald and mint (`ui/test/star_coin_{emerald,mint}.webp`) in the library, not used yet.

## Screen 23, settings (approved 2026-11-26)
- [x] (**done 2026-11-30**, `core/reminders.dart`, ticked 2026-12-19 at the app review) **Daily reminder**: today only stored; wire the real notification with screen 12 (owner, 2026-11-26):
      notifications package, Android permission, the time chosen in settings.
- [x] **Reciter**: today only stored; use it for the audio of the listening lessons (22) and the rules' audio
      examples (08). **Done 2026-12-19** for 22, 09 and the listening part of 31: quran.com audio **and word times** per
      reciter (المنشاوي 9 murattal, عبد الباسط 2 murattal, العفاسي 7), cached in the app's folder, held-ghunna dots moved
      proportionally; Husary stays bundled; offline / web → bundled Husary. 08 has no audio examples yet (separate item). The 4 names (الحصري، المنشاوي، عبد الباسط، العفاسي) are OK **for now** (owner).
- [x] **Light theme** changes only lesson 08 (owner OK for now; **done 2026-11-29**: every screen has its light theme, PR #84): every other screen follows it once its light design
      exists.
- [x] **Text size** 90–110%: course cards and screen 14 scale too since 2026-11-30 (E4; card texts keep their number of lines,
      `LinesKeptText`). Was: course cards and screen 14 do not scale; every new screen must be checked at 110%
      (`?textScale=1.1`) and opt out the same way if a fixed art layout breaks.
- [x] **Reset progress** clears the saved progress too: done 2026-11-27 (`flutter/saved-progress`, `ProgressStore.clear`).
- [x] **Saved progress**: done 2026-11-30 (E2): points + ledger, badges, daily challenges with their day (new path at midnight)
      in `ProgressStore`; the streak was already saved by `PracticeStore`. A new learner starts from 0 (owner); `?demo=1` = old mock.
- [ ] **Critic of 23**: the owner launches it himself when he wants.
- [ ] Side rail with 7 items scrolls: check on small / tall phones that the gear is easy to find.

## Screen 22, listening lesson (approved 2026-11-27)
- [x] **Headphones asset H1**: done 2026-11-27 (owner's H1 v2 in the 22 header, `ASSETS.md`).
- [x] **Audio for the release** (owner, Q1): stream the ayat from everyayah.com (or another host) with the **reciter of
      the settings** (23), cached; the word times per reciter come with the data (today: Husary only, times by hand).
      **Done 2026-12-19** with quran.com instead of everyayah: it gives each reciter's word times too (`core/reciter_audio.dart`).
- [ ] **«Tap the word where you heard the ghunna»** question type (owner, Q4: later).
- [ ] **Real listening lessons** in the data (today one mock lesson, سورة الكوثر, in the unit «النون المشددة»).
- [ ] **Word light as a user setting** (owner, 2026-11-26): glowing letters (default) or the light box around the word
      (`listenWordLight`, `?wordLight=box`; look in `screens/22-listening-lesson/word-light-variants.jpg`); add the switch
      to the settings (23).
- [ ] **Loudness normalisation of the recitations** (owner, 2026-11-26: later, to hear first): same level for every
      ayah, fuller on phone speakers; today the Husary files are bundled as downloaded.
- [x] Guided voice for the listening lessons (Gemini 3.1 TTS, Orus, calm style): done 2026-11-26 (DECISIONS).
- [ ] **Rotate the API keys pasted in the chat** on 2026-11-26 (Gemini, YouTube, Plainsight): owner. The narration
      script reads `GEMINI_API_KEY` from the environment; no key is stored in the repo.
- [ ] Points (+10) are counted in the lesson only: show them at the end of the lesson (screen 24) and save them.
- [ ] **Listening quiz** (owner, 2026-11-26): the first version of 22 (listen, then «what did you hear in the word X?»)
      stays on the branch as the lesson «اختبار الاستماع»; later it becomes part of the **practice after several rules**,
      of the **daily practice** (screen 31) and possibly a question type of the tests (10).
- [ ] Rule lessons for the other rules (qalqala, madd, ikhfa, …) with their wheel colours: data only (the page reads
      `rule.colour`).

## Screen 01, splash (merged into `master` 2026-11-26)
- [x] Owner review on a physical phone, including the native launch handoff: **OK** (owner, 2026-11-27).
- [x] **Longer splash, heartbeat** (done 2026-12-02, r10 «vai»: two glow + scale beats in a 2 s cycle, bar 1.8 + 0.2 s, fade 0.45 s; owner's verdict on page r11) (owner, 2026-11-27, future): today it is a little fast. Let the «رتل» logo light up
      (glow pulse) **at least twice**, like a heartbeat, before the fade into the courses, so the start feels calm and
      deliberate. Motion only (`lib/splash/startup_screen.dart`, `_glow`), same look.
- [ ] Small differences from `01-avvio.webp` seen at the merge check (Claude, 2026-11-26): the gold divider is
      wider than the reference (x ≈ 660–1180 vs 693–1150); the status reads «جارٍ» with tanween, the reference «جار».
      Owner to decide whether to align them. The critic was not run on screen 01.

## Screen 27, badges (approved 2026-11-27, merged into `master`; **still has placeholders**)
Placeholders to replace before release:
- [ ] **Mock data**: **progress is now real and saved (2026-11-30, `progress_rewards.dart`); M07 right ghunna answers and M10 repeated lessons wired 2026-12-01; **M09 recordings measured 2026-12-02** (`countRecording`, one per take saved in 09); was: still to measure: M09 recordings (09)**; the list and its requirements are still Claude's. Was: the 12 badges, their requirements, rewards and progress (4 earned, M05 34/50…) are invented (`lib/badges/badge_data.dart`) and live in memory only. Wire them to real progress (lessons, units, tests, streak, recordings): set `badgeEarned.value = id` when a requirement is reached; save progress; M09 needs screen 09 (recordings).
- [x] **Rewards** are added to the points when a badge is earned (2026-11-30, E2); «5K» and «1K» became 500 (owner).
- [x] **Rail count bubble** of «الإنجازات» = number of earned badges, no bubble at 0 (2026-11-30, E1).
- [x] **Celebration sound** of 27: keeps `Sounds.passed`, now P7 plinkfx level-complete (owner, 2026-11-27, with the test sounds).
- [x] **Review aids** only in review builds (2026-11-30, E3): `?earn=`, `?medals=`, `?section=` and every other review link.
- [ ] **Unused kit** in the library: `blank_olive`, `blank_gold`, `l1` (locked medal) are spare.
- [x] Phone checks at text size 110% (`?textScale=1.1`): the detail panel text fits (2026-11-30, E4 check).
- [x] (**done 2026-12-19**: tiers bronze / silver / gold / platinum / diamond as the old Angular app, each with its own metal and shape, Codex) **More variety between the badges** (owner, 2026-11-27): today every medal is the same rosette with a different icon. Generate **other badges in other styles** (other shapes, metals, ribbons, frames), so that the user is curious to see what the next ones look like and wants to earn them. Needs: a plan of the style families (e.g. by level or theme), ChatGPT prompts (pasted in the chat, with the app screenshots and the current medals as style references), the progress-fill kit (empty medal + filled one + padlock) for each style, and a choice of which badge gets which style.

## Screen 29, profile (v1 on `flutter/29-profile-v2`, 2026-11-27; merged into `master` 2026-11-28, PR #70)
- [x] **Done 2026-11-30** (owner's PNGs, `assets/ui/glyphs/flat/`, all gold). **Stat icons do not match** (owner, 2026-11-30): today a flat star, an outline book, a 3D rosette and a 3D flame. One family of
      four single-colour glyphs (star, book, rosette, flame) as the reference: prompt **I2** in `prompts/icons-points-profile/images-v1.txt`;
      waiting for the owner's SVGs, then wire them in `_Tile._glyph` (gold dark, gold / brown light).
- [x] **Quran on the wooden stand** and glyphs (A1–A7, ring): owner's assets wired 2026-11-28 (`ASSETS.md`).
- [ ] **Code items of critic v1** (`screens/29-profile/critic-v1.md`) not solved by the assets: radii, phone width, dividers,
      pill text, light-theme header arch and shadows, conflicts with tokens (owner to decide). Waiting for the owner's go.
- [ ] **Mock data**: name, avatar, city, points, lessons, rank (leaderboard user), streak (12), starting level «مبتدئ»
      (30 onboarding). Wire to the saved profile (30) and real progress; points and level with 13.
- [x] Light theme of the side rail (done 2026-11-29, PR #84).
- [x] Edit name / avatar: **already built 2026-11-28** (tap on the identity card opens step A of 30 prefilled); confirmed by the owner 2026-11-30 (r2).
- [ ] Critic of 29 (phone only, ask the owner first).

## Screen 13, achievements (redesign v2 **merged into `master` 2026-11-29** with the light theme; owner's phone verdict pending)
Built in session https://claude.ai/code/session_017kS8iV5j47ogdjc7VLvvLQ on branch `claude/flutter-13-achievements-xa7myj` (not merged). Hand-off and prompt to resume: `NEXT-SESSION.md`.

**Owner, 2026-11-27: 13 and 27 are different screens.** 13 is the achievements page with the **levels** (points, level, progress bar, tabs الإنجازات / الأوسمة / النقاط / المجموعة, achievement cards; reference `13-traguardi`, copy in `screens/27-badges/ref-13-traguardi.png`). **27 (badges) is reached from 13** (tab «الأوسمة»). Until 13 exists, the rail item «الإنجازات» opens 27 directly; when 13 is built, the rail opens 13 and 27 opens from its «الأوسمة» tab.
- [ ] Screen 13: **v1 built 2026-11-27**, owner review and critic (phone 915×412, ask first) pending. Card emblems C1–C5 **done 2026-12-20** (Codex, background-free icons: book+seedling, Quran on rehal, sealed Quran, trophy, book+crown; `docs/design-assets/achievements-codex/i1–i5`). Open: tier-tinted frame prompts after C1, level page row emblems/descriptions (units have no description or letter in the data), unit rows do not open the unit yet, reward of a level and points are mock. Earlier note: plan v1 written 2026-11-27 (`screens/13-achievements.md`, 11 questions waiting for the owner; assets P1, P2, C1–C5 to be generated: `prompts/13-achievements/`).
- [x] Rail item «الإنجازات» opens 13; 27 opens from the tab «الأوسمة» (done 2026-11-27). Still to do: the rail count bubble (5) = earned achievements.
- [x] **Done 2026-11-30** (owner's PNG `glyphs/flat/coin_star.webp`, `_CoinsPainter` removed). **Points tab icon** (owner, 2026-11-30): the drawn coin stack (`_CoinsPainter`) is a black blob on the selected gold tab, «you cannot
      tell it is points». New single-colour glyph (coin with a star, same style as the other tab icons): prompt **I1** in
      `prompts/icons-points-profile/images-v1.txt`; waiting for the owner's SVG, then replace `_CoinsPainter` in `_TabBar`.
- [ ] Share button of the achievement detail (Angular `achievement-details-modal`): needs a share plugin, not in the first version of 13.
- [ ] **Screen 13 redesign** (owner 2026-11-28): build on the references `screens/13-achievements/redesign-*-{dark,light}.webp`
      (plan §11 of `13-achievements.md`), dark + light, app's visual language, ChatGPT skeleton only.
- [ ] **Many emblems of different natures** (owner 2026-11-28): generate a large, varied set of achievement / badge emblems
      (not only C1–C5) so the app feels alive; prompts in the chat when we start it. Today 13 uses the medals of 27.
- [ ] Style conflicts of the 13 redesign: rarity pills colours (blue «نادر», purple «ملحمي», gold «أسطوري») and the red «-20»
      of the points tab have no token: owner decides (`STYLE-CONFLICTS.md`).
- [ ] **11 and 27 redesigned by ChatGPT** (2026-11-28, `redesign-2026-11-28-{dark,light}.webp`): use them for the light theme of
      the whole app (`flutter/light-theme`); 11 shows «هذا الأسبوع / هذا الشهر» instead of the approved «الأصدقاء / المنطقة».
- [x] **Screen 13 redesign v2 built** (2026-11-28, dark + light, `DECISIONS.md`); owner review, critic (ask first) and APK pending.
- [ ] Screen 13 redesign leftovers: **gift icon** for «المكافآت» / daily bonus (`redesign-b`, today the trophy; ChatGPT prompt when
      we do the emblems); **light ribbon** for the level page title (the dark ribbon asset is used in the light theme too);
      the **detail sheet** of a card and screen **27** (opened from «الأوسمة») are still dark only; the side rail is light since PR #84; 13's light parts still to check against the app's light (NEXT-SESSION).
- [x] **Screen 13 assets from critic v1**: A1–A6 received and wired 2026-11-29 (A7, A8 optional, not generated). Earlier note (owner generates them; prompts `prompts/13-achievements/images-v2.txt`): A1 gift, A2 coin
      stack, A3 clipboard with check, A4 light ribbon, A5 light locked medal, A6 star frame dark + light, A7 arch (optional),
      A8 header mosque (optional). Then wire them (`ASSETS.md`) and re-run the critic (ask first).
- [ ] Critic v1 of 13, still open: light side rail (high, `flutter/light-theme` or before if the owner asks); hard-coded colours
      (rarity pills, #F4EAD0, #8E9A55, shadows) to move into `RateelColors`; type scale of the app (conflict 4).
- [ ] Critic v2 of 13 (7.4), still open: level page row frames with eight points as `redesign-d` (asset A9, prompt in
      `critic-redesign-v2.md`, only if the owner wants it), brown outline of the light row icons, low items of the report;
      optional A7 arch, A8 mosque, darker A5.
- [ ] (owner 2026-11-29: mosque and ribbon fine for now; A9 star done) **Screen 13 asset A8** (header mosque dark + light, one minaret + onion dome on a thin platform): prompt in
      `critic-redesign-v3.md`; then place it on the bar (platform bottom 19.8u) and remove the stop-gap. Optional A9 (8-point row
      frame), A10 / A11 (tile arch as art), bar glass rims (critic v3 point 1).
- [x] **Decided 2026-11-30 (r2): keep the green.** Was: **Decide later (owner 2026-11-29): «earned» = green** on 13 (cards, tiles, green tab of the dark cards): keep it or change it.
- [ ] Screen 13: wire the regenerated SVG emblems for the points tab (activity P15–P18, totals P12–P14) when the owner sends them.
- [ ] Points: one shared ledger (`userPoints`, `pointsLedger`): **13, the tests (10), listening (22), practice (31), challenges (12)
      and badge rewards (27) use it and it is saved (2026-11-30, E2)**; **the profile (29) reads it since 2026-11-30** (points and lessons done;
      rank still the mock leaderboard's); the leaderboard (11) stays mock until a server exists (owner, decision page). Full points only
      the first time a lesson is finished, then +5 (review); video / reading +5 the first time, no end card (owner 2026-11-30).
- [ ] **26 points history lives in 13** (owner, 2026-11-27): the tab «النقاط» (v1 on `claude/flutter-13-achievements-xa7myj`, mock
      ledger) is screen 26; save the points with `ProgressStore` when real points exist.

## Lesson content (`docs/content/`, branch of the content review)
- [ ] **Bank approvals → app** (2026-12-01; since 2026-12-02 the drafts are shown in every build at the owner's word, so once approvals exist decide whether the store build goes back to approved only): read the approval page (`verdicts`), write `docs/content/approvals.json`, re-run
      `build_bank.py --assets`, regenerate the page's `questions.json`. **Store builds**: `bankTestLesson` shows the bank lesson only in
      review builds today; once a course has enough approved questions (≥ 10), show it in the store build too (an index of approved counts
      per course written by the converter, read at startup). Questions marked «da correggere»: rewrite them in their source batch.
- [ ] **AI video subscription (Higgsfield), owner's idea 2026-12-01**: produce the lessons and the stories in the 7 unlimited days.
      Facts (Dec 2026, Higgsfield blog / pricing): a paid Plus, Max or Ultra plan gives **7 days of unlimited generation**
      (new users also get 1 free unlimited day), models include Kling 3.0 (720p), Seedance 2.0, Wan 2.7, Nano Banana 2; **web app
      only** (no MCP / CLI: every generation is a manual click), standard (slower) queue, short clips. Need: ≈ 45 lesson videos of
      ~4 min (≈ 180 min) and 20 stories × 60 s (≈ 150–200 clips). Claude's advice: in 7 days the generation fits — every lesson
      image (≈ 600) and every story clip, plus a few illustrative shots per lesson — but only if **everything is ready before
      subscribing**: story scripts with checked sources, lesson scripts, shot lists, one prompt per shot, reference images, voice
      chosen. Lessons stay voice + exact Arabic text + animated images (AI video gets Arabic text wrong and draws faces). Owner to
      decide; prep work in a `lesson-production` session.
- [ ] **Lesson videos** (owner, 2026-11-30: «dobbiamo arrivare a fare i video ad un certo punto»): the real lesson videos (07) are the
      goal the app work leads to; keep the remaining app items short and plan the video production (`lesson-production`) next to the
      content bank. **Owner 2026-11-30 (r2): in parallel, a separate session on `lesson-production`.**
- [x] **Check the content against the book PDFs** «التجويد المصور» page by page (Claude, 2026-11-27): transcribe each
      chapter into `docs/content/sources/musawwar/` and compare. **Done: all 22 chapters (2026-11-27).** PDFs download with `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`
      (ids in `lesson-production:docs/production/LESSONS-TRACKER.md`).
- [ ] Rewrite or drop the weak "app policy" questions and expand the 3-line narrations 58–70 into full lesson scripts
      (`REVIEW-2026-11-27.md`, «Still open»).
- [x] Optional tashil/ibdal (آلذكرين، آلآن، آلله) written from the book ch. 19 (pool 99, 2026-11-27); الاسم is in ch. 15 p. 471.

## Screens page round 10 leftovers (owner «vai» 2026-12-02, no answers saved → Claude's picks)
- [ ] 22 «word light» switch in 23 (later).
- [ ] 14 brown panel in light (later).
- [ ] Rail headphones as SVG, prompt N1 (later).
- [ ] Placeholders: contact e-mail, store link (owner's data; see «Placeholders to fill before the release»).
- [x] 13 gift icon: already done (r10 Q4, no change).

## Book lessons in the app (2026-12-02)
- [ ] Book reading cards are the narration only: the Quranic examples of `compare` / `listen` steps (ayat, word marks, audio) are not
      shown yet (they need the Amiri Quran cards of 22 / 25 and the verse audio).
- [ ] The video lessons (07) of each book topic, when the videos are hosted: add `book-video-<topic>` first in each unit.
- [ ] Course 0 «أساسيات التجويد» keeps its 4 Angular units (mock content) before the 5 book units: the owner decides whether they go.
- [ ] Courses «لام التعريف» (data 12) has no book topic: stays «قريبًا».

## Lesson videos (style decided 2026-12-21, `docs/design/LESSON-STYLE.md`)
- [ ] Owner: who records the recited parts (al-Ḥuṣarī or the teacher); waqf sukūn on «ٱلرَّحِيمْ» in the four ways; passive quizzes in the video.
- [ ] U0.L4: real recitation and explanation voice over the whole prototype (only the four ways scene has a draft voice).
- [ ] U0.L4: larger generated book close-up for the opening push-in if soft pixels show on a big screen.
- [ ] Storyboard and produce the other lessons in this style (one lesson at a time, owner's yes on each storyboard).
- [ ] Decide the explanation voice (Orus / Hamed / human) for the new style.
- [ ] U0.L2 / U0.L3: owner's answers on the storyboard page (db `answers/sb1`), then 2–3 Codex samples (ḥalaqa wide with the student, lawḥ close-up, mosque with three people), then the batch.
- [ ] U0.L2 / U0.L3: recordings needed (teacher's demonstrations of the mistakes, three speeds of 1:2, teacher + student repetition) per the owner's answers.
- [ ] Anime lessons: choose the video generator (owner's answer v1 on the storyboard page) and set it up (API key via the environment's secrets, or owner's web generation).
- [ ] Anime lessons: character sheets (student, teacher, father) with Codex, 2–3 samples first; then key frames of U0.L2 / U0.L3.
- [ ] U0.L2 anime v1: owner's review; then real ḥadr recording (teacher) instead of the as-Sudais placeholder, and the teacher's voice if he explains instead of the narrator.
- [x] U0.L2: per-word timings of the recitations from real segments (v2, 2026-12-21: quran.com word segments).
- [ ] U0.L2 anime v2: owner's review of the motion (pose swaps, particles, whip pans) and of the Arabic text.
- [ ] Lesson videos: more pose variants per shot (3–4 frames instead of 2) where the owner wants smoother limited animation; shot 03 (pointing hand) and 04 (profile) have none (Codex changed the tablet / head position).
- [ ] U0.L3 episode: same pipeline once U0.L2 is approved (needs the teacher's recording of the فَكَثَّرَكُمْ mistake as a demonstration, or the scene stays silent).
- [x] U6.L1 anime: images, animation and episode v1 (2026-12-23).
- [ ] U6.L1 anime v1: owner's review; critic if they say yes; final yāʾ is dotless (Madinah muṣḥaf form of KFGQPC Hafs): owner to say if learners should see the two dots.
- [x] U5.L6 «الإِقْلَابُ» all-morph v1: owner's review (2026-12-23, style kept).
- [x] U5.L6 v2 sample: owner's review (2026-12-23, world kept, letters to be flat).
- [ ] U5.L6 v3: owner's ok on the s01-s05 sample, then s06-s15 with the same method (narration already recorded for the renamed steps); then update `docs/design/LESSON-STYLE.md` with the morph rules.
- [x] (2026-12-23, `v5-painted/`) U5.L6 video A: more fluid closing of the shell (valve turning on its hinge instead of a drop morph).
- [x] U5.L6 video B: story images in the mixed style, for the owner's ok before any video (2026-12-23).
- [ ] U5.L6: owner chooses between video A (painted world) and video B (flat, anime light), then s06-s15 in the chosen world.
- [ ] U5.L6 s06-s15 and every other lesson: choose recitation excerpts with the rule «about 2 seconds or 2 words more, to the end of a phrase», voice only, the text on screen does not change (owner, 2026-12-23).
- [ ] U5.L6: if the owner wants, replace the elements drawn in code (boat, sea, garden, lanterns, shell) with ChatGPT images.
- [ ] Rename «الْقَلْب» to «الإِقْلَاب» in the app's lesson data and the other lesson scripts too (owner's decision 2026-12-23).
- [ ] Apply the U6.L1 motion pipeline (pose drawings + RIFE) and the word timing to U0.L2 and the next episodes.
- [ ] U0.L2 v2: remove the grey highlighter box behind words on paper (visible on the lawḥ).
- [ ] U5.L6: after the owner confirms the focus/shell sample, render the whole video B with `episode-u5l6/v5-focus/`; the hinge closing is in video A too (done).
- [ ] `docs/design/LESSON-STYLE.md`: add the rule «movement tells the lesson» (word heard / thing seen table before animating), selective focus and motion trails, once the owner confirms U5.L6 video B.
- [ ] Screen 07: quiz stops in the video (rule in DECISIONS 2026-12-23, «Quizzes: never blocking»): `ask` / `resume` times and the rectangles of the answers per quiz in the lesson data, one still per quiz exported from our render, countdown that resumes by itself.
- [ ] Screen 07: the tap layer and the pause veil already lie **in front of** the YouTube player, which YouTube's required minimum functionality forbids ("You must not display overlays, frames, or other visual elements in front of any part of a YouTube embedded player"): decide before release (controls beside the player, or own hosting).
- [ ] Remove «!» from the on-screen Arabic texts of the lesson data (e.g. `title` of the summary steps «أَحْسَنْتَ! أَتْمَمْتَ الدَّرْسَ») and check the app strings (owner 2026-12-23).
- [ ] U5.L6: the fixes of 2026-12-23 are in video B only; carry them to A if the owner wants A too (`check_gaps.py` works for both).
- [ ] Lessons (look B confirmed 2026-12-23): owner to approve `lessons/PLACES.md` and to choose the next lesson; covers and trailer in the painted look A.
- [ ] Lessons: decide with the owner where the 65 new videos are kept (about 3 GB, not in git): YouTube unlisted, Drive or other.
- [ ] Lessons, wave 1 (U5.L1-L5, U5.L7): stories and stills to the owner on one page, then the videos of the approved ones (`lessons/AGENTS-PLAN.md`).
- [x] Lessons: Google monthly spending cap raised by the owner (2026-12-24).
- [ ] Lessons, voice in one request: U0.L1, U5.L4, U5.L5, then U5.L1, L2, L3, L7 again with one voice.
- [x] Lessons: the map of islands in front of every lesson (3-4 s), as a piece of the engine. (`lessons/engine/opening.py`, 2026-12-24)
- [ ] Lessons, limits of the engine met in wave 1: a `Track` whose key goes from one changing track to another draws the old text; the arc of `verse` is a V for joined letters; a custom place needs `kind`; slow drift moves objects off their marks; `L.behind` stands in front of the shaykh; `Tx` cannot move; `L.ghunna` is straight and not seen by check_gaps; «،» drawn as a rosette; stars behind words; closing rows closer than 14 px; label names of `L.closing`; fish when the water is high; `words` and `screen` differ on pause signs; the head for meem needs a closed mouth; the night sound dips every 40 s (overlap by 0.1 s).
- [ ] Lessons: check in every lesson, U5.L6 included, that each recitation starts at the first letter of its first word and ends at a real pause (owner, 2026-12-24; done in U5.L1-L5 and L7; to do in U5.L6)
- [ ] Lessons engine: take in the new pieces of the lessons listed in `lessons/LEARNED.md` 7 (threads along a line, carried letter, fixed item, flowing ink, real map, scenery behind the shaykh)
- [ ] Lessons, intro section (owner, 2026-12-25): the video of the **names and places** «أَسْمَاءٌ وَأَمَاكِنُ», when he wants. Ready: story, text, frames (`lessons/U0.N-asma-wa-amakin/`), part of the voice (`lessons/U1.L1-al-huruf-al-arabiyya/names/`); the sentences on Kufa and Tanta are not confirmed.
- [ ] Lessons (owner, 2026-12-25): a video that explains **why Arabic is called «لُغَةُ الضَّادِ»** (the message was dictated and reads «l'ora Dod»: understood so, to be confirmed by the owner). Story and sources first.
- [ ] Lessons (owner, 2026-12-25): **make the old covers again** (N. 00-04) as the one of U1.L1: larger words and emblem (`tools/cover.py ... .80 big`), a large light object on the island; then change them on YouTube and Drive.
- [ ] Lessons (owner, 2026-12-25): **the sign of every unit** (`entry(style=)` and the first shape of the lesson's letters): the entrance is `map` for all (all the big islands first); the next units need their own sign (a constellation that draws the sign of their island, `core.constellation`, as unit 1 with ض; confirmed). `moon`, `stones`, `clouds`, `boat`, `ink` are kept, but do not begin with all the big islands. Rules in `lessons/STORY-RULES.md`.
- [ ] Lessons (owner, 2026-12-25): **from one small island to the next**: from the second lesson of a unit the light starts on the small island just finished and goes on the stones to the new one, only among the small islands. The view of all of them from above and the zoom stay.
- [ ] Lessons, intro section (owner, 2026-12-25): an entry of its own, or a part of another intro video, that explains **the difference between the riwayat** (what a قراءة, a رواية and a طريق are; e.g. Hafs from Asim and Warsh from Nafi; why this course follows Hafs by way of the Shatibiyya). Natural follow-up of «أَسْمَاءٌ وَأَمَاكِنُ». Story and sources first, then the owner's ok.
- [ ] Lessons: `engine/entry.py` (sea, island, small islands, one goes in) in every new lesson (confirmed by the owner on 2026-12-25); for units not in the lowest row of the map the place of the small islands is still to be found (`U.pos` in `entry.py`).
- [ ] Lessons: entrance of every unit (13 short films, 20-30 s, islets of its lessons): sketch b chosen by the owner on 2026-12-24 (`lessons/U0.L0-intro/unit/`); then the map at the start of a lesson ends on its small island.
- [x] Lessons: the intro into the Drive folder `Rateel 00 - Intro`: new voice there since 2026-12-25 (way in two steps: `lessons/LEARNED.md`, «Google Drive»), link in `lessons/STATUS.md`.
- [ ] Lesson videos, engine: paths of the painted islands (`lessons/engine/painted.py`: `_way`, `road`, `pave`) redrawn as one continuous way, before the entrance of unit 0 and before the next lesson opening is rendered; a check in `lessons/tools/places.py` for the joints (owner, 2026-12-24).  **Drawn as one line on 2026-12-24 (U0.L2, `_land`, `_full`); still to do: the check of the joints in `places.py` and in movement.**
- [x] **YouTube, U0.L0 on سراج الأحاديث**: public; since 2026-12-25 with the new voice (https://youtu.be/7ppYjIcO1HI, the first one deleted, `lessons/youtube.json`), first comment written by the session.
- [ ] YouTube, U0.L0: the owner pins the first comment by hand on the **new** video (no API for it).
- [x] YouTube, U0.L1 and U0.L2: public since 2026-12-24 (`lessons/youtube.json`), first comments written. U0.L2 with the new voice since 2026-12-25 (https://youtu.be/cM8k_A0juBA), the old one deleted. U0.L1 too (https://youtu.be/xiuM0MPxu5g).
- [ ] YouTube, U1.L1 (https://youtu.be/uzBqdXebl_o): the owner pins the first comment by hand.
- [x] «Why is the alif always sakin»: reason to be checked with a source, then told in U2.L2 (`lessons/STORY-RULES.md`, «Say why»). Source found on 2026-12-25 (Ibn al-Jazari, التمهيد ch. 7): `lessons/U2.L2-makhraj-al-jawf/NOTES.md`.
- [ ] YouTube, U0.L1 and U0.L2: the owner pins the first comments by hand. Both on the **new** videos.
- [x] **YouTube, U0.L3**: public with the new voice since 2026-12-25 (https://youtu.be/7ECdAH3BjUI), first comment written; the old video deleted.
- [ ] YouTube, U0.L3: the owner pins the first comment by hand.
- [x] YouTube, U0.L4: public since 2026-12-25 (https://youtu.be/Y3ofxomPsKg), first comment written.
- [ ] YouTube, U0.L4: the owner pins the first comment by hand.
- [x] **YouTube, number of the lesson next to its title** (owner, 2026-12-25): at the start of the title on U0.L1-U0.L5 («الدرس 3: …»), rule for all the next ones (`lessons/LEARNED.md`).
- [ ] YouTube: first comment of U1.L2 (from 2026-12-28), U1.L3 (12-31), U2.L1 (2027-01-04), U2.L2 (2027-01-07), all from 17:00 Italian time, then pinned by the owner.
- [ ] U2.L4, both parts: mouth positions of the eighteen letters to be seen by a teacher, better before 2027-01-14 (`lessons/U2.L4-makharij-al-lisan/story/tavola-bocca.jpg`; for ل ن ر the book draws the middle of the tongue lower than ours).
- [ ] YouTube: release days of U2.L3 (proposed Monday 2027-01-11) and U2.L4 part 1 (proposed Thursday 2027-01-14), 17:00 Italian time: waiting for the owner's ok; then the first comments.
- [ ] U2.L1 and U2.L2: mouth positions to be seen by a teacher (`story/` sheets).
- [ ] YouTube, numbers, possible next steps (Claude, to be decided by the owner in the channel stop): the number also on the covers, and the total («3 / 66»).
- [ ] **CHANNEL STOP (owner, 2026-12-25): for the next session, to be proposed at its start even if the owner asks for videos; at the latest after lesson N. 10 it comes before any other video.** (Owner, 2026-12-26: put off a little, lesson N. 11 first; remind at its start and end.) In this order: (1) customise the channel (the study of name and look below: picture, banner, description, name and handle, sections, playlist first); (2) start the Shorts (item below), to make the channel known; (3) an Instagram and / or a TikTok account for the channel (the owner thinks it is needed; which one, or both, to be decided; the owner opens the accounts, the same vertical videos serve all three). Questions on an artifact page with samples.
- [ ] **YouTube Shorts from the lessons** (owner, 2026-12-24: needed for more views on the channel): **studied in a separate chat** (owner, 2026-12-24). Claude's proposal to start from, not confirmed: one idea in 20-40 s, made vertical (9:16) and not cut from the lesson, 3 samples first (one from the intro, two from U0.L1), each one leading to its full lesson.
- [ ] **Study: name and look of the YouTube channel closer to the app** (owner, 2026-12-24: to keep in mind, not now): new name, handle, picture, banner and style near «رَتِّلْ»; weigh what the channel already has (about 3,290 subscribers, 145 videos, mostly recitations). Until then everything stays as it is.
- [ ] **Lessons recorded with the old voice and not published** (U5.L1 to U5.L7; **U0.L3 done on 2026-12-25**, Drive and YouTube too): record again with the voice of 2026-12-25 (the owner's yes came on 2026-12-25); then `align.json`, movements and checks again (U0.L3 also on Drive and YouTube; there the words of the answers also touch their containers: `lessons/tools/quizfit.py`).
- [x] **U0.L5, quizzes** (2026-12-25, done the same day): the words of quiz 3 touch the lower border of their container (`quizfit.py`), the other two are near it; put right and upload again if the owner says so.
- [ ] **U0.L5, meanings of the 12 difficult words** (list in its `NOTES.md`): to be seen by a teacher. The video is public since 2026-12-25 (owner's yes); no teacher's check is recorded.
- [x] YouTube, U0.L5: public since 2026-12-25 (https://youtu.be/ELstSqLvV7w, `lessons/youtube.json`), first comment written.
- [ ] YouTube, U0.L5: the owner pins the first comment by hand.
- [x] **Scheduling on YouTube** (owner, 2026-12-25): from N. 07 on; `youtube.py schedule` made and used the same day.
- [ ] YouTube: the owner chooses the rhythm (days and hour); N. 07 is on Monday 2026-12-28 17:00 Italian time, chosen by the session.
- [ ] YouTube, U2.L1: after 2027-01-04 17:00 (Italian time) write the first comment (`youtube.py comment U2.L1-al-makharij-al-khamsa`); the owner pins it by hand.
- [ ] U2.L1, positions of the mouth for ع, ق and the quick letters of the recitation: to be seen by a teacher of tajwid, better before 2027-01-04.
- [ ] YouTube, U1.L2: after 2026-12-28 17:00 write the first comment (`youtube.py comment U1.L2-ada-an-nutq`); the owner pins it by hand.
- [ ] **U1.L2, doubts for a teacher of tajwid** (`lessons/U1.L2-ada-an-nutq/NOTES.md`): the still sheet of the mouth, the three parts of الحافة.

## Published lessons: reach on YouTube, and lessons 1-3 (owner, 2026-12-26)
The owner watched all the lessons public on YouTube (N. 00-06) and finds them very good. **Nothing is to be touched now.**
- [ ] **Study: why the published lessons seem to reach nobody** (owner, 2026-12-26: a next session studies only this; prompt:
      `lessons/YOUTUBE-REACH-PROMPT.md`). His doubt, not verified: YouTube may have limited them because public videos were deleted
      and published again, or because all came out one after the other. Facts: N. 00, 01, 02 public on 2026-12-24, deleted and
      published again with new links on 2026-12-25, the day N. 03-06 came out too. The owner remembers about 8 views and 17 people
      reached on one of the deleted videos; `DECISIONS.md` has 4, 4 and 5 views for the three. On 2026-12-26 the new ones are
      one day old. Until the study is done, no public video is deleted or replaced; the scheduled ones stay as they are.
- The next item waits for that study: is it worth replacing videos that are already public?
- [ ] **Lessons 1, 2 and 3 (U0.L1 «الْقُرْآنُ الْكَرِيمُ», U0.L2 «مَا هُوَ عِلْمُ التَّجْوِيدِ؟», U0.L3 «حُكْمُ التَّجْوِيدِ»): think about whether to make them
      again.** The owner finds them a bit different from the others and some concepts and names difficult. Only to think about: no
      work without his word. Checked by Claude on 2026-12-26 (sources and story sheets on branch `lessons`, not the final videos):
      - **Pictures. Lesson 1 is the different one:** its objects are painted with ChatGPT (`tools/u0l1.list`), but its places are not:
        it uses the older flat city / garden / hall (`engine/places.py`: ChatGPT elements turned into flat silhouettes) and a map drawn
        by code. It is the only one of lessons 1-6 without its own painted places (no `u0l1bg.list`). Lessons 2 and 3 have painted
        places and objects (`u0l2bg`, `u0l2`, `u0l3bg`, `u0l3`), like 4, 5 and 6.
      - **Words.** The rule «every difficult word is explained by the voice» is of 2026-12-25 and starts from U0.L5: lessons 1-4 were
        written before it. Left without a simple explanation (Claude's reading):
        U0.L1 المعجز، المتعبَّد بتلاوته، المتحدَّى به، المستفيض، يحيل العقل، الإسناد، رسم المصاحف, and many names in one lesson;
        U0.L2 ترعيد، تطنين، تمضيغ، تقعير (s08, probably the owner's dictated «Taraid, Sotranin»), الصفات الذاتية والعرضية،
        المتماثلان والمتجانسان، تمطيط; U0.L3 (the hardest) حيّز، الإعراب، التزيينية، الهمس، التفشي، التلقي والمشافهة، السليقة.
      - Claude's advice, not decided: U0.L3 and U0.L2 new words and voice, keeping the pictures; U0.L1 painted places and simpler words.
