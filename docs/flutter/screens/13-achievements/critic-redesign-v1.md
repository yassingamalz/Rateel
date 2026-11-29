# Screen 13 achievements: critic of redesign v2 (critic-redesign-v1, 2026-11-29)

Reviewer: independent critic sub-agent (did not write the code). Branch `flutter/13-achievements` @ 674d8c3.
Flutter captures `capture-v4-{a,b,c,d}-{dark,light}-phone.png` (915×412, dpr 2.625 → 2402×1082) were **scaled to the
reference height** (853 px, or 841 px for `redesign-a-achievements-light`). All numbers are in px of that frame and in
**u** (1 u = 1 % of the height = 8.53 px; 8.41 px for a-light). Colours were sampled from the pixels with PIL (scripts
in the session scratchpad: column/row profiles, band-averaged rim peaks, colour-mask bounding boxes). Scored at **phone
size only** (owner rule 2026-11-24). Evidence crops (reference left or top, Flutter right or bottom):
`critic-redesign-v1/*.jpg`.

Note on width: the phone frame is 222 u wide, the reference 216 u; the rail is present in b/c/d references and in every
Flutter capture, but **not** in `redesign-a`. Horizontal differences of ≤ 3 u that come only from this are marked low.

## Not scored (owner-approved ✅ in DECISIONS.md)
- 2026-11-28 «Screen 13, tab «الإنجازات»: **the 5 cards in one row** (`redesign-a`)».
- 2026-11-28 «Screen 13 header … **the same header on every tab, without title** … the «الإنجازات» title + logo and the
  «التالي» button + dots of `redesign-a` … are not built; the rail stays.»
- 2026-11-28 «Screen 13 emblems (owner): **use what we have** (the medals of 27 in the arch frame, as `redesign-c`);
  prompts C1–C5 are not needed now.» (The choice of medals is not scored. Their **brightness** still is: owner rule
  2026-11-24 «always check brightness of round elements».)
- 2026-11-28 «**Light theme of 13 now** (references `*-light.webp`)».

Rows marked 🟡 are scored, in particular row 390 (earned = green in both themes, bonus = trophy, spent = single coin).

## Owner's 3D instruction
Where the reference is 3D (glossy pills, bevelled star frames, glowing arches, the 3D gift / clipboard / ribbon), the
**target is the reference's level of finish moved slightly toward the app's flatter language** (screens 03, 11, 27, 30,
31): gradients of 2–3 stops instead of glossy specular bands, one soft glow (≤ 30 %, blur ≤ 1.5 u) instead of
stacked bevels, flat-shaded assets with a soft bevel like the medals of 27. Each such row says "adjusted target".

---

