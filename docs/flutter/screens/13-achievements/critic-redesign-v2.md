# Screen 13 achievements: critic round 2 (critic-redesign-v2, 2026-11-29)

Reviewer: independent critic sub-agent (did not write the code). Branch `flutter/13-achievements` @ 246e8ab (code of
01d11f1 + owner assets of 6f3d7d0). Flutter captures `capture-v6-{a,b,c,d}-{dark,light}-phone.png` (915×412, dpr 2.625 →
2402×1082) were **scaled to the reference height** (853 px; 841 px for `redesign-a-achievements-light`). Numbers are px of
that frame and **u** (1 u = 1 % of the height = 8.53 px). Colours sampled with PIL (column/row profiles, colour-mask
boxes, alpha statistics). Scored at **phone size only**. Evidence crops (reference first/top, Flutter second/bottom):
`critic-redesign-v2/*.jpg`.

The phone frame is 222 u wide vs 216 u for the reference; horizontal offsets ≤ 3 u that come only from that are low.

## Not scored (owner-approved ✅ in DECISIONS.md)
- 2026-11-28 «the 5 cards in one row» (`redesign-a`).
- 2026-11-28 «the same header on every tab, without title … the «الإنجازات» title + logo and the «التالي» button + dots … are not built».
- 2026-11-28 «use what we have (the medals of 27 in the arch frame …)» — the choice of medals only; their brightness is scored.
- 2026-11-28 «Light theme of 13 now».
- 2026-11-29 «Light side rail of 13: on the dedicated branch `flutter/light-theme` (owner) … the critic's high item stays open until then» — not scored here.
- 2026-11-29 ««Earned» is green everywhere on 13 (owner, option A) … the gold rim of the dark `redesign-c` is not followed» — the hue is not scored; rim brightness/width still is.

🟡 rows are scored (row 389 build, 391 v1 fixes, 392 assets A1–A6 wired, A7/A8 not generated).

## Owner's 3D instruction
Where the reference is 3D (glossy tiles, bevelled frames, glowing arches), the target is its finish moved slightly toward
the app's flatter language: 2–3-stop gradients, one soft glow (≤ 30 %, blur ≤ 1.5 u), assets with the soft bevel of the
27 medals. Rows using it say **adjusted target**.

