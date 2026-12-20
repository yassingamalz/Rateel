# Brief: opening animation of a Tajweed lesson video (lesson "al-isti'ādha")

Build `opening.html`: a single self-contained HTML page (canvas and/or DOM, no external network, no libraries from CDNs)
that animates the OPENING of the lesson, about 20–24 seconds, at 1280×720. It will be recorded frame by frame, so it
must expose a deterministic renderer:
- `window.ready = {dur: <seconds>}` once fonts and images are loaded (also set `document.body.dataset.ok = 1`);
- `window.draw(t)` that renders exactly time t (seconds) — no requestAnimationFrame clocks, no randomness without a
  fixed seed, no CSS transitions/animations that run on their own.

## Story (three beats, one continuous camera — this is the part that must be MORE CREATIVE)
1. `mosque-night.png`: a mosque at night. Calm, slow camera with parallax (cut the image into depth layers with masks,
   gradients or procedural shapes you draw yourself: sky, mosque, foreground plants…), soft drifting light motes.
2. The camera travels INTO the scene and arrives over the shoulder of a reader holding an open book (`b.jpg`). The
   isti'ādha «أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ» appears ON the book page as part of the scene (in perspective / on the
   paper, lit like ink catching lamp light), then lights word by word.
3. The camera dives into the book page and it becomes the full mushaf page (`page.jpg`, cream paper) with the real
   verses 16:96–16:100 (text in `verses.json`, key → [uthmani text, page]); the camera settles so that the line with
   16:98 sits on the optical centre (46 % of height), the other verses dim to ~32 %, and the words of 16:98 light one
   by one; «فَٱسْتَعِذْ» stays highlighted longest. The final frame should look like `ref-final-page-state.jpg`.

The transitions between beats must be real MORPHS / camera moves (zoom through, match-cut on a shape, light that
travels, the page of the book growing into the mushaf page, the isti'ādha words flying/settling into their place, etc.).
**Do not use plain cross-dissolves / fades between whole images** (the owner explicitly does not want that). Motion must
be calm and never tire the eye: eased, no shakes, no fast spins, one focal point at a time.

## Style rules (must keep)
- Palette: deep green #043226 / #02271E, gold #ffd77a (medium intensity, never heavy), cream #F6EBCB, ink #2c2418.
- Text highlight levels: not yet read = cream 42 % (on dark) or ink (on paper); word being read = gold with soft glow
  for ~0.55 s; already read = flat gold 80 % on dark / brown-gold #6b5320 on paper.
- Grid at 1280×720: 5 % safe margin; bottom 12 % reserved for the app player (no text, no focal point there);
  optical centre at y≈331. See `ref-grid.jpg`.
- Arabic is RTL. Fonts: `Amiri-Regular.ttf` for the isti'ādha, `amiri-quran-arabic.woff2` for Quran (Uthmani) text.
- NEVER invent or alter Quran text: use only the strings in `verses.json`. No other text on screen (no titles,
  no captions, no Latin text).
- `film.html` is our current (simpler) version of beats 2–3, for reference on fonts, palette and the word-by-word logic.

Deliver `opening.html` in this folder. Test it yourself if you can (e.g. a headless browser if available) and fix
layout problems. Keep everything in this folder.
