# Style conflicts register (whole project)

**Single register of every conflict between a reference and the confirmed tokens** (owner, 2026-11-24): every screen adds
its conflicts here, with the value built provisionally. The owner decides them **one by one at the end of the project**;
until then nothing is unified. Sections: screens 03/05/06 (C1–C10), screen 11 (K1–K6).

## Screens 03 / 05 / 06 vs the confirmed tokens (2026-11-24)

Audit of the code on `master` (all four screens merged) against `DESIGN-SYSTEM.md`. **Nothing was changed**:
the owner postponed the unification ("save everything for now, no interventions, we do it in the future").
Take this list when the unification session starts, ask the owner, then apply in `rateel_theme.dart` and the screens,
and run the critic without exclusions (desktop 1844×853 and phone 915×412).

| # | What | Confirmed token | Value in the screens | Proposal |
|---|---|---|---|---|
| C1 | Page background | `bgTop #063728 → bgBottom #00281C` | 03/05/06 `contentTop #07362A → contentBottom #00271D` (1–2 levels apart) | one token: `bgTop/bgBottom` |
| C2 | Glass rim | 2 px `#245843`, no fill | locked course card 4 px gradient `#2F6954→#559174`; «قريبًا» chips and toasts (05/06): solid `cardMid` fill + `cardRim #27654F` 0.23u | chips/toasts → `rowRim`; card rim = documented «card» token (to decide) |
| C3 | Gold rim | `#DAA42A` 1.2 px + `#FFDA6B` 1 px | active course card `#C69F3D/#D3A436` 4 px; unit ring `#EAAA16`, `#F8BC2C`, `#FFD54A`; lesson running light `cardRimGold` | lines = `goldEdge/goldHighlight`; card and unit ring as documented tokens (to decide) |
| C4 | Gold fill | `amber #E2A51E`, pills `#EDB120` | `badge #E5A416` (+`badgeTop #F8C343`), `progressFill #EBB335`, active lesson `#F1C23E→#D9A11C`, `gold #F2B623` as fill | badge → `amber`; progress → `amberPill`; active lesson → `amberPill→amber`; `gold` only for lines/glows |
| C5 | Text on gold | `countText #132C1A` | `badgeText #062016`, `origCardText #13261A`, `playGlyph #013321` | one `onGold #132C1A` |
| C6 | Text | labels `label #FFFDF5` w340 4u; titles `titleCream` ✅; descriptions `cream` ✅ | toasts/chips `titleCream` w450 4u; screen titles 9.3u (03) and 7.5u (05/06) | toasts → `label` w340; title scale 9.3u / 7.5u |
| C7 | Radii | row 4.1u, tile 3.0u, menu button 2.4u, pills h/2 | course card 4.7u (also lesson page); toast 3u; empty chip 4u; lesson card 3.2u; course pill 3.05u fixed | toast 3.0u; chip 4.1u; lesson card 3.0u; pill h/2; course card 4.7u «card» token |
| C8 | Shadows | `railShadows` | cards black 40% blur 2.2u y 0.6u (03 = 06); discs/badges black 35% blur 0.8–1.2u; toasts 35% | tokens `cardShadow`, `smallShadow` |
| C9 | Line widths | – | side nav (04) uses fixed px (1.2 / 1.7 px), screens use u | nav → u |
| C10 | Content dimming under the open menu | 12% black (🟡, reference has none) | unchanged | owner to confirm |

