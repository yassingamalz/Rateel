# Demo: a geometry lesson told with morphing (for another teacher)
Asked by the owner on 2026-12-25: show a maths teacher (YouTube, preparatory year 3, similarity of polygons) how our way of
telling a lesson (one continuous story, shapes that become other shapes, on the word that is heard) could explain **his** lesson with **his own voice**.
Not the Rateel colours. Private demo: nothing is published, and his recording and film stay out of git (this repository is public).

State: voice cut (4:33). Plan with the kites confirmed by the owner on 2026-12-25. Three painted samples (Codex: city, kites, boy) and one scene (`sample-scene.jpg`) wait for the owner. Then stills, video.

## Voice (`cut.py`)
Source 1:46-9:35 and 10:47-12:03. Only his words, in their order; the pauses while he draws, asides and some false starts are taken out.
One splice: at the end «إذًا المضلع» is followed by his own «ABCD يشابه المضلع EFGH» said earlier.
Edges are checked on the energy of the sound; listening is still to be done by the owner.

## The rule as one action (proposed)
**Two kites of the same shape, one near and one far.** Same angles, all sides divided by the same number: the far one looks smaller, the shape is the same.
Place: roofs of Cairo and the Nile at sunset. Colours: plum and indigo sky, coral, amber, cream; no Rateel green.

| Film | He says | Seen |
|---|---|---|
| 0:00 | what makes two polygons similar? | a kite rises, its cloth becomes a clean polygon; a second one, small, far away |
| 0:09 | 1: corresponding angles equal | the corners of the small kite fly onto the big one and fit; one wrong corner: the kite bends and falls («خلاص») |
| 0:36 | 2: corresponding sides in proportion | each side leaves the kite and lies beside its partner; the pairs become fractions |
| 1:00 | the sign ~ | the tail of the kite becomes the sign, between ABCD and EFGH |
| 1:20 | example, 4.5 cm; "the drawing goes in the bin" | only lengths and angles stay lit, the rest of the drawing crumples and flies away |
| 1:55 | first two letters with first two letters | the letters slide out of the names and become AB/EF, BC/FG, CD/GH, AD/EH |
| 2:25 | 4.5/3, 6/4, 3.6/2.4, 3/2 | the letters become their numbers; the four fractions flow into one: 3/2 |
| 3:10 | angles: first with first, ... | A-E, B-F, C-G, D-H light up in pairs, same colour |
| 3:48 | so the polygons are similar | the small kite comes nearer, grows 1.5 times and fits exactly on the big one (picture to remember) |
| 4:00 | ratio of similarity, perimeters, "do not turn it round" | the two outlines unroll into two straight threads, 17.1 and 11.4, ratio 3/2; if turned round, 2/3 |

Checked: 4.5/3 = 6/4 = 3.6/2.4 = 3/2; 17.1/11.4 = 3/2.

## How it is made (2026-12-25)
Owner: samples approved, story stills then straight to the video («procedi direttamente con il video»).
The scripts ran in one scratch folder (paths inside them point there): `cut.py` (voice) → `shapes.py` (texts to outlines, for the morphs) →
`film.html` (`draw(t)`: the whole film, t = second of the voice) → `stills.js` (contact sheets) → `render.js k n` (parts, in parallel) → `mix.py` (sounds,
at least 20 dB under the voice) → `qc.py` (jumps between frames, a sheet of frames). Pictures: `gen.sh` (Codex), then `lessons/tools/key.py` (branch `lessons`).
Font: Cairo (@fontsource/cairo). The kites are drawn from the teacher's lengths; the diagonal (5.4) is ours, his drawing does not give the angles.
Not in git: his recording, the edited voice, the finished video.