## Shared header and tab bar (identical on a, b, c; measured on `redesign-b`, both themes)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Header panel box (dark) | x 112–1640 (13.1–192.3 u, w 179.1 u), bottom rim y 270 (31.7 u) | x 106–1694 (12.4–198.6 u, w 186.2 u), bottom rim y 270–273 | low | code | width difference is the phone aspect; keep. |
| Panel rim colour (dark) | bottom rim highlight #B9CB7C (L 193), 1 px gold under it #587033 | #A6A046 (L 155) over 2 px | low | code | lift the rim light stop to ≈ #C9C97A (gold highlight) on the lower edge. |
| Panel rim colour (light) | #CBAD6A (L 175), 1 px light #FFF1CB under it | #F2D690 (L 215), too pale | medium | code | rim edge → `achLRimEdge` darker: ≈ #C9A35A at 0.12 u + #FFF1CB 0.1 u inner light. |
| Points medal glow (dark) | warm halo above/around the medal: L 43 → 103 over 20 px (≈ 2.4 u), gold ≈ 25 % | none (#042C20 flat to the medal edge) | medium | code | add `BoxShadow(gold 25 %, blur 2.2 u)` behind both header medals (same as the level medal already has when bumping). |
| Medal size / position | points medal y 96–216 (11.3–25.3 u, h 14.1 u); level medal disc ≈ same | y 100–216 (h 13.6 u) | low | code | +0.5 u (pointsW 14.6 → 15.1). |
| Level bar track (dark) | y 171–198 (h 3.2 u), inner gradient #0C4D29 → #043D23 → #09492A, bottom light #226C3C | same box, flat #053920, rims #4C6B3C / #71864B | low | code | 3-stop vertical gradient (inset look) in the track. |
| Level bar track (light) | y 169–202 (h 3.9 u), inset gradient #FDF6EB → #ECDEC5 → #FCF0E2, rim #DACAB2 / #D7C6AC | y 169–199 (h 3.5 u), flat `achLBarTrack` #EFE5DA, faint rim | medium | code | barH 3.5 → 3.9 u in light; inset gradient + 0.12 u rim #D7C6AC. |
| Mosque in the arch | one minaret + large dome; ≈ 21 × 15 u, dome ≈ 11.7 u wide, dome #3C6B44 → #12442A at the base | 31's mosque (small domes), ≈ 20 × 13.5 u, dome ≈ 8.2 u, #2B6948 | low | asset (opt.) | silhouette differs; see asset A8 (try `mosque_v2_*` first). |
| Active tab pill (dark) | y 297–363 (7.7 u), w 375 px (44 u); gradient #F8D330 → #EDA611, top light line #FFFB9B (L 245), gold glow under the pill (#4C703B at +5 px, ≈ 30 %, blur ≈ 1.5 u) | y 297–362, w 396 px (46.4 u); #FABE42 → #E9A723, no top light, no glow | medium | code | adjusted target (reference is glossy): 2-stop gradient #F9D03A → #EDA613, 0.12 u top line `goldHighlight` 60 %, glow gold 25 % blur 1.4 u y 0.3 u. |
| Active tab pill (light) | #FCF6B9 → #FDC63E (L 243 → 200), rim warm #DEB563; label + icon dark brown #502E09 | same pill as dark #FBBE43 → #EAA823; label + icon #182C18 (dark green) | **high** | code | light pill gradient #FFF3B0 → #FCC63E, ink on it = the light theme's brown ink (≈ #4A2A0C), icon same colour. |
| Tab label text | «النقاط» 36 px glyph box (4.2 u), centred 16 / 15 px in the pill | 35 px, 16 / 15 px | — | — | OK (optical centring correct). |
| Rail in light theme | light rail (cream panel, cream tiles, gold badges) | dark green rail on the cream page | **high** | code | scored (not a ✅ exception); the fix is the light rail planned on `flutter/light-theme` (✅ 2026-11-28 row 383): do it before 13 is shown in light. |

## State a, tab الإنجازات, dark (`redesign-a-achievements-dark`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Card boxes | 5 cards w 309 px (36.2 u), gap 30 px (3.5 u), y 409–702 (47.9–82.3 u, h 34.3 u) | w 292 px (34.2 u), gap 32 px (3.75 u), y 406–697 (h 34.1 u) | low | code | rail present (approved); keep, or gap 3.75 → 3.2 u to gain 0.4 u per card. |
| Card fill | edge-lit: top #074828, middle #023822, bottom #094525 (L ≈ 52 / 40 / 52) | flat #023327 / #013126 / #012F25 (L ≈ 40) | medium | code | adjusted target: vertical 3-stop #08472A → #023823 (50 %) → #08442A, no specular. |
| Earned card rim | 2 lines ≈ 4 px (0.47 u): outer #59823B + inner light #9BC972 (L 185), soft green glow ≈ 1 u outside | 1 line 2 px (0.24 u) #27B260 (L 143), glow almost none (#0B4C30) | medium | code | rim 0.24 u #5E9A48 + 0.2 u inner #A6D27C, glow `achDoneGreen` 22 % blur 1.2 u. |
| Earned strip (right edge of earned cards) | bright strip #35DD5C / #3AC65C, ≈ 7 px (0.8 u) | #23B65C / #2FCD6C, ≈ 5 px (0.6 u) | low | code | 0.6 → 0.8 u, colour #35D95E. |
| In-progress card rim | gold double rim #DAAD46 / #A78C43 with inner sheen | single gold rim #C9A53F | low | code | add 0.1 u inner `goldHighlight` 50 %. |
| Locked card rim/fill | rim grey #6A7868 → #9BA08F, fill #0C3F28 → #0D2E1F → #1A3523 | rim #617265, fill #1A3324 → #022F24 | low | code | rim lighter #8E9A8C at top (vertical gradient). |
| Arch behind the emblem | filled arch: lighter green glass inside (radial glow ≈ #1B5A36 centre), rim gold/green 0.25 u, outer glow | outline only (0.22 u #E9B743), no fill, no glow | medium | code | adjusted target: fill the arch path with radial `cardTop` → +8 % white at 18 %, rim as now, glow gold 18 % blur 1.2 u (no 3D bevel). |
| Emblems | new arch icons | medals of 27 | — | — | ✅ 2026-11-28 (not scored). Brightness OK (gold medals mean L 124 vs ref emblem 92 over the box). |
| Title | «بداية الرحلة» 3.9 u weight ≈ 700, #FFF6DC | 3.9 u w 700 `_ink` | — | — | OK. |
| Divider under the title | gold line ≈ 0.25 u with diamond, ≈ 15 u wide | `GoldDivider(u·0.8)` ≈ 13 u, thinner | low | code | width 15 u, line 0.2 u. |
| «مكتمل ✓» pill | h 45 px (5.3 u), w ≈ 24.6 u, fill #0A3A22 with green glow inside, text #2EC85C | h 39 px (4.6 u), w ≈ 23 u, text #2AB25F | medium | code | height 4.6 → 5.3 u, width 24.6 u; text #2EC85C. |
| Progress bar in card | track ≈ 1.9 u, fill gradient #F9D24A → #E9A517 with light top | track ≈ 2.1 u with green rim, fill round cap | low | code | track rim 0.12 u (thinner), fill 2-stop gradient. Reference fills left-to-right; Flutter fills from the right (RTL, as the header bar): keep Flutter. |
| Points pill | h 50 px (5.9 u), star 30 × 26 px (3.5 × 3.0 u) glossy gold | h 48 px (5.6 u), star 22 × 20 px (2.6 × 2.3 u) | medium | code | star 3.6 → 4.6 u box (glyph 3.5 u), pill h 5.9 u. |
| Bottom area | «التالي» + dots (not built, ✅), mosque silhouette bottom right | mosque silhouette bottom right | — | — | OK. |

## State a, light (`redesign-a-achievements-light`, 1870×841, u = 8.41 px)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Card geometry | as dark (w ≈ 36 u, h ≈ 34 u) | as dark | low | code | as dark. |
| In-progress rim | #B4892F (L 140), 3 px (0.35 u), light line #FFEEC8 inside | #EEC57A (L 200), 2 px (0.24 u) | medium | code | light rim `achLRimEdge` → #B98E35 at 0.3 u + 0.1 u #FFEEC8. |
| Earned rim | #85B85C (L 167) 0.3 u + #CEE8B9 inner | #A1D590 (L 197) 0.24 u | medium | code | `achLDoneRim` #9FD48D → #86B85D. |
| Card fill + shadow | gradient top #F7FAE6 → bottom #EEF6E0 (earned), #FEF4E5 → #F7EAD3 (progress); soft warm drop shadow ≈ 1.5 u, 12 % | flat #F3F9E7 / #FDF7ED, shadow barely visible | medium | code | 2-stop vertical fill (−3 % at the bottom) and shadow #8A5A22 12 % blur 1.6 u y 0.5 u. |
| Locked emblem brightness | light grey padlock + laurel: emblem box mean L 212, p10 102 | locked medal of 27, olive-brown: mean L 158, p10 81 (dark blob on cream) | **high** | asset | light-theme locked medal (asset A5); until then do not darken it more. |
| «مكتمل» pill | glossy green gradient #DDF5D2 → #B8E6A5, glow | flat #E6F4DA, rim #9FD48D | low | code | 2-stop fill, no gloss (adjusted target). |
| Title ink | dark brown #3A2412 | brown `pracLInk` | low | code | OK within ±10 %. |
| Rail | light rail | dark rail | high | code | see shared table. |

## State b, tab النقاط, dark (`redesign-b-points-dark`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Summary tiles | y 394–517 (46.2–60.6 u, h 14.4 u), rim gold/green with inner light and outer glow ≈ 1 u | y 395–515 (h 14.1 u), rims flat, glow ≈ 0 | low | code | add glow (green / gold / red 20 %, blur 1.4 u). |
| Bonus icon | gift box (gold, green ribbon) | trophy (`trophy_gold_01`) | **high** | asset | asset A1 gift; 🟡 row 390, not approved. |
| Spent icon | stack of gold coins (3 coins) | single coin (`coin_gold`) | medium | asset | asset A2 coin stack (or reuse `coins_gold` until it exists). |
| Star frame of the tile icons | 12-point scalloped frame, bevelled gold rim ≈ 0.35 u, dark inner fill | 8-point frame drawn in code, line 0.22 u | medium | asset | adjusted target: flat gold star frame asset A6 (soft bevel like the 27 medals), not drawn in code. |
| Numbers «+195» | ≈ 5.2 u w 700, #35D06A | 5.2 u w 680 | — | — | OK. |
| «آخر النشاطات» divider | line 2–3 px (0.3 u), **bright next to the title** (#FCDF6C, L 221 at 25 px from the text) fading outward over ≈ 29 u, diamond tip at the title | hairline 1–2 px, **bright in its middle** (#FCCA48 at x 1275–1300) and dim next to the title (#3D562C), long (≈ 40 u each side) | medium | code | per-side gradient: bright gold at the title end → transparent at 29 u, 0.3 u thick, diamond 1.2 u at the inner end. |
| Activity cards | y 589–739 (17.6 u), fill gradient #0B4A2C top → #04361F, gold rim #E8D27A with glow | y 588–736 (17.4 u), flat dark, rim #B8963A, no glow | medium | code | same fill and glow as the cards of tab a. |
| Activity icon size | book on stand ≈ 60 × 50 px (7.0 × 5.9 u) inside an arch with glow | ≈ 45 × 25 px (5.3 × 2.9 u) in a thin arch | **high** | code | icon box 5.3 → 7.5 u wide (padding 2.6/4.2/2.6/1.6 → 1.4/3.0/1.4/1.2 u), arch fill + glow as tab a. |
| Activity icon per type | lesson = Quran on rehal, daily bonus = gift, test passed = clipboard with check | icon by `PointsKind` only: test passed shows the Quran | **high** | code + asset | choose the icon by activity source (lesson / test / bonus), not by kind; clipboard = asset A3, gift = A1. |
| Arrows | Ø ≈ 8 u, rim #A7B6A0, white chevron, both active | Ø 8 u; right arrow dimmed (first page) | low | code | OK (state). |
| Dots | Ø 22 px (2.6 u), y 775–796 | Ø 19 px (2.2 u), y 775–793 | low | code | dot 2.3 → 2.6 u. |
| Bottom wave | gold wave line across the bottom | wave of the 30/31 background | — | — | OK. |

## State b, light (`redesign-b-points-light`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Active tab pill | see shared table (pale gold, brown ink) | dark-theme pill, green ink | high | code | shared fix. |
| Summary tile fills | green #E9F7E2 / gold #FFF2D8 / red #FFEAE2, rim 0.25 u, soft shadow | same fills (`achLBonusFill`, `achLSpentFill`), shadow faint | low | code | shadow as tab a light. |
| Bonus / spent icons | gift / coin stack | trophy / single coin | high / medium | asset | A1 / A2. |
| Divider | bright gold next to the title, fading outward | symmetric hairline, bright in the middle (#E5C66E) | medium | code | as dark. |
| Activity icons | cream star/arch frames with gold icons ≈ 7 u | small icons ≈ 5.3 × 2.9 u | high | code | as dark. |
| Activity cards | white fill #FFFDF8, rim #E9D3B4, shadow ≈ 1.4 u 10 % | fill #FFF8EE, rim #E0C4AC, no visible shadow | low | code | add shadow. |
| Rail | light | dark | high | code | shared. |

## State c, tab المجموعة, dark (`redesign-c-collection-dark`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Grid rows | row 1 y 400–607 (h 24.3 u, with pill), row 2 y 625–800 (h 20.5 u), 12 tiles visible, nothing cut | row 1 y 417–602 (21.7 u), row 2 y 620–806 (21.8 u), **row 3 starts at ≈ 820 and is cut by the screen bottom** | medium | code | add a bottom fade (ShaderMask, 4 u) to the scroll area or a bottom padding so the cut row reads as scrollable; start row 1 at y ≈ 47 u (now 48.9 u). |
| Tile width | 235 px (27.5 u), gap ≈ 17 px (2.0 u) | 248 px (29.1 u), gap 1.9 u | low | code | phone aspect; keep. |
| Earned tile rim | **gold** rim with gold glow (dark reference) | green rim (🟡 row 390, Claude's choice) | medium | code | ask the owner; reference = gold `goldRim` + glow 20 % blur 1.4 u. |
| Arch behind the medal | filled glass arch, rim gold (earned) / grey (locked) | outline only | medium | code | as tab a. |
| Medal size | ≈ 110 px (12.9 u) incl. laurel | ≈ 100 px (11.7 u) | low | code | medal box 10 → 11 u. |
| Rarity pills | h ≈ 35 px (4.1 u), w «نادر» ≈ 95 px; fill #104A45, text #74CBE2 | h ≈ 32 px (3.8 u), w ≈ 85 px; fill #144547, text #71B8F6 | low | code | h 3.8 → 4.1 u, padding 2.6 → 3.0 u. |
| «المجموعة 5 / 14» + divider | text ≈ 3.6 u w 700 right; gold line with two diamonds, bright near the text | 3.4 u w 600; hairline symmetric | low | code | 3.6 u w 680; divider as tab b. |

## State c, light (`redesign-c-collection-light`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Locked medals (8 of 14) | light silver-beige medal, white padlock (mean L ≈ 210) | dark olive-brown locked medal (mean L ≈ 158): eight dark blobs on cream | **high** | asset | asset A5. |
| Earned tile | green fill #EEF7E4, rim #8FC772 0.3 u, green glow | fill #F3F9E7, rim #A1D590 0.22 u | medium | code | rim #86B85D, glow green 18 % blur 1.2 u. |
| Locked tile | cream #FBF3E8, rim #E6CFA6 (warm gold) | #F5EFE9, rim #D8CEC4 (grey) | low | code | rim warmer #E3CBA4. |
| Rarity pills | filled pastel: epic fill #ECDAF0, text #501E8C | fill #EFDFE6, text #7F3EC6 | low | code | text darker (#5A2596) for contrast. |
| Grid cut row, rail | as dark | as dark | medium / high | code | as dark / shared. |

## State d, level page, dark (`redesign-d-level-dark`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Title ribbon | x 594–1245 (w 652 px = 76.4 u), y 21–121 (h 11.8 u) | x 584–1151 (w 568 px = 66.6 u), y 15–114 (h 11.6 u) | medium | code | ribbon width 66.6 → 76 u (keep height), centred on the content. |
| Subtitle + side lines | 3.6 u, lines with diamonds ≈ 30 u each side | same idea, lines ≈ 26 u | low | code | — |
| Left panel box | x 62–550 (7.3–64.5 u), y 195–790 (22.9–92.6 u) | x 34–529 (4.0–62.0 u), y 200–808 (23.4–94.7 u) | low | code | left 4.0 → 7.0 u, bottom margin 5.3 → 7.4 u. |
| Left panel rim | 3 px (0.35 u) #F5DF45 (L 217) + glow both sides ≈ 1.2 u (L 69 at 2 px) | 2 px #FDEC65, no glow | medium | code | rim 0.3 u + glow gold 30 % blur 1.2 u (adjusted target: one soft glow, no double bevel). |
| Left panel fill | #013620 top → #002E1E → #09331B bottom (edge-lit) | #05351F → #033320 → #012F1D | low | code | brighten the bottom stop. |
| Level medal | ≈ 23 u wide incl. laurel | ≈ 24 u | — | — | OK; brightness OK. |
| Reward box | rim gold 0.3 u + glow, coins ≈ 5.5 u | rim thinner #B8963A, coins ≈ 5 u | low | code | rim/glow as the panel. |
| Right list | 4 rows (pitch 118.6 px = 13.9 u, h 12.5 u) and ≈ 5 u bottom padding inside the panel | same pitch; **5th row «تدريبات النطق المتقدمة» cut by the panel's bottom rim** (row top 764, rim 802) | medium | code | clip the list inside the panel with 1.5 u inset and a 4 u bottom fade, so no text runs under the rim. |
| Row fill | #073B2A with lighter top edge | flat, rim #2E5C49 | low | code | 2-stop fill. |
| Lock button | Ø ≈ 5 u, padlock glyph ≈ 2.6 u, #F4EAD0 | Ø ≈ 4.6 u, glyph ≈ 1.6 u | medium | code | glyph 1.6 → 2.6 u. |
| Row icon star frame | bevelled gold 8-point frame ≈ 9 u, icon ≈ 4.5 u gold | thinner frame, icon ≈ 3.5 u, dimmer | medium | asset + code | frame asset A6; icon 3.5 → 4.5 u. |
| Tabs (الدروس …) | active gold pill with glow | flat gold | low | code | as the main tab pill. |

## State d, light (`redesign-d-level-light`)

| Element | Reference (numbers) | Flutter (numbers) | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Title ribbon | **cream/ivory ribbon with gold edges**, brown title text #4A2A0C, w 667 px (78 u) | **dark green ribbon** (dark asset) in the light theme, w 568 px | **high** | asset + code | asset A4 (light ribbon); width as dark. |
| Rows | fill #FDF6EE with soft shadow (≈ 1.4 u, 10 %), no hard rim | fill = panel, hairline rim #E1C5AD | medium | code | white-ish fill + shadow #8A5A22 10 % blur 1.4 u y 0.4 u. |
| Row icon frame | star frame filled cream-gold #FFF0B0 with brown icon #5A3510 | pale outline, pale icon (low contrast) | medium | asset + code | A6 light variant; icon in light ink. |
| Lock buttons | brown padlock #4A3524 in a cream circle with rim #D8C4A8 | faint padlock, thin rim | medium | code | glyph colour light ink, 2.6 u. |
| Left panel | cream with gold rim #D9B25A 0.3 u and arch top | same shape, rim paler | low | code | rim as header light. |
| List cut / rail | as dark | as dark | medium / high | code | as dark / shared. |

---

## Assets needed

Attach order for every prompt: the app screenshots first, the redesign reference last «only for the idea».
Dark set: `docs/flutter/app-references/app-27-badges.webp`, `app-11-leaderboard.webp`, `app-03-courses.webp`.
Light set: `docs/flutter/app-references/app-08-reading-light.webp`, `app-10-test-results-light.webp`,
`docs/flutter/screens/31-daily-practice/reference-a-practice-light.webp`, `docs/flutter/screens/30-onboarding/reference-a-welcome-light.webp`.
Every image is keyed from magenta with the existing tools (`tools/assets/badge_assets.py`-style) and logged in `ASSETS.md`.

**A1, gift icon (bonus «المكافآت», daily-bonus activity)**: attach app-27-badges.webp, app-11-leaderboard.webp,
`app_flutter/assets/ui/icons/trophy_gold_01.webp` (for the gold), then `screens/13-achievements/redesign-b-points-dark.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style: the same polished golds, the same soft bevel and lighting as the gold trophy icon of image 3. A small gift box seen from the front and slightly above: a gold box with a gold lid, a flat dark emerald green ribbon (#0E5A34) crossing it vertically and horizontally, and a neat bow of the same green ribbon on top. Flat illustration with soft shading, not glossy, not photographic. Perfectly symmetrical. No text, no digits, no watermark.
```

**A2, coin stack icon (spent «المستخدمة»)**: attach app-27-badges.webp, app-11-leaderboard.webp, `app_flutter/assets/ui/leaderboard/coins_gold.webp` and `app_flutter/assets/ui/icons/coin_gold.webp`, then `redesign-b-points-dark.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style: exactly the same gold coins as images 3 and 4 (same gold, same rim, same soft bevel). A single neat stack of three gold coins lying flat, seen slightly from above, the stack centred, no other objects. Flat illustration with soft shading, not glossy. No text, no digits, no symbols on the coins, no watermark.
```

**A3, clipboard with check (test passed activity)**: attach app-27-badges.webp, app-03-courses.webp, `app_flutter/assets/ui/icons/quran_rehal_gold.webp`, then `redesign-b-points-dark.webp` (only for the idea: the left activity card).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style: same gold and the same soft bevel as the gold Quran-on-stand icon of image 3. A clipboard seen from the front: gold clip at the top, a cream sheet with two short thin gold lines, and a large bright green check mark (#2FCB6A) in the middle of the sheet. Flat illustration with soft shading, not glossy, upright, symmetrical. No text, no digits, no watermark.
```

**A4, light title ribbon (level page, light theme)**: attach the light set, the current dark ribbon of the level page (crop `screens/13-achievements/critic-redesign-v1/d-light-ribbon.jpg`, bottom half), then `screens/13-achievements/redesign-d-level-light.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. Recreate EXACTLY the shape, proportions and folds of the gold-edged banner ribbon of image 5 (a wide horizontal ribbon with a slightly curved centre band and two folded tails), but for a light theme: the centre band and the tails are warm ivory cream (#FFF6E2 to #F6E6C4, gentle vertical gradient), edged with a thin polished gold border (#D9A93F with a light #FFE9A8 highlight), the inner side of the folds a slightly darker cream (#EBD3A6). The centre band is completely EMPTY (no text). Soft, flat shading, not glossy, no 3D extrusion. No text, no digits, no watermark.
```

**A5, locked medal, light-theme variant**: attach the light set, `app_flutter/assets/ui/badges/l1.webp` (the current locked medal), `app_flutter/assets/ui/badges/m01.webp`, then `redesign-c-collection-light.webp` (only for the idea: the silver locked medals).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. Recreate EXACTLY the locked medal of image 5 (same scalloped disc, same laurel, same ribbon, same padlock, same size and position of every part, same soft bevel) but in light colours for a cream page: the disc and laurel in soft warm silver-beige (#D9CFC3 to #B8AA9A), the ribbon in a muted sage green (#9DB59A), the padlock in warm white (#FFFBF2) with a thin taupe outline (#8C7B6A). Gentle contrast, no dark areas, matte, not glossy. No text, no digits, no watermark.
```

**A6, star frame (summary tiles of النقاط, row icons of the level page), dark and light**: attach app-27-badges.webp, app-11-leaderboard.webp, app-03-courses.webp (light: the light set), then `redesign-b-points-dark.webp` / `redesign-d-level-light.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. An empty decorative frame: a twelve-pointed Islamic star with slightly rounded tips, drawn as a polished gold outline (#E2A51E with a thin light #FFDA6B inner line, the same golds as the app's gold rims), with a flat dark emerald inside (#063A27) that is completely EMPTY. Front view, perfectly symmetrical, soft flat bevel only, not glossy. No text, no digits, no watermark.
(Light variant, second image: same frame with a warm cream inside #FFF3D6 and the gold outline #D9A93F.)
```

**A7, filled arch frame for cards and activity icons (optional, only if the code arch with fill + glow cannot match)**: attach app-27-badges.webp, app-03-courses.webp, then `redesign-a-achievements-dark.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. An empty onion-dome arch window (mihrab shape), open at the bottom: a thin polished gold outline (#E9B743) and inside a soft translucent emerald glow (#1B5A36 at the centre fading to #063A27 at the edges), completely EMPTY. Front view, symmetrical, flat with one soft glow, not glossy. No text, no digits, no watermark.
```

**A8, header mosque (optional)**: first check `assets/ui/decor/mosque_v2_dark.webp` / `mosque_v2_light.webp`; if neither has one minaret + one large dome, attach app-14-coming-soon.webp, app-11-leaderboard.webp, then `redesign-b-points-dark.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. A flat mosque silhouette in a single soft green (#3C6B44 fading to #12442A at the base): one slender minaret on the left with a small onion top and a balcony, one large onion dome on the right with a small crescent finial, a low base wall, two tiny domes at the foot. Flat silhouette with a gentle vertical gradient only, no details, no outline. No text, no digits, no watermark.
```

## Conflicts with tokens (DESIGN-SYSTEM.md) — for the owner, not fixed silently

1. **Earned green rim** (`achDoneGreen` #2FCB6A, 0.24 u) vs selected-rim token (gold #DAA42A 1.2 px + #FFDA6B 1 px): the
   dark collection reference itself uses gold for earned tiles. Already listed as N3 / 🟡 row 390: needs the owner.
2. **Spent red** `achSpent` #E8624E / `achLSpent` #D9473A: no red token exists.
3. **Rarity pill colours** are hard-coded in `achievements_screen.dart` l. 2103–2107 (`Color(0xFF…)`), not in
   `RateelColors`; DESIGN-SYSTEM says screens never hard-code style values. Also hard-coded: #F4EAD0 (rail-icon token
   value, l. 709, 1021; level_screen 609), #8E9A55 (level_screen 1126), 0x1F8A5A22 shadow (l. 1289).
4. **Type scale**: the token table confirms only «labels #FFFDF5 weight 340 size 4u». This screen uses 11 sizes
   (2.7–6 u) and weights 500–700 with no shared style set; tab labels 3.9 u w 500/620 vs the 4 u w 340 token. Either
   a type scale is confirmed for the app or these are conflicts.
5. **Active tab pill**: gradient #FABE42 → #E9A723 vs gold-fill token «pills #EDB120 flat»; the reference asks for a
   gradient + glow (dark) and a pale pill with brown ink (light) — the light pill ink conflicts with «text on gold #132C1A».
6. **Glows**: reference glows on cards / panel rims (gold 25–30 %, blur 1.2–1.5 u) vs the selected-rim token glow
   (gold 15 %, blur 2 u).

## Fidelity scores (phone, 915×412)

| State | Score | Main reasons |
|---|---|---|
| a dark | 7.0 | layout and proportions right; flat card fills, thin rims, arch without fill, small stars. |
| a light | 5.5 | dark rail, wrong active pill, pale rims, dark locked medal. |
| b dark | 6.5 | tiles right; tiny activity icons, wrong icon for test, trophy instead of gift, divider gradient reversed. |
| b light | 5.5 | as dark + dark rail + pill. |
| c dark | 7.0 | grid close; cut third row, green vs gold earned, arch outline. |
| c light | 5.0 | eight dark locked medals, dark rail, pill. |
| d dark | 7.0 | close; narrow ribbon, 5th row under the rim, small lock glyphs, no panel glow. |
| d light | 5.0 | dark ribbon in light, dark rail, flat rows, pale icons. |
| **Overall** | **6.1** | |
