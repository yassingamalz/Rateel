# Light theme for the whole app: study (2026-11-28, merged 2026-11-29)

Branch `flutter/light-theme` from `master` `74c107b`. Owner's request (2026-11-28, `NEXT-SESSION.md`): list every screen and
shared piece that exists **only in the dark theme**, and what each needs for the light theme. **No code before the owner's
yes.** (2026-11-29: merged with a second study made in another session, which added the state of screen 13, the 11 / 27
light redesigns, the SVG rule for new assets and the token count.) Replaces the backlog items «Light side rail», «Light background A1» and «Light theme changes only lesson 08».

How this was checked: `master` built for the web, every screen captured dark and with `?theme=light` at 1844×853
(`tools/flutter-review/light-theme-capture.js`), pixel difference dark vs light, plus a read of the code.
Sheets: `screens/light-theme/study-dark-vs-light-{0..3}.jpg` (left dark, right light),
`screens/light-theme/study-assets-dark-vs-cream.jpg` (raster assets on the dark background and on cream #F9F1E3).

## 0. Status (2026-11-29 evening): conversion complete, owner-approved
Every app screen follows the light setting. **Approved by the owner on the phone-size sheets**: rail + open menu (04), 03, 05, 06,
07, 11, 12, 14, 23, 27, 29, 31 (DECISIONS 2026-11-29 «Owner's review», «Owner's choices»). Final choices: base = 08 family ✅,
**dark-brown flat titles** (`titleInk #603A17`) ✅, gold panel rims ✅, 27 earned tiles pale green ✅, gold padlocks (03 B, 05, 06) ✅,
11 «me» rim soft gold ✅, streak flame = pale gold disc + yellow flame ✅, moon switches the whole app ✅, video player dark ✅.
Dividers stay **copper** (owner did not choose; `?lightDivider=gold` shows the alternative). Critic v1 done (A + B), its code
items fixed. **No ChatGPT regeneration needed** (prompts R0–R8 kept in `prompts/light-theme/reference-v1.txt` for later).

**Left (BACKLOG «App-wide»)**: 13 and its detail sheet after the merge of 13 (then 11 / 27 take 13's `ribbon_light.webp`);
ribbon title curved and centred as on 27 everywhere; 01 splash light (Q6, later); 07 arch still dark green inside; flames to
redesign; light SVG assets only when needed (L2 menu caps, L4, L6 / L7 optional now, L8, A1); kept variants (tan rims, lock C,
green padlocks); APK of the light theme for the owner's phone test.

## 1. How the light theme works today (code)
- One setting: `AppSettings.light` (`lib/core/app_settings.dart`) **is** the notifier `readingLight` of lesson 08
  (`lib/lessons/reading_data.dart`), saved as `light` in shared_preferences. The switch is in settings 23 (row «المظهر»).
- The moon button inside lessons 08 / 10 / 22 flips the same notifier: **it changes the theme of the whole app**, not only
  the lesson (DECISIONS 2026-11-25 Q1 said «the moon switches this lesson's theme»). To confirm with the owner (Q2).
- Light screens mix dark and light values with `LessonPal(t)` (`lib/lessons/lesson_decor.dart`: `p.c(dark, light)`), t
  animated 0→1 in the lessons, 0/1 elsewhere.
- `MaterialApp` has only `rateelDarkTheme()` (`main.dart`: «light theme: not designed yet»); `rateel_theme.dart` says «both
  modes resolve to the dark palette». No screen depends on `ThemeData` colours for its look (they use `RateelColors`).

## 2. Already light (follow the setting)
| Screen | Notes |
|---|---|
| 02 lesson top bar + pause menu (`LessonShell`, `LessonPill`, `LessonRoundButton`, `SkipButton`) | light when the page passes `light:` |
| 08 reading lesson, text-size popup | reference `screens/08-reading-lesson/reference-light.webp` (R6) |
| 10 / 10b test lesson, results (25) | light from the 08 tokens, filled buttons with white text (owner 2026-11-26) |
| 22 listening lesson | 08 light family |
| 24 end of lesson | reference 24-B light (E1–E3) |
| 28 help overlay | 08 light family |
| 29 profile, **content only** | reference `29-profile/reference-light.webp` (P5); the rail stays dark |
| 30 onboarding | references 30 A/B/C light (O1–O5), background `splash/background_light.webp` |
| 31 daily practice, **content only**; 31-B reminder popup; practice session | references 31 light; background = 30's light background until A1 |

Not on `master`, so outside this list: **09 recitation** (PR #78, has its own dark/light references) and **13 achievements**
(**complete on `flutter/13-achievements`**, `2ab6ae0`, dark + light, waiting for the owner's phone test and merge). They join
the branch once merged (merge `master` into `flutter/light-theme`). 13 brings light pieces this branch reuses: the `achL*`
tokens, `achievements/ribbon_light.webp` (replaces **L5**), `locked_medal_light.webp`, `star_frame_light.webp`,
`arch_card_light.webp`. Still dark on 13: the **detail sheet** of a card (item 17 below) and the 27 it opens.

## 3. Dark only today (the light setting changes nothing, checked on the captures)
Colours: from the light families of section 4 once the owner picks the base (Q1). «Asset» = a new image is needed (prompt in
`prompts/light-theme/images-v1.txt`); «tint» = the same asset recoloured in code (one-colour art only).

| # | Screen / shared piece | Files | What the light theme needs | New assets |
|---|---|---|---|---|
| 1 | **04 side rail (closed)** — shown on 03, 05, 06, 11, 12, 14, 23, 27, 29, 31 | `nav/side_nav.dart`, `nav/nav_items.dart` | panel gradient + 4 px bevel, glass rims, count bubbles, active disc, icon colour (SVG `currentColor`, cream → brown), gear, rail shadow (black 45% is too heavy on cream). Reference: rail of `29-profile/reference-light.webp` (cream tiles, brown icons, gold active disc, gold count bubbles). | none |
| 2 | **04 open menu** | `nav/side_nav.dart` | panel, rows, selected row fill (#3B4C1F olive), gold rim, close button, labels, `star_tile.svg` pattern, `arch.svg`, dimming (12% black). **No light reference exists** for the open menu. | **L2** row end caps `decor/cap_left/right.png` (dark green fill baked in) |
| 3 | **03 courses** | `courses/courses_screen.dart`, `course_card.dart` | background `contentTop/Bottom`, header (arch, crescent, title, `title_divider.svg`), mosque → `mosque_light.webp` (exists), corner glows (gold, OK on cream), cards (fill, locked rim, gold rim of the open course, `card_pattern.svg`), path line/nodes, progress, level pill, streak chip, play disc, completion animation (light along the path, lock pop), toasts | **L3** lock disc `glyphs/lock_badge.webp` (dark disc baked in). Course icons `courses/course_02–12.svg`: colours to check on cream |
| 4 | **05 units** | `units/units_screen.dart`, `unit_circle.dart` | dark green glass discs, gold rings (bright golds fade on cream), girih U6 tint, mosque, line + diamond, «تغيير المقرر» chip, padlock, completion sequence (flash, sparkles), toasts | none (`corner_units_*.webp` gold, `units/book.webp` OK on cream) |
| 5 | **06 lessons** | `lessons/lessons_screen.dart`, `lesson_card.dart` | background, `angular_pattern_2.webp` (gold, OK; maybe lower opacity), dark cards, gold active card (variant B), duration texts, locked veil + padlock, toasts | none (lesson type icons are gold, OK) |
| 6 | **07 video lesson** | `lessons/video_lesson_page.dart` | passes no `light:` to `LessonShell` → bar and skip stay dark; background `videoBg*`, skip pill `videoSkip*`, «not available» texts, mosque. The full-screen player can stay dark (suggestion, ask). | **L4** arch frame `video/arch_frame.webp` (dark gradient inside); `bottom_band`, corners, `unavailable_icon` OK |
| 7 | **11 leaderboard** (light redesign reference `screens/11-leaderboard/redesign-2026-11-28-light.webp`, branch 13: colours only, its tabs differ from the approved ones) | `leaderboard/leaderboard_screen.dart` | background + lattice (gold, OK), rows, current-user green bar (K2), tabs, rank discs, very bright gold rims (`leaderRim*` #FFF878: invisible on cream), texts `leaderText` | **L5** ribbon `leaderboard/ribbon.webp` (dark band baked in; also used by 27). Avatars, medals, coins, book OK |
| 8 | **12 daily challenges** | `challenges/daily_challenges_screen.dart` | dark tiles, open tile, pills, connector (lemon #FFE451 on cream), streak capsule, bottom band, header | none (calendar, coin, flame gold OK) |
| 9 | **14 coming soon** | `coming_soon/coming_soon_screen.dart` | background, cards (`soonCard*`), texts (Cairo, S4), gold title line | **A1** light background (prompt already in `prompts/31-daily-practice/images-v1.txt`); **L6** badge frame `coming_soon/badge_frame.webp`; **L7** emblem `coming_soon/quran_emblem.webp` (both with a dark green inside). Cream glyphs `glyph_*.webp`: tint brown |
| 10 | **23 settings** (only the switch changes) | `settings/settings_screen.dart` | background (same as 14 → A1), card rim/fill, separators, labels, pills, switches, reciter dropdown, theme switch, Material icons | A1 (shared) |
| 11 | **27 badges** (light redesign reference `screens/27-badges/redesign-2026-11-28-light.webp`, branch 13) | `badges/badges_screen.dart` | left panel, tiles, tabs, reward panel, progress bar, detail, celebration overlay, gold rims of 11 | L5 ribbon (shared); medals, padlocks OK |
| 12 | **01 splash** | `splash/startup_screen.dart` | background → `splash/background_light.webp` (exists), emblem → light emblem B `emblem_inner.webp` (exists, 30). **Timing**: the setting is read in `_initialize` while the splash is already on screen → read it before the first frame, or keep the splash dark (Q6) | **L8** wordmark `splash/wordmark.webp` (cream «رتل» is pale on cream) |
| 13 | **29 profile / 31 practice: rail** | — | come with item 1 | — |
| 14 | **31 background A1** | `practice/practice_screen.dart` | today 30's light background (other arc); A1 when generated | A1 |
| 15 | Placeholder lesson page (types without a page yet) | `lessons/lesson_page.dart` | `LessonShell` without `light:` | none |
| 16 | Shared decor | `core/screen_decor.dart` (`ScreenBackground`, `ScreenGirih`, `GoldCorner`, `GoldDivider`), `title_divider.svg`, title styles (`titleCream`), `railShadows`, card shadows, toasts | one light version each, used by every screen above | none |
| 17 | **13 detail sheet** of an achievement card (branch 13) | `achievements/achievements_screen.dart` | from the `achL*` tokens of 13 | none |

Light assets already in the library: `decor/mosque_light.webp`, `mosque_v2_light.webp`, `quran_mihrab_light.webp`,
`splash/background_light.webp`, `splash/emblem_inner.webp`, `icons_white/*_brown.webp`.

## 4. Light colours: what exists and the conflicts
There is **no light table in `DESIGN-SYSTEM.md`**: the light values live per screen in `rateel_theme.dart`. Four families on
`master`, five with 13 (`achL*`: panel #FFFBF5 → #FDF3E6, gold rim #C9A35A / #EBC56A, ink and title from 31), not equal:

| Role | 08 family (`readL*`, `lessonL*`, `testL*`; 08, 10, 22, 24, 28) | 29 (`profL*`) | 30 (`onbL*`) | 31 (`pracL*`) |
|---|---|---|---|---|
| Background | radial #F9F1E3 → #FBF2E5 (code) | #FEF3E8 | image `background_light.webp` | image `background_light.webp` |
| Text ink | #341E06 | #643913 | #5C3B13 | #5E3C1B |
| Title | copper #A17550 | #643913 | #643E12 | #603A17 |
| Card / panel rim | #E6D6C2 / #CBAC93 | gold #BA8642 / #D59E5E | #E4CAAA | #E1C7B0 |
| Gold divider | copper tint #C99561 | #BE8E33 | gold #D8A028 (O1) | gold |
| Mosque | tinted #DEC5A7 | `mosque_light.webp` | `mosque_light.webp` | tinted #E6C8A5 |

Conflicts to decide (new IDs, to add to `STYLE-CONFLICTS.md` with the owner's answers):
- **LT1 Ink and title**: four browns (above). 29/30/31 are «as the reference, reviewed at the end» (P5, O2, P31-5).
- **LT2 Background**: code radial (08) vs flat (29) vs images (30/31).
- **LT3 Rims**: pale tan (08/30/31) vs gold (29 card, 31 session card P31-3).
- **LT4 Gold divider**: copper (08 family) vs gold (30/31).
- **LT5 Mosque**: tinted in code vs `mosque_light.webp`.
- **LT6 Bright golds** of 05 rings, 11 rims, 12 tiles/connector, 27 panels: designed for dark green, they fade on cream;
  the light theme needs deeper golds (e.g. the 10 light golds `testLGold*`, `testLScoreGold`).
- **LT7 Shadows**: black 30–45% shadows (rail, cards) are heavy on cream; the light screens use soft warm shadows.
- **LT8 Rail**: three light rails in the references: 29 (today's rail with counts), the 11 redesign light (today's rail
  with counts, cream panel, brown outline icons, gold active disc, coloured count bubbles) and 31-A (redesign: no counts,
  headphones). The redesign is a separate backlog item.

## 5. Questions for the owner
- **Q1 Light base.** Suggestion (Claude): the **08 family** is the base for every screen (it is the first light design
  approved, R6, and 10/22/24/28 already follow it), written as a «Light» table in `DESIGN-SYSTEM.md`; 29/30/31 keep their
  values until the end-of-project review (LT1–LT5). Alternatives: the 31 values, or decide LT1–LT5 one by one.
- **Q2 Moon in the lessons**: keep it switching the whole app (today), or only the open lesson?
- **Q3 References.** Suggestion: no new ChatGPT screen references; derive the light screens from the base (as 10, 24, 28),
  rail from the 29 light reference. Exceptions to consider: the **open menu** (no light reference) and screens with very
  bright golds (11, 12, 27): a light reference generated from the app screenshots, if wanted.
- **Q4 Rail**: the 29 light rail (today's rail with counts), the redesign stays in the backlog. OK?
- **Q5 Video**: the full-screen player stays dark in the light theme? (suggestion: yes, as video players do)
- **Q6 Splash**: light splash (read the setting before the first frame) or always dark?
- **Q7 Assets** A1, L2–L4, L6–L8 (prompts in the chat and in `prompts/light-theme/images-v2.txt`, **SVG** since the owner's
  rule of 2026-11-29): generate them, or try a code tint first where possible (lock disc L3 and wordmark L8 could be tinted;
  caps, frames, emblem cannot: dark fill baked into the art). **L5 ribbon is not needed**: 13 has `ribbon_light.webp`.
- **Q8 Critic**: at the end only, if you want (it consumes a lot).
- **Q9 11 / 27 light redesigns**: take only their colours (layout and tabs of the approved 11 / 27 stay), right?

## 6. Order of work on the branch (suggestion, after the yes)
0. When 13 is approved and merged into `master`: merge `master` into this branch (13's light tokens and assets).
1. Base: «Light» table in `DESIGN-SYSTEM.md`, shared light palette in `rateel_theme.dart`, `ScreenBackground` / header /
   divider / toasts / shadows in light (item 16).
2. Rail and open menu (1, 2) — they appear on almost every screen.
3. 03, 05, 06 (learning path), then 23 and 14 (A1), then 11, 27, 12, then 07, 15, then 01.
4. Check every screen dark + light at 1844×853 and at phone size 915×412, `?textScale=1.1` too; one APK; merge only at the
   owner's request.
