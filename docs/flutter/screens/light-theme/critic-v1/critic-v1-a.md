# Light theme critic v1, part A: rail, open menu, 11, 27, 29 (phone 915×412)

Reviewer: separate critic (did not write the code), 2026-11-29. Branch `flutter/light-theme`.

**Inputs.** Captures `captures/<name>-{dark,light}.jpg` (2402×1082, phone 915×412 at DPR 2.625); references
`refs/11-leaderboard-redesign-light.webp`, `refs/27-badges-redesign-light.webp` (1843×853),
`../../29-profile/reference-light.webp` (1844×853). Sizes below are given **in reference px** (capture px ÷ 1.2685)
unless marked "cap". Colours are sampled from pixels (PIL; medians of boxes, run profiles, darkest-3 % for text,
most-saturated-1 % for rims). Scoring: one to one, no accepted list. The light-theme rows of `DECISIONS.md`
(2026-11-29) are 🟡, so they are scored; where the code follows a provisional decision the difference is also
listed under "Conflicts / owner decisions". Q9 (colours only, keep the approved layout and tabs) is applied:
layout differences of the redesigns (header icons, column dividers, coin pills, laurel medals, tab labels,
filter positions) are **not** listed.

Comparison crops (next to this file):
- `a-rail-refs-vs-app.jpg`: rail of ref 11, ref 29, app 11, app 03, app 29
- `a-rail-active-disc.jpg`: active disc, ref 11 / ref 29 / app 11 / app 29 (gear)
- `a-11-tabs-ref-vs-app.jpg`, `a-11-row1-ref-vs-app.jpg`, `a-11-merow-ref-vs-app.jpg`
- `a-27-panel-ref-vs-app.jpg`, `a-27-left-ref-vs-app.jpg`

---

## 1. Side rail (closed): refs 29 light + 11 light (rail on the right)

Geometry matches: panel 158 px wide (ref 11: 164, ref 29: 159), tiles 98 px wide (ref 11: 98, ref 29: 89),
tile gap 27 px (refs 24 / 28), active disc Ø 99 px (ref 11: 99), bubbles 63×39 (refs 58–61 × 39–40). Panel fill
#FEF4E8 = ref 29 #FEF4E8 / ref 11 #FEF4EA. Nothing overlaps or is broken.

