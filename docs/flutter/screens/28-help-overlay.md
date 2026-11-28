# Screen 28: help / tips overlay (كيف تستخدم الدرس؟)

Reference from the owner (2026-11-27): `28-help-overlay/reference.webp` (1844×853), drawn on lesson 08. Angular origin:
`interactive-lesson/components/help-tips` (two tip cards shown before the lesson starts). Built first (owner: 24 skipped).

## Layout of the reference
- Lesson dimmed (veil, no blur: performance rule), title banner «كيف تستخدم الدرس؟» with pointed ends and diamonds at
  the top, ✕ close top left, the lesson's 02 bar and pause stay visible.
- Each tip: the explained control is shown bright inside a dotted gold outline (spotlight), a gold arrow points to it
  from a tooltip card (gold rim, title + one or two lines).
- Bottom: gold «التالي» button and step dots.
- Note: the reference's tip «استمع وسجّل» points at the moon / «A» buttons (theme and text size): texts come from the app,
  each tip describes the control it points at.

## Questions for the owner
See the chat of 2026-11-27 (Q1–Q6); answers go here.

Postponed by the owner on 2026-11-27 (future improvement); answers in `BACKLOG.md`.

## Owner's answers (2026-11-27, kept in `BACKLOG.md`)
- Shown the **first time** each lesson type opens, then remembered (saved on the device).
- Reopened by a third item **«؟ كيف تستخدم الدرس»** in the 02 pause menu, next to back / restart.
- Each tip must describe the control it points at (fix of the reference's tip «استمع وسجّل»).

## Build v1 (2026-11-28, branch `flutter/28-help-overlay` from `master` b975efb)
Owner, 2026-11-28: «the reference is fine as it is: build it, then a check identical to the reference, then the colours for
the light theme». Built on the reading lesson 08 (the reference's lesson). The older branch `flutter/28-help` (one commit by
the owner, 2026-11-27, outside the process) was used only for its tip texts; nothing merged from it.

### Code
- `lib/help/lesson_help.dart`: `LessonHelpOverlay` (generic: pages of `HelpTip`), `HelpMetrics` (measured on the reference,
  u = 8.53 px). Veil (even-odd path with a hole per explained control, `readBgEdge` α 0.44 = the reference's dimming:
  cream text 255 → 147), dotted gold outline with glow, curved gold arrows, tip cards, title banner with pointed ends and
  diamonds, ✕, gold «التالي» (`LessonPill` gold, › right of the label as the reference; «تم» on the last page), step dots.
  Entry fade 320 ms, outlines glide between pages (380 ms), cards cross-fade (300 ms). Android back closes it.
- `lib/help/reading_help.dart`: the pages of 08, placed on the real controls' geometry (`ReadMetrics`, `LessonBarMetrics`,
  `SkipMetrics`); cards and arrows at the reference's distances from their control.
- `lib/help/help_store.dart`: `help.seen.v1` (lesson types already shown), loaded in `_initialize`; tests that skip the
  initialisation never see the overlay.
- `LessonShell` (02): `onHelp` adds the third pause item (glyph «؟», slides out last), `onSystemBack` lets the page handle
  Android back first. `LessonPill.leadingGap` (default unchanged).
- 08: opens the help 900 ms after the content loads when `HelpStore.shouldShow('reading')`; the auto-completion of the last
  sentence waits while it is open; the lesson's dots fade out under the help's dots.
- Review aids: `?help=1` (opens every time, nothing saved), `?helpPage=0..2`, with `&readTheme=light` for the light theme.

### Pages (texts: page 1 tip 1 from the reference; the others proposals, owner to confirm)
| Page | Tip (control) | Text |
|---|---|---|
| 1 | تابع تقدمك (02 capsule «n/N») | يعرض عدد الأجزاء المنجزة من الدرس. |
| 1 | المظهر وحجم الخط (moon + «A») | بدّل بين الداكن والفاتح واضبط حجم النص للقراءة. (replaces the reference's «استمع وسجّل») |
| 2 | قواعد التجويد (rules pill) | افتح شرح القواعد والألوان في النص. |
| 2 | التنقل بين الأجزاء (‹ n/N ›) | استخدم السهمين أو اسحب للانتقال بين أجزاء الدرس. |
| 3 | إيقاف الدرس (02 pause) | أوقف الدرس مؤقتاً، ومن القائمة تعود إلى هذه الإرشادات. |
| 3 | تخطي («تخطي») | أنهِ الدرس مباشرة إن كنت تعرفه. |

### Check against the reference (Claude, 2026-11-28; not the separate critic)
`screens/28-help-overlay/compare-v1.jpg` (reference above, build below), `pages-v1.jpg` (pages 2–3), `light-v1.jpg`.
Measured on the build at 1844×853 (gold bounding boxes, reference → build): banner 747×94 → 748×96; «التالي» 300×78 → 298×76
(same place); tip card 2 405×163 → 405×175 (with the arrow's glow); ✕ 70×69 → 69×69; tip title glyphs same width (173 px).
Dimming of the lesson as the reference (cream 255 → 147 / 143). Deliberate differences (STYLE-CONFLICTS H1–H4):
- **The lesson is not moved**: ChatGPT drew 08 lower and smaller under the overlay; in the app the outlines must sit on the
  real controls, so the capsule, toolbar and card stay where 08 has them, and tips 1–2 move with them.
- ✕ between the capsule and the banner (H1); banner 3u higher (H2); step dots right-to-left as the lesson dots (H3); 3
  dots for 3 pages (the reference shows 7).

### Light theme (owner: «then turn the colours to the light theme»)
No light reference: the colours come from the confirmed light tokens of 08 / 10: cream veil (`readLBgEdge` α 0.55), cream
cards and banner (`readLCard*`), deeper gold rim and outlines (`testLPartRim`, `#C08A26`), brown ink (`readLInk`), copper title
(`readLTitle`), light dots (`readLDot*`), soft brown shadows instead of the gold glow. «التالي» keeps the gold fill.

### Still open
- Owner's phone check (APK), texts of pages 2–3, the H1–H4 choices.
- The other lesson types (07 video, 10 test, 22 listening, 31 practice): same overlay, their own pages (`HelpPages`).
- Critic (separate reviewer) not run: ask the owner first.
