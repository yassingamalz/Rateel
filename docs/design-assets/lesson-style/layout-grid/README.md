# Layout grid for lesson scenes (2026-12-20)

Owner's request: place the approved ideas "engineering-correct for the human eye": centring, where the text starts,
how it is highlighted. Frame 1280×720 (scale proportionally).

| Rule | Value |
|---|---|
| Title-safe margin | 5 % (x ≥ 64, y ≥ 36) |
| Player band (app controls) | bottom 12 % (y > 634): no text, no focal point |
| Reading axis (RTL, flush right) | 2/3 of the width (x = 853) |
| Gutter text ↔ reciter face | ≈ 6 % of the width |
| Optical centre | 46 % of the height (y ≈ 331) |
| Reciter mouth = first line | 38 % of the height; nose at ≈ 73 % of the width |
| Highlight levels | inactive cream 42 %; current word gold `#ffd77a` + glow (~0.55 s); already read flat gold 80 % |
| Counters | on the reading axis, under the block (y = 592) |
| Focal points | one at a time |
| Mushaf page | the camera centres the active line on the optical centre; other verses dimmed (~0.32) |
| Close-up of letters | phrase centred, the junction on the vertical centre |

Files: `frames.html` (stills, open with `?spalla|pagina|fatiha|lettere|griglia`), `verses.json` (real Uthmani text
from quran.com, 16:96–100 and 1:1–7: never fabricate Quran text), exported stills `*.jpg`, annotated sheet
`tavola-griglia.jpg`. The animated four-ways scene on this grid is in `../prototype-four-ways-v3/`.

## Grid animatic (2026-12-20)
`film.html` animates the storyboard scenes on the grid (`?spalla|pagina|fatiha|lettere`, deterministic `draw(t)`);
`rec-film.js <scene> full` records each clip (server on port 8767 in this folder). The clips are joined with the
four-ways v3 video using ffmpeg `xfade` (zoomin 1.2 s spalla→pagina, then fades 1.2 s) and the v3 narration delayed
to its start (27.4 s). Total 79 s. Video not committed.
