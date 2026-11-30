# Screen 13 achievements: critic round 4 (critic-redesign-v4, 2026-11-29)

Reviewer: independent critic sub-agent (did not write the code). Branch `flutter/13-achievements`, captures
`capture-v18-{a,b,c,d}-{dark,light}.png` (desktop 1844×853, latest build, ChatGPT arches + `star8_*` wired).
Focus of this round (owner): **geometry**: position, size, radii, gaps, type sizes, optical centring, line widths.

**Units and normalisation.** 1 u = 8.53 px (1 % of 853). y values are absolute u in both images (same height, no
scaling; `a-light` reference scaled 841 → 853). x values: the Flutter content area is x 0–1688 (rail from 1688); the
references' rails start at 1700–1705 (b, c, d) or are absent (a, content 102–1745). Horizontal sizes are therefore
compared in u directly for b/c/d (rail difference 1.4–2 u, ignored), and for **a** as a share of the row width (cards
ref 18.6 % vs Flutter 18.2 % of the row: OK). Horizontal *positions* are compared to a local anchor (card edge, tile
edge, arch apex, panel edge), never to the screen edge, except where the anchor itself is the issue (d ribbon, d page
margin). Measured with PIL masks / row profiles and read from 0.85–2× crops with u ticks (precision ≈ ±0.2 u).
Evidence (reference first / top, Flutter second, magenta ticks = absolute u): `critic-redesign-v4/*.jpg`.

**Not scored** (owner ✅ in DECISIONS.md): 5 cards in one row; same header on every tab without title/logo and without
«التالي» + dots; 27 medals as emblems; light theme now; light side rail (on `flutter/light-theme`); green «earned»
everywhere; header mosque asset and level-page ribbon asset kept (their **placement/size** and the title text inside the
ribbon are scored).

**Since v3, fixed and now matching (no action):** header panel / bar / medals / tabs geometry (all within 0.3 u);
a-card box, title, progress row, pill (within 0.5 u); b summary tiles box and activity cards box (within 0.3 u);
c tile box 24.4 u tall, tile arch (code) 14.9 u vs 14.6 u, title +15.4 vs +15.0 u, pill 12.1×3.9 vs 11.9×4.4 u;
d left panel (tent arch apex 16.6 u = ref, medal 22.5 u = ref, title / description / progress / divider / reward box all
within 0.4 u), d ribbon box (76 u × 11.8 u, top 2.5 u), d 8-point stars (`star8_*`: 9.8 u vs 9.6 u, same place).
The v3 high items (points 2, 4, 5) are closed.

---

# Fix list (high and medium, apply directly)