| # | Element | Reference | App (light) | Sev. | Type | Fix (exact values) |
|---|---|---|---|---|---|---|
| R1 | Count bubbles fill | vertical gradient, ref 11 #FFD35E → #FFC533 → #FABC16; ref 29 #F4B831 → #F6B30F → #EBAA08; faint glow | **flat #E2A51E** (dark token `RateelColors.amber`), duller and darker | medium | code | light only: `LinearGradient(top→bottom) #FFD45A → #F7B414`, keep dark `amber`; same for the menu pills (`amberPill`) |
| R2 | Count bubble text | dark brown, ref 11 #200000–#2E1400, ref 29 #341B00 | **dark green #132C1A** (`RateelColors.countText`) | medium | code | light: `RateelLight.ink #341E06` (`_bubble` in `side_nav.dart` uses `countText` unthemed) |
| R3 | Active disc fill | ref 11 #FEE9B2 (top) / #FEE5A0 (centre) / #FEE69A; ref 29 #FEE39E / #FDDD8B / #FDE196 | top #F8CE6C, centre **#FCD87C**, bottom #F7CD6A: 1–2 steps more saturated/darker than both refs | low | code | `railActiveCentre #FEE4A0`, `railActiveEdge #FDDC8E` (between the two refs) |
| R4 | Active disc inner ring | none: one flat disc (both refs) | **visible inner ring** Ø ~70 px (#F4CC5D / #F2CA56 dips at 75 % radius, see `a-rail-active-disc.jpg`, also on the 29 gear) | medium | code | the inner `Container` is transparent in light but keeps its `BoxShadow(gold 15 %, blur 1.2u)`, which draws the ring: scale that alpha by `(1 - _p.t)` (`_activeBadge`, `side_nav.dart` ~l.536) |
| R5 | Active disc rim | ref 29: gold #F2C34F / #EEBE41, ~2 px; ref 11: white #FFFEE6 hairline + #EDC770 bottom | #EDC241, **4 px** (1.7 logical px fixed = 4.5 cap px) | low | code | width in u: `u*0.2` (≈2 ref px); colour OK (ref 29) |
| R6 | Rail edge line | ref 11 #9A8B77 / #B6A99B 2 px; ref 29 #DDC6A9 / #C8B196 2 px; **both with a 1 px highlight #FFFCF5 / #FFF7F0 on the panel side** | #C19C78, 2.4 px (1.2 logical fixed), no highlight | low | code | add 1 px `#FFF8EE` right of the line; width `u*0.25`; colour OK |
| R7 | Rail shadow on content | ref 11: #F1E4D1 → bg over ~12 px; ref 29: #F5E4D0 → bg over ~16 px | #F0E2D0 → bg over ~24 px | low | code | blur `u*3.2` → `u*2.2` in light |
| R8 | Tile fill | ref 11 #FEEEDD–#FDF0E0 (a touch **darker** than the panel); ref 29 #FEF2E6 (= panel) | #FFF7EC (**lighter** than the panel #FEF4E8) | low | code | `railTileFill #FEF2E6` (ref 29) |
| R9 | Tile rim | ref 29 #E5D3C0 / #E9DAC6 ~1.5 px; ref 11 #F4E1CA soft 2–3 px | #E7D2BC, 1.4 logical (3.7 cap px) fixed | low | code | colour OK; width in u (`u*0.15`) per LESSONS (line widths in u) |
| R10 | Icons | ref 11 #472604 / #4A2200 / #4C280B; ref 29 #59340C / #5E340E / #4C2603 | #5A3210 | low | code | OK for ref 29; ref 11 is ~10 % darker (`#4A2808` would sit between). Keep. |
| R11 | Tile shadow | small, warm (#F9E1C9 1 px under the tile, ref 11) | #F8EBDD → bg over 8 px | — | — | matches |

## 2. Open menu (no reference: consistency with the light rail and the 08 light family)

Sampled: panel #FEF4E8, edge #C19C78 (3 cap px), rows #FFF7EC with rim #E7D2BC, labels #341E06 (= 08 ink),
icons #5A3210, dividers #DCC7B0, selected row #FBE7B5 rim #D9A441 + inner #FFF3D2, selected icon disc #FEDE8C rim
#EDC241, close button #FDDC88 → #F8CE6D rim #EDC241 with brown ✕ #5A3210, content dimmed #FAF1E4 → #EFE1D0
(brown 10 %). Readable, consistent with the rail; no overlap.

| # | Element | Expected (rail / 08 family) | App | Sev. | Type | Fix |
|---|---|---|---|---|---|---|
| M1 | Count pills | as rail fix R1/R2 (bright gradient, brown text) | flat #EDB120, text **#132C1A green** | medium | code | `#FFD45A → #F7B414`, text #341E06 |
| M2 | Filigree caps of the selected row | present in dark | hidden in light (known, L2) → the selected row loses its ornament | medium | asset | L2 (light caps) as in `prompts/light-theme/images-v2.txt`; pending, known |
| M3 | Star band at the bottom | warm copper family (#C99561 at low opacity) | `star_tile.svg` stroke #8D8350 (olive-grey) at 0.38 × 0.72 → strokes #E4DAC5, darkest #BFBEAE: cold/greenish on cream | low | code | light: tint the SVG with `ColorFilter.mode(RateelLight.copper, srcIn)` at opacity 0.30 |
| M4 | Arch line above the rows | copper of the 08 family (#C99561 / #A17550) or the rail's tan | gold #DBB356 / #DEB65A | low | code | keep gold (it matches 03's header arch) or use copper; owner decision with LT4 |
| M5 | Selected row glow | warm | gold 25 % blur 2u | — | — | OK |

## 3. Screen 11 leaderboard (ref `11-leaderboard-redesign-light.webp`, colours only)

| # | Element | Reference | App (light) | Sev. | Type | Fix (exact values) |
|---|---|---|---|---|---|---|
| L1 | Chevron button of the «me» row | disc #F1F5D6, **olive ring #899741 / #92A447** (~2 px), **chevron dark brown #472D0D** | disc = row #EEF2D5, ring **#FCD542** (dark `leaderRing`), chevron **#FFFDF5 cream** (dark `RateelColors.label`): contrast ≈ 1.1 : 1, the arrow is practically **invisible** | **high** | code | `_ChevronPainter` light: ring `#8FA145` width `u*0.3`, chevron `RateelLight.ink #341E06`, optional disc fill `#F1F5D6`; remove the gold 22 % outer glow in light |
| L2 | Title ribbon | light ribbon (cream/gold band, brown title) | **dark green ribbon** with cream title | high | asset | known pending: `achievements/ribbon_light.webp` of 13 after the merge (LIGHT-THEME §0) |
| L3 | Rank disc «15» | gradient #FFE47C (top) → #FED43C, brown text #2A1300 | #ECAD1A → #EFB21E (dark `leaderDisc`), text **#132C1A green** | medium | code | light: `#FFE47C → #FED43C`, rim `#F2C34F` `u*0.3`, text #341E06 |
| L4 | Active tab «الكل» | #FED558 (top) → #FFCB2D, text brown #472000 | darker amber #E9AB1E (bottom) with the dark shaded left edge (top area #AC8117), text **#132C1A green** | medium | code | light: `leaderTab` → `#FED558, #FFD64E, #FFCF3A, #FFCB2D, #F4BE28` (5 stops kept), `leaderTabLeft` alpha 0.7 → 0.25, label #341E06 |
| L5 | Inactive tab strip | cream #FEF3E4, brown text #442100 | **tan #EDDFCC** (`railShade` 14 % over cream), text #341E06 | medium | code | strip fill light: `#FEF3E4` (or `RateelLight.railPanel`), keep separator #DCC7B0 |
| L6 | «me» row rim | bright lemon-gold #FFF07D with #F6D059 / #EFC03C bottom line and a soft outer glow (#FCDDAC → bg) | muted #DFB964 / #D6B060 / #F9E5B0 (13 light rim) | medium | code | follows 🟡 LT6 choice (13 rim). Ref: core `#F6D059`, light `#FFF07D`, edge `#EFC03C`, glow gold 25 % blur 2u |
| L7 | Panel rim | #E0B878 (most saturated), highlight #FFFEF4 outside, ~6 px gold band (#F1CA4A / #FFD954 at the top) | #DFB964 / #EBC56A / #FFF1CC, 4 px | low | code | colour OK on the sides; top band of the ref is brighter (#FFD954): optional |
| L8 | Row rims | #C6B5A2 1 px + white highlights #FFFFF6 / #FFF8F4 | #E2D3BF ~2 px, no highlight | low | code | rim `#CDBBA6` 1 px + 1 px `#FFFBF4` inside |
| L9 | Lattice | very faint, only in the top-left corner (strokes #F9D9A0 at p2) | tan strokes #EAD3B5 across the whole top band (y 0–180 cap) | low | code | light lattice opacity −40 % (strokes ≈ #F3E2CB) |
| L10 | Background / panel / rows | bg #FFEFE0–#FFF5EB; header #FEF2E6; rows #FEF4EA | bg #FEF4E8; panel #FFF5EB; rows #FFF7EE → #FCEFE4 | — | — | match |
| L11 | «me» row fill | #F3F5D9 → #EFF3D6 | #F3F6DD → #E7EDC7 | low | code | bottom stop `#ECF1D0` (app bottom is a bit greener) |
| L12 | Texts | names #421C00, header #462503, points #402006, «درس» #6F6357 | #341E06 for all, «درس» #5D4833 | low | code | fine (08 ink); «درس» could be #6F6357 |

Still dark in light, checked: only the ribbon (L2, known) and the chevron ring/arrow (L1, not known: a bug).

## 4. Screen 27 badges (ref `27-badges-redesign-light.webp`, colours only)

| # | Element | Reference | App (light) | Sev. | Type | Fix (exact values) |
|---|---|---|---|---|---|---|
| B1 | Title ribbon | light ribbon | **dark green ribbon** | high | asset | known pending (13's `ribbon_light.webp`) |
| B2 | Earned tiles | **pale green** fill #FBFBEB → #F8FAE3, green rim #ACC48E / #A3BC86 (~2 px) | cream #FFF8EF, rim #E6D6C2 | medium | code | known open («to decide»): fill `#FAFBE8 → #F5F9E0`, rim `#ADC58F` — owner decision |
| B3 | Active filter pill «الكل» | #FFE65A (top) → #FFCD21, text #351500 | #F9BC3F → #ECAB28 (`setGoldTop/Bottom`, dark tokens), text **#132C1A green** | medium | code | light: `#FFE65A → #FFCD21`, label #341E06 |
| B4 | Progress bar | fill bright yellow #FFDF46, track **cream #FEF5E6** with a tan rim | fill amber #F2B332 (`setGold*`), track **tan #E9D6C0** | medium | code | light: fill `#FFE45C → #FFD22E`, track `#FEF5E6`, rim `#E6D6C2` 1 px |
| B5 | Main panel rim | tan #D7BA99 (thin) | gold #EAC66F (13 rim, 5 cap px) | low | code | follows 🟡 LT3/LT6: ref says tan `#D7BA99` |
| B6 | Left panel rim | warm gold #DE9835 core / #F0C894, ~3 px with white highlight | #EAC46C (13 rim) | low | code | follows 🟡; ref is a warmer orange-gold `#E0A040` |
| B7 | Selected tile rim | #EBAC27 + gold glow | #ECC870 + glow `railActiveEdge` | low | code | core `#EBAC27` |
| B8 | Reward box rim | pale gold #F1D293 | tan #EBDDCB | low | code | `#F1D293` |
| B9 | Dividers (subtitle, panel) | gold #E5AF3D / #D5A438 with gold diamond | copper #D4A97D / #D3A87C | low | code | follows 🟡 Q1 (08 copper). Conflict LT4 |
| B10 | Texts | title #301301, desc #311600, subtitle #391506, labels #301303 | title/labels #341E06, desc/subtitle **#442F18** | low | code | desc/subtitle `#341E06` (ref uses one dark ink) |
| B11 | Check icon | #288823 | #2F9A4A | low | code | `#288823` (or keep 13's token) |
| B12 | Lattice | none at the top centre | tan lattice band at the top | low | code | as L9 |
| B13 | Panels / page fill | bg #FEF4EA, left panel #FEF7EE → #FDF6E9, main #FDF6EB, inactive pills #FFF6E9 | #FDF3E7, #FFFAF4 → #FDF3E6, #FEF4E8, #FEF4E8 | — | — | match |

Bottom row of tiles cut by the panel: same in dark (approved scroll layout), not a light issue.

## 5. Screen 29 profile (content already light; rail and clashes)

| # | Element | Reference | App (light) | Sev. | Type | Fix |
|---|---|---|---|---|---|---|
| P1 | Rail bubbles | as R1/R2 | flat #E2A51E, green text | medium | code | R1/R2 |
| P2 | Active disc (gear) | flat pale-gold disc (ref 29: active is the trophy, #FEE39E / #FDDD8B) | gear disc with the **inner ring** (#F4CC5D / #F2CA56 dips) and 4 px rim | medium | code | R4/R5 |
| P3 | Rail top | first tile complete under ☰ | the rail is scrolled to the gear: a 30 px slice of the «الدروس» tile shows between ☰ and «114» | low | code | same in dark (not a light regression); consider scrolling so that no partial tile shows, or a fade under ☰ |
| P4 | Title / page | title #613A15, bg #F8EADC | #643913, #F6E9DC | — | — | match |

Rail and 29 content are the same cream: the tan edge line (R6) is the only separation, as in the reference.

---

## Conflicts / owner decisions

1. **Count bubbles "unchanged (amber)"** (`DESIGN-SYSTEM.md` light table 🟡): both light references use a brighter
   gradient bubble with **brown** text; the app keeps the dark amber with **green** text (rail, open menu, 11 rank
   disc, tab labels). Proposal: light bubbles `#FFD45A → #F7B414`, text #341E06 (R1/R2/M1/L3/L4/B3).
2. **LT6 gold rims = 13's `achL` rim (#C9A35A / #EBC56A)** (DECISIONS step 9, 🟡): the 11 ref «me» row rim is a
   brighter lemon-gold (#FFF07D / #EFC03C) and the 27 ref main panel rim is **tan** #D7BA99, left panel orange-gold
   #DE9835. The app uses one gold rim everywhere (L6, B5, B6, B7).
3. **LT4 dividers**: copper (08 family, Q1) in the app vs gold #D5A438 / #E5AF3D in the 27 reference (B9).
4. **27 earned tiles green tint** (DECISIONS step 9: "to decide"): reference has a pale green fill + green rim (B2).
5. **Active disc**: ref 11 is paler (#FEE5A0, white hairline rim), ref 29 deeper (#FDDD8B, gold rim). Rail tokens
   follow ref 29; pick one (R3).
6. **Open menu**: no reference; arch gold vs copper (M4), and how the selected row looks until L2 caps exist (M2).
7. **Assets pending (scored, known)**: ribbon light of 11 / 27 (13 merge), menu caps L2.

## Fidelity scores (light)

| Screen | Score | Main reasons |
|---|---|---|
| Side rail (closed) | **8.0** | geometry and fills match; bubbles dull/green text, inner ring in the active disc |
| Open menu | **7.5** | coherent with the rail and 08 ink; pills as rail, caps missing (L2), cold star band |
| 11 leaderboard | **6.0** | dark ribbon (asset), invisible chevron, dark-token rank disc / active tab / tan tab strip |
| 27 badges | **6.5** | dark ribbon (asset), dark-token pill and bar, no green earned tiles, copper vs gold dividers |
| 29 profile | **8.5** | content matches; rail inherits R1/R2/R4 |

Counts (code items): **high 1** (L1), **medium 9** (R1+R2 / M1 / P1 counted once as bubbles, R4 (+P2), L3, L4, L5,
L6, B2, B3, B4). Assets: high 2 (ribbon 11, 27; known), medium 1 (L2 caps; known).
