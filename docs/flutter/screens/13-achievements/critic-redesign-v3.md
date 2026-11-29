# Screen 13 achievements: critic round 3 (critic-redesign-v3, 2026-11-29)

Reviewer: independent critic sub-agent (did not write the code). Branch `flutter/13-achievements` @ 1593e44 (owner review 2).
Build captures `capture-v14-{a,b,c,d}-{dark,light}-phone.png` (915×412 dp, dpr 2.625 → 2402×1082) **scaled to the reference
height** (853 px → 1894×853). Numbers are px of that frame and **u** (1 u = 1 % of the height = 8.53 px); x positions are
compared relative to a shared anchor (arch apex, tile centre, panel edge) because the phone frame is 222 u wide vs 216 u.
Measurements: PIL column / row profiles, colour masks, cross-correlation of the title glyphs, curve fits.
Evidence crops (reference first / top, Flutter second / bottom, magenta ticks = absolute u): `critic-redesign-v3/*.jpg`.

## Not scored (owner-approved ✅ in DECISIONS.md)
- 2026-11-28 «the 5 cards in one row» (`redesign-a`).
- 2026-11-28 «the same header on every tab, without title … the «الإنجازات» title + logo and the «التالي» button + dots … are not built».
- 2026-11-28 «use what we have (the medals of 27 in the arch frame …)» — choice of the medals only; their size and place are scored.
- 2026-11-28 «Light theme of 13 now».
- 2026-11-29 «Light side rail of 13: on the dedicated branch `flutter/light-theme`» — not scored.
- 2026-11-29 ««Earned» is green everywhere on 13 (owner, option A)» — hue not scored; rim width / glow are.

The two 🟡 rows of 2026-11-29 (owner review 1 and 2) are **scored**: they are exactly the five points below.

Owner's 3D rule: where the reference is 3D / glowing, the target is its finish moved slightly toward the app's flatter
style (2–3-stop gradients, one soft glow ≤ 30 % blur ≤ 1.5 u). Rows using it say **adjusted target**.

---

# Owner's five points

Verdicts: **1 partly** · **2 not fixed** · **3 partly** · **4 not fixed** · **5 not fixed**.

## 1. Mosque in the header arch, above the level bar — PARTLY
Evidence: `p1-mosque-dark.jpg`, `p1-mosque-light.jpg`.