## Screen 11, leaderboard (2026-11-24)
Measured on `screens/11-leaderboard/reference.webp`. **Owner, 2026-11-24 (v5): the leaderboard matches the reference**
(gold brightness, title, text): K1, K3, K6, K7, K8, K9, K10, K11 are built with the **reference values** (`leader*` tokens);
the last column below is the original proposal. Decide at the end of the project whether the tokens or the reference win app-wide.

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| K1 | Panel rim | gold rim 1.2 px #DAA42A + 1 px #FFDA6B, glow 15% | ≈ 4 px gold, core #FFF878/#FDE55F, edge #A18C34, soft gold glow outside | token rim in u (thinner than the reference) |
| K2 | Current-user bar fill | selected row fill #3B4C1F (olive) | green #185727 → #0A4322 → #14431C, gold rim + glow | reference green as `meRowTop/meRowMid/meRowBottom`, rim = gold rim token |
| K3 | Active tab | flat gold #E2A51E | vertical gradient #A47915 → #E5A71C | flat `amber` + gold rim token |
| K4 | Background | `bgTop #063728 → bgBottom #00281C` | flat #00251C … #0A2F1E + gold lattice | `bgTop/bgBottom` + lattice (same as C1) |
| K5 | Rows | glass rim 2 px #245843, no fill | fill #052B1D/#02291E getting lighter downwards, light edge at the **bottom** (#7CA078, critic v1), no visible rim | `rowRim` in u, fill `cardTop → cardMid` |
| K6 | Rank disc «15» | `amber #E2A51E`, `countText #132C1A` | #EEB326, text #0B2315 | tokens (critic option: the screen 02 paused-button gold `badgeTop → amber`) |
| K7 | Glow of the panel and the pinned bar | gold glow 15% | ≈ 35% gold over ≈ 2.5u (critic v1) | token 15% |
| K8 | Chevron button | glass button: ring 0.2u #D8C35A, gold radial fill | ring 0.5u #FFDC4A, dark inside (critic v1) | glass button token |
| K9 | Text cream | `titleCream #FAF1D8` | #FDFBDB … #FFFEDE (critic v1) | **reference value** `leaderText #FFFBDC` (owner 2026-11-24: brightness as the reference) |
| K10 | Title in the ribbon | screen-title gradient `titleTop #FFFBEA → titleBottom #E9D7A8` | warm gold-cream ≈ #F5E9B4 | **reference value** `leaderTitleTop #F8F0C6 → leaderTitleBottom #F1DFA2` (owner 2026-11-24) |
| K11 | Gold glyphs and art | star `glyphGoldTop #FFD556 → glyphGoldBottom #EFB527`; medals/coins as drawn | star #F0B42C → #F4B81C; medals/coins warmer and darker | **reference**: `leaderStar`, `leaderArtTone` modulation |

