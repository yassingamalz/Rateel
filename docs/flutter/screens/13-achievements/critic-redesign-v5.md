# Screen 13 achievements: critic round 5 (critic-redesign-v5, 2026-11-29)

Reviewer: independent critic sub-agent (did not write the code). Branch `flutter/13-achievements` at `00e784b`
(the code of `capture-v18-b-{dark,light}.png`, 1844×853, and the `-phone` captures, 915×412 @2.625).
Focus (owner): **the icons and the frames (activity arches, summary seals): size and position**, points tab, both themes.

**Method.** 1 u = 8.53 px. Every value is **relative to its own card** (card box = centre of the outer rim, found as the
brightest (dark) / darkest (light) pixel of the rim on a profile through the card's centre). Frame and icon boxes are the
bounding boxes of connected components of a colour mask in the card's right 17 u (activity) / 22 u (tile): the largest
component is the frame, the components inside it are the icon (dark mask `R>110 & R−B>45`; light `R−B>55` (arches) or
`>95` (tiles, to drop the yellow fill) `& R>150`, or `sum<330` for dark outlines). Precision ±1 px (±0.12 u). The mask
reads app icons ≈ 0.1 u smaller than their layout box (anti-aliasing); every code value below already compensates.
"Gap R" = card right rim → frame's right-most pixel. References are AI images and **not consistent between the three
cards**: every ref value is given per card and the target is their mean.

Evidence (`critic-redesign-v5/`, reference left, app right, cyan = frame box, red = icon box, magenta ticks = u from the
card's **right edge** (top scale) and from the card's **top** (right scale)): `act-dark.jpg`, `act-light.jpg`,
`tile-dark.jpg`, `tile-light.jpg`.

Assets (alpha > 128 bbox): all trimmed to ≤ 0.6 % margins (`icon_coins_light` 2.3 %), so `BoxFit.contain` places them
correctly; **no asset-margin compensation is needed**. `arch_line` 844×1024 is solid to the feet (no fade); its stroke is
29/844 of the width (= 0.38 u at 11 u; ref line 0.27 u). `seal_frame` 986×1002, stroke 40/986 (0.45 u at 11 u; ref
0.30 u). `arch_activity_light` 832×1022, opaque 10–820 × 6–1014.

---

# Fix list (apply directly)

`light` = `p.t > 0.5`. Values per theme where they differ.

| # | Sev. | Widget · parameter | Now | New |
|---|---|---|---|---|
| 1 | **high** | `_ActivityCard` · right spacer `SizedBox(width: u*(light?3.2:3.0))` | 3.2 / 3.0 | **light 2.2 / dark 3.9** |
| 2 | **high** | `_ActivityCard` · frame `SizedBox(width:, height:)` | light 10.0×11.2, dark 11.0×12.8 | **light 10.9 × 12.9 / dark 10.6 × 11.5** |
| 3 | **high** | `_ActivityCard` · dark frame vertical place | centred (top 2.3, feet 2.6 u above the bottom) | wrap the frame `SizedBox` in `Padding(padding: EdgeInsets.only(bottom: light ? 0 : u*1.2))` (apex 2.3 u below the card top, feet 13.8 u below it = ref) |
| 4 | **high** | `_ActivityCard` · icon `Padding(EdgeInsets.fromLTRB(...))` | light (1.6, 2.6, 1.6, 2.2), dark (1.5, 4.6, 1.5, 1.7) | **light (1.95, 3.45, 1.95, 3.05) / dark (1.6, 4.2, 1.6, 1.2)** → icon box light 7.0 × 6.4 u, dark 7.4 × 6.1 u, `BoxFit.contain` kept |
| 5 | medium | `_ActivityCard` · spacer frame → text `SizedBox(width: u*2.2)` | 2.2 | **light 2.5 / dark 2.9** |
| 6 | medium | `_ActivityCard` · text `Column` vertical place | block centre 0.7–0.8 u below the card centre | wrap the `Column` (inside `Expanded`) in `Padding(padding: EdgeInsets.only(bottom: u*2.0))` (block 1.0 u higher; inner spacing already = ref) |
| 7 | medium | `_SummaryTile` · frame `SizedBox(width: u*11, height: u*11)` | 11 | **11.3** (both; seal drawn 11.1 u = ref mean) |
| 8 | medium | `_SummaryTile` · right spacer `SizedBox(width: u*9.0)` | 9.0 | **light 4.3 / dark 7.3** |
| 9 | medium | `_SummaryTile` · left spacer `SizedBox(width: u*4.0)` | 4.0 | **light 6.0 / dark 11.0** (text centre 23.8 / 24.8 u from the tile's left edge = ref 23.5 / 25.1) |
| 10 | **high** | `_StarFrame` · icon `Padding(EdgeInsets.all(u*2.9))` → pass the padding in from `_SummaryTile` per kind | 2.9 all | **dark: earned (coins2) `fromLTRB(2.05, 1.8, 2.05, 2.3)`, bonus (gift) `all(3.05)`, spent (coins) `all(3.3)`; light: earned `all(2.9)`, bonus `all(2.9)`, spent `all(3.15)`** (u) |
| 11 | medium | `_SummaryTile` · value `readex(u*4.8, weight: 680)` | 4.8 | **`u*5.5`, weight 720**; label `Transform.translate offset -u*0.1` → **`-u*0.6`**; wrap the text `Column` in `Padding(EdgeInsets.only(bottom: u*1.8))` |
| 12 | medium | `_StarFrame` light: seal interior | transparent (tile tint shows) | ref light seals hold a **white disc**: add as first `Stack` child (light only) `Center(child: Container(width: u*8.4, height: u*8.4, decoration: BoxDecoration(shape: BoxShape.circle, gradient: RadialGradient(colors: [Color(0xFFFFFFFF), Color(0x00FFFFFF)], stops: [0.75, 1.0]))))` |
| 13 | medium | `_ActivityCard` light arch colour | saturated yellow line (#FFD23A-ish) with a pink outer edge, 0.5 u | ref line is a faint dull gold (≈ #E3B862, 0.25 u) on a cream fill. Add `color: const Color(0xC7FFFFFF), colorBlendMode: BlendMode.modulate` to the light `Image.asset` (≈ 78 % opacity) as the code step; a thinner/duller re-export of `arch_activity_light` (owner, ChatGPT) is the real fix |
| 14 | low | dark arch feet | solid to the end | ref legs fade over the last ≈ 1.5 u: wrap the dark arch `Image` in `ShaderMask(blendMode: BlendMode.dstIn, shader: LinearGradient(begin: topCenter, end: bottomCenter, colors: [white, white, transparent], stops: [0, 0.86, 1]))` |
| 15 | low | line weight | arch 0.40 u, seal 0.43 u (dark) | ref arch 0.27 u, seal 0.30 u: needs thinner asset re-exports (`arch_line`, `seal_frame`), no code value |

Nothing else on the points tab is high or medium for this focus.

---

# A. Activity cards (arch + icon)

Cards: 0 = right («إكمال درس النون الساكنة», Quran), 1 = middle (gift), 2 = left (clipboard). Values in u.

## Card boxes
| | Ref dark | App dark | Ref light | App light |
|---|---|---|---|---|
| box (x, y, w, h) card 0 | 132.4, 69.1, 52.8 × 17.6 | 132.4, 68.9, 52.9 × 17.35 | 129.8, 72.0, 53.1 × 16.8 | 132.4, 68.9, 52.9 × 17.35 |

(The light reference layout is ≈ 3 u lower and its cards 0.55 u shorter; everything below is card-relative.)

## Frame (arch)
| Card | Ref dark w × h | gap R | apex / feet from card top | App dark | gap R | apex / feet |
|---|---|---|---|---|---|---|
| 0 | 11.25 × 11.4 (to the 50 % fade; fully gone at 14.2 u) | 3.6 | 2.0 / 13.4 | 10.9 × 12.5 | 2.9 | 2.5 / 15.0 |
| 1 | 10.3 × 10.9 | 4.1 | 2.3 / 13.2 | 10.9 × 12.5 | 2.9 | 2.5 / 15.0 |
| 2 | 10.3 × 10.7 | 4.2 | 2.6 / 13.3 | 10.9 × 12.5 | 2.9 | 2.5 / 15.0 |
| **mean** | **10.6 × 11.5 (visible)** | **4.0** | **2.3 / 13.8 visible** | | | |

Dark arch: 0.3 u too wide, **1.0 u too long at the feet**, **1.1 u too close to the right edge**; the ref arch is not
vertically centred (apex 2.3 u, feet 3.8 u above the bottom) → fixes 1–3, 14.

| Card | Ref light w × h | gap R | gap top / bottom | App light | gap R | gap top / bottom |
|---|---|---|---|---|---|---|
| 0 | 10.9 × 12.9 | 2.2 | 1.9 / 2.0 | 9.7 × 11.0 | 3.2 | 3.3 / 3.0 |
| 1 | 10.9 × 12.8 | 2.3 | 1.9 / 2.1 | 9.8 × 11.0 | 3.2 | 3.3 / 3.0 |
| 2 | 10.9 × 12.8 | 2.3 | 1.9 / 2.1 | 9.7 × 11.0 | 3.2 | 3.3 / 3.0 |

Light frame: **12 % too small** in both directions and 1.0 u too far from the edge; ref is centred → fixes 1, 2. The
ref frame is also lighter in weight and colour (fix 13).

## Icon inside the frame
| Card | Ref dark w × h, top / bottom from card top | App dark | Ref light w × h, top / bottom (card) , inside frame top / bottom gap | App light |
|---|---|---|---|---|
| 0 Quran | 7.4 × 6.0, 6.8 / 12.8 | 7.6 × 6.4, 7.0 / 13.5 | 7.0 × 5.7, 5.6 / 11.4; 3.75 / 3.4 | 6.7 × 5.5, 6.2 / 11.7; 2.9 / 2.6 |
| 1 gift | 5.9 × 6.2, 6.4 / 12.6 | 6.2 × 6.3, 7.0 / 13.4 | 5.7 × 6.0, 5.3 / 11.3; 3.4 / 3.4 | 6.0 × 6.3, 5.8 / 12.1; 2.5 / 2.2 |
| 2 clipboard | 4.7 × 5.6, 6.9 / 12.5 | 4.9 × 6.1, 7.3 / 13.4 | 5.0 × 6.4, 5.0 / 11.5; 3.2 / 3.2 | 5.0 × 6.4, 5.8 / 12.2; 2.5 / 2.1 |

Horizontal: every icon is centred on its frame (±0.1 u) in ref and app. Icon / frame width: ref dark 0.66 / 0.57 / 0.45,
app 0.70 / 0.57 / 0.45; ref light 0.64 / 0.52 / 0.46, app 0.69 / 0.62 / 0.52.
- Dark: icons ≈ 0.6 u (top) to 0.8 u (bottom) **too low** and 0.3–0.5 u too tall → fix 4 (box 7.4 × 6.1 u, bottom 12.6 u
  from the card top: Quran 7.25 × 6.1, gift 5.9 × 6.1, clipboard 4.7 × 6.1).
- Light: icon sizes already = ref (±0.3 u); they look crowded because the frame is small: with fix 2 the icon box
  7.0 × 6.4 u centred 0.2 u below the frame centre (fix 4) gives Quran 7.0 × 5.7, gift 6.0 × 6.4, clipboard 5.0 × 6.4.

## Text block next to the arch
| | Ref dark | App dark | Ref light | App light |
|---|---|---|---|---|
| title right edge → frame left | 3.4 / 3.4 / 2.7 (mean 3.2) | 2.5 | 2.7 / 2.9 / 3.0 (2.9) | 2.6 |
| title right edge from card right | 18.3 / 17.8 / 17.2 | 16.3 | 16.1 / 16.3 / 16.4 | 15.5 |
| points row top / title top / date top (from card top) | 1.7 / 7.1 / 12.1 | 2.9 / 8.3 / 13.1 | 1.8 / 7.3 / 12.2 | 2.9 / 8.4 / 13.1 |
| block centre vs card centre | −0.4 | +0.7 | 0.0 | +0.8 |

Internal spacing (points → title 5.4–5.5 u, title → date 4.7–5.0 u) matches; the whole block is ≈ 1.1 u low → fix 6.
With fixes 1, 2, 5 the title edge lands at 3.9 + 10.6 + 2.9 + 0.3 = 17.7 u (dark, ref 17.8) and 2.2 + 10.9 + 2.5 + 0.4 =
16.0 u (light, ref 16.3).

# B. Summary tiles (seal + icon)

Tiles: 0 = right (earned, two coin stacks), 1 = middle (bonus, gift), 2 = left (spent, coin stack).

## Tile boxes
| | Ref dark | App dark | Ref light | App light |
|---|---|---|---|---|
| tile 0 | 133.2, 46.2, 58.4 × 14.3 | 134.5, 46.3, 57.2 × 14.2 | 132.1, 47.4, 54.3 × 14.0 | 134.6, 46.4, 57.0 × 14.0 |
| tile 1 / 2 width | 55.8 / 57.8 | 57.1 / 57.1 | 52.8 / 54.0 | 57.0 / 57.0 |

## Seal frame
| Tile | Ref dark size, gap R, v-centre offset | App dark | Ref light | App light |
|---|---|---|---|---|
| 0 | 11.25 × 11.25, **9.1**, −0.1 | 10.8 × 10.8, 9.2, +0.1 | 11.1 × 11.1, **4.8**, 0.0 | 10.7 × 10.8, 9.1, 0.0 |
| 1 | 11.25 × 11.1, **5.5**, −0.2 | 10.8, 9.2, +0.1 | 11.25 × 11.1, **4.2**, 0.0 | 10.8, 9.2, 0.0 |
| 2 | 10.8 × 10.7, **7.5**, −0.1 | 10.8, 9.2, +0.1 | 11.0 × 10.9, **4.3**, 0.0 | 10.7, 9.2, 0.0 |
| **mean** | 11.1, **7.4** | | 11.1, **4.4** | |

Seals are vertically centred everywhere (±0.2 u). Size 0.3–0.4 u small → fix 7. Horizontal: dark seal 1.8 u, light seal
**4.8 u** too far from the right edge → fix 8 (the dark ref is inconsistent, 5.5–9.1 u; the mean is used).

## Icon inside the seal
| Tile | Ref dark w × h (÷ seal) , centre offset x / y | App dark | Ref light | App light |
|---|---|---|---|---|
| 0 coins2 | **6.8 × 5.7 (0.60)**, −0.8 / −0.5 | 4.7 × 4.2 (0.43), 0 / 0 | 5.5 × 4.8 (0.49), 0 / +0.1 | 5.2 × 4.7 (0.48), 0 / 0 |
| 1 gift | 5.2 × 5.3 (0.46), +0.1 / −0.2 | 5.2 × 5.2 (0.48), 0 / 0 | 5.4 × 5.3 (0.48), 0 / −0.1 | 4.9 × 5.2 (0.46), 0 / 0 |
| 2 coins | 4.8 × 4.2 (0.45), 0 / 0 | 5.2 × 4.7 (0.48), 0 / 0 | 4.8 × 4.3 (0.44), 0 / 0 | 4.9 × 4.5 (0.46), 0 / 0 |

(x offset negative = toward the text.) The dark **earned icon is 45 % too small** — the main visible miss of the tiles;
spent coins 10 % big; light icons within 5 % → fix 10 (the −0.8 u x offset of the dark ref earned icon is an artefact of the
image, kept centred; the −0.5 u y offset is applied as −0.25 u). Light ref seals have a white inner disc (fix 12).

## Text next to the seal
| | Ref dark | App dark | Ref light | App light |
|---|---|---|---|---|
| «+195» glyph box | 12.3 × 4.1 | 10.7 × 3.3 | 11.8 × 3.9 | 10.7 × 3.3 |
| label glyph box | 14.2 × 2.7 | 13.8 × 2.7 | 12.9 × 2.5 | 13.7 × 2.7 |
| value top → label top | 5.6 | 5.2 | 6.1 | 5.4 |
| block centre vs tile centre | −0.65 | +0.4 | −0.4 | +0.4 |
| label centre from tile left (mean) | 25.1 (0.44 of width) | 20.5 | 22.0 (0.41) | 20.5 |
| label → seal gap | 6.6 / 7.6 / 8.7 | 9.7 | 10.2 / 9.7 / 8.0 | 9.7 |

The value is 15 % too small (v4 fix #8 shrank it the wrong way) → fix 11; text placement → fix 9.

# Score (points tab, phone size)

| State | v4 | v5 | Why |
|---|---|---|---|
| b dark | 8.0 | **8.2** | v4 #8/#9 applied (frames now line-art, texts resized); still: arch 1 u too long and too close to the edge, icons 0.7 u low, earned coins icon 45 % small, value 15 % small |
| b light | 7.7 | **7.8** | onion frame 12 % small and 1 u too far in, heavy saturated outline vs the faint ref line, seals without the white disc and 4.8 u too far in |

With fixes 1–13 both should reach ≈ 8.8 for this tab (remaining: line weights, fix 15, and the v4 low items).
