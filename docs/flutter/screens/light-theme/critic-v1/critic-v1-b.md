# Light theme critic v1 (part b): screens without their own light reference

Reviewer: separate critic sub-agent (did not write the code). Date 2026-11-29. Branch `flutter/light-theme`.
Scope: 03 courses, 05 units, 06 lessons, 07 video («video not available»), 12 daily challenges, 14 coming soon,
23 settings. Phone size only: 915×412 at DPR 2.625, so captures are 2402×1082 px. All px values below are in
capture px; for coordinates on the half-size sheet, divide by 2.

Targets:
- (a) **Layout** = the approved dark capture of the same screen.
- (b) **Style** = the 08 light family: `08-reading-lesson/reference-light.webp`, `app-08-reading-light.webp`,
  `app-10-test-results-light.webp`. For cards, tiles and background in light, also `31-daily-practice/reference-a-practice-light.webp`
  and `29-profile/reference-light.webp`.

Method: every colour was sampled from the pixels with PIL. Patches use the median of a 7×7 px box. For text and icons,
"ink" is the mean of the 2 % darkest (or brightest) pixels in the element's box, and the contrast ratio (CR) is WCAG,
measured against the median background of the box. Layout was checked by overlaying the edge maps of the dark and light
captures (FIND_EDGES > 40, 3 px tolerance) and searching shifts of ±6 px.

Skipped as approved: nothing. Every light-theme row in `DECISIONS.md` (2026-11-29) is 🟡 provisional. Where the code follows
one of those provisional choices, the item is scored and also listed under «Conflicts / owner decisions».

Comparison crops next to this report (top dark, bottom light): `b-03-title-white-dots.jpg`, `b-05-locked-disc.jpg`,
`b-06-locked-card.jpg`, `b-07-arch.jpg`, `b-12-tiles.jpg`, `b-12-streak-capsule.jpg`, `b-14-title-emblem.jpg`,
`b-23-chevrons.jpg`.

## Reference values (sampled)
| Role | 08 ref / 08 app / 10 app | 31 ref | 29 ref |
|---|---|---|---|
| Background | #FBF4E8 / #FAF1E4 (10 app #FBF2E5) | #FDF5EF → #FCEFE1 | #FEF2E6 |
| Card fill | #FCF5EA, #FDF6EB | tile #FAF6EC | #FEF4E8 |
| Card rim (top) | #E3D1BE | panel #E1C7B0 (token) | gold #BA8642 (token) |
| Screen title | copper #9F724D (CR 3.8), flat | dark brown #4B2A0C | #5B330D |
| Body / ink | #311B06 (CR 15) | #452608 | #572F0B |
| Pill text | ink #341B03 on #E4D0BC | – | – |
| Header ornaments | book #C0854E, crescent #E1B178, arch #D6B082 (copper / tan) | gold | gold |
| Shadows | soft and warm | warm | warm |

## Layout check (dark vs light)
| Screen | Best shift (px) | Dark edges matched in light | Light edges matched in dark | Verdict |
|---|---|---|---|---|
| 03 | 0, 2 | 0.94 | 0.88 | same layout |
| 05 | 0, 0 | 0.96 | 0.82 | same layout |
| 06 | 0, 0 | 0.93 | 0.85 | same layout |
| 07 | 0, 0 | 0.87 | 0.71 | same layout. Unmatched edges: arch rim, video icon frame, progress rim (contrast loss, see 07) |
| 12 | 0, 0 | 0.83 | 0.91 | same layout. Unmatched edges: tile glyph outlines and bottom-band lattice (contrast loss, see 12) |
| 14 | 0, −2 | 0.95 | 0.87 | same layout |
| 23 | −2, 0 | 0.95 | 0.81 | same layout |

The ±2 px best shifts are edge-polarity noise (dark text on light vs light text on dark). On all seven screens nothing has
moved, gone missing or started to overlap. Every defect below is colour or contrast.

---