**Reference (`redesign-b`/`c`, dark).** A flat silhouette, one slender minaret left + one big onion dome right, no
building/windows: the dome sits directly on a **thin low platform** (14.1 u wide, 1.5 u high) and the platform sits **on the
bar**: platform bottom 19.7 u, bar top rim 19.9 u (gap ≈ 0.2 u). Heights: minaret spike top 4.7 u, minaret top balcony 9.4 u,
lower ring 14.9 u; dome crescent top 7.6 u, dome body top 9.6 u, widest at ≈ 15.8 u, base 18.2 u → onion 8.6 u tall ×
11.7 u wide (ratio 0.74, base slightly pinched). Minaret shaft 2.9 u, balcony 3.8 u wide. One small pointed side dome, left
of the minaret only (3.4 u wide, top 17 u). Horizontal: minaret centre 5.2 u left of the arch apex, dome centre 3.6 u right
of it (composition centred 1.2 u right of the apex). Colour: top #50825A → #447247 (dome middle) → background at the base,
a linear vertical fade that keeps the form readable down to ≈ 14 u (minaret still #32613D at 14 u) and dissolves only in the
last 4–5 u. Hue blue-grey green (R 54, G 103, B 67).
**Light reference** is bigger: spike top 1.8 u, dome 14.7 u wide (×1.26), body top 8.8 u, base 18.8 u, platform 17.5 u wide,
bottom 20.6 u resting on the bar top 21.0 u; minaret 4.8 u left / dome 6.4 u right of the apex; colour solid tan
#E2C296 down to 14 u, then fading over 14 → 20 u.

**Bar under it (ref dark).** Glass tube: top rim 1 px #7DBE98 (L 170), bottom rim #659F7B (L 140), body gradient
#08462A → #013C22 → #0A4C28 (inset), gold fill. Light: cream inset with a white top line and a darker #CDBB9C bottom line.

**Flutter (phone @853).** `mosque_v2_{dark,light}` (32 u wide box, top 3.0 u, ShaderMask fade stops 0.45 → 0.82): spike top
3.1 u, minaret balcony 7.8 u, crescent top 6.5 u, dome body top 9.0 u, **dome base 16.1 u**, the dome sits on a **tall
windowed building** (2.3 u) that is faded out, last visible pixels ≈ 18.5 u → the whole mosque floats **≈ 2 u above** the
bar (bar top rim 19.9 u) and its base is a haze instead of a platform. Dome 11.3 u wide × 7.1 u tall (ratio 0.63: a bell /
hemisphere, not an onion). Side domes on both sides. Minaret centre 6.4 u left / dome 2.0 u right of the apex (≈ 1.5 u too far
left). Fade starts at 45 % of the box (≈ 11.7 u): at 14 u the minaret is already #154D2A (ref #32613D). Hue more
yellow-green (46, 103, 53). Light: same 32 u size as dark (ref ×1.26), colour #EBCBA7 (pinker, B +17, paler) and faded
from 11.7 u. Bar track dark: flat #053920, single olive top line #5F7943 (L 113), no bottom light line; light: flat #EFE5DA.

**Differences.** (a) mosque 2 u too high, floating; (b) no platform on the bar — the asset's windowed building is
hidden by the fade, so the base reads as a cut; (c) dome bell-shaped and 1.5 u shorter; (d) extra side dome right;
(e) 1.5 u too far left; (f) fades too early; (g) light: 26 % too small, too pink; (h) bar track has no glass rims.

**Fix.** Best: asset **A8** (prompt below: exact reference silhouette, platform included), then placement:
dark box so that the platform bottom = 19.8 u, dome width 11.7 u, minaret 5.2 u left of the apex; light box ×1.26
(dome 14.7 u) with platform bottom = bar top. Fade: `stops: [0.55, 1.0]` (alpha 1 → 0 from 55 % of the height to the
bar), no ClipRect. Tint dark `#5A8F66 → #2E6340` (vertical, `srcIn`), opacity 0.75; light `#DDBB8C → #EAD5B4`.
With the current asset as a stop-gap: `mosqueW` 32 → 33 u, `mosqueTop` 3.0 → 4.7 u (dome base 18.2 u), x offset +1.6 u
right, `ClipRect` at the bar top (19.9 u) and fade stops `[0.40, 0.77]`; light `mosqueW` 40 u, top 2.5 u, +3.6 u right,
tint `ColorFilter.mode(Color(0xFFE0C092), BlendMode.srcIn)`. Bar (dark): `BadgeProgressBar` track add a 1 px top line
#7DBE98 and bottom line #659F7B, inner vertical gradient #08462A → #013C22 → #0A4C28.

## 2. The arch in the «المجموعة» tab (collection) is not the same — NOT FIXED
Evidence: `p2-collection-arch-dark.jpg`, `p2-collection-arch-dark-locked.jpg`, `p5-tile-top-apex-ref-vs-flutter.jpg`.

**Reference (dark, tile top = 0).** A thin **pointed arch completely inside the tile**: apex 0.9 u **below** the tile's top
rim (there is no bump on the rim). Profile (drop below apex → half-width): 0.3 → 1.1, 1.7 → 2.8, 2.0 → 3.5, 2.5 → 4.2,
3.1 → 4.9, 3.9 → 5.6, 5.2 → 6.3 u (straight-ish flanks ≈ 32° from horizontal, no concave neck, no onion bulge), then
near-vertical legs (6.4 → 6.6 u) down to drop 8.8 u, ending in small outward feet to half-width 7.4 u at drop 9.2 u.
Total 13 u wide (legs), 14.8 u at the feet, 9.2 u tall. Line ≈ 0.3 u, **brightness gradient along the line**: apex
near-white #F4EFAC (L 235), shoulders #AE9232 → #8D8837, feet dim olive #5C601D (L 90); a faint lighter glow inside
behind the medal. The medal sits inside: disc 8.8 u, with laurel 10.4 u wide, 9.0 u tall, top 2.1 u under the apex,
ribbon bottom ≈ 0.2 u below the feet.

**Flutter (dark).** The arch is a wide **onion dome joined to the rim**: the rim itself rises into a narrow tent spike
(0.95 u wide, 1.05 u high) and the dome's gold sides start at the spike's base: apex on the rim line (≈ 1.9 u higher than
the reference apex relative to the tile). Profile: half-width 2.5 u at drop 1.1, 3.9 at 1.6, 5.3 at 2.2, 6.0 at 2.6, 6.7
at 3.3 (fuller, rounder shoulders: onion), legs 7.0 u, feet to 8.9 u at drop 9.2 u → 14 u legs, 17.8 u feet (ref 13 /
14.8). Line uniform #F4C34E → #CBAB47 (no white apex, no fade to olive), 0.28 u. The medal is 12.3 u tall / 11.4 u wide
(ref 9.0 / 10.4) and fills the dome to its shoulders.

**Differences.** (a) arch attached to the rim through a spike vs free inside the tile; (b) onion/bulbous shoulders vs
straight pointed flanks; (c) 1–3 u wider; (d) no brightness gradient; (e) medal 37 % taller, crowding the arch.

**Fix (code, `_ArchTilePainter` dark).** Tile = plain rounded rect (`rise` 0, no union with the dome). Arch path in u,
apex at (cx, a0 = 0.9 u + rim): left half `moveTo(cx, a0)`, `cubicTo(cx-1.2, a0+0.6, cx-6.6, a0+3.2, cx-6.45, a0+6.3)`,
`lineTo(cx-6.6, a0+8.8)`, `quadraticBezierTo(cx-6.7, a0+9.2, cx-7.4, a0+9.2)`; mirror for the right. Stroke 0.3 u with a
vertical `LinearGradient` shader: #FFF6D0 (at a0) → #C9A640 (a0+3 u) → #6E6A22 at 60 % alpha (a0+9.2 u); inside fill a radial
#2E7A48 at 18 % → 0 centred 3.5 u below the apex. Medal: box 9.4 u high, top a0+2.1 u. Locked tiles the same arch at
70 % (ref locked arch apex #E8E6D0, legs #6E7458). If the owner prefers art: asset **A10** below.

## 3. The title at the top does not have the same curve — PARTLY
Evidence: `p3-ribbon-title-dark.jpg`, `p3-ribbon-title-light.jpg`.

**Reference (`redesign-d`).** Ribbon 76.2 u (dark) / 78.0 u (light) wide, 11.6–11.8 u high, top at 2.6 u (dark) / 2.3 u
(light). The title follows the band's arch: comparing the same glyphs (alif / lam tops, 10 matched strokes) the reference's
**ends sit 0.30–0.40 u lower relative to the centre** than in Flutter, in both themes (dark: ends +7/+8 px vs centre
+4/+5 px; light: +6/+5 px vs +2 px). Text width 39.9 u dark, 41–42.6 u light; glyph height 5.4 u; band inner height at
the centre 8.3 u (light).
**Flutter.** `LeaderRibbon(u: 0.85u, titleScale 1.08, sagScale 1.0)` → sag 0.89 u over ±18.8 u; text 38.0 u (dark) /
37.6 u (light) wide, height 5.2 u; ribbon 75.6 / 75.1 u wide, **top 1.8 u** (0.8 u higher than the reference, dark) /
2.0 u (light). Light ribbon (A4) band inner height 7.5 u (ref 8.3 u).

**Differences.** (a) curve 30–40 % too shallow (needs ≈ 1.25 u sag instead of 0.89 u); (b) text 5 % (dark) / 10–12 %
(light) narrower; (c) ribbon 0.8 u too high (dark); (d) light band 0.8 u thinner (asset).

**Fix (code).** Level page only: `sagScale` 1.0 → **1.4**; `titleScale` 1.08 → 1.12 (dark) and a horizontal stretch
`scaleX 1.06` (light 1.10) of the title image in `_RibbonTitle` (add an optional `stretchX`, default 1 so 11/27 stay
unchanged); ribbon `top` 1.7 → 2.5 u; light ribbon height 12.0 → 12.6 u (band 8.3 u). Other top titles: «آخر النشاطات»,
«المجموعة 5 / 14» and the level-page subtitle are straight in the reference too — OK.

## 4. Level page, left card (tab الدروس) — NOT FIXED (drawing style)
Evidence: `p4-left-panel-dark.jpg`, `p4-left-panel-arch-dark.jpg`, `p4-left-panel-light.jpg`.

All y relative to the panel's top edge (ref 22.7 u, Flutter 23.4 u).

| Element | Reference (dark) | Flutter (dark) |
|---|---|---|
| Top arch shape | **concave tent**, apex 16.5 u, rise 6.1 u; drop below apex at half-width 1/2/3/4/6/8/10/12/14 u = 1.15/2.1/2.8/3.5/4.5/5.2/5.6/5.9/6.0 u (sharp tip, flanks sag inward, merges into the top edge at ±14 u) | onion: rise 6.9 u; drops 0.55/1.25/1.8/2.45/3.5/4.4/5.1/5.65/6.15 u, still falling at ±20 u (blunt rounded tip, convex shoulders, 6 u wider) |
| Rim | neon: 0.47 u core #FCE249 (L 216), outer bloom L 43 → 32 over 1 u, **inner bloom** #51531A → bg over 1.6 u; panel reads lit from its edge | 0.45 u 3-stroke rim (core L 225, 0.28 u) with a faint outer glow; **no inner glow** (bg L 31 right after the line) |
| Inner arch line | green #358646 0.22 u, apex 2.4 u under the outer apex, ≈ 2.4 u inside the outline, reaches the sides 8.3 u under the top edge | olive #475A30 at 28 %, apex 4.7 u under the outer apex |
| Fill | gradient #003D22 (top) → #002D20 (bottom) + soft halo behind the medal | flat #08402A (L 40) |
| Medal | top +2.6 u, ribbon bottom +24.5 u (21.9 u tall) | +3.2 → +27.7 u (24.5 u tall, 12 % bigger) |
| Title «المستوى الثالث» | centre +28.8 u, 33.6 u wide | +31.8 u, 32.7 u |
| Description | 2 lines at +34.3 / +38.6 u, line 1 44.8 u wide | +36.5 / +41.0 u, 47.1 u |
| Progress row | centre +45.4 u; bar 28.2 × 3.5 u, rim bright #88A86A, fill 6.3 u | +47.2 u; 26.9 × 3.2 u, dim rim, fill 5.3 u |
| Divider | +50.8 u, 40 u bright gold, diamond 1.4 u | +52.9 u, thinner/dimmer |
| Reward box | +54.1 → +67.1 u (13.0 u), 48.4 u wide, **neon rim** 0.3 u #F3DD55 + glow, label 29 u wide, coins 6.0 u, «3K» glyph 4.8 u, gap coins→3K 2.4 u | +56.0 → +67.2 u (11.2 u), rim 0.16 u at 75 % (dim olive), label 27.7 u, «3K» glyph 3.2 u, gap 1.0 u |
| Panel left / bottom | 7.0 u / 93.0 u | 4.2 u / 94.3 u (frame difference; low) |

Light: reference rim at the sides is a soft pale gold #FCE4B3 0.4 u with a white inner band, the arch part brighter
#E8B53C with a soft glow; Flutter rim darker #D3AB58 (L 173) and uniform; inner arch line ref taupe #E5D2B5, Flutter fainter.

**Fix (code).** `ArchPanelPainter` gets a `tent` mode for this panel: left half `moveTo(cx-14u, 0)`,
`cubicTo(cx-11u, 0, cx-3.75u, -1.1u, cx, -6.1u)`, mirror right (fit error < 0.1 u on all 10 measured points);
`archRiseU` 6.1, panel top 22.7 u. Inner line: same tent offset 2.4 u inward, apex at −3.7 u, ending on the sides at
+8.3 u; colour #3A8C4E 0.22 u (light #E5D2B5). Rim (adjusted target): core 0.45 u #FCE249, outer glow gold 25 % blur 1.0 u,
**inner glow** drawn after the fill, clipped to the path: stroke 1.6 u #B8C040 at 28 %, blur 1.0 u. Fill: #0B4A2C → #002D20
plus radial #1C6B3E 30 % behind the medal. Layout (`_LeftPanel`, values relative to the panel top): medal top 2.9 → 2.4 u,
height 25.4 → 22.7 u; title box top 28.8 → 25.8 u; description top 34.0 → 31.7 u; progress row top 45.2 → 43.6 u, bar
width 27 → 28.2 u, h 3.5 u; divider top 52.3 → 50.2 u; reward box top 56.0 → 54.1 u, height 11.7 → 13.0 u. `RewardBox`
(level page variant): rim 0.3 u #F3DD55 + glow gold 25 % blur 1 u, label 2.9 → 3.1 u, coins 5.6 → 6.0 u, gap 1.0 → 2.4 u,
«3K» 4.2 → 6.2 u weight 700, label top 1.0 → 1.6 u. Light: rim sides #F3D79A 0.4 u + white 0.3 u inner line, arch part
#E8B53C with gold glow 15 %.

## 5. Collection cards: «the arch starts from the card» — NOT FIXED
Evidence: `p5-tile-top-apex-ref-vs-flutter.jpg`, `p5-collection-tile-light.jpg`, `p2-collection-arch-dark.jpg`.

**Reference.** Dark: the tile's top edge is a **straight rim** (no bump); the arch is a separate line inside (point 2).
Light: the tile outline itself swells into a **broad ogee cusp**: 6.3 u wide, 1.05 u high, convex shoulders turning
concave into a small point, drawn with the same green rim (#8FC772 0.3 u) + white inner bevel; **no inner arch line and
no dome tint** inside; the medal (12.2 u tall here) starts 0.8 u under the rim. Tile 27.4 × 24.2 u (W/H 1.13), radius ≈ 2.8 u,
title centre +15.1 u, pill 11.8 × 4.1 u centred at +20.5 u, 1.7 u above the bottom.
**Flutter.** Both themes: the rim rises into a **narrow tent spike** 0.95 u wide × 1.05 u high (straight concave flanks)
— this is the «arch starting from the card» the owner sees; dark adds the onion sides from the spike; light adds a pale
mint onion silhouette (radial glow 10 %) behind the medal (not in the reference). Tile 29.4 × 22.5 u (W/H 1.31), title
+15.4 u, pill 12.2 × 3.6 u at +19.9 u, 0.8 u above the bottom (pill nearly touches the title). The «المجموعة 5 / 14» title
sits 0.5 u above the spike.

**Differences.** (a) spike shape (narrow tent) vs nothing (dark) / broad ogee swell (light); (b) light: extra mint dome;
(c) tile too short and wide; (d) bottom crowding (pill 0.8 u from the edge, 1.7 u in the ref); (e) dark medal too big.

**Fix (code).** Dark: see point 2 (no spike). Light: outline top edge `lineTo(cx-3.2u, 0)`,
`cubicTo(cx-2.0u, 0, cx-1.5u, -0.8u, cx-0.7u, -0.9u)`, `quadraticBezierTo(cx-0.3u, -0.95u, cx, -1.05u)`, mirror; drop the
radial dome glow in light; rim green 0.3 u + inner white 0.3 u at 80 %. Grid: `childAspectRatio = tileW / (u * 24.2)` plus
1.1 u row gap for the light cusp; on the phone frame keep columns at 27.4 u by adding 1.0 u more side padding if needed.
Pill h 4.1 u, centre +20.5 u; title centre +15.1 u. If the owner prefers art: **A11** (light tile with cusp) below.

---

# Per-state tables

Shared header (a, b, c): points / level medals, tabs, active pill — unchanged since v2, **OK**. Header mosque and bar:
point 1 (**medium**).

## State a, tab الإنجازات, dark
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Header mosque / bar | point 1 | point 1 | medium | asset+code | point 1. |
| Card boxes, rims, fills | earned rim + glow, edge-lit | match | — | — | OK. |
| Medal / title gap | 1.5 u | ≈ 1.5 u | — | — | OK (fixed in v2 round). |
| Card arch | apex 1 u inside the card top, white-gold apex fading down, inner glow | apex on the rim, uniform gold, no inner glow | low | code | as point 2 (inside, line gradient, glow 18 %). |
| Emblem size | 10.3 × 9.5 u | 9.2 × 9.3 u | — | — | OK. |

## State a, light
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Header mosque | point 1 light (×1.26, tan) | 32 u, pinker | medium | asset+code | point 1. |
| Cards | rims, shadows, pills | close | — | — | OK. |
| Card arch | cream arch, apex inside | gold line on the rim | low | code | as dark. |

## State b, tab النقاط, dark
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Mosque + bar | point 1 | point 1 | medium | asset+code | point 1. |
| Side lines «آخر النشاطات» | bright + diamond next to the title | match | — | — | OK (fixed). |
| Summary tiles | tinted fills, bright rim + glow | tinted, inner light line, glow | — | — | OK. |
| Activity arch | filled arch, inner glow | outline arch | low | code | radial fill 18 % as tab a. |
| Dots | 2.6 u | 2.3 u | low | code | 2.6 u. |

## State b, light
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Mosque | 14.7 u dome, tan #E2C296, on the bar | 11.3 u, #EBCBA7, floating | medium | asset+code | point 1. |
| Bar track | cream inset, white top / #CDBB9C bottom line | flat #EFE5DA | low | code | add both lines. |
| Activity icons | gold line icons | full-colour 3D icons | low | asset | keep (app style). |

## State c, tab المجموعة, dark
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **Tile arch** | point 2 | point 2 | **high** | code (or A10) | point 2. |
| **Tile top / proportions** | straight rim, 27.4 × 24.2 u | spike, 29.4 × 22.5 u | **high** | code | point 5. |
| Medal | 9.0 u tall in the arch | 12.3 u | medium | code | 9.4 u box. |
| Pill / bottom | 4.1 u, 1.7 u margin | 3.6 u, 0.8 u | medium | code | point 5. |
| Earned rim | thin 0.2 u + soft bloom (gold in ref; ✅ green) | solid saturated 0.35 u #2EC46A, no bloom | low | code | 0.24 u `achDoneGreen` 85 % + inner #C9F5D2 0.12 u 50 % + glow 22 % blur 1.2 u. |
| Collection line | long line (≈ 90 u) with a centre diamond | short line (≈ 30 u) ending in a diamond near the text | low | code | `_SideLine` to the left edge of the grid, diamond at the middle. |
| Row 2 pills | none (and row 2 tiles 20.5 u) | pills on row 2 | low | owner | the reference is inconsistent between rows; keep pills unless the owner says otherwise. |

## State c, light
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **Tile cusp** | broad ogee 6.3 × 1.05 u, no dome tint | tent spike 0.95 × 1.05 u + mint dome | **high** | code (or A11) | point 5. |
| Proportions / pill | as dark | as dark | medium | code | point 5. |
| Medal | 12.2 u | 12.3 u | — | — | OK. |
| Locked medals (A5) | mean L 166 | mean L 183 | low | asset | optional regeneration (v2). |

## State d, level page, dark
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **Left panel** | point 4 | point 4 | **high** | code | point 4. |
| Ribbon title | point 3 | point 3 | medium | code | point 3. |
| **Row icon frame** | 8-point star, thin gold line | 12-point A6 frame (v2 item still open) | medium | code (or A9) | 8-point frame in code (#E2A51E 0.3 u + #FFDA6B 0.1 u, fill #063A27) or A9. |
| Lock disc / rows rim / fill | — | fixed in v2 round | — | — | OK. |
| Corner mosque | slim minaret + dome (as header ref) | 31 `mosque.webp` | low | asset | reuse A8. |

## State d, light
| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Left panel | point 4 light (pale-gold sides, bright arch, white band) | darker uniform rim #D3AB58 | **high** | code | point 4. |
| Ribbon title | point 3 (curve, width, band 8.3 u) | shallower, narrower | medium | code | point 3. |
| Row icon frame / contrast | 8-point cream frame, brown-outlined gold icon | 12-point, pale icon | medium | code (or A9) | as dark + 1 px brown outline on the icon. |

---

# Assets needed

Attach order for every prompt: app screenshots first, then app assets, the redesign reference **last**, «only for the idea».
Dark set: `docs/flutter/app-references/app-27-badges.webp`, `app-11-leaderboard.webp`, `app-03-courses.webp`.
Light set: `docs/flutter/app-references/app-08-reading-light.webp`, `app-10-test-results-light.webp`,
`docs/flutter/screens/31-daily-practice/reference-a-practice-light.webp`.

**A8 — header mosque, dark and light (needed for point 1).** Attach `app-14-coming-soon.webp`, `app-11-leaderboard.webp`,
`app_flutter/assets/ui/decor/mosque_v2_dark.webp`, then `redesign-b-points-dark.webp` and `redesign-b-points-light.webp`
(only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. A flat mosque silhouette, front view, no details, no windows, no doors, no outline: on the left one slender minaret (shaft about one quarter of the dome width) with two thin balcony rings, a small onion cap and a thin spike on top; on the right, touching the minaret base, one large ONION dome (taller than half its width, widest at two thirds of its height, slightly pinched at its base) with a small crescent finial; the dome sits directly on a thin low flat platform (as wide as the dome plus the minaret base, very low); one tiny pointed dome at the far left at the foot of the minaret, nothing on the right. The minaret top is a little higher than the crescent. Single soft green colour with a gentle vertical gradient: #5A8F66 at the top to #2E6340 at the platform. No text, no digits, no watermark.
(Second image, light variant: exactly the same silhouette in warm tan, #DDBB8C at the top to #EAD5B4 at the platform.)
```

**A10 — inner arch for the collection tiles, dark (optional, only if the code arch of point 2 is not preferred).**
Attach the dark set, `app_flutter/assets/ui/achievements/star_frame_dark.webp` (finish), then
`redesign-c-collection-dark.webp` (only for the idea: the thin arch around each medal).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. An empty thin arch outline, open at the bottom: a broad POINTED arch (straight flanks at about 30 degrees, no onion bulge, no concave neck), the flanks curve down into two short vertical legs, each leg ends in a tiny outward foot. Width about 1.4 times the height. The line is thin and of even width; its colour fades along the line: almost white pale gold (#FFF6D0) at the tip, warm gold (#C9A640) at the shoulders, dim olive gold (#6E6A22) at the feet. A very soft faint emerald glow inside the arch (#2E7A48, very transparent). Flat, not glossy. No text, no digits, no watermark.
```

**A11 — collection tile, light, with the cusp (optional, only if the code outline of point 5 is not preferred).**
Attach the light set, then `redesign-c-collection-light.webp` (only for the idea: the top edge of the tiles).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. An empty rounded card, slightly wider than tall (ratio 1.13 to 1), corner radius about one tenth of its width, very light mint-cream fill (#F1F8E8) with a soft green outline (#8FC772) and a thin white inner bevel line. In the middle of the top edge the outline swells upward into a small broad ogee cusp: about one quarter of the card width wide and very low, rounded shoulders turning into a small sharp point. Nothing inside the card. Flat, soft, not glossy. No text, no digits, no watermark.
```

**A9 — eight-point star frame for the level rows (still open from v2)**: use the v2 prompt unchanged
(`critic-redesign-v2.md`, «A9»), or draw it in code.

---

# Conflicts with tokens (for the owner)
1. **Neon rim of the level panel and reward box** (point 4): reference core #FCE249 with an inner bloom 1.6 u; tokens
   (`leaderRim*`, N10 glows ≤ 30 % blur ≤ 1.5 u) have no inner glow. Proposed adjusted value (28 %, blur 1.0 u) stays
   inside N10 but adds a new «inner glow» kind: owner to confirm.
2. **Ribbon title curve**: `LeaderRibbon` is shared with 11 / 27 (approved sag ×1). The proposed ×1.4 and `stretchX`
   apply to 13 only (parameters, defaults unchanged); if the owner wants one curve everywhere, 11 / 27 change too.
3. **Mosque colours** (#5A8F66 → #2E6340, light #DDBB8C → #EAD5B4) are not tokens (`achMosque` / `pracLMosque` exist with
   other values): move the new values into `RateelColors`.
4. Still open from v2: type scale (N11), rarity pills (N6), spent red (N7), hard-coded `Color(0x…)` in
   `achievements_screen.dart` / `level_screen.dart` (e.g. the mosque fade, `_ArchTilePainter` light glow `0x148A5A22`).

# Fidelity scores (phone, 915×412)

| State | v1 | v2 | v3 | Main remaining reasons |
|---|---|---|---|---|
| a dark | 7.0 | 7.8 | 7.9 | mosque floating / bar flat; card arch on the rim. |
| a light | 5.5 | 7.6 | 7.7 | mosque small and pink; card arch. |
| b dark | 6.5 | 7.2 | 7.4 | mosque 2 u high, no platform; glassless bar. |
| b light | 5.5 | 7.2 | 7.1 | mosque 26 % small, pink, floating; flat bar. |
| c dark | 7.0 | 7.6 | 6.6 | arch joined to the rim by a spike, onion shape; tile 29.4 × 22.5 u; medal 12.3 u; crowded bottom. |
| c light | 5.0 | 7.4 | 6.7 | spike instead of the broad cusp; mint dome; proportions. |
| d dark | 7.0 | 7.3 | 6.6 | left panel style (onion arch, no neon / inner glow, everything 2–3 u low, small «3K»); title curve; 12-point frames. |
| d light | 5.0 | 7.0 | 6.6 | as dark + darker uniform rim; ribbon band thin. |
| **Overall** | **6.1** | **7.4** | **7.1** | |

The v3 scores weigh the owner's five points as they are seen at first glance (two of them high in c and d); the drop in c / d
is not a regression of the code but the owner's points scored strictly. Open: **high** 3 (point 2 + 5 dark tile, point 5
light tile, point 4 panel), **medium** 6 (mosque, title curve, collection medal/pill, 8-point frames ×2, light row icon
contrast), the rest low. Assets: **A8** needed; A10 / A11 optional; A9 still open (or code).
