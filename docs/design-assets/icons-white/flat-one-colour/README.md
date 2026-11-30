# Flat one-colour icons (owner, ChatGPT PNG, 2026-11-30)

Shared library: usable by every screen and stream. Prompts I1 / I2 v2 in `docs/flutter/prompts/icons-points-profile/`.

- `*_src.png`: the owner's originals (white on transparent, 1254 px, with a faint haze).
- `clean/*.png`: haze removed, small specks dropped, trimmed; pure white + alpha, full size. Use these for other apps / streams.
- App copies: `app_flutter/assets/ui/glyphs/flat/*.webp` (256 px lossless, square), made with `tools/flutter-review/flat-icons.py`.

They are one-colour silhouettes: tint them in code (`Image.asset(color: …, colorBlendMode: BlendMode.srcIn)`), so one file serves
dark, light and selected states.

| Icon | Meaning | Used in the app |
|---|---|---|
| `coin_star` | points (coin with a star) | 13, tab «النقاط» |
| `star` | points | 29, tile «النقاط» |
| `book` | lessons | 29, tile «الدروس» |
| `rosette` | rank | 29, tile «الترتيب» |
| `flame` | days in a row | 29, tile «أيام متتالية» |
