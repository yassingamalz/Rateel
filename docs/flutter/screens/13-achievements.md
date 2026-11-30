# Screen 13: achievements (الإنجازات), the page with the levels

Branch: `flutter/13-achievements` (session branch `claude/flutter-13-achievements-xa7myj`), from `master` a20159c (27 badges merged, PR #59).
Reference (visual only): `13-achievements/reference.webp` (= `ref-13-traguardi.png` of 27; original `13-traguardi.webp` on
`lesson-production`), 1844×853. Angular origin: `src/app/features/gamification/achievements/` (+ `services/gamification.service.ts`).
**Status (2026-11-27): plan approved, v1 built, owner review and critic pending. A particular screen: we come back to it (owner).** Built in session https://claude.ai/code/session_017kS8iV5j47ogdjc7VLvvLQ on branch `claude/flutter-13-achievements-xa7myj`; hand-off in `NEXT-SESSION.md`.

13 is the page of the rail item «الإنجازات». It shows the **points**, the **level with its progress bar**, **4 tabs**
(الإنجازات / الأوسمة / النقاط / المجموعة) and, in the first tab, a **carousel of achievement cards**. **27 (badges) is part of 13**:
it opens from the tab «الأوسمة». Until 13 is built the rail opens 27; with 13 the rail opens 13 (`DECISIONS.md` 2026-11-27).

## 1. What the Angular app does (source of the data; the reference is only visual)
| Part | Angular behaviour |
|---|---|
| Points | `getUserScore()`, shown in a circle with a star, label «النقاط». Mock: random 500–1500 (`generateMockData`). |
| Level | `1 + floor(sqrt(points / 100))`, cap 99. Level 2 at 100 pts, 3 at 400, 4 at 900, … Label «المستوى». |
| «n التالي» | `(level+1)² · 100 − points`. **Bug**: at 511 pts the level is 3 and shows «1089 التالي», but level 4 starts at 900 (389 pts away). The reference copies the bug (Q2). |
| Progress bar | `unlocked achievements / total achievements` (2 of 5 = 40 %), **not** the level progress (Q1). The reference shows ≈ 53 %. |
| Tabs | الإنجازات `all` (carousel of achievement cards) · الأوسمة `badges` (3 categories, becomes **27**) · النقاط `points` (summary earned / bonus / spent + activity cards) · المجموعة `collection` (grid of badges with rarity). Swipe changes tab. |
| Achievement card | emblem, title, **not earned**: progress bar + «n %»; **earned**: «مكتمل ✓»; points pill «★ n». Tap opens a detail modal (description, progress, date, share). |
| Carousel | arrows, dots, swipe; 3 cards per page in Angular (the reference shows 2, 3 dots: 5 achievements / 2 = 3 pages). |
| Achievements (5, mock) | بداية الرحلة bronze 50 (5 lessons, earned) · متقن القراءة silver 100 (10 lessons, earned) · حافظ النص gold 200 (all lessons of the basic course, 70 %) · المتفوق platinum 300 (full marks in 5 tests, 40 %) · سيد التجويد diamond 500 (all courses, 0 %). |
| Rarity | bronze → common, silver → uncommon, gold → rare, platinum → epic, diamond → legendary (used by المجموعة). |

## 2. Layout (measured by eye on the reference; exact numbers come from `measure.py` at build time)
Content area x 0–1665, rail from 1665 (the approved rail, unchanged). u = 8.53 px = 1 % of the height (1844×853).
| Element | Reference px | u |
|---|---|---|
| Header panel, gold rim, arch bump at the top centre with the mosque skyline + crescent | x 25–1625, y 108–278 (arch to y 0) | 187.6 × 19.9 |
| Points medal: gold ring, laurel branches, star disc at the bottom, number inside, label «النقاط» below; **points on the left, level on the right** (as the reference) | centre (203, 128), Ø ≈ 190, laurel 252 wide | 22.3 / 29.5 |
| Level emblem (eight-pointed star, number inside), «المستوى» below, «n التالي» in gold below that | centre (1515, 108), ≈ 130; labels y 198 and 242 | 15.2; 3.8 / 2.9 |
| Progress bar: dark track with rim, gold fill from the **right** (RTL) | x 380–1400, y 180–207, fill ≈ 53 % | 119.6 × 3.2 |
| Tab bar (glass pill, dividers) | x 93–1585, y 306–404 | 175 × 11.5 |
| Active tab: gold pill with trophy + label | x 1197–1585, y 306–402 | 45.5 × 11.3 |
| Achievement card | 654 × 314; right card x 871–1517, left x 159–813, y 449–763; gap 58 | 76.7 × 36.8; gap 6.8 |
| Card green strip (earned) | 16 px on the **left** edge, full height | 1.9 |
| Card emblem (gold arch frame + picture) | ≈ 165 × 162, top centre | 19.3 × 19 |
| Card title (cream) | ≈ 42 px glyph, y 640 | 4.9 |
| Pills «★ 100» and «مكتمل ✓» | y 680–740; 154 and 210 wide | 7 tall; 18 / 24.6 |
| Arrow buttons (glass, ‹ at the left = next, › at the right = previous) | centres (83, 597) and (1591, 597), Ø 80 | 9.4 |
| Dots (active gold, first page at the **right**) | y 807, pitch 39, Ø ≈ 20 | 2.3 |

Everything fits in one screen (no vertical scroll). Phone 915×412: same layout in u; tap targets ≥ 48 dp; check at text size 110 %.

## 3. States
- **Header:** level and next-level points from the points (Q2); bar from Q1; level 99 → «المستوى الأقصى», bar full.
- **Tabs:** one selected (gold pill, glides to the tapped tab); swipe left/right changes tab; content cross-fades (Angular: scale 0.95 → 1, 400 ms).
- **Card earned:** green strip, «مكتمل ✓» pill, full colour. **Card in progress:** no strip, progress bar + «n %» in place of the pill, emblem dimmed and desaturated as the locked medals of 27 (0.35 / 0.6), small padlock. **Card tap:** detail sheet (Q7).
- **Carousel:** page 0 at the right; arrows disabled (dimmed) at the ends; dots; drag with finger/mouse.
- **Tab الأوسمة:** opens 27 (Q8). **النقاط:** summary + activity cards (Q5). **المجموعة:** grid with rarity (Q4).
- **Level up** (points cross a level threshold, review aid `?points=`): short gold burst on the level emblem, the number rolls up, `Sounds.passed` + `Haptics.success` (same piece as the badge celebration of 27).

## 4. Motion (proposal, as 11 and 27; no endless animation, `PERFORMANCE.md`)
- Entry: header panel fades and rises, **points count up** 0 → value (700 ms easeOut), the **bar fills** to its value (900 ms easeOutCubic), tabs fade, cards pop in staggered (60 ms, 1.2u rise + fade), dots last.
- Tab change: gold pill glides (as the 04 selection), `Haptics.tap`, content cross-fade.
- Carousel: `PageView`-like drag with snap; arrows and dots animate the page (350 ms easeInOutCubic); card tap = press scale 0.98.
- One controller per small `AnimatedBuilder`; `RepaintBoundary` on the header, the tab bar and each card; no blur on live content.

## 5. Code, reused pieces, new assets
| Element | Source |
|---|---|
| Header panel, arch bump, mosque skyline, crescent | **reuse** 03 pieces: `ui/decor/header_arch.svg`, `mosque.webp`, `crescent_star.svg`; gold rim = `GoldRimPainter` of 11 |
| Background, girih / lattice, corner ornaments | **reuse** 03/11 background (`bgTop → bgBottom`) + `girih_tile.svg` tint (the reference has a faint carved lattice all over) |
| Progress bar | **reuse** 27 `_ProgressBar` / 03 progress token (moved to a shared widget, same look) |
| Tab bar, active pill | code, glass token + gold fill (as the 11 tabs) |
| Tab icons: trophy, medal, book | **reuse** `ui/nav/leaderboard.svg`, `ui/nav/achievements.svg`, `ui/leaderboard/book.webp` or `nav/quran.svg` (cream, `currentColor`) |
| Tab icon: coins | code (3 stacked ellipses, one glyph painter) or `coins_gold.webp` of 11 (owner's choice at review) |
| Cards: fill, rim, radius, pills, green strip | code, card token of 03 + rim tokens; completed green from 10's «correct» green if it matches, else a new token (tell the owner) |
| Star in the pills | **reuse** `ui/glyphs/star.svg` (as 11) |
| Check ring, padlock, burst, selection glow, divider, reward box | **reuse** 27 painters (`_CheckRingPainter`, `_BurstPainter`, `kitPadlock`, `_Divider`, `_RewardBox`), promoted to shared widgets |
| Arrow buttons, dots | code (glass button token of 02/11, chevron painter of 11) |
| Level emblem (eight-pointed star) | **new asset P2** (ChatGPT), number drawn in code. Fallback: code painter (two rotated squares, gold rim) |
| Points medal (gold ring + laurel + star disc) | **new asset P1** (ChatGPT), number drawn in code |
| Card emblems ×5 (gold arch frame + picture) | **new assets C1–C5** (ChatGPT); the dimmed in-progress state is done in code |
| Level, points, bar, titles, descriptions | from the app data (Angular service), never from the reference |

Prompts: `docs/flutter/prompts/13-achievements/images-v1.txt` (also pasted in the chat). Attach the **app screenshots**
(`docs/flutter/app-references/`: 03, 11, 12, 27) as the style, the old reference only for the layout idea.

## 6. Conflicts with the confirmed tokens (owner decides; registered in `STYLE-CONFLICTS.md` when built)
| # | What | Token | Reference | Proposal |
|---|---|---|---|---|
| N1 | Header panel and tab bar rim | gold rim 1.2 px + 1 px, glow 15 % | ≈ 3 px gold, soft glow | as 11: reference values (owner chose them for 11) |
| N2 | Active tab | flat amber | vertical gold gradient | as 11 K3: flat `amber` + gold rim |
| N3 | «Earned» green (strip, pill, check) | none confirmed | bright green ≈ #22C55E | 10's «correct» green if close, else one new token `doneGreen` |
| N4 | Card fill | `cardTop → cardMid` (03) | dark green with a faint lattice | token + `card_pattern` tint |

## 7. Questions for the owner (recommendation first)
1. **Progress bar**: level progress (points between this level and the next), or unlocked / total achievements as Angular? *Recommended: level progress*: the bar sits between the level and «التالي».
2. **«n التالي» bug**: Angular shows 1089 at 511 pts, but level 4 starts at 900. *Recommended: fix it* (level L starts at (L−1)²·100, next = L²·100 − points → **389**) and say so in the docs; or keep 1089 as the reference.
3. **Two lists of achievements**: Angular has 5 achievements (13 cards), 27 has 12 badges (invented by Claude); three overlap (بداية الرحلة 5 lessons, المتفوق, سيد التجويد) with different rewards. *Recommended: keep both lists; the 13 cards follow Angular; the three overlapping ones become the same event with the same reward (paid once)*. Alternative: drop M01 / M11 / M12 from 27.
4. **Tab المجموعة**: *recommended: build it as Angular* (grid of all 5 achievements + 12 badges with rarity common → legendary, padlock when locked, tap = detail), reusing the 27 tile. Or «coming soon» for now.
5. **Tab النقاط** (this is also screen 26, points history): *recommended: build it now with a mock ledger* (earned / bonus / spent totals + activity cards, Angular titles) and a small shared points ledger `userPoints` (start at 511, as the leaderboard user), so that 11, 22 (+10), 27 (rewards) and 13 read one number. Or «coming soon».
6. **Points of the demo**: start at **511 / level 3** (matches the reference and the leaderboard user) as a mock; real progress later (BACKLOG). OK?
7. **Detail of a card** (not in the reference): *recommended: a sheet over the page* with the big emblem, description, progress, reward, date earned (Angular modal), **without the share button** (needs a plugin → BACKLOG).
8. **How الأوسمة opens 27**: the 27 screen needs the full height (4-column grid + detail panel), the area under the tabs is only 45u. *Recommended: the tab opens 27 full screen* (as 12 opens from 03); back = the same way back as 12 (swipe / Android back / tap «الإنجازات» in the rail), and 13 reopens on that tab. Alternative: shrink 27 inside the area (loses the approved layout).
9. **Tier look**: should the card frame change with the tier (bronze, silver, gold, platinum, diamond) so the next card looks different, as you asked for the badges? *Recommended: yes, subtle metal tint on the arch frame* (3 more prompt variants later); or all gold as the reference.
10. **Level-up celebration** and **count-up / bar-fill entry** (section 4): OK?
11. **Conflicts N1–N4** (section 6): accept the proposals?

## 8. Plan of the work (after the owner's yes)
1. Shared points ledger + level maths (`lib/gamification/`), unit tests for the formula (levels, next points, cap 99).
2. Promote the reusable 27 / 11 pieces to shared widgets (no visual change) and run the 27 tests.
3. Screen 13: header, tabs, carousel, card, detail sheet; hook the rail (`section 4 → 13`), 27 from the tab; review aids `?section=4`, `?achTab=`, `?points=`.
4. Placeholders from the owner's assets (P1, P2, C1–C5) until they arrive; tabs النقاط / المجموعة (per Q4–Q5).
5. Capture at 1844×853 and 915×412, number checks, then **ask the owner before the critic** (phone 915×412 only), APK when asked.

## 9. Level detail page «المستوى الثالث» (new reference from the owner, 2026-11-27; proposal, not decided)
Reference: `13-achievements/reference-level-detail.webp` (1303×1207, not the 1844×853 of the others; visual only). Opened by tapping the
level emblem of the header of 13. Same family as 27: ribbon + subtitle, **left panel with arch top** (level medal, name, description,
progress «1089 / 1500», divider, reward box «10K»), **right panel with 3 tabs** (الدروس / الإنجازات / ترتيب المستوى) and a **scrolling list of rows**
(completed: green check + «مكتمل»; in progress: gold rim, play button, mini bar «4 / 6»; locked: padlock + «مقفل»).
- **Reused:** ribbon A1, lattice (top and bottom), the 27 detail panel (medal, divider, reward box, 11 coins), 27 `_ProgressBar`, filter tabs of 27 with icons, rows like the 05/06 lesson cards (same three states, check, play, padlock), gold rim tokens.
- **The level medal is the empty gold medal already in the library** (`ui/badges/blank_gold.webp`, rosette + laurel + green ribbon): number drawn in code. So **P2 (eight-pointed star) is dropped** if the owner prefers this one medal for the header of 13 too (one style).
- **Row emblems** (scalloped octagon with a Quran / letter ن / م / arrows / dots): code frame + letters in text + existing glyphs; no new asset for now.
- **Open points:** (a) «1089 / 1500» again uses the Angular numbers that do not match its own level formula (Q2); (b) in Angular a level is only a points range, it has no lessons: here a level is a **stage with lessons**, so which lessons, from which course (level N = course N?); (c) tabs الإنجازات (of the level) and ترتيب المستوى (level ranking) have no data: «coming soon» (screen 14) in the first version; (d) the reference is almost square: in landscape 1844×853 the list **scrolls** and shows ~3 rows (header and left panel fixed).

## 10. Plan v2 (2026-11-28, session from `master` 74c107b; waiting for the owner's yes)
Starting point: v1 on `claude/flutter-13-achievements-xa7myj` (base a20159c, 79 commits behind `master`). GitHub mode B this
session: work on the local branch `flutter/13-achievements`, delivered as patch files.

**Differences of v1 from the reference** (seen on `compare-13-v1.jpg`, `compare-level-v1.jpg`; to be measured with numbers at build):
| # | Element | Reference | v1 | Proposed action |
|---|---|---|---|---|
| D1 | Card emblems | gold arch frame + picture (C1 seedling + book, C2 Quran on rehal + mosque) | placeholders = medals of 27 inside a code arch tinted by tier | assets **C1–C5** (prompts below); the frame comes with the asset, the code arch is removed; tier tint = later prompt variants (BACKLOG) |
| D2 | Header arch | stepped arch, mosque skyline (dome + minarets) with crescent, lighter green | arch too wide and flat, single mosque too dark | code: reshape the arch on the reference; mosque: reuse `mosque.webp` of 03 brighter, or a new skyline asset (owner decides, Q-B) |
| D3 | Points medal | gold ring + laurel + small star disc (P1) | `blank_gold` (rosette + green ribbon), approved 2026-11-27 for the level only | Q-A |
| D4 | Level emblem | eight-pointed star (P2) | `blank_gold` (P2 dropped, ✅ 2026-11-27) | none (decided) |
| D5 | Card emblem size | ≈ 19u | smaller | resize to the reference with the real assets |
| D6 | Arrows | both bright | the arrow at the end is dimmed | Q-C |
| D7 | Tab icons | filled cream glyphs (book, coins, medal, trophy) | outlined book, stacked lines | reuse library glyphs closest to the reference; missing ones as prompts (only if the owner wants) |
| D8 | Level page rows | description line + letter emblem (ن, م…) | unit title + «3 دروس», code icons | keep v1 (units have no description/letter in the data, approved: real units); BACKLOG |

**Steps (after the yes)**
1. Merge `master` into the branch: conflicts in `main.dart` (rail routes: 13 + the newer 29/30/31/28 hooks, keep both) and the
   docs (appended rows: keep every row, older first). `flutter analyze`, `flutter test` (27, 13, points, the rest).
2. Code fixes D2, D5, D6, D7 on the reference, number checks at 1844×853 and 915×412, text size 110 %.
3. C1–C5 when the owner sends them: key magenta (`scripts/assets/key-magenta.py`), trim, `assets/ui/achievements/`, `ASSETS.md`;
   in-progress state dimmed in code (0.35 / 0.6 as 27).
4. **Light theme** of 13 (and of its level page) from the confirmed light tokens (as 29 / 31), only if the owner says yes (Q-D).
5. Rail count «الإنجازات» = earned achievements (easy win E1, same number source).
6. Captures, then **ask the owner before the critic** (phone 915×412), APK on request; patches to the owner.

**Questions for the owner**
- Q-A Points medal: keep `blank_gold` for points and level (one style, built), or generate **P1** (ring + laurel, as the reference)?
- Q-B Header mosque: brighter `mosque.webp` of 03, or a new skyline asset (prompt)?
- Q-C Arrows at the ends: dimmed (v1) or always bright (reference)?
- Q-D Light theme of 13 now, or in the `flutter/light-theme` branch with the rest of the app (27 is still dark only)?
- Q-E Profile 29 shows «مستوى مبتدئ» (starting level of 30), 13 shows level 3 from the points: align 29 on the numeric level, or keep both?

## 11. Redesign (2026-11-28): replaces the layout of §2 and the open questions of §10
**Status: v2 built 2026-11-28 (dark + light), owner review pending; critic not run.** Comparison `13-achievements/compare-redesign-v2-{dark,light}.jpg`,
phone `phone-redesign-v2.jpg`; captures `node tools/flutter-review/achievements-capture.js <outdir>`.
References (visual only; texts and numbers from the app): `13-achievements/redesign-a-achievements-{dark,light}.webp` (tab
الإنجازات), `redesign-b-points-*` (tab النقاط = 26), `redesign-c-collection-*` (tab المجموعة), `redesign-d-level-*` (level page).
1844×853 except `redesign-a-achievements-light` (1870×841: measure in u on its own height). **Follow the app's own visual
language; keep only the skeleton and organisation of the references** (owner): no 3D illustrations, glossy effects from the tokens.

| Part | Decision |
|---|---|
| Background | as 30 / 31 (big gold oval arc, lattice corners, bottom wave, mosque silhouette): reuse their pieces |
| Header (every tab) | as `redesign-b/c`: panel with arch bump + mosque, points medal (511) left, level medal (3) + «المستوى» + «389 للتالي» right, level bar between; same on every tab; no title / logo, no «التالي» button or dots (owner: «decidi tu», Claude's choice) |
| Tabs | glass bar, 4 tabs with dividers, active = gold pill (as v1) |
| Tab الإنجازات | **5 cards in one row** (owner): arch top, emblem, title, divider, state (earned: green rim + «مكتمل ✓»; in progress: bar + «n%»; locked: grey, padlock emblem, 0%), points pill «★ n». No carousel |
| Emblems | the medals of 27 inside the arch (as `redesign-c`), locked = the locked medal; no new asset now (owner) |
| Tab النقاط | 3 summary cards (earned green, bonus gold, spent red), «آخر النشاطات» divider, activity cards carousel with arrows and dots |
| Tab المجموعة | «المجموعة n / 14», grid 6 × 2 of medals with rarity pills |
| Tab الأوسمة | opens 27 (unchanged) |
| Level page | as `redesign-d` (ribbon, subtitle, left panel medal + progress + reward, right panel 3 tabs + rows): v1 already close; restyle background |
| Light theme | from the `*-light` references and the confirmed light tokens of 29 / 30 / 31; the toggle of 23 switches it |

Conflicts to note in `STYLE-CONFLICTS.md` at build: rarity pill colours, red of «spent», green rim of earned cards (N3).

**Steps (after the owner's yes):** merge `master` (conflicts `main.dart` + docs rows) → tests → header + background → tab
الإنجازات (5 cards) → النقاط → المجموعة → level page → light theme of all of them → number checks 1844×853 and 915×412, text 110 %
→ ask before the critic → APK on request → patches to the owner.
