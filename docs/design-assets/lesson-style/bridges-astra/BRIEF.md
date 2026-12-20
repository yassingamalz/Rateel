# Brief: morph bridges between the scenes of a Tajweed lesson video (1280×720, 25 fps)

The lesson is a chain of clips. They will be joined with HARD CUTS only (no dissolves: the owner does not want
cross-fades). So each bridge must START on exactly the last frame of the previous clip and END on exactly the first
frame of the next clip (pixel-close), and in between transform one into the other with a real morph / camera move.

Deliver `bridges.html`: open as `bridges.html?b1`, `?b2`, `?b3`. Deterministic renderer: `window.ready={dur}` and
`document.body.dataset.ok=1` when assets are loaded; `window.draw(t)` renders time t exactly (no rAF clock, no CSS
animations, seeded randomness only). Self-contained (no CDN). About 3–4 s each.

Frames (PNG in this folder) and the sources that produced them (use them to get exact geometry, fonts and colours):
- b1: `end-opening.png` (mushaf page, 16:98 on the optical centre) → `start-fatiha.png` (`film.html?fatiha`, draw(0)).
  Idea: the other verses fade back into the paper, the paper glides and its edges grow into the green-gold ornament of
  the Fātiḥa page (d.jpg as positioned in film.html) — the ornament drawn by light lines, the 7 verses of al-Fātiḥa
  writing in at their final place.
- b2: `end-fatiha.png` (`film.html?fatiha`, draw(10)) → `start-fourways.png` (`fourways.html` canvas engine, draw(0)).
  Idea: the lines 1:1 and 1:2 lift off the page and travel/scale to their places (line 2 and 3) of the four-ways layout,
  the page recedes into the dark green background while the reciter (bg2.jpg) slides in from the right, the isti'ādha
  line appears on line 1. Colours end as in start-fourways (cream 42 %).
- b3: `end-fourways.png` (fourways.html, last frame) → `start-lettere.png` (`film.html?lettere`, draw(0)).
  Idea: the camera moves to the junction «الرَّجِيمْ» (end of line 1) + «بِسْمِ» (start of line 2): these two words fly
  together and grow into the centred close-up, everything else dims away, the reciter slides out to the right.

Rules: palette deep green #043226/#02271E, gold #ffd77a (medium), cream #F6EBCB, ink #2c2418; RTL Arabic; fonts
Amiri-Regular.ttf (isti'ādha, close-up) and amiri-quran-arabic.woff2 (Quran). NEVER invent or alter Quran text: only
strings from verses.json / the sources. No other text on screen. Calm, eased motion; one focal point at a time; bottom
12 % reserved for the app player; optical centre y≈331 (ref-grid.jpg). You cannot run a browser in this sandbox, so be
careful with geometry: measure with the same fonts/CSS the sources use (you can reuse their code).
