# Achievements group (shared library)

Owner's ChatGPT images of 2026-11-29 (prompts `docs/flutter/prompts/13-achievements/images-v2.txt`, from the critic of
screen 13). Common property of the project: any screen or stream (lesson videos, future screens) can use them.

| Original (magenta #FF00FF) | Keyed, transparent (`keyed/`) | In the app (`app_flutter/assets/ui/achievements/`) | What |
|---|---|---|---|
| `a1_gift.png` | `gift.png` | `gift.webp` | gold gift box, green ribbon (bonus, rewards) |
| `a2_coin_stack.png` | `coin_stack.png` | `coin_stack.webp` | stack of three gold coins (points spent) |
| `a3_clipboard.png` | `clipboard.png` | `clipboard.webp` | gold clipboard with a green check (test passed) |
| `a4_ribbon_light.png` | `ribbon_light.png` | `ribbon_light.webp` | ivory title ribbon with gold edges, empty (light theme) |
| `a5_locked_medal_light.png` | `locked_medal_light.png` | `locked_medal_light.webp` | locked medal for cream pages (light theme) |
| `a6_star_frame_dark.png`, `a6_star_frame_light.png` | `star_frame_dark.png`, `star_frame_light.png` | same names `.webp` | empty ten-point star frame, gold rim, emerald / cream inside |

Keyed with `tools/assets/key-magenta.py` (trimmed, longest side 1024 px). Details and uses: `docs/flutter/ASSETS.md`.

## Arches and frames (owner's ChatGPT images of 2026-11-29, recreated from reference crops)
The crops given to ChatGPT are in `docs/flutter/prompts/13-achievements/ref-parts/` (P1–P10, with their prompts in the chat log).

| Original (magenta) | Keyed (`keyed/`) | In the app | What |
|---|---|---|---|
| `p_02-mihrab-dark-reference.png` | `arch_card_dark.png` | `arch_card_dark.webp` | filled onion mihrab arch, dark emerald + gold rim (cards) |
| `p_05-mihrab-light.png` | `arch_card_light.png` | `arch_card_light.webp` | same, cream (light theme) |
| `p_01`, `p_03`, `p_04` | `arch_card_dark_alt`, `_v3`, `_v4` | same names | spare variants (with feet / shoulders) |
| `p_06-tall-mihrab-dark.png` | `arch_activity_dark.png` | `arch_activity_dark.webp` | tall pointed arch frame (icons in lists) |
| `p_07-onion-frame-light.png` | `arch_activity_light.png` | `arch_activity_light.webp` | onion frame, cream (light theme) |
| `p_08`, `p_09` | `star8_dark.png`, `star8_light.png` | same names | empty eight-point star frame, dark / light |

Keyed with `tools/assets/key-magenta-solid.py` (interiors opaque in their original colour).