## 03 courses: fidelity (light) **8.0 / 10**
Measured: background #FAF1E4 → #FBF2E5 ✓. Locked card #FBF3E9 → #FDF6EB with rim #E6D6C2 / bottom #CDAF96 ✓ (08 card).
Open card rim #D3A436 ✓. Ink #341E06 (CR 14.4) ✓. Description #5E3C1B (CR 9.1) ✓. Track #E9D6C0 ✓. Shadow under the cards
#C5A589 contact line, then #F2E7D6 (warm) ✓. Streak chip fill #FCEBC9 with rim #D59C31 ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B03-1 | Title «المسارات التعليمية»: dots of ي / ب / ة and the foot of ت | title gradient #A17550 → #8A5F3C, like the rest of the glyphs | **pure #FFFFFF**, 1004 px of the title box (x 740–1620, y 180–330). The glyphs overflow the `height: 1` line box, so they fall outside the `ShaderMask` and keep the base colour `Colors.white`. Dark has the same 908 px of white, which is not visible there because white is close to the cream title. | **high** | code | `courses_screen.dart` ~l.650: base colour of the masked `Text` `Colors.white` → `p.c(titleBottom, RateelLight.titleDeep)`, or wrap the `Text` in `Padding(vertical: g.u*1.5)` inside the `ShaderMask` so its rect covers the descenders. |
| B03-2 | Header ornaments (crescent, open book, arch) | 08 family: crescent `readLCrescent` #E2B278, book `readLBook` #C1864E, arch copper #C99561 / #D6B082 (sampled 08 ref) | crescent #C5911F (fill #D4A129), book #E1A72A, arch #D4AF51: the dark-theme golds, unchanged | medium | code (or LT4) | in light, tint `crescent_star.svg` → #E2B278, the header book → #C1864E, `header_arch.svg` → `RateelLight.copper`. Same on 05 and 12. |
| B03-3 | Level pill text «مستوى مبتدئ» | ink #341B03 on the pill (08 ref «قواعد التجويد») | copper #A17550, CR **3.72** at small size (< 4.5) | medium | code | `course_card.dart:452` `RateelLight.title` → `RateelLight.ink` (#341E06). Star may stay `RateelLight.gold`. |
| B03-4 | Play disc of the open course | – | cream #FCF4E8 with a gold #D9A441 triangle (CR ≈ 2.0). 05 uses a gold disc with a dark green triangle. | low | code | follows the dark split (03 gold triangle / 05 dark triangle), so acceptable. Optional: triangle `RateelLight.title`. |
| B03-5 | Lock disc of the locked courses | no reference: variant A (cream disc, gold rim #D9A441, gold padlock) | variant A, disc #FCF4E9, padlock #FCD251 | – | owner | provisional `?courseLock=a|b` (see Conflicts). Reads well on cream. |
| B03-6 | Streak chip flame | – | gold flame on pale gold disc #FBE4AE, CR ≤ 1.33 | medium | code | same fix as B12-3 (shared widget). |

## 05 units: fidelity (light) **7.5 / 10**
Measured: background #FAF2E4 ✓. Open disc centre #F7EEE1 ✓. Title gradient ink #8D623F (CR 4.75) ✓. Chip «تغيير المقرر»
#FCF4E8 with ink #341E06 (CR 14.4) ✓. Connector copper #C99561 ✓. Diamonds #F0B025. Mosque #DEC5A8 ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B05-1 | Locked disc fill (veil) | warm cream of the family. 12 already uses a warm veil, railShade #8A5A22 at 12 %. | **#DDD5CA / #DDD4C9**, a cool grey-beige. The veil is a neutral ×0.90 matrix on R, G and B. | medium | code | `unit_circle.dart:261`: in light, use a warm matrix (R 0.95, G 0.92, B 0.86) or overlay `RateelLight.railShade` α 0.12, giving a disc ≈ #EADCCA. |
| B05-2 | Locked unit titles («أساسيات التلاوة», «تدريبات النطق») | dark: locked #8A8577 (CR 4.8) vs open #FAF1D8 (CR 11.8), so locked reads clearly muted | locked #2F1B05 (CR **11.5**) vs open #341E06 (CR 13.8): **the locked/open hierarchy is lost** | medium | code | locked label colour in light #6F5A45 (CR ≈ 4.8 on the veiled disc, same ratio as dark). |
| B05-3 | Title «وحدات المقرر» | gradient copper | 49 px of pure #FFFFFF at the left tail of ر (same cause as B03-1, `height 1.35`) | low | code | `units_screen.dart` ~l.693: same fix as B03-1. |
| B05-4 | Gold rings, %-badge, diamonds | LT6: deeper golds on cream (e.g. `testLGold*` #E6BB58 → #C48F2C) | rings #EEB32C / #F8BC2C (CR 1.7 on cream), kept as in dark (DECISIONS step 4 🟡) | low | owner | see Conflicts LT6. |
| B05-5 | Crescent (45 %) | 08 crescent #E2B278 | #E2C68B, CR 1.48 (dim, as in dark) | low | code | follows dark. Tint #E2B278 if B03-2 is applied. |

## 06 lessons: fidelity (light) **7.5 / 10**
Measured: background #FAF0E1 → #FAF1E3 ✓. Title ink #8E633F (CR 4.61) ✓. Back button pale gold #FAD479, rim #F5C95F, brown arrow
#5A3210 (CR 7.6) ✓, the same as the rail's active disc. Padlock disc cream with a green padlock ✓. Shadows warm (#EFE2CD below the cards) ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B06-1 | Locked card fill | 08 card #FCF5EA (veiled warm) | **#E2DBD2 → #E4DDD4**: a grey card. Same neutral ×0.90 veil as 05. | medium | code | `lesson_card.dart:490`: same warm veil as B05-1, giving a card ≈ #EEE2D2. |
| B06-2 | Locked card texts | dark: locked title, description and duration dimmed to #8A8577 | title #2F1B05 (CR 12.0), description #553618 (CR 8.0), duration #6F563D (CR 5.1): almost as strong as on an open card | medium | code | locked title and description in light #6F5A45. Duration and clock #8A7560. |
| B06-3 | Lesson-type book on locked cards | dark: very dim | green #487256 (CR 4.1), while the open card's book is ink #142619 | low | code | locked book tint #A88C6E (soft tan), or leave as is. |
| B06-4 | Gold card of the lesson in progress | 08 family selection = #F8E7C4 → #F3DDB2, rim #D9A441. 10 light gold buttons #E6BB58 → #C48F2C. | unchanged dark-theme gold #EFBF3B → #DBA31E with green ink #13261A (CR 8.6) | low | owner | readable. Listed as an owner decision (DECISIONS step 5 «unchanged» 🟡). |

## 07 video («video not available»): fidelity (light) **6.0 / 10**
Measured: background #FBF2E5 ✓. Bar, pause and skip use the approved 08 lesson tokens (track #DBD8CB, pause rim #F1CFA4,
skip #E3CFBB, ink #341900 / #341E06, CR 10–14) ✓. Subtitle #5E3C1B (CR 8.8) ✓. Mosque tinted #DEC5A8 ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B07-1 | Arch frame `video/arch_frame.webp` | cream inside with a copper / gold outline (08 family) | **dark green gradient baked in**: #516256 at the rim top, #6B7C72 at y 140, #A4AB9F at y 240, #D5D1C5 at y 320, then cream. It reads as a grey-green smudge. Known pending **L4**. | **high** | asset (L4) | Generate L4 (prompt `prompts/light-theme/images-v2.txt`). Interim code: in light, hide the raster and draw the shared `header_arch.svg` outline in `RateelLight.copper` over the cream. |
| B07-2 | Video icon (frame + play) on the arch | readable icon | frame #E2CFB1 / #F3ECDF on the grey-green fill: CR **1.30**; play triangle CR **1.14**. The edge map loses most of the frame. | medium | asset (follows B07-1) | resolved with B07-1. If the arch stays, tint the frame #C1864E. |
| B07-3 | Title divider | copper divider of the family (`RateelLight.dividerStops`, sampled #A17550 on 03/05/06/12) | shared `GoldDivider`, which has **no light variant**: #C49B3D, CR 2.3 (videoDivider #E7B142 → #B59135) | medium | code | `core/screen_decor.dart` `_GoldDividerPainter`: read `appPal(context).t` and lerp the stops to `RateelLight.dividerStops` and the diamond to `RateelLight.title`. This also fixes 14 and 23 and the 23 dialogs. |
| B07-4 | Title «الفيديو غير متاح» | 08: flat copper #9F724D. 03/05/06/12: gradient → #8A5F3C. | flat #A17550 (CR 3.58) | low | code | choose one rule for screen titles (see Cross-screen). |
| B07-5 | Arch rim | dark: continuous gold rim around the arch | light: pale rim, visible only near the top. The sides are lost in the edge map. | low | asset (L4) | with B07-1. |

## 12 daily challenges: fidelity (light) **6.0 / 10**
Measured: background #FAF1E3 ✓. Title ink #8C613E (CR 4.8) ✓. Subtitle #5E3C1B (CR 8.8) ✓. Done tile #FDF8EE → #FFF5E9 with rim
#D9A441 ✓. Open tile pale gold #FFF0CE → #FBE8B8 ✓. Locked tile warm #EFE5D5 → #F1E2D1 ✓ (warm veil). Pills: ink #341E06 (CR 12–13)
and locked #3F2509 (CR 10.2). Connector done #DCA431 / unlit #E9D6C0 ✓. Capsule #FCE9BE with rim #E4A935, ink #341E06 (CR 13.5) ✓.
Shadows warm ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B12-1 | Tile glyphs (`icons/document_01`, `coming_soon/glyph_microphone`, `icons/quran_rehal_01`, `icons/trophy_cream_01`) | a whole, readable glyph (31 light: one-colour brown glyph #5E3A17) | The **cream bodies vanish** on the cream tiles. Only the green inner lines are left: the microphone becomes 3 dashes, the rehal a «V», the document loses its outline. The locked trophy is invisible (CR **1.01**). BACKLOG names only the trophy; in fact **all 4 glyphs** are broken. | **high** | asset (+ code interim) | Brown one-colour versions, as the 31 glyphs. Interim code: in light, apply a `ColorFilter.matrix` that maps luminance to brown (cream → #5E3A17, dark green lines → #FCF4E8). |
| B12-2 | Locked tile rim | dark: locked rim dim #7D6208 vs done #FBC411 | locked #D09B3D ≈ done #D9A441: locked and done tiles have **the same rim** | medium | code | locked rim in light = `RateelLight.cardRim` #E6D6C2, side #CBAC93 (as the 03 locked cards). Done and open keep the gold. |
| B12-3 | Flame disc of the capsule (and the 03 streak chip) | flame readable on its disc (31 ref: amber flame on cream) | gold flame #FBAB00 / #FBE5AF on pale gold disc #FBE2A4: CR ≤ **1.33** | medium | code | disc fill `RateelLight.pillFill` #FCF4E8 with a 1.2u rim #D9A441, or draw the flame with `pracLFlame` + `pracLFlameInner` (31). |
| B12-4 | Calendar over the title | 08 header ornament copper #C1864E | lemon gold (dark asset `calendar_gold.webp`), CR ≈ 1.5 on cream | low | code / LT6 | tint toward #D9A441 → #C48F2C, or keep (owner, LT6). |
| B12-5 | Bottom band lattice | dark: lattice #65672A on #002B21, CR 2.57 | #E7CB97 on #FBF2E5, CR **1.41**: much fainter than dark, and the edge map loses it | low | code | tint `RateelLight.lattice` #E4C7A5 at 100 % (or copper 35 %). |
| B12-6 | Band curve vs side dividers | one line colour | band curve gold #D9A? vs side dividers copper #A17550 | low | code | band stroke `RateelLight.copper`, or decide LT4. |

## 14 coming soon: fidelity (light) **5.5 / 10**
Measured: background #FFF5E9 / #FFF5EB / #FFF6EE (30's light image) vs 08 family #FAF1E4. Card #FCF5EB → #FDF6EC with rim
#E6D6C2 ✓ and warm shadow (#EBDECB → #F6EADC) ✓. Body #5E3C1B (CR 9.1) ✓. No dark text shadow ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B14-1 | Emblem `quran_emblem.webp` and the 4 badge frames `badge_frame.webp` | cream / gold art in the light family | **dark green #023B2A** inside (L6 / L7 pending). They are the 5 most prominent elements of the screen. | **high** | asset (L6, L7) | generate L6 / L7 (`prompts/light-theme/images-v2.txt`). The cream glyphs `glyph_*.webp` then need the brown tint. |
| B14-2 | Title line 2 «القرآن قريباً» | large text ≥ 3:1. Dark: gold on green is strong. | #D9A441 on #FFF5EB: CR **2.09** | **high** | code | `coming_soon_screen.dart:403` `soonTitleGold` light → #AE7A22 (`testLGoldRimBottom`, CR 3.48), or a gradient #C48F2C → #AE7A22. |
| B14-3 | Title divider | copper divider | gold #C59C3E, CR 2.38 | medium | code | B07-3 (shared painter). |
| B14-4 | Card titles («تدريب النطق»…) | card headings = ink #341E06 (03, 06, 12, 08 verse) | copper #A17550 (CR 3.72): the title token is reused for card headings | medium | code | add `soonCardTitle => p.c(RateelColors.soonTitle, RateelLight.ink)` and use it for the 4 cards. The screen title stays copper. |
| B14-5 | Short rule under the card titles | 03 card divider copper #C99561 | #D9A441, CR 2.08 | low | code | `soonRule` light → `RateelLight.copper`. |
| B14-6 | Background | 08 family #FAF1E4 (radial) | 30's light image #FFF5EB (A1 pending) | low | asset (A1) | see Conflicts LT2 / A1. |
| B14-7 | Mosque bottom right | dark: a visible silhouette | #FCEFDF on #FFF5E9: almost invisible | low | code | tint `RateelLight.mosque` #DEC5A7 (as on 03/05/12). |

## 23 settings: fidelity (light) **8.0 / 10**
Measured: card #FBF3E9 → #FCF5EB, bottom #F4E9DB, rim #C9A35A ✓ (13 gold rim). Separators #E6D6C2 ✓. Labels #341E06 (CR 14.4) ✓.
Badges cream with a copper line and brown glyph #5A3210 (CR 10.1) ✓. Pills #FCF4E8 with rim #D8BDA4 and ink #341E06 ✓.
Shadow under the card #F3E2CB → #FBF0E0 (warm) ✓.

| # | Element | Target (source) | App (light) | Sev | Type | Fix |
|---|---|---|---|---|---|---|
| B23-1 | Chevrons: profile row «<» and reciter dropdown «⌄» | readable affordance; 08 nav arrows are ink #341E06 | `RateelColors.gold` #F2B623, CR **1.67** | medium | code | `settings_screen.dart:715, 754, 815`: `p.c(RateelColors.gold, RateelLight.title)` (#A17550, CR 3.6) or `RateelLight.railIcon` #5A3210. |
| B23-2 | Title divider | copper | gold #C69C3F, CR 2.37 | medium | code | B07-3. |
| B23-3 | Selected segment «فاتح» | ink of the family | dark green #132C1A on gold #F0B02F (CR 7.8) | low | code | readable. Optional `RateelLight.ink`. |
| B23-4 | Switches | – | gold track #F2B332 and thumb #F8EBC0, unchanged (DECISIONS step 7) | low | owner | readable. |
| B23-5 | Background | 08 #FAF1E4 | #FFF5EB (A1 pending) | low | asset (A1) | Conflicts. |
| B23-6 | Card rim | – | 13 light gold #C9A35A. The same "main panel" role on 14 uses tan #E6D6C2. | low | owner | LT3, see below. |

---

## Cross-screen consistency
| Role | 03 | 05 | 06 | 07 | 12 | 14 | 23 | 08 family | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| Background | #FAF1E4 | #FAF2E4 | #FAF0E1 | #FBF2E5 | #FAF1E3 | **#FFF5EB** | **#FFF5EB** | #FAF1E4 | 14 / 23 use 30's image (A1) |
| Card / tile fill | #FBF3E9 | disc #F7EEE1 | #FBF3E9 (open) | – | #FDF8EE | #FCF5EB | #FBF3E9 | #FCF5EA | ✓ |
| Card rim | tan #E6D6C2 / gold #D3A436 | gold ring | tan | – | gold #D9A441 (locked #D09B3D) | tan #E6D6C2 | gold #C9A35A | tan #E3D1BE | mixed (LT3); 12 locked = gold ✗ |
| Screen title | gradient → #8D623E | gradient #8D623F | gradient #8E633F | **flat #A17550** | gradient #8C613E | **flat #A17550** | **flat #A17550** | flat #9F724D | two rules: gradient (03/05/06/12) vs flat (07/14/23) |
| Title divider | copper #A17550 | copper | copper | **gold #C49B3D** | copper | **gold #C59C3E** | **gold #C69C3F** | copper | shared `GoldDivider` not converted (B07-3) |
| Card heading | ink #341E06 | ink | ink | – | ink (pills) | **copper #A17550** | ink | ink | 14 differs (B14-4) |
| Locked veil | none | **neutral ×0.90 → grey #DDD5CA** | **neutral ×0.90 → grey #E2DBD2** | – | warm railShade 12 % → #EFE5D5 | – | warm `pracLVeil` (dialogs) | – | 05 / 06 vs 12: two recipes (B05-1 / B06-1) |
| Locked text | full ink (dark is also full) | **full ink** (dark muted) | **full ink** (dark muted) | – | ink #3F2509 (dark muted) | – | – | – | hierarchy lost on 05 / 06 (and slightly 12) |
| Padlock | variant A: cream disc, gold padlock | green padlock, no disc | green padlock on cream disc | – | none | – | – | – | three treatments (dark also has two); owner, together with the variant A/B choice |
| Header ornaments | dark golds | dark golds | – | tan mosque | dark golds + lemon calendar | – | – | copper / tan | B03-2 |
| Shadows | warm #C5A589 → #F2E7D6 | warm | warm #EFE2CD | warm | warm #EEDDC5 | warm #EBDECB | warm #F3E2CB | warm | ✓ no black shadow found |
| Pure white artefacts | 1004 px under the title | 49 px | 0 | 0 | 0 | 0 | 0 | – | B03-1, B05-3 |
| Elements still dark | lock disc → code A ✓ | – | – | arch (L4) | – | emblem + 4 badges (L6 / L7) | – | – | menu caps L2 are hidden in light (rail, not in this scope) |
| Round elements | play disc cream ✓, lock disc ✓, streak disc pale gold (flame lost) | discs ✓ (locked greyish) | back disc pale gold ✓ | pause cream ✓ | flame disc pale gold (flame lost) | – | gear active disc ✓ | – | flame discs B12-3 |

## Conflicts / owner decisions (code follows a 🟡 provisional choice)
1. **Q1 / LT1 base = 08 family** (DECISIONS 2026-11-29 «Light theme started» 🟡): every screen here uses the 08 copper title and
   ink, while 29 / 31, the light references for cards and tiles, use dark brown titles (#4B2A0C / #5B330D, CR 10–12). The copper
   titles here have CR 3.6–4.8. This is acceptable for large text, but the two light families still read differently.
2. **Title rule**: gradient #A17550 → #8A5F3C (03 / 05 / 06 / 12) vs flat #A17550 (07 / 14 / 23, and 08 itself). One rule is needed.
3. **LT3 rims**: 23 card = 13 gold rim #C9A35A; 14 cards and 03 locked cards = tan #E6D6C2; 12 tiles = gold. The same "panel"
   role has different rims.
4. **LT4 divider / ornaments**: copper (08) vs gold (30 / 31). Today the code mixes both on the same screens (B07-3, B03-2, B12-6).
5. **LT6 bright golds kept**: 05 rings #EEB32C, 12 calendar lemon, 06 in-progress gold card, 23 switches (DECISIONS steps 4, 5, 7 «unchanged»).
6. **03 lock disc variant A vs B** (`?courseLock`, DECISIONS 2026-11-29 🟡): A is the default and reads well. It is a third padlock
   style next to 05 / 06.
7. **A1 background** for 14 / 23: 30's light image (#FFF5EB, pinker and lighter) vs the 08 radial #FAF1E4 on the other five screens.
8. **Q5 / L4 video arch**: the code keeps the dark raster until L4. An interim code arch is possible (B07-1).
9. **12 glyphs**: brown versions are listed in BACKLOG for the trophy only; all four tile glyphs are affected (B12-1).

## Scores (light, phone)
| Screen | Score | High code | Medium code | High asset |
|---|---|---|---|---|
| 03 courses | 8.0 | 1 (B03-1) | 3 (B03-2, B03-3, B03-6) | – |
| 05 units | 7.5 | – | 2 (B05-1, B05-2) | – |
| 06 lessons | 7.5 | – | 2 (B06-1, B06-2) | – |
| 07 video | 6.0 | – | 1 (B07-3) | 1 (B07-1 L4; B07-2 follows it) |
| 12 challenges | 6.0 | – | 2 (B12-2, B12-3) | 1 (B12-1) |
| 14 coming soon | 5.5 | 1 (B14-2) | 2 (B14-3 = B07-3, B14-4) | 1 (B14-1 L6 / L7) |
| 23 settings | 8.0 | – | 2 (B23-1, B23-2 = B07-3) | – |

Distinct code fixes: **2 high** (B03-1, B14-2) and **11 medium** (B03-2, B03-3, B03-6 / B12-3 flame disc, B05-1, B05-2, B06-1,
B06-2, B07-3 shared divider, B12-2, B14-4, B23-1). B05-1 / B06-1 and B05-2 / B06-2 share one change each.
