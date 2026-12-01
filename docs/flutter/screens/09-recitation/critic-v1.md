# Visual critic v1: Rateel recitation practice lesson (screen 09)

Method: PIL/numpy on the desktop pair (reference 1842x854, capture 1844x853; 2 px scale difference ignored). Gold-mask bounding boxes and colour samples were measured on the desktop pair. Phone values come from the 2402x1082 captures read at display scale (x1.20 to original px); phone numbers are visual estimates (about +/-5 logical px) and are marked "est." Light-mode values are sampled colours from the light pair. Coordinates are px at 1844x853 unless marked "logical" (915x412 phone).

## Differences

| # | Element | Reference value | Capture value | Severity | Type | Fix suggestion |
|---|---|---|---|---|---|---|
| 1 | Main pill «ابدأ القراءة», light mode | Dark green fill #47553A, gold rim, gold glow | Beige fill #E3CFBB, no dark fill, weak rim | high | code | Light theme token for the primary pill: fill to the dark green (#47553A or the theme's primary-dark), keep gold rim and cream text. Same in phone light. |
| 2 | Side tab (left edge), light mode | Dark green fill #3C4B30 to #4B5840, gold rim, white chevron and cream badge | Cream fill #FCF4EA, tan rim, dark badge and chevron | high | code | Use the dark green surface token for the side tab in light mode, with cream badge and chevron. |
| 3 | Background, dark mode | Base #00291F (near-black teal green), lattice #00271E | Base #043E2C to #002D22 (gradient). Samples at (600,600) #043E2C vs ref #00291F; (1000,820) #002D22 vs #002219 | high | code | Darken the dark background gradient so the centre sits near #00291F to #002A1F. Re-check the glow strength. |
| 4 | Verse card fill, dark mode | #002A1F (fill at 400,260 is #002A1F; at 900,240 #013023) | #10462D at top-left, #154A2D at top-right, #013729 lower; reads visibly lighter at the top | medium | code | Reduce the top highlight in the card gradient so the top sits near #00301F to #002A1F. |
| 5 | Instruction cards fill, dark mode | #01271E to #00271E | #043E2C | medium | code | Use the same dark surface token as the reference for the card fill. (The gold rim itself is accepted, see below.) |
| 6 | Background lattice, light mode | Tan base #E7D2B4 near bottom, gold lattice visible through the page | Pale cream #FAF1E4 to #FCF5EB, lattice very faint | medium | asset | Increase the lattice opacity and move the base tone toward #EFDFC6 to #E7D2B4. Check the phone light background at the same time. |
| 7 | Open-book emblem (header) | About 165x82 px at x 848 to 1013, y 68 to 150 (ref, approx from gold mask) | About 93x40 px at x 875 to 968, y 50 to 90 (capture, gold mask) | medium | asset | Scale the book SVG to about 1.7x (about 165 px wide) and centre it on the arch apex. |
| 8 | Crescent and star (header) | Gold bbox x 1285 to 1360, y 44 to 115 | x 1330 to 1412, y 82 to 179 (includes the star). Crescent centre about (1322, 80) ref vs about (1370, 120) capture | medium | code | Move the crescent up about 35 to 40 px and left about 45 px, or anchor it to the arch's right shoulder as in the reference. Re-measure after the title line is added. |
| 9 | Mosque silhouette (header) | Minaret top about y 28; mosque about 210 px tall (est.) | Minaret top about y 55; mosque about 150 px tall (est.) | low | asset | Scale the mosque asset up about 1.25x, or keep the ratio and reposition it so the minaret top sits near y 28. |
| 10 | Verse card top edge (desktop) | Outer lobed frame, top rim at y 212 to 214 | Single gold rim at y 236 to 237 (about 24 px lower) | accepted (see list) | - | - |
| 11 | Verse card bottom edge (desktop) | Rim at y 495 to 497 | Rim at y 495 to 497 (matches) | - | - | No change needed. |
| 12 | Progress dots in the card | Y 425 (ref), 0.68 of card height from top; active dot #FDDD14 at x 992; inactive #3F6A48 | Y 450, 0.83 of card height from top; inactive #3E6942 (colour matches); active gold at x 1047 (6th dot) | medium | code | Place dots at a fixed offset from the verse-text baseline (about 50 px below the text bottom), not at the card bottom. Keep the 6-dot count. |
| 13 | Verse-text baseline position | Text bbox y 262 to 376 | Text bbox y 296 to 399 (text is about 30 px lower, mostly because the card top is lower) | low | code | Centre the text vertically within the card's inner area. Fine to leave once the card gets its frame back. |
| 14 | Verse badge (number star, desktop) | Star about 114 px across (x 1508 to 1622, y 247 to 362, visual estimate) | About 101 px across (x 1527 to 1628, y 268 to 372, visual estimate), single rim | low | asset | Scale the badge to about 113 px. The shape and single rim are accepted, see below. |
| 15 | Main pill geometry (desktop) | Pill about 384x97 px, x 722 to 1106, y 698 to 795, centre x about 914 | Pill about 380x92 px, x 732 to 1112, y 698 to 790, centre x about 922 | low | code | Set the pill to about 384x96 and move its centre left by about 8 px. |
| 16 | Instruction card R, horizontal position | Left edge x 940, right edge about 1662 | Left edge x 952, right edge 1674 (12 px right) | low | code | Re-check the instruction row's horizontal layout: left card 183 to 903 in ref, 189 to 913 in capture; row should be centred the same way. |
| 17 | Moon button, bottom left (desktop) | Circle about 84 px, centre (88, 737) | About 80 px, centre (88, 740) (bbox 48 to 128, y 704 to 777) | low | code | Set the button to 84 px and move the centre up about 3 px. |
| 18 | Moon button fill, light mode | #FBF8EB with dark moon | #EADCCB | low | code | Lighten the light-mode round button fill to #FBF8EB. |
| 19 | Header title color, light mode | Dark brown title (sampled dark stroke) | Mid brown-tan (#A8764E-like, lower contrast) | low | code | Darken the title in light mode to the dark brown token used in the verse text. Contrast improves. |
| 20 | Phone (logical 915x412), instruction cards and pill, dark | Shape and layout comparable to desktop (est.) | Cards and pill fit inside the width; no overflow, wrap or clipping in the idle state; side tab cut at the edge as in ref | - | - | No defect found. |
| 21 | Phone light, same items as #1, #2, #6 | As above | As above | high (same root causes) | code | Fix #1, #2 and #6 once; the phone inherits them. |

Recording and recorded states (capture-v3-recording*, capture-v3-recorded*) were not checked in this pass; no reference exists for them. Visual check of the idle phone pair shows no overflow or clipping.

## Accepted (product-owner decisions; not scored)

- Header title line «تلاوة: سورة الناس» and the diamond line under it (this is what pushes the card about 24 px lower; measured card top 236 vs 212).
- Verse text is a different ayah (data), so text bbox and glyph size are not comparable.
- Latin digits in the badges («1», «2», «0/6»).
- Instruction and audio cards use the gold-rimmed help-card style (gold rim instead of thin green rim, dark: rim #517953 ref vs gold capture).
- Left card text «استمع إلى القارئ» instead of the swipe tip.
- 6 dots instead of 4 (6 ayat).
- 02 progress capsule and pause button are the shared approved component: capsule and pause differ in size and position (pause ref about 122 px dia at 1655 to 1777, y 48 to 170; capture about 131 px at 1686 to 1817, y 26 to 157). Light-mode pause is outline in capture, filled in ref. Shared component: do not score.
- Verse card is screen 08's approved card: single gold rim, no double lobed frame, so the card's top is lower and the badge is single-ringed.

## Fidelity scores (0 to 10)

- Desktop, dark: **6.5** (layout and element placement match; background and card fill too light; header emblem and crescent off).
- Desktop, light: **4.5** (primary pill and side tab wrong colour family, background too washed out, lattice too faint).
- Phone, dark: **6.5** (same deviations as desktop dark, est.; no layout defects in idle state).
- Phone, light: **4.5** (same as desktop light).

## Priority for the next pass

1. Light-mode primary pill fill (#1) and side tab fill (#2). These account for most of the light-mode score loss.
2. Dark background and card gradient (#3, #4, #5).
3. Header emblem scale and crescent placement (#7, #8).
4. Dot position relative to the verse text (#12).
