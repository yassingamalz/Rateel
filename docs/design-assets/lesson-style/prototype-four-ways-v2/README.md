# Prototype v2: U0.L4 «four ways» (s07), concrete version

Owner, 2026-12-20: the river prototype (`../prototype-four-ways/`) moved well but «non c'entra nulla con le lezioni»:
a generic metaphor does not teach. The scene must show the thing itself: the reciter, his voice, his breath and the
real words. This version does that.

- Background: one Codex image (`bg.jpg`), the approved stylised reciter in profile (no eye, no mouth details), the left
  65 % left empty for the words.
- The three parts are the real words, drawn by the engine (Amiri for the isti'ādha, Amiri Quran + Uthmani text for 1:1
  and 1:2), dim cream until recited.
- **The voice is a ribbon of light** leaving the mouth and running under the words right to left; each word turns gold as
  the ribbon passes it.
- **Qaṭʿ:** the ribbon stops at the end of the part (it stays, dimmer), a breath is drawn in (particles flowing into the
  mouth), then a new ribbon leaves the mouth for the next part.
- **Waṣl:** one ribbon only, returning under the line to the start of the next part; at that moment the sukūn on the final
  mīm («الرَّجِيمْ», «ٱلرَّحِيمْ») dissolves and a kasra drops under the letter (the iʿrāb rule of s11, shown where it
  happens). Marks are separated from the word by rendering the word with and without the mark on canvas and keeping the
  pixel difference.
- Four small lights under the text count the ways. Narration (free voice Hamed) names each way as its demo starts.

Run: serve this folder (`python3 -m http.server 8765`) with `Amiri-Regular.ttf` and `amiri-quran-arabic.woff2` next to
`scene.html`, then `node rec.js probe 3,12` for stills or `node rec.js full` for `video.mp4` (25 fps); the narration is
mixed with ffmpeg from the schedule in `schedule.json`. The mp4 is not committed.