| # | Sev. | File · widget / constant | Change (exact values) |
|---|---|---|---|
| 1 | **high** | `achievements_screen.dart` · `_CollectionTab` | Row 2 is cut by the screen bottom (tile rims at 50.2 u / 77.4 u, ref 46.8 / 73.2 u, ref row 2 ends 93.6 u). Grid `Positioned top: u*4.6` → `u*3.2`; `GridView padding top u*0.6` → `0`; `childAspectRatio: tileW/(u*25.25)` → `tileW/(u*23.45)` (visible tile 22.4 u); `mainAxisSpacing: gap` → `u*1.05` (visible gap 2.1 u = ref, the 1.05 u cusp space adds to it); keep `crossAxisSpacing` 1.9 u. Result: row 1 48.25–70.65 u, row 2 72.75–95.15 u, fully visible above the 4 u fade. |
| 2 | **high** | `_CollectionTile` (inner layout for 22.4 u) | medal `top u*(light?1.85:4.25)` → `u*(light?1.5:3.75)`, size `light?12.2:9.4` → `light?11.0:9.0` (left `b.maxWidth/2 - u*(light?5.5:4.5)`); title `top 13.85` → `12.6`; pill `top 19.5` → `18.0`, `height 4.1` → `3.9`, radius 1.9 → 1.95 u. Bottom margin 1.5 u (ref 1.4 u). |
| 3 | medium | `_CollectionTab` title «المجموعة 5 / 14» | `right: padR + u*1` → `padR + u*4.8` (ref inset 4.8 u from the grid edge); `top: -u*0.5` → `-u*0.9` (centre 45.3 u; ref 43.4 u is impossible with the shared tabs, bottom 43.1 u); font `u*3.6` → `u*3.45` (text 28.2 → 26.9 u). |
| 4 | medium | `_AchievementCard` dark arch (`_ArchImage` box) | Ref arch is wider and lower-profile (15.0 u at the shoulders, apex 49.3 u, feet 60.5 u; Flutter 13.1 u, 48.8 → 61.9 u). `left: cw/2 - u*7.6, width: u*15.2, top: u*0.9, height: u*13.6` → `left: cw/2 - u*8.4, width: u*16.8, top: u*1.7, height: u*12.0`, and in `_ArchImage` `fit: BoxFit.contain` → `BoxFit.fill` (card arch only). Medal unchanged (top 4.1 u). |
| 5 | medium | `_AchievementCard` light: cusp + arch | Ref light card outline swells into a cusp: apex 2.0 u above the rim, half-width 4.6 u at 0.5 u above it, base ≈ 12 u. Draw the card light outline as `_ArchTilePainter` light with `cx±6.0u`: `lineTo(cx-6.0u,t)`, `cubicTo(cx-3.6u,t, cx-1.6u,t-0.9u, cx-0.4u,t-1.8u)`, `quadraticBezierTo(cx,t-2.1u, cx+0.4u,t-1.8u)`, mirror; same rim (#C9A04A-ish `achLProgRim` / done green). Arch box light: `width 16.2u, height 12.0u, top 1.3u, BoxFit.fill` (ref 16.0 u wide, apex 48.8, legs to 60.4 u). |
| 6 | medium | `_Pill` (dark, a-cards points pill) | Ref pill: top edge lit gold #D9BE57, sides #354F2C, fill #023220; Flutter rim `leaderRowEdge` invisible (#0C3B2D), fill #04291D. Dark: `border` → gradient rim via `foregroundDecoration`/CustomPaint: top `Color(0xFFD9BE57)` → sides `Color(0xFF4A5A30)` 0.2 u; fill `Color(0xFF033422)`. |
| 7 | medium | `_PointsTab` section title «آخر النشاطات» + `_SideLinePainter` | Diamonds sit 8.2 u from the text in the ref (Flutter 3.5 u) and are 2.3 u (Flutter 1.2 u). `SizedBox(width: u*2.4)` ×2 → `u*6.6`; title font `u*4.0` → `u*4.3` (text 24.6 → 26.4 u); `_SideLinePainter`: `d = u*0.6` → `u*1.1`, line `cy ± u*0.15` → `cy ± u*0.22` at the diamond end, colour for this use `Color(0xFFE4B43C)` (dark) / `Color(0xFFD9A441)` (light). |
| 8 | medium | `_SummaryTile` row | Ref icon centre 14.8 u from the tile's right edge (Flutter 9.3 u). `SizedBox(width: u*3.6)` (right) → `u*9.0`; `SizedBox(width: u*6)` (left) → `u*4.0`; value font `u*5.2` → `u*4.8` (cap 3.8 → 3.5 u); label `offset -u*0.6` → `-u*0.1` (value→label 4.7 → 5.2 u). |
| 9 | medium | `_ActivityCard` arch + text | Arch box `width u*11.0, height u*13.4, BoxFit.contain` (visible 9.0 u) → `width u*11.3, height u*12.8, BoxFit.fill` (ref 11.3 × 12.7 u, apex 71.2 u). Text: title `readex(u*3.4)` → `u*2.95` (34.9 → 30.1 u wide); points `u*4.0` → `u*4.4`, star `3.2` → `3.8u`; add `SizedBox(height: u*0.6)` after the points row; `SizedBox(height: u*0.4)` → `u*1.0` before the date; left end `SizedBox(width: u*2.4)` → `u*3.7` (star 4.0 u from the card edge). Gives +40 at 72.2 u, title 77.0, date 82.4 (ref) instead of 73.7 / 78.4 / 82.9. |
| 10 | medium | `achievements_screen.dart` header mosque | Dark 1.3 u too low (spike 4.9 vs 3.4 u, dome base 18.1 vs 17.1 u): `AchMetrics.mosqueTop 4.7` → `3.4`. Light 1.9 u too low and 5 % small, fades too early (ref solid tan to 14 u): light top `2.5` → `1.0`, width `40` → `42`, light ShaderMask `stops [0.55, 1.0]` → `[0.70, 1.0]`. Keep x (minaret 4.6–5.0 u left of the apex = ref 4.8 u). |
| 11 | medium | `level_screen.dart` ribbon title (`LeaderRibbon` args) | Text 1.1 u above the band centre in the ref (Flutter 0.65 u) and 8.5 % bigger. Dark: `titleScale 0.98` → `1.06`, `centre 0.35` → `0.30`. Light: `titleScale 0.98` → `1.03`, `stretchX 1.10` → `1.15`, `centre 0.385` → `0.355`. Target dark text 39.5 × 5.1 u, centre 7.45 u; light 42.7 × 5.7 u, centre 7.75 u. |
| 12 | medium | `level_screen.dart` ribbon + subtitle x | Ref ribbon centre is 6.7 u right of the panels' centre and clears the mosque by 7.6 u; Flutter is centred and its left tail touches the mosque dome. Ribbon `left: (w - u*76)/2` → `(w - u*76)/2 + u*7.5`; subtitle `left: 0` → `left: u*15` (centre +7.5 u). Subtitle `top 15.6` → `14.8u` (centre 17.1 u = ref) and `GoldSubtitle` text ×1.05. |
| 13 | medium | `level_screen.dart` corner mosque | Ref 21.4 u wide, spike 1.4 u, base 17.5 u (16 u tall); Flutter 17.3 u, base 12.4 u (30 % small, high). `left 43.0, top 1.2, width 21` → `left 40.6, top 1.4, width 26` (height `u*26*542/900`), ShaderMask stops `[0.66, 0.9]` → `[0.72, 0.95]`. |
| 14 | medium | `level_screen.dart` page margin | Ref left panel at 7.2 u from the content edge (Flutter 4.3 u). `left = u*4.2` → `u*7.0`; `leftW 57.6` → `56.4` (right panel stays 127.5 u wide; ref 127.2 u). |
| 15 | medium | `_RightPanel._tabs` | Ref pills 30.1 / 29.9 / 34.2 u, gap 2.8 u; Flutter 25.4 / 28.3 / 33.2. `_widths = [25.5, 28.5, 33.5]` → `[30.1, 29.9, 34.2]`, gap `2.4` → `2.8`; label `readex(u*3.0, weight: i==tab?560:420)` → `u*3.2, weight: i==tab?620:560` (ref labels semi-bold in both themes; light label text 20.2 → 22.8 u). |
| 16 | medium | `_UnitRow` | Rows start 1.4 u too high (32.8 vs 34.2 u) and the title is 8.5 % too big. `_UnitList` padding top `u*1.0` → `u*2.4`; title `readex(u*3.9)` → `u*3.6`; `Padding horizontal u*2.4` → `u*3.2`; `SizedBox(width: u*2.4)` after the emblem → `u*3.4` (text 3.6 u from the star, ref); row gap so the pitch is 13.7 u (ref) instead of 14.1 u. |
| 17 | medium | asset A12 (optional) or code | Summary-tile icon frame: ref = thin scalloped 12-lobe seal (line 0.25 u, dark fill, flat line-art coins), Flutter = thick spiky 3D star with 3D coins. Prompt below; code fallback in the b table. |

Low items are in the tables only.

---

# State a · tab الإنجازات

Evidence: `a-card-dark.jpg`, `a-card-light.jpg` (card 2 «المتفوق», ×2).

## a dark
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Card box | top 48.0, bottom 82.3, 35.9 u wide = 18.6 % of row, gap 3.5, radius ≈ 4.2 | 47.5 → 81.7, 32.8 u = 18.2 %, gap 3.5 (3.9 px more), radius 4.2 | — | OK (0.5 u high: optional `_AchievementsRow.top 3.5` → `4.0`). |
| Card rim | gold 0.3 u + soft glow, lit top | 0.24 u + inner line | low | `width u*0.24` → `u*0.3` dark. |
| Card arch | apex 49.3, shoulders 15.0 u wide at 57.5, feet 60.5 (feet flare to 16.7 u), thin line, no fill | apex 48.8, max 13.1 u at 56.5, legs 13.9 u to 61.9, filled green dome | medium | Fix #4. |
| Emblem | 7.6 × 9.1 u, 52.2–61.3 | 9.1 × 9.4 u, 51.6–61.2 | — | OK (approved medals). |
| Title | centre 64.7, 13.5 u wide, glyph 3.0 u | 65.0, 13.8 u, 3.2 u | — | OK. |
| Divider | 68.0, 18.2 u wide, bright gold, diamond 1.0 u, arrow tips | 67.3, 14.4 u, dim | low | `width u*15` → `u*18`, `left cw/2 - u*9`, `GoldDivider(u: u*0.8)` → `u*1.0`, `top 19.4` → `20.0`. |
| Progress bar | 21.0 × 1.9 u, centre 71.4 | 20.6 × 2.3 u, 70.7 | low | `_ProgressLabel` bar `height u*2.4` → `u*2.0`, `BadgeProgressBar u: u*0.7` → `u*0.58`; row `top 20.4` → `21.0`. |
| Points pill | 16.8 × 6.0 u, centre 77.7, gold-lit rim | 17.6 × 5.4 u, 77.3, no visible rim | medium | Fix #6; `height 5.9` already, measured 5.4 because of the faint rim. |
| Pill text «300» | digits 2.9 u, star 3.0 u | 2.6 u, 3.0 u | low | `_PointsLabel` `u*3.8` → `u*4.1`. |
| Earned green tab | 0.9 u peek | 0.9 u | — | OK. |

## a light
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Card outline cusp | apex 46.3 (2.0 u above the rim 48.3), half-width 4.6 u at 0.5 u above | flat top 47.5 | medium | Fix #5. |
| Inner arch | thin gold line 0.2 u, no fill, 16.0 u wide, apex 48.8, legs to 60.4 with small feet | asset with cream fill, 15.0 u, 48.8 → 61.7 | medium | Fix #5 (box); the asset's cream fill is faint, keep. |
| Divider | none | present | low | hide `GoldDivider` when `light`. |
| Progress bar | 19.5 × 2.3 u, centre 69.9 | 20.6 × 2.3 u, 70.7 | low | as dark (`top 21.0` moves it +0.6, so for light use `20.0`). |
| Pill | 18.5 × 5.9 u, centre 76.7 | 17.9 × 5.7, 77.2 | — | OK. |
| Title | 14.1 u wide | 13.9 u | — | OK. |

Score a: dark **8.2**, light **7.6**.

---

# State b · tab النقاط

Evidence: `b-header-mosque-dark.jpg`, `b-header-mosque-light.jpg` (×1.2), `b-tiles-activity-dark.jpg` (×1.4),
`b-tiles-activity-light.jpg` (×1.3), `b-section-title-dark.jpg` (×1.3).

## Header (shared by a, b, c)
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Panel / bar / medals / tabs | panel 14.7–31.9, bar 19.9–23.4, tabs 34.2–43.1 | same within 0.3 u | — | OK. |
| Arch | rise to 0, half-width 20.3 u at 5 u, 29.5 u at 10 u; **foot**: line comes down to 12.5 u then a 5.4 u shelf into the rim at 14.6 | 20.5 / 29.3 u; smooth S foot | low | `ArchPanelPainter` onion foot: add a 5.4 u flat shelf at 12.5 u before the final quarter-round into the rim (optional). |
| Arch centre | apex 2.7 u left of the panel centre (dark; c 1.3 u, light b 3.3 u: inconsistent) | panel centre | low | keep. |
| Mosque dark | spike 3.4, dome 11.7 u wide, crescent 6.8, dome base 17.1, platform bottom 18.6 (1.2 u above the bar), minaret 4.8 u left of the apex | spike 4.9, dome 11.7, crescent 8.3, base 18.1, platform 19.5 (on the bar), 5.0 u left | medium | Fix #10. |
| Mosque light | spike 0.5, dome 14.8 u, crescent 4.9, base 17.6, platform 17.4 u wide, bottom 19.3; solid tan to ≈ 14 u | spike 2.4, dome 14.1, crescent 6.3, base 19.0; fades from ≈ 12 u | medium | Fix #10. |
| Bar track light | cream inset, white top / #CDBB9C bottom line | flat #EDE5DC | low | add 1 px white top + `Color(0xFFCDBB9C)` bottom line. |

## b dark
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Summary tiles box | 46.1–60.5, widths 57.8 / 55.7 / 58.1 u, gap 3.3, radius 3.8 | 46.4–60.5, 57.1 each, gap 3.3, radius 3.4 | low | radius `u*3.4` → `u*3.8`. |
| Summary icon | frame 11.3 u, centre 14.8 u from the right edge, thin scalloped seal | 10.9 u, 9.3 u from the edge, spiky 3D star | medium | Fix #8 (place) + #17 (style). Code fallback: draw a 12-lobe seal (R 5.4 u, lobe depth 0.35 u) stroke 0.25 u `achArchGold`, fill #06301F, coin icon padding 3.0 u. |
| Value / label | «+195» cap 3.5 u, centre 50.5; label 55.7; gap 5.2 | 3.8 u, 51.4; 56.2; gap 4.7 | medium | Fix #8. |
| Section title | text 26.4 u, centre 64.4; diamond 2.3 u at 8.2 u from text; bright tapered lines 29 u | 24.6 u, 64.1; 1.2 u at 3.5 u; thin dim lines 29 u | medium | Fix #7. |
| Activity cards box | 69.0–86.6, 53 u wide, gap 4.5 | 69.0–86.4 | — | OK. |
| Activity arch | line arch 11.3 × 12.7 u, apex 71.2, 3.3 u from the right edge | 9.0 × 13.1 u, apex 71.2, 3.2 u | medium | Fix #9. |
| Activity icon | line-art Quran 6.0 u, centre 78.9 | 3D Quran 6.7 × 3 u, 78.4 | low | icon padding `(2.2, 4.4, 2.2, 2.6)` → `(2.0, 4.6, 2.0, 2.2)` u (taller icon area). |
| Activity texts | +40 72.2 (cap 3.2 u, 4.0 u from the left edge); title 77.0, 30.1 u wide; date 82.4 | 73.7 (2.8 u, 2.7 u); 78.4, 34.9 u; 82.9 | medium | Fix #9. |
| Arrows | Ø 7.7 u at y 78.3, both bright | Ø 7.7 u at 77.6, right one dimmed | low | arrows centre `midY` +0.7 u; the dim right arrow is the first-page state, OK. |
| Dots | y 92.1, Ø 2.6 u, pitch 5.3 u, centred on the cards (x 855 ≈ cards 865) | 91.9, Ø 2.4 u, pitch 4.9 u, centred on the screen (843) | low | `padding horizontal u*1.15` → `u*1.35`; centre the dots row on the card row (`left 17.6u / right 12.3u` of the pager instead of full width). |

## b light
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Layout | tiles 47.2–61.3, cards 71.9–88.7 (ref light is ≈ 1–3 u lower than ref dark and its tiles 54 u wide) | as dark | low | follow the dark reference (one layout); no change. |
| Summary icon | cream scalloped seal 10.8 u, 11.3 u from the edge, line-art coins | spiky 3D star, 6.4 u from the edge | medium | Fix #8 / #17 (light variant). |
| Activity frame | closed onion rosette 10.8 × 11.5 u | `arch_activity_light` 10.6 × 12.6 u | low | with Fix #9 it becomes 11.3 × 12.8; fine. |
| Activity icon | line-art 6.3 × 5.4 u | flat 3D rehal 6.7 × 3 u | low | as dark. |

Score b: dark **8.0**, light **7.7**.

---

# State c · tab المجموعة

Evidence: `c-grid-dark.jpg` (whole grid ×0.6), `c-tiles-dark.jpg`, `c-tiles-light.jpg` (×1.6).

Reference header in c is 3.2 u more compact than in b (tabs 31.1–39.9 u). With the owner's «same header on every tab»
that space does not exist in Flutter, so the fix compresses the tiles by 2 u instead of moving the title up.

## c dark
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| **Grid rows** | row 1 46.8–71.2 (24.4 u), gap 2.1, row 2 73.2–93.6 (20.3 u, no pills) | row 1 50.2–74.6, row 2 77.4 → cut at 100 (pills at 99 u) | **high** | Fix #1. |
| Tile inner layout | arch apex +1.1, medal +3.3 (9.6 u), title +15.0, pill +20.7 (4.4 u), bottom margin 1.4 | +1.2, +3.5 (9.1), +15.4, +20.5 (3.9), 1.9 | **high** (follows #1) | Fix #2 (values for the 22.4 u tile). |
| Columns | 6 × 27.6 u, gap 2.1 | 6 × 28.4 u, gap 1.9 | — | OK. |
| Title «المجموعة 5 / 14» | centre 43.4, 26.9 u wide, right inset 4.8 u | 45.6, 28.2 u, 0.9 u | medium | Fix #3. |
| Title line | one long line ≈ 107 u (x 450–1360) with a diamond at 64 % from its left end | 29 u line ending in a diamond near the text | low | in `_CollectionTab` replace `Expanded(_SideLine)` by a `CustomPaint` line from the text −3 u to `padL + 40u`, 0.22 u, gradient transparent → #E4B43C → transparent, diamond 1.0 u at 64 %. |
| Tile arch (code) | apex +1.1, 14.6 u, legs to +10.7 | +1.2, 14.9 u, +10.4 | — | OK. |
| Medal | 9.1 × 9.6 u | 8.8 × 9.1 u | — | OK. |
| Pill text | «عادي» 5.3 u wide | 5.9 u | low | `readex(u*2.7)` fine; with Fix #2 keep. |

## c light
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Grid rows | as dark | as dark (row 2 cut) | **high** | Fix #1. |
| Cusp | 4.4 u wide × 1.0 u high | 5.1 × 1.6 u | low | `_ArchTilePainter` light cusp `cx±3.0u` → `±2.6u`, `t - u*1.6` → `t - u*1.1`, control `t-0.6` → `t-0.45`. |
| Medal | 12.8 u wide, 1.4 u under the rim | 11.7 u, 1.2 u | low | with Fix #2 (11.0 u in a 22.4 u tile) the ratio stays as ref. |
| Rarity pill «عادي» | pale green fill / green text in the ref light | grey | low | conflict N6 (owner). |

Score c: dark **7.5**, light **7.5** (would be ≈ 8.3 with #1–#3).

---

# State d · level page

Evidence: `d-ribbon-dark.jpg`, `d-ribbon-light.jpg` (×1.4), `d-mosque-dark.jpg`, `d-mosque-light.jpg` (×2),
`d-rows-dark.jpg`, `d-rows-light.jpg`, `d-left-panel-dark.jpg`, `d-left-panel-light.jpg` (×0.9 / ×0.85).

## d dark
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| Ribbon box | 76.2 × 11.5 u, top 2.6 | 75.6 × 11.7, top 2.6 | — | OK (asset approved). |
| **Title in the ribbon** | 39.5 × 5.1 u, centre 7.45 u = 1.1 u above the band centre (8.55) | 36.4 × 4.7 u, centre 8.1 = 0.65 u above (8.75) | medium | Fix #11. |
| Ribbon x | centre 6.7 u right of the panels' centre; 7.6 u gap to the mosque | centred; tail touches the mosque | medium | Fix #12. |
| Subtitle | centre 17.1, 72.7 u wide | 17.9, 69.2 u | medium (with #12) | Fix #12. |
| Corner mosque | 21.4 u wide, 1.4 → 17.5 u | 17.3 u, 1.2 → 12.4 u | medium | Fix #13. |
| Page margin | left panel at 7.2 u, gap 3.5 u, right panel 127.2 u, right margin 4.1 | 4.3, 3.4, 128.4, 4.2 | medium | Fix #14. |
| Left panel | apex 16.6, body 22.9–93.2; medal 24.9–47.4; title 51.6; bar 28.3 × 3.9 u; reward box 48.3 × 12.8 | apex 16.6, 22.5–94.4; same within 0.4 u; bar 27.9 × **3.2** u | low | `_LeftPanel` bar `height u*3.5` → `u*3.9` (`BadgeProgressBar` u ×1.1); panel bottom `u*5.3` → `u*6.5` (ref 93.2). |
| Left panel rim | neon core #FCE249 0.45 u + inner bloom | gold rim, thinner, no inner bloom | low | v3 point 4 rim values still apply (inner glow 1.6 u #B8C040 28 %). |
| Tabs | pills 30.1 / 29.9 / 34.2 u, h 6.2 u, centre 28.7; labels semi-bold, «ترتيب المستوى» 20.7 u | 25.4 / 28.3 / 33.2, h 6.1, 28.1; regular, 20.2 u | medium | Fix #15. |
| Rows | first 34.2–46.8 (12.5 u), pitch 13.7 u; title 42 u wide at +4.0, subtitle +8.5; text 3.6 u from the star; star right pad 3.4 u | 32.8–45.2, pitch 14.1; title 45.6 u at +4.8, +9.2; 2.2 u; 2.3 u | medium | Fix #16. |
| 8-point star (`star8_dark`) | 9.6 u, centre x 1563 | 9.8 u, 1560 | — | OK (good size and place). |
| Lock pill / disc | 14.7 × 4.9 u, Ø 6.5 u, disc 3.0 u from the row edge | 15.6 × 4.6, Ø 6.2, 2.2 u | low | `_StatusPill` width `15.5` → `14.7`, height `5.0` → `5.0` (OK); `_Disc 6.2` → `6.5`. |

## d light
| Element | Reference (u) | Flutter (u) | Sev. | Fix |
|---|---|---|---|---|
| **Title in the ribbon** | 42.7 × 5.7 u, centre 7.75 (1.75 u above the band centre 9.5) | 38.1 × 5.4 u, centre 8.1 | medium | Fix #11. |
| Ribbon x / subtitle / mosque / margin | as dark (mosque 17.5 u base) | as dark | medium | Fixes #12–#14. |
| Tabs | labels bold dark brown, 22.8 u; raised pills with shadow | regular, 20.2 u; flat | medium | Fix #15; light pill shadow `0x1A8A5A22` blur 1.2 u y 0.4 u. |
| Rows / panel | ref light is ≈ 1.17× the dark (rows 14.7 u, stars 12.5 u, medal 24 u, panel to 95.2 u) | as dark | low | follow the dark reference (one layout). |
| Left panel rim | soft pale gold #FCE4B3 0.4 u + white inner band | #D3AB58, more defined | low | v3 point 4 light rim values. |
| Reward box | cream fill #FBF3E4, pale rim | white, stronger rim | low | fill `Color(0xFFFBF3E4)`, rim `achLTabRim` at 70 %. |

Score d: dark **7.8**, light **7.4**.

---

# Assets

No asset is required for the high items. One optional asset (Fix #17); the code fallback is in the b table.

**A12 — summary-tile icon seal, dark and light (optional).** Attach `docs/flutter/app-references/app-27-badges.webp`,
`app-11-leaderboard.webp`, `app_flutter/assets/ui/achievements/star_frame_dark.webp` (finish), then
`redesign-b-points-dark.webp` and `redesign-b-points-light.webp` last, «only for the idea: the round frames around the
coins in the three top tiles».
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. An empty round seal frame: a thin gold outline shaped like a circle with twelve small soft scallops (rounded lobes, shallow, about one twentieth of the radius deep), line thin and even, warm gold (#E2B23A) with a slightly lighter top (#F6D77A); inside a flat dark emerald disc (#06301F) with a very faint soft inner glow near the line. Nothing inside the disc. Flat, not glossy, not 3D. No text, no digits, no watermark.
(Second image, light variant: exactly the same seal with the line in soft gold #D9A441 and the inner disc warm cream #FFF6E6.)
```

# Conflicts with tokens (for the owner)
1. Fix #6 / #7 colours (#D9BE57, #4A5A30, #033422, #E4B43C, #D9A441) are not tokens: add them to `RateelColors`
   (`achPillRimTop`, `achPillRimSide`, `achPillFillDark`, `achLineBright`, `achLLineBright`).
2. Fix #11 changes `LeaderRibbon` arguments of the level page only (11 / 27 untouched).
3. Reference light vs dark layouts differ by 1–3 u (b, d): this review follows the dark reference for both themes
   (one layout); say so if the owner prefers the light reference proportions.

# Fidelity scores

| State | v1 | v2 | v3 | **v4** | Main remaining reasons |
|---|---|---|---|---|---|
| a dark | 7.0 | 7.8 | 7.9 | **8.2** | card arch narrow/tall; pill without lit rim; divider short. |
| a light | 5.5 | 7.6 | 7.7 | **7.6** | no outline cusp; arch narrower. |
| b dark | 6.5 | 7.2 | 7.4 | **8.0** | summary icon 5.5 u too far right and spiky; activity arch 9 vs 11.3 u; text sizes; section diamonds. |
| b light | 5.5 | 7.2 | 7.1 | **7.7** | as dark; mosque 1.9 u low. |
| c dark | 7.0 | 7.6 | 6.6 | **7.5** | row 2 cut by the screen edge; title inset. |
| c light | 5.0 | 7.4 | 6.7 | **7.5** | as dark. |
| d dark | 7.0 | 7.3 | 6.6 | **7.8** | title small/low in the ribbon; ribbon not offset; small high mosque; tabs widths; rows 1.4 u high, title big. |
| d light | 5.0 | 7.0 | 6.6 | **7.4** | as dark + tab labels light weight. |
| **Overall** | **6.1** | **7.4** | **7.1** | **7.7** | |

Open: **high 2** (c grid rows / tile inner layout, both themes), **medium 15** (#3–#17), the rest low. Asset: A12 optional.