## Resolved since v1
- Light active tab pill: now #FEF0A8 → #FCC743 with brown ink #4D2D0D (ref #FFF2B9 → #FBC336, ink #472400): match.
- Dark active pill: top light line #FFE15C at the top edge, gold body #F8CD37 → #EDA714 (ref #FBFA9D, #FDD238 → #EFAB10): match.
- Earned card rim (a dark): #8AB86D two-line rim + soft glow (ref #A3CF75); card boxes y 405–698 (ref 409–702).
- Card fills edge-lit; arch over the emblem filled (inside #0C4428 vs outside #054026; ref +2–4 L): match within ±3 L.
- Medal halo in the header, light rims darker, light bar thicker, light rows with shadow.
- Activity icons chosen by source (test = clipboard, bonus = gift, lesson = Quran) and larger (≈ 8 × 6.5 u).
- Collection: bottom fade on the scroll area; larger medals (11.8 u, ref 11.7 u) and pills.
- Level page: ribbon 75.4 u wide dark / 74.1 u light (ref 75.8 / 77.7 u); 5th row faded inside the panel; level-page tab pill h 6.1 u (ref 6.3 u).
- Assets: gift (A1), coin stack (A2), clipboard (A3), light ribbon (A4), light locked medal (A5), star frames dark/light (A6) wired.
  Light locked medals: mean L 183 / p10 148 (ref 166 / 103; v1 Flutter 158 / 81) — the eight dark blobs are gone.

---

## Shared header and tab bar (a, b, c)

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Active tab pill (both) | see "Resolved" | see "Resolved" | — | — | OK. |
| Points medal (dark) | disc + laurel y 93–222 (15.1 u) | y 96–224 (15.0 u) | — | — | OK. |
| Points medal (light) | larger and higher: y 54–205 (17.7 u), centre y ≈ 14.1 u | y 95–224 (15.1 u), centre ≈ 18.8 u | low | code | the light reference sets the medals ≈ 2.6 u bigger and 4.5 u higher (crossing the panel top). Same header in both themes is fine; optional `pointsW`/`levelW` +2 u in light only. |
| Mosque in the arch (A8, not generated) | one minaret + large dome, ≈ 15 u high (light), dome ≈ 11.7 u wide | 31's mosque, ≈ 11.7 u high, dome ≈ 8.2 u | low | asset | A8 (prompt below), or scale the current one ×1.25. |
| Level bar track (light) | h 3.9 u inset gradient #FDF6EB → #ECDEC5, rim #D7C6AC | h ≈ 3.7 u, gradient present | — | — | OK. |
| Rail (light) | light rail | dark rail | — | — | ✅ 2026-11-29: done on `flutter/light-theme`; not scored. |

## State a, tab الإنجازات, dark

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Card boxes / rims / fill | y 409–702, earned rim #A3CF75, edge-lit fill | y 405–698, #8AB86D, edge-lit | — | — | OK. |
| **Medal vs title** | emblem bottom ≈ 1.5 u above the title ascenders | medal box `top 2.6u, h 12.4u` → bottom at 15.0 u, title box starts 14.0 u: the medal ribbon tip **touches the title** (gap 0 px; ظ / ا ascenders meet the green ribbon) | **medium** | code | medal box 12.4 → 11.4 u, centre y 8.8 → 8.6 u (bottom 14.3 u); title box top 14.0 → 14.6 u. Evidence `a-light-medal-title.jpg`. |
| Arch shape | short onion with side shoulders, feet end ≈ 1.5 u above the title, flared | taller onion whose legs run down to the title line (h 13.2 u) | low | code (or A7) | arch height 13.2 → 11.5 u so the feet end above the title; shoulders optional (A7). |
| Divider under title | ≈ 17.6 u wide, 0.25 u line, diamond 1.1 u | ≈ 12.5 u, thinner | low | code | `GoldDivider` box 15 → 18 u, line 0.2 u. |
| Points pill | h 5.9 u, thin gold/green rim | h 5.5 u, no rim (dark fill only) | low | code | h 5.9 u, rim 0.12 u `achArchGold` 50 %. |
| Progress bar | track 2.0 u | 2.3 u, RTL fill | low | code | track 2.0 u; RTL fill kept. |
| Bottom area | التالي + dots (✅ not built) | empty band 82–100 u with mosque | — | — | OK. |

## State a, light

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Medal vs title | gap ≈ 1.5 u | ribbon tip y 524, title ascender y 525 (touching) | **medium** | code | as dark. |
| Locked medal (A5) | silver-beige, padlock ≈ 45 % of disc, mean L 166, p10 103 | owner asset: mean L 183, p10 148, padlock ≈ 35 % of disc, sage ribbon | low | asset | acceptable; slightly washed out. If regenerated: darker taupe disc (#B8AA9A) and padlock 45 % of the disc. |
| Arch pokes above the card | yes (light ref) | yes (top −2.6 u) | — | — | OK. |
| Card rims / fills / shadows | #B4892F 0.35 u, warm drop shadow | darker rims, 2-stop fills, shadow 1.6 u | — | — | OK (v1 fixed). |

## State b, tab النقاط, dark

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **«آخر النشاطات» side lines** | bright next to the title (#FCDF6C), diamond at the title end, fading outward over ≈ 29 u | **reversed**: diamond and bright end at the OUTER tips (x 60 and 1340 of 1894), fading toward the title; visible line starts ≈ 34 u away from the title | **medium** | code | RTL bug in `_SideLine` flags: in an RTL `Row` the first child is right of the title, so its inner end is its LEFT end. l. 1793 `towardRight: true` → `false`; l. 1803 `false` → `true`; collection row l. 2171 `false` → `true`. Evidence `b-dark-divider.jpg`, `b-light-divider.jpg`. |
| Summary tile rim + fill (earned) | rim 3 px peak #E5FFED (L 240) on #B8F1C3, green glow outside (L 30 → 50 over 10 px), fill green #02692F → #014A2B (L 51 → 39) | rim 2 px #2ABC63 (L 109), no glow, fill flat #033428 (L 31) | **medium** | code | adjusted target: rim 0.24 u #6FCF8C + inner 0.12 u #C9F5D2 60 %, glow `achDoneGreen` 22 % blur 1.2 u, fill #045A31 → #023E26. |
| Summary tile rim + fill (bonus / spent) | rim peak #F1EB77 (L 198), fill olive #244423 (L 45) | rim #D0AA40 (L 147), fill #033428 (L 31) | **medium** | code | rim `goldHighlight` 0.12 u inside `goldRim` 0.24 u, glow gold 20 % blur 1.2 u; fill #1E4326 → #0C3A25 (bonus), spent same with red glow `achSpent` 18 %. Evidence `b-dark-tiles.jpg`. |
| Star frame of the totals (A6) | 12-point thin gold line ≈ 0.25 u, dark inside, ≈ 11.1 u | owner asset 12-point, bevelled rim ≈ 0.6 u, ≈ 11.1 u | low | asset | adjusted target: OK. |
| Icons in the frames (A1, A2) | flat monochrome gold glyphs ≈ 4.5 u | full-colour gift (green ribbon), coin stack ≈ 5.5 u | low | asset | consistent with the app's 3D-lite library golds (gift #FBCB19 ≈ trophy #FDD320); keep. |
| Activity icon arch | filled arch with inner glow, icon in the lower half | outline arch, no fill; icons full-colour 3D (Quran #DCA241, clipboard, gift) | low | code | fill the arch as the cards of tab a (radial +8 % white 18 %). |
| Activity cards | y 589–739, fill #0B4C28 → #013921 | y 589–742, #074529 → #084329 | — | — | OK. |
| Dots / arrows | dot 2.6 u; both arrows active | dot 2.3 u; right arrow dimmed (first page) | low | code | dot 2.6 u. |

## State b, light

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Side lines | bright gold next to the title | reversed (bright at the outer tips, very faint near the title) | **medium** | code | same RTL fix. |
| Activity icons | gold LINE icons (outline, brown/gold) in a cream arch | the same full-colour 3D icons as dark | low | asset | keep (app style); optional light line set later. |
| Disabled right arrow | — | rim and chevron ≈ L 200 on the cream mosque silhouette: nearly invisible | low | code | disabled opacity 0.35 → 0.55 in light. |
| Summary tiles / cards | fills + shadows | fills + shadows | — | — | OK. |

## State c, tab المجموعة, dark

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **Tile height / medal place** | row 1 y 400–606 (24.2 u); medal 1.3 u below the tile top, arch tip at the rim; pill ≈ 2 u above the bottom | row 1 y 410–595 (**21.7 u**, `u * 22.0` in `childAspectRatio`); medal 0.5 u below the top (reads as touching the rim), pill ≈ 1.2 u above the bottom | **medium** | code | tile 22 → 23.5 u; medal top +0.8 u; keep the 4 u bottom fade. Evidence `c-dark-tiles.jpg`. |
| Earned tile rim | bright double rim (peak L ≈ 230) + glow (gold in ref; ✅ green) | single 2 px #2ABA62 (L 110), faint glow | low | code | add 0.12 u inner light #C9F5D2 60 % as the cards of tab a. |
| «المجموعة 5 / 14» line | bright next to the text, diamond at the text | reversed (bright at the far left, x ≈ 180) | **medium** | code | RTL flag fix (l. 2171). |
| Locked medals (dark) | mean L 132 | mean L 118 | — | — | OK. |
| Row 3 at the bottom | — | rims of row 3 visible at y 817+ under the fade | low | code | OK as a scroll cue. |

## State c, light

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| Locked medals (A5) | mean L 166, p10 103 | mean L 183, p10 148 | low | asset | see a light. |
| Tile height, line direction | as dark | as dark | medium | code | as dark. |
| Earned tile | rim #8FC772 0.3 u, green fill | rim + fill close | — | — | OK. |

## State d, level page, dark

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **Lock button glyph** | disc Ø 6.4 u (ring 319–374), padlock 2.2 × 3.0 u #D8DFC0 | disc Ø 5.5 u, padlock **1.2 × 1.5 u** (the v1 fix did not land: `_Disc` padding 1.6 u leaves a 2.6 u box and `lock.svg` uses only 40 × 50 of its 64 viewBox) | **medium** | code | `_Disc` 5.8 → 6.4 u, padding 1.6 → 0.9 u (glyph ≈ 2.4 × 3.0 u). Evidence `d-dark-lock.jpg`. |
| **Row rim** | 2 px #568C68 / #6EA983 (L 110–136) | `leaderRowEdge` ≈ #0D3B2E (L 39): rim invisible | **medium** | code | `_RowRimPainter` dark colour → #5E9A74 at 0.24 u (+0.1 u #6EA983 top light). |
| Row fill | #023823 (L 31) | #08462A (L 40) | low | code | `achCardMid` → `achCardBottom` darker stop. |
| **Row icon frame** | **8-point** star (two squares), thin gold line ≈ 0.3 u, icon bright gold ≈ 60 % of frame | owner A6 **12-point** frame (made for the points tiles) with bevel; icon dimmed to 60 % (locked modulate `0x99FFFFFF`) | **medium** | code (or asset A9) | draw the 8-point frame in code with A6's colours (#E2A51E 0.3 u + #FFDA6B 0.1 u inner, fill #063A27), or A9 below; do not dim the icon of locked rows (ref shows them at full brightness), opacity 1. Evidence `d-dark-row-icon.jpg`. |
| Left panel box | x 60–551 (7.0–64.6 u), bottom 797 (93.4 u) | x 34–529 (4.0–62.0 u), bottom 809 (94.8 u) | low | code | left 4.0 → 7.0 u, bottom margin +1.4 u. |
| Ribbon, tabs, list fade | — | — | — | — | OK. |

## State d, light

| Element | Reference | Flutter | Sev. | Type | Fix |
|---|---|---|---|---|---|
| **Row icon contrast** | 8-point cream frame, gold icon with dark brown outline (#5A3510) | 12-point cream frame (A6 light), pale gold icon dimmed to 60 %: low contrast | **medium** | code | as dark (8-point, no dimming); icon in light: add a 1 px brown outline/shadow (`Shadow(#5A3510 70 %, blur 0)`) or tint the type icon `achLInk` for the line. Evidence `d-light-row-icon.jpg`. |
| Lock glyph | 2.2 × 3.0 u brown | 1.2 × 1.5 u | medium | code | as dark. |
| Light ribbon (A4) | warm ivory #FEF9EF, h 11.8 u, w 77.7 u | owner asset: centre #FCFEE4 (lime-cream, G > R), h 10.9 u, w 74.1 u | low | code | tint the asset warm: `color: Color(0xFFFFF6E6), colorBlendMode: BlendMode.modulate`; height 11.8 u. |
| Row rim | faint #ECE2DA + white inner line | #E0C3AB (warmer, darker) | low | code | `pracLTileRim` → #ECE2DA in light rows. |
| Left panel | rim #D9B25A 0.3 u | close | — | — | OK. |

---

## New owner assets in context (A1–A6)

| Asset | Size in use | Brightness / colour | Keying | Fit | Verdict |
|---|---|---|---|---|---|
| A1 gift `gift.webp` (853×870) | ≈ 5.5 u in the star frame, ≈ 6.5 u in the activity arch | gold #FBCB19 (= trophy gold), ribbon green | clean edges, 0 % magenta fringe, opaque interior | good | keep. |
| A2 coin stack (884×931) | ≈ 5.5 u | gold #F5C412 (≈ `coins_gold` #F1C018) | clean | good | keep. |
| A3 clipboard (757×1024) | ≈ 6.5 u | gold #ECB846, green check | clean edge; cream sheet alpha 228–249 (89–98 %) | good | low: re-key interior opaque. |
| A4 light ribbon (1024×224) | 74 × 10.9 u | centre lime-cream #FCFEE4 | **88 k px (38 %) at alpha 200–249**: the whole cream band is ≈ 92 % opaque (keyed by colour distance) | close | low: tint warm in code; re-key with alpha 255 inside the silhouette. Evidence `asset-ribbon-alpha.jpg`. |
| A5 light locked medal (959×1024) | 11.8 u | mean L 183 (ref 166) | disc/padlock alpha 214–249 (147 k px) | good | low: re-key interior opaque; optional darker regeneration. |
| A6 star frames (dark 1012², light 1011²) | 11.1 u (totals), 9.3 u (rows) | dark fill #063A27-ish, rim #E2A51E | light: 279 k px at alpha 200–249 (interior ≈ 96 %) | right for the points tiles; **wrong shape for the level rows** (8-point in `redesign-d`) | keep for b; see A9 / code for d. |

Keying fix for A3/A4/A5/A6-light (tool, not ChatGPT): compute the silhouette from the magenta key, erode 2 px, set alpha 255 inside,
keep the soft alpha only on the outer 2–3 px band.

## Assets needed

Attach order for every prompt: app screenshots first, then app assets, the redesign reference last «only for the idea».
Dark set: `docs/flutter/app-references/app-27-badges.webp`, `app-11-leaderboard.webp`, `app-03-courses.webp`.
Light set: `docs/flutter/app-references/app-08-reading-light.webp`, `app-10-test-results-light.webp`,
`docs/flutter/screens/31-daily-practice/reference-a-practice-light.webp`.

**A9, eight-point star frame for the level rows, dark + light (only if the code-drawn frame is not preferred)**: attach the
dark set, `app_flutter/assets/ui/achievements/star_frame_dark.webp` (same finish), then
`docs/flutter/screens/13-achievements/redesign-d-level-dark.webp` (only for the idea: the frames at the right of the rows).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style: exactly the same gold rim, the same soft bevel and the same dark emerald inside as the star frame of image 4. An empty decorative frame shaped as an EIGHT-pointed Islamic star (two overlapping squares, one rotated 45 degrees) with sharp tips, drawn as a thin polished gold outline (#E2A51E with a thin light #FFDA6B inner line), the inside flat dark emerald (#063A27) and completely EMPTY. Front view, perfectly symmetrical, soft flat bevel only, not glossy. No text, no digits, no watermark.
(Second image, light variant: same frame with a warm cream inside #FFF3D6 and the gold outline #D9A93F.)
```

**A7, arch frame with shoulders for cards and activity icons (optional; code arch is close)**: attach the dark set, then
`redesign-a-achievements-dark.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. An empty onion-dome arch window (mihrab shape) open at the bottom: a pointed onion top, two small rounded shoulders on each side halfway down, short straight legs that end in small outward curls. Thin polished gold outline (#E9B743) and inside a soft translucent emerald glow (#1B5A36 at the centre fading to #063A27 at the edges), completely EMPTY. Front view, symmetrical, flat with one soft glow, not glossy. No text, no digits, no watermark.
```

**A8, header mosque (optional)**: attach `app-14-coming-soon.webp`, `app-11-leaderboard.webp`, then `redesign-b-points-dark.webp` and `redesign-b-points-light.webp` (only for the idea).
```
One single object, centred, large in the frame, high resolution (2048x2048), on a flat pure magenta #FF00FF background, no shadow on the background. Same style as the attached app screenshots, do not invent a new style. A flat mosque silhouette in a single soft green (#3C6B44 fading to #12442A at the base): one slender minaret on the left with a small onion top and a balcony, one large onion dome on the right with a small crescent finial, a low base wall, two tiny domes at the foot. Flat silhouette with a gentle vertical gradient only, no details, no outline. No text, no digits, no watermark.
(Second image, light variant: the same silhouette in warm sand #D9C3A0 fading to #EADBC2.)
```

A5 (optional regeneration, only if the owner finds the light locked medal too pale): reuse the v1 A5 prompt with «disc
#B8AA9A to #A89886, padlock 45 % of the disc diameter».

## Conflicts with tokens (DESIGN-SYSTEM.md) — for the owner, not fixed silently

Registered already in `STYLE-CONFLICTS.md` (N5–N11); still open:
1. **Type scale** (N11): 11 sizes 2.7–6 u, weights 380–700 vs the only confirmed «labels 4u weight 340».
2. **Glows** (N10): 18–30 % blur 1.2–1.6 u vs selected-rim glow 15 % blur 2 u. The tile fixes proposed above (22 %, 1.2 u) stay inside N10.
3. **Rarity pills** (N6) and **spent red** (N7): no tokens; rarity colours still hard-coded (`achievements_screen.dart` l. 2226–2230).
4. **Hard-coded colours** (DESIGN-SYSTEM: «screens never hard-code a style value»): 28 `Color(0x…)` in `achievements_screen.dart`
   (e.g. l. 754/1066 #F4EAD0 = rail-icon token value, l. 1289–1299 card fills, l. 1393 #CEE8B9, l. 1609 #E6F4DA, l. 2029/2294
   shadow #8A5A22) and 8 in `level_screen.dart` (l. 626 #F4EAD0, l. 780 #FFFAF3, l. 786 shadow, l. 1100 lock dim). Not a visual
   conflict but against the rule: move them into `RateelColors` (`ach*` / `achL*`).
5. **Level-row rim** (new): the proposed #5E9A74 rim is brighter than the glass-capsule token (2 px #245843 rows). Reference wins
   only if the owner agrees; currently the row rim uses `leaderRowEdge` and is invisible.

## Fidelity scores (phone, 915×412)

| State | v1 | v2 | Main remaining reasons |
|---|---|---|---|
| a dark | 7.0 | 7.8 | medal touches the title; arch legs long; small divider/pill rims. |
| a light | 5.5 | 7.6 | medal touches the title; locked medal slightly pale. |
| b dark | 6.5 | 7.2 | side lines reversed; summary tiles flat (rim L 109–147 vs 198–240, no glow, no tint). |
| b light | 5.5 | 7.2 | side lines reversed; faint disabled arrow. |
| c dark | 7.0 | 7.6 | tiles 21.7 u vs 24.2 u (medal against the top rim); line reversed. |
| c light | 5.0 | 7.4 | as dark; locked medals slightly pale. |
| d dark | 7.0 | 7.3 | lock glyph 1.2 × 1.5 u; row rims invisible; 12-point frames and dimmed icons. |
| d light | 5.0 | 7.0 | as dark + low-contrast row icons, lime tint of the ribbon. |
| **Overall** | **6.1** | **7.4** | |

Open **code** items: 6 medium (side-line RTL flags; medal/title gap; summary tile rims/fills; collection tile height; lock
glyph; level-row rim + 8-point frame/undimmed icon incl. light contrast), the rest low. Open **assets**: A9 (or code), A7/A8
optional, re-key of A3/A4/A5/A6-light (tool).
