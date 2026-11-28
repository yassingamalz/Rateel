# Screen 09: practice lesson, recitation (درس التلاوة)

Branch `flutter/09-recitation` from `master` 8feeb31 (2026-11-28). The owner approved the plan **in advance** and asked Claude to
choose the recommended option for every open question (written below as proposals 🟡, to confirm on the phone test).

References (visual only, `LESSONS-LEARNED.md`): `09-recitation/reference-dark.webp`, `reference-light.webp` (branch
`lesson-production`, `docs/design/glassy-gamified/screens/09-lezione-pratica-recitazione-{dark,light}.webp`). Behaviour: the
Angular original `src/app/features/lessons/interactive-lesson` (`recording-controls`, `help-tips`, `interactive-lesson.service`).
Owner (2026-11-28): bring the reference close to the approved app style: **the 02 bar, the header and verse card of 08/22,
`LessonPill` / `LessonButton`, confirmed colours and tokens, the help cards of 28 (`lib/help`) for the instruction cards, the
reciter audio of 22**; no new assets (placeholder + ChatGPT prompt if one is needed: none was needed, see «Assets»).

## What the Angular original does
- One ayah at a time (swipe between ayat), a microphone button «ابدأ القراءة» ↔ «إيقاف» with seven wave bars while recording,
  two help tips before the first recording («انقر على زر الميكروفون للبدء في القراءة», «اسحب يميناً أو يساراً للتنقل بين الآيات»),
  a moon to switch the theme, % progress bar.
- Microphone: Capacitor permission («تحتاج إلى السماح باستخدام الميكروفون» if refused), MediaRecorder on web.
- «Recognition» is a **mock**: each word is "recognised" at random (85%) every 700 ms, «حاول مرة أخرى» on a miss, the ayah
  completes at 85% of the words. Nothing listens to the audio.

## Layout (u = 1% of the height, measured on the reference at 1844×853)
| Element | Reference | Build |
|---|---|---|
| 02 capsule «n/N», pause | top left / top right | shared 02 bar; N = ayat, n = ayat recorded |
| Header: arch, open book, mosque, crescent | arch with the book, no title | 08 header (R4 arch, book 11.4×5.5u, mosque and crescent of 08) **with the lesson title** «تلاوة: سورة الناس» and the line with the diamond (as 22 «g») |
| Verse card | x 190–1673 px, y 211–496, double lobed gold frame | 08/22 gold card (`GoldCardPainter`), same x (22.2u / 19.8u from the edges), y 27.6–58.4u (2.5u lower: title) |
| Badge | lobed star 140×121 px | 08 badge, 12.4u |
| Ayah, words underlined, first word gold | 9u Naskh | Amiri Quran 9.6u (22), one line under each word; the rule letters in the tajweed wheel colour (22); while the reciter plays, the recited word glows (22 «glow») and its line turns gold |
| Dots in the card | 4 dots, current gold | one per ayah (6), current gold, recorded olive (08 «done»), tap → ayah |
| Side tab on the left edge «٢ ‹» | x 0–123, y 243–481 px | same box (14.4 × 28u), 08 card glass + gold rim, next ayah's badge and ‹; on the last ayah ✓ (ends the lesson when every ayah is recorded) |
| Two instruction cards | y 529–653 px, thin green rim, icon disc on the right | same boxes, **28 help-card look** (`helpCardDecoration`), disc Ø 10.4u with a gold ring; they become the audio cards (below) |
| «ابدأ القراءة 🎤» with two lines and diamonds | 722–1104 × 700–792 px | `LessonPill` 44.7 × 10.8u, mic = library glyph `coming_soon/glyph_microphone.webp`; lines 3 px gold with a diamond, fading outwards |
| Moon bottom left | Ø 82 px at (89, 738) | 08 moon button (`LessonRoundButton` compact) |
| Background | dark emerald, lattice corners and bottom band | `LessonBackground` of 08 + the R1 lattice band at the bottom |