## Screen 07, video lesson (2026-11-24)
Measured on `screens/07-video-lesson/reference.webp` and `reference-playing.webp`. Built with the **reference values**
(`video*` tokens), as decided for screen 11; the owner decides at the end of the project.

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| V1 | Background | `bgTop #063728 → bgBottom #00281C`; screens 03–06 `contentTop #07362A → contentBottom #00271D` | radial, centre #012D22, edges #01261D, girih over the whole screen | reference (`videoBgCentre/Edge`) (same family as C1/K4) |
| V2 | Skip button | glass button token (ring 1.7 px #D8C35A, gold radial fill) | pill 33.6×12.9u, dark green #033223, thin gold rim #E6A533 ≈ 0.28u, soft gold glow ≈ 16% | reference (`videoSkip*`) |
| V3 (obsolete v5: no frame, full-screen video) | Player frame | gold rim token #DAA42A 1.2 px + #FFDA6B 1 px | ≈ 0.3u #F5C958, gold glow ≈ 20% | reference (`videoPlayerRim*`) |
| V4 (obsolete v5: no time line; the dots use these colours) | Progress line under the video | progress `track #265343 / fill #EBB335` (03); 02 capsule gold | track #687538, fill #EDAC37 → #F1B53E, cream knob #FDF1DA 3u; **fills from the left** while the 02 capsule fills from the right | reference |
| V5 | Text cream | `titleCream #FAF1D8`, `cream #F4EAD0` | titles #F6E8CA–#FAF3D1 (kept `titleCream`), sentence #D2D0C2 (`cream` 82%), times #FBFCE4 (`leaderText`) | tokens |

## Screen 14, coming soon (2026-11-24)

| # | What | Confirmed token | Value in the screen | Proposal |
|---|---|---|---|---|
| S1 | Background | shared `ScreenBackground` + `ScreenGirih` | owner's baked image `ui/coming_soon/background.webp` (arcs, girih, waves, mosque), `soonBgTone` | reference |
| S2 | Text colours | `titleCream #FAF1D8`, `cream #F4EAD0` | titles #FFFFE4, subtitle #FFFFFF, card text #EFFFE6, gold line #F5B71F | reference |
| S3 | Card glass | 03/06 card tokens | fill #09332A → #0B382B, rim #3F7558 0.3u, radius 4.7u | reference |
| S4 | Font | Readex Pro (whole app) | Cairo (variable) on screen 14, owner's choice as closest to the reference (2026-11-25) | owner decides at the end: Cairo everywhere, or Readex here |

## Screen 08, reading lesson (2026-11-25)
Measured on `screens/08-reading-lesson/reference-{dark,light}.webp` and `reference-panel.png`. Built with the **reference
values** (`read*` tokens), as screens 07/11; the owner decides at the end of the project.

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| R1 | Background | `bgTop/bgBottom`; 07 `videoBgCentre/Edge` | flat radial #013024 → #002B21, no girih, lattice only in the top corners | reference (`readBg*`) (same family as C1/K4/V1) |
| R2 | Toolbar, panel rows, search field | glass rim 2 px #245843, no fill | fill #01362A, rim 0.25u #3E7055 (top) → #2E5E45 (bottom), radius 3.2u | reference (`readTool*`) |
| R3 | Verse card | gold rim token #DAA42A 1.2 px + #FFDA6B 1 px; card radius 4.7u | rim 0.35u #F7E27A / #D4B44A with a gold glow ≈ 38%, fill #174C2E → #033B2C → #013729, radius 3.6u | reference (`readCard*`) |
| R4 | Toolbar round buttons and «8 / 1» | glass button token; 07 `videoSkip*` (V2) | thin ring 0.24u #8C7A2C (top) → #F7D660 (bottom), glow ≈ 16%; «A» filled green #2F6448 → #184832 | reference (`readRing*`, `readADisc*`, `LessonRoundButton(compact:)`) |
| R5 | Text cream | `titleCream #FAF1D8` | verse and buttons #FFFBDC (= `leaderText`, K9) | reference |
| R6 | **Light theme** (first light screen of the app) | none yet | cream #F9F1E3 / #FBF2E5, ink #341E06, copper #C99561, title #A17550, tan rims | reference (`readL*`, `lessonL*`; 02 bar and shared lesson buttons take `light:`) |
| R7 | Font of «A» and of the verse number | Readex Pro | serif (Times-like) in the reference | Readex Pro |


## Screen 10, test lesson (2026-11-25)
Measured on `screens/10-test-lesson/reference.webp` and `reference-answer.webp`. Built with the **reference values**
(`test*` tokens), as 07/08/11; the owner decides at the end of the project. Feedback colours have no reference value
(owner's choice A from Claude's mockups).

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| T1 | Lesson title | `titleCream` (08 title cream) | gold gradient ≈ #FBDD72 → #F0BE34, bold | reference (`testTitleTop/Bottom`, `HeaderSpec.goldTitle`) |
| T2 | Option rows, result rows, stat tiles | glass rim 2 px #245843, no fill | flat #0B3A2A, rim 0.3u #70A685 → #498163, radius 1.9u; selected: #214E2D → #1A4728, gold rim #FCE680, gold dot #FDCE2D | reference (`testRow*`, `testSel*`) |
| T3 | Question card | 08 card `readCardTop #174C2E → readCardBottom #013729` (R3) | darker #002F23 → #00251E, same gold rim | reference (`testCard*`, `GoldCardPainter(fill:)`) |
| T4 | Question circles | glass button / `amber #E2A51E` | dark disc #104430, rim #5C8F6F 0.3u, number #D5E4D2; current gold #F4C842 → #DDA00A | reference (`testNav*`) |
| T5 | Correct / partly correct / wrong (feedback, rows, circles, discs) | none | none in the reference: jewel green #1F6A45 → #10503A rim #56C98C, amber #5A4A1A rim #E2B243, red #5A2A22 → #43201B rim #D0644F (owner's choice A of the mockups, amber 2026-11-26) | `testOk*`, `testPart*`, `testKo*`, light `testL*` |
| T6 | «+10 نقطة» pill; buttons «تأكيد الإجابة», «السؤال التالي», «إنهاء الدرس», «إعادة الاختبار» | 07 skip `videoSkip*` (V2) / gold rim token | olive → dark fill #2B481C → #00211A, rim #F7EE9E → #FFD229 with a gold glow, text #F9EAAC | pill: reference (`testPill*`); **buttons: owner 2026-11-26, filled gold #E6BB58 → #C48F2C (green / red for the restart) with white text in both themes** |
| T8 | Results ring | gold arc (`testNavOn*`) | none in the reference | score colours red → amber → gold → full gold (`testScore*`, owner 2026-11-26) |
| T7 | Subtitle | `leaderText` / `cream` | pale green-cream ≈ #C3DBC2 | reference (`testSubtitle`) |
## Screen 12, daily challenges (2026-11-26)
From critic v1 (`screens/12-daily-challenges/critic-v1.md` §3). Built with the reference values (`chal*` tokens), as
screens 07/08/11; the owner decides at the end of the project. C7 (two corner lattices) is solved in v3 (03 corners).

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| D1 | Header arch stroke | library `header_arch.svg`, flat #E6C159 | luminous three-tone stroke with halo | library (asset direction ✅ 2026-11-25) |
| D2 | Title colour | `titleTop #FFFBEA → titleBottom #E9D7A8` | flat #F5EDCA | token |
| D3 | Dividers | 03 `title_divider.svg` and the shared `GoldDivider` (07/08): two styles in the app | bright pale lemon #FFF94B…#FFF8AC at full length | 03 divider (v3) |
| D4 | Content background | 🟡 #07362A → #00271D | #002418…#002819 | token (03) |
| D5 | Golds of the tiles, line, capsule, disc | gold rim #DAA42A + #FFDA6B, gold fill #E2A51E, active ring #D8C35A; glass tile 2 px #1C4E38 | rim #FBC411, open rim #EBC952/#FDFBD1/#B47F01, line #FFE451, capsule #FFFE64→#FAC102 / #FFB201, disc #F5CC02 | reference (`chal*`) |
| D6 | Pills | 03 pill 🟡 outline gold 2 px, fill #062D20, gold text | fill #0E4422 → #0B3519, rim #B9A52E, cream number | reference |
| D7 | Connector | 03/05 path: 3 px #D1A93C on #265343 | #FFE451 core, olive glow, on #2C4A25 | reference |
## Screen 22, listening lesson (2026-11-26)
Measured on `screens/22-listening-lesson/22-lezione-ascolto.webp`; built with the reference values (`listen*` tokens),
the owner decides at the end of the project.

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| L1 | Answer pills | 03 pill 🟡 outline gold 2 px, fill #062D20, gold text; 10 option rows (`testRow*`) | fill #032F21, pale gold-cream rim #C9D39A 0.25u, cream text | reference (`listenPill*`) |
| L2 | Selected answer (gold fill) | gold fill `amber #E2A51E`, pills `#EDB120` | #F3BF41 → #E49F17, rim #FEE987 | reference (`listenGold*`) |
| L3 | Waveform and asked word | `progressFill #EBB335`, lesson gold | played #EAB00B, rest #3B6C39, word #E2B92B | reference (`listenWave*`, `listenWord`) |
| L4 | Header title size | 08 title 6.3u | 7.0u (wider in the reference) | reference |

## Screen 24, end of lesson (2026-11-27)
Measured on `screens/24-end-of-lesson/reference-{dark,light}.webp`. Built with the **confirmed tokens** (the buttons, tiles and
card are the approved ones of 10 / 08 / 22); the owner decides at the end of the project.

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| E1 | Light «متابعة» (filled gold) | 10 light gold `testLGoldTop #E6BB58 → testLGoldBottom` | brighter, more saturated #F3B310 → #D88E08 | token (10 button) |
| E2 | Light «إعادة الدرس» (filled green) | `testLGreenTop #4FA676 → testLGreenBottom #2E7A52` | darker #2D8155 → #1A6943 | token (10 button) |
| E3 | Card title, light | `readLInk #341E06` | warmer brown ≈ #44 1D 00 | token |
| E4 | Tile rim, dark | gold card rim `readCardRim #F7E27A → readCardRimSide` 0.24u | thin bright gold ≈ #E0E785 | token |

## Screen 29, profile (2026-11-27)
Measured on `screens/29-profile/reference-{dark,light}.webp`. Built with the **reference values** (`prof*` / `profL*` tokens), as
screens 07/08/11; the owner decides at the end of the project.

| # | What | Confirmed token | Reference value | Built provisionally |
|---|---|---|---|---|
| P1 | Identity card rim | gold rim #DAA42A 1.2 px + #FFDA6B 1 px | pale gold core #FAFFC2 ≈ 0.35u with a gold glow | reference (`profCardRim`, `profCardGlow`) |
| P2 | Stats panel and tile rims | glass rim 2 px #245843 | lighter green #579177 / #5A9578 ≈ 0.3u | reference (`profPanelRim`) |
| P3 | Level bar rim | glass rim #245843 | pale mint #B3E1B6 | reference (`profLevelRim`) |
| P4 | Text cream | `titleCream #FAF1D8` | #FAFBE6 (= `leaderText`, K9) | `leaderText` |
| P5 | Light theme ink | 08 `readLInk #341E06`, title `readLTitle #A17550` | brown #643913 for title and texts | reference (`profLInk`) |
| P6 | Mosque / crescent place | 03/12 standard (mosque left 10.5u, top 8u, 49u wide; crescent right 25.5u, 10.65u) | mosque 13.6u / 3.9u / 42u; crescent 26.3u / 6.7u / 8.9u (header higher than 12) | reference |

## Screen 30, onboarding (owner 2026-11-28: «as the reference»; reviewed at the end of the project)
| N° | Element | App standard | Screen 30 (reference) | Used now |
|---|---|---|---|---|
| O1 | Gold line with the diamond, light theme | `GoldDivider` tinted copper `readLCopper` (08/10/22 light headers) | gold #D8A028 also in light | reference (no tint) |
| O2 | Text colours | dark `titleCream #FAF1D8` / `leaderText #FFFBDC`; light `readLTitle #A17550` / `readLInk #341E06` | dark title #F1E7C6, text #EEEBC8, hint #9BBA8F; light title #643E12, text #5C3B13, hint #AC8C67 | reference (`onbTitle`, `onbInk`, `onbHint`, `onbL*`) |
| O3 | Flame | `icons/flame_gold_01` (round hole; 03 chip, 12) | flame with a flame-shaped hole, halo in dark, amber in light | reference: owner's `icons/flame_inner.webp` |
| O4 | Option cards, field, avatar rings, check, dots | option rows of 10 (`testRow*` / `testSel*`), tile radius 3.0u | values sampled on the references (`onb*` tokens, `rateel_theme.dart`) | reference |
| O5 | Background | `LessonBackground` / screen decor in code | splash background of 01 (dark) and the owner's light version (light) | reference (full-screen images) |


## Screen 31, daily practice (owner 2026-11-28: «as the reference»; reviewed at the end of the project)
Measured on `screens/31-daily-practice/reference-*.webp`; tokens `prac*` / `pracL*` in `rateel_theme.dart`.
| N° | Element | App standard | Screen 31 (reference) | Used now |
|---|---|---|---|---|
| P31-1 | Week panel | glass rim 2 px #245843, no fill | rim ≈ 0.35u mint #70B892 (top) / #4D8A6C / #63B580, fill #023F28 → #00291B; light rim #E1C7B0, fill #FEF6EE | reference (`pracPanel*`) |
| P31-2 | Day discs (done / today / other) | gold fill `amber`, active ring #D8C35A | done gold #E9BD3C → #846401 with glow; today ring #E8D25A; others #0C442C rim #2F6A4F | reference (`pracDone*`, `pracToday*`, `pracDay*`) |
| P31-3 | Session card and popup card | gold card of 08/10 (`GoldCardPainter`) | rim ≈ 0.4u pale gold #F7FAB2 with dark lines and glow; light: gold rim #EDB02E ≈ 3 px | **standard** (gold card) |
| P31-4 | Tiles | option rows of 10 / glass tile | rim ≈ 0.3u #73B991 / #4C966F, fill #0B4F34 → #023926; light rim #E3C9B2 | reference (`pracTile*`) |
| P31-5 | Text colours | `titleCream` / `readLInk` | dark #EFE7C5 / #ECE6C6; light #603A17 / #5E3C1B | reference (`pracTitle`, `pracInk`, `pracL*`) |
| P31-6 | Veil under the popup | `lessonVeil` 45 % + blur (24) | ≈ #001A0C 76 %, no blur; light warm ≈ 34 % | reference (`pracVeil`, `pracLVeil`) |
| P31-7 | «لاحقاً» | none (10 green button is filled) | dark fill #013720, rim #3B7E5A; light cream #FDF0DE, rim #EECA9D, brown text | reference (`pracLater*`) |
| P31-8 | Header (arch, mosque, crescent, title) | 03/12: arch 102.8 × 26.4u, mosque 49u at 10.5u / 8u, crescent right 25.5u, title 7.4u at 22.4u | arch flatter (97.6 × 22u), mosque 38.8u at 191 px / 5.6u, crescent right 30.3u, title 9.6u at 17.5u | reference (owner Q1) |
| P31-9 | Flame and tile glyph colours | `flame_inner` as drawn; white icons as drawn | flame gradient #F8D05D → #F0BE45 (light #FDC540 → #C2800C, pale inner); glyphs #EEE8C7 / #5E3A17 | reference (owner 2026-11-28) |

## Screen 28, help overlay (2026-11-28; Claude's choices, owner to decide)
| # | What | Reference | Built | Why |
|---|---|---|---|---|
| H1 | ✕ close | top-left corner (78, 54) | between the 02 capsule and the banner, on the banner's line | the reference's corner spot is the real 02 capsule (ChatGPT drew the lesson lower) |
| H2 | Title banner | top 5.6u | top 2.6u, same size | keeps the lesson title of 08 readable under it |
| H3 | Step dots | first dot on the left, 7 dots | first dot on the right (RTL, as the 08 lesson dots), one per page (3) | app convention; the reference's 7 dots are a copy of the lesson dots |
| H4 | Lesson under the veil | 08 drawn lower and smaller | 08 unchanged | the outlines must sit on the real controls |

## Screen 09, recitation (2026-11-28; owner: «bring the reference close to the approved app style»)
Measured on `screens/09-recitation/reference-dark.webp`; built with the **app standards**, as the owner asked; the owner decides at
the end of the project.
| # | Element | Reference | Built | Why |
|---|---|---|---|---|
| 09-1 | Verse card | double gold frame with lobed corners, darker fill | 08/22 gold card (`GoldCardPainter`, single rim) | app standard (owner's brief) |
| 09-2 | Instruction cards | thin green rim #3F7558-like, no glow | 28 help card: gold rim #F2CD5A 0.3u, gold glow 32 % | owner: «the help of 28 for the instruction cards» |
| 09-3 | «ابدأ القراءة» pill and moon | thicker bright gold rim ≈ 0.45u with a strong glow | `LessonPill` / `LessonRoundButton` (lesson standard, thinner rim) | app standard |
| 09-4 | Header | no title, card at 25u | 08/22 header with the title and the line, card at 27.6u | lesson standard (title) |
| 09-5 | Badge digits | Arabic-Indic «١» | Latin «1» as 08/10/22 | app standard |
| 09-6 | «ابدأ القراءة», light | dark green fill #47553A, gold rim (critic v1 #1) | `LessonPill` light (beige, tan rim), as 08/22/28 | lesson standard |
| 09-7 | Side tab, light | dark green #3C4B30 → #4B5840, cream badge | 08 light card (cream, tan rim) | lesson standard |
| 09-8 | Background, dark | #00291F, flatter | `LessonBackground` of 08 (#043E2C → #002D22 sampled) | same family as C1 / R1 |
| 09-9 | Background, light | tan #E7D2B4 near the bottom, gold lattice visible | 08 light background and lattice (#FAF1E4) | lesson standard |
| 09-10 | Crescent and star, mosque | crescent ≈ 40 px higher and 45 px left; mosque taller | standard place of 08/22 | rule of 12 v2 (standard place) |
| 09-11 | Moon fill and title, light | moon #FBF8EB, title dark brown | 08 light moon button, `readLTitle` copper title | lesson standard |
## Screen 13, achievements (2026-11-27)
Built provisionally with the proposals of `screens/13-achievements.md` §6; the owner decides at the end of the project.
| # | What | Token | Reference | Built |
|---|---|---|---|---|
| N1 | Header panel rim | gold rim token | ≈ 3 px gold | `GoldRimPainter` of 11 (reference values, as 11) |
| N2 | Active tab | flat amber | vertical gold gradient | `setGoldTop → setGoldBottom` as 27 |
| N3 | «Earned» green (strip, pill, check) | none | bright green ≈ #22C55E | new `achDoneGreen` #2FCB6A, `achDoneStrip` #22B25A |
| N4 | Card fill | `cardTop → cardMid` | dark green + faint lattice | token, no lattice yet |

## Screen 13 redesign (2026-11-28)
Built with the reference values of `screens/13-achievements/redesign-*`; the owner decides at the end of the project.
| # | What | Token | Reference | Built |
|---|---|---|---|---|
| N5 | Earned colour (cards, tiles, pill) | none (N3 `achDoneGreen`) | green in `redesign-a`, gold rim on earned tiles in dark `redesign-c` | green everywhere (`achDoneGreen`, light `achLDoneRim` / `achLDoneFill`); **owner chose green, 2026-11-29** |
| N6 | Rarity pills | none | grey / green / blue / purple / gold | reference hues, darker in the light theme |
| N7 | «Spent» red | none | ≈ #E8624E dark, red tile in light | `achSpent`, `achLSpent`, `achLSpentFill` |
| N8 | Light panels and rims of 13 | light tokens of 29 / 31 | warm cream panels, thin gold rims | `achL*` (sampled) with the 31 light tile tokens |
| N9 | Active tab pill (critic v1) | gold fill flat #EDB120, text on gold #132C1A | gradient + glow (dark); pale gold with brown ink (light) | `achPillTop/Bottom`, `achLPillTop/Bottom`, `achLPillInk` |
| N10 | Card / panel glows (critic v1) | selected rim glow gold 15 % blur 2u | 25–30 %, blur 1.2–1.5u | 18–30 %, blur 1.2–1.4u |
| N11 | Type sizes of 13 (critic v1) | labels 4u weight 340 | 2.7–6u, weights 500–700 | as the reference (no app type scale confirmed yet) |