## Behaviour (v1)
1. The lesson opens on ayah 1. First time: the **help of 28** for the recitation lesson (3 pages: capsule + «ابدأ القراءة»;
   «تلاوتك» + «القارئ»; side tab + moon). «التالي» of the help sits bottom right here (the centre is the lesson's pill).
   Reopened from the pause menu «؟».
2. **Listen to the reciter** (left card «استمع إلى القارئ · القارئ الحصري، ثم اقرأ مثله»): the ayah of 22 (Husary, bundled)
   plays, the recited word glows and its line turns gold.
3. **Record** («ابدأ القراءة»): permission asked the first time (Android RECORD_AUDIO); the pill turns gold «إيقاف ■» with a
   breathing halo; the right card shows seven level bars from the microphone, «جارٍ التسجيل» and the time. Stops by the pill
   or after 60 s. Refused / failed microphone: the right card says so (Angular texts).
4. After the take: the right card «تلاوتك» plays it back (time shown); the left card becomes **«قارن تلاوتك بالقارئ»**: the
   reciter, a short pause, then the take. The pill reads «أعد القراءة» (a new take replaces the old one). The capsule counts
   the ayah, the dot turns olive, the side tab pulses twice.
5. Next ayah: side tab, swipe (finger to the right = next, as 08) or a dot. Changing ayah drops a take in progress.
6. Last ayah: the tab shows ✓; with every ayah recorded it ends the lesson (passed sound, 02 sweep, **end card 24**: 3 stars,
   +10 per ayah); otherwise it goes back to the first ayah without a take (haptic «denied»).
7. Pause menu: the take in progress is dropped, audio stops; restart clears the takes.

## Proposals 🟡 (owner's questions, answered by Claude as asked)
| # | Question | Proposal built |
|---|---|---|
| Q1 | Microphone and Android permission | `record` 7.2 (AAC .m4a in the app's temporary folder on Android, Opus on web); `RECORD_AUDIO` in the manifest; permission asked at the first «ابدأ القراءة», not at start-up; refusal explained in the card, tap retries. |
| Q2 | Replay | yes: «تلاوتك» plays the take of the current ayah; takes live only during the lesson (deleted when it closes; nothing uploaded). |
| Q3 | Comparison with the reciter | yes: «قارن» plays the reciter, then the take (same card); listening to the reciter alone is available before the first take. |
| Q4 | Automatic evaluation in v1 | **no**: there is no reliable on-device recogniser for Quranic recitation; the Angular «recognition» was random and would mislead. The student judges by comparing; evaluation stays in the backlog. |
| Q5 | Points | **+10 per ayah recorded** (first take only), as 22's +10; shown on the end card 24. Not saved yet (as 22/24). |
| Q6 | Screen 24 at the end | yes, it is a practice lesson (owner 2026-11-28: 24 after practice): 3 stars (no evaluation), points. |
| Q7 | Mock lesson data | the practice lesson of the data **«تطبيقات عملية» (`practical-lesson-1`, unit «تطبيقات عملية» of course 02, `noon-meem-practical`)** = **سورة الناس 1–6** with Husary, word times and ghunna letters reused from 22 (`assets/data/recitation/practical-lesson-1.json` → `listen-ghunna`): no new audio. The other practice lessons (مخارج الحروف…) keep the placeholder until their data exists. |
| Q8 | Light theme | yes, as 08/22: the moon switches the lesson (shared `readingLight`); light values from the confirmed light tokens. |
| Q9 | Instruction cards | 28 help-card style, functional: before the first take the right card shows the Angular mic tip (reference); the swipe tip moves to the 28 help (page 3), the left card is the reciter. |
| Q10 | Title in the header | yes (the reference has none): lesson title as 08/22; the card is 2.5u lower than the reference. |

## Code
- `lib/lessons/recitation_lesson_page.dart` (`RecitationLessonPage`, `ReciteMetrics`), `recitation_data.dart`
  (`RecitationContent`), `recitation_recorder.dart` (`RecitationRecorder`, `MicRecorder`, `FakeRecorder`).
- `lib/help/recitation_help.dart` (pages of 28); `lesson_help.dart`: `helpCardDecoration`, `helpCardInk`, `helpGold` made
  public, `LessonHelpOverlay(nextRight:)` (default unchanged).
- `lesson_page.dart`: `practice` lessons with recitation content open 09.
- Performance (`PERFORMANCE.md`): no endless animation (the pill halo runs only while recording, the tab pulse twice); level
  bars, timer and lit word follow their own `ValueNotifier`s; `RepaintBoundary` on background, header, card layers; audio
  players created at the first playback.
- Review aids (with `?lessons=1,3&openLesson=0`): `?reciteVerse=k`, `?reciteState=recording|recorded|playing|denied|all`,
  `?reciteAt=0.55`, `?fakeMic=1`, `?help=1&helpPage=n`, `?readTheme=light`. Captures: `tools/flutter-review/recitation-capture.js`.
- Tests: `test/recitation_test.dart` (data, routing, record → stop → take counted, refused microphone).

## Assets
None new. Reused: mic glyph `coming_soon/glyph_microphone.webp` (tinted), headphones `icons_white/headphones_{cream,brown}`,
08 badge, arch, book, mosque, crescent, R1 lattice; stop ■, level bars, ‹, ✓ and pause bars drawn in code (as the 02 glyphs).
The reference's ↔ glyph is not used (the swipe tip is in the help overlay).

## Check against the reference (Claude, 2026-11-28)
Sheets `09-recitation/compare-v2.jpg` (1844×853, dark + light), `compare-v2-phone.jpg` (915×412) and `states-v2.jpg` (recording, take, playing, refused microphone, last ayah, lit word, light, help pages). Gold boxes measured on
both (px at 1844×853, reference → build): verse card x 189–1675 → 190–1674; side tab 0–124 × 243–481 → 0–122 × 244–482; main
pill 722–1107 × 698–793 → 731–1112 × 699–790; moon 47–130 → 48–128; badge 140×121 → 12.4u (v2, was 80 px). Differences kept on
purpose: title in the header (card 2.5u lower), 08 card and badge (single rim, Latin digits), 28 card look, pill and moon of the
lesson standard (thinner rim than the reference): `STYLE-CONFLICTS.md` 09-1…09-11. Critic: see «Critic v1» below.

## Critic v1 (2026-11-28, owner's OK in the brief: one run, cheaper model)
Report `09-recitation/critic-v1.md` (on the v3 captures): desktop dark 6.5, light 4.5; phone dark 6.5, light 4.5 (phone values
estimated). What was done with the high / medium items:
| Critic # | Item | Outcome |
|---|---|---|
| 7 | open book too small (93×40 vs 165×82 px) | **fixed**: the 08 book (13.8 × 6.6u); a larger book would touch the title (the reference has none) |
| 12 | dots too low (0.83 of the card vs 0.68) | **fixed**: verse 0.8u higher and 9.2u, dots at 24.2u (0.79; clear of the underlines) |
| 1 | light «ابدأ القراءة» beige, reference dark green | **conflict 09-6**: `LessonPill` light is the approved lesson standard (08/22/28) |
| 2 | light side tab cream, reference dark green | **conflict 09-7**: the tab uses the 08 light card |
| 3, 4, 5 | dark background, card and instruction-card fills lighter than the reference | **conflicts 09-8, 09-1, 09-2**: `LessonBackground`, 08 card and 28 card are confirmed / approved values (same family as C1, R1, R3) |
| 6 | light lattice faint | **conflict 09-9**: 08 light decor |
| 8 | crescent 35–40 px lower, 45 px right | **conflict 09-10**: standard place of the header decor (08/22; rule of 12 v2) |
Low items: pill centred on the screen (the reference's is 8 px left), cards aligned to the verse card, moon and light title as
the 08 standard (09-11): kept.
