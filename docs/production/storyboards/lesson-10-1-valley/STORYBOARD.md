# Lesson 10.1 «النُّونُ وَالْمِيمُ الْمُشَدَّدَتَانِ» (U5.L1): storyboard in the «valley of light» style (PROPOSAL 🟡)

Owner, 2026-12-02: «finalmente forse ho trovato lo stile»: 8 ChatGPT images (one 16:9 hero + 7 boards of 6 panels) in a
new lesson-video style. This storyboard maps them onto the approved content script `lessons-video/content/U5.L1.json`.
Owner's page with the questions: https://claude.ai/artifact/BEPBFqy5QufpapEbCM6Fx1 (db `answers/r1`; generator
`tools/storyboard-page/`). **Nothing is built until the owner answers.**

Files: `boards/` (the owner's originals, WebP q92), `frames/` (each panel cropped: `b<board>-<row><col>`, col a/b/c from
the left; `hero` = the 16:9 valley).

## Style
Flat 2D illustration, deep emerald greens, layered soft hills, grain, one warm gold light (#F4B13A-ish) that glows;
plants and rocks as dark silhouettes in the corners; faceless profile for the articulation scenes. No text inside images.

## Visual language (same meaning in every lesson)
| Element | Means | Frame |
|---|---|---|
| Flowing gold stream | the sound / the ghunna | hero |
| Light point | one letter (نّ, مّ) | b2-1a |
| Point splitting / Y branch to two stones | a shadda letter = two letters | b2-1b, b3-1c |
| One long wave + shorter waves | ghunna length (أَكْمَلُ = the longest) | b4-1c |
| Stones | quiz options; the right one lights up | b5-1a, b7-2a |
| Ripples on water | listening: they pulse with the reciter | b6-2b |
| Mushaf under an arch | «listen to Shaykh al-Ḥuṣarī» | b5-1b |
| Faceless profile | where the sound comes out (nose, lips) | b6-1b |
| Sun and mosque | opening and closing | hero, b7-1c |

## Scenes (13 scenes for the 15 script steps)
| # | Step(s) | Frames | On screen | Motion |
|---|---|---|---|---|
| 1 | s01 intro | hero → b2-1b | title in gold in the sky | push into the valley, stream lights up to the sun, mosque windows light; stream narrows into one line |
| 2 | s02 ghunna | b6-1b → b1-2b | الْغُنَّةُ · صَوْتٌ يَخْرُجُ مِنَ الْخَيْشُومِ | hill line morphs into a profile; light at the nose, then flowing through it. **New frame needed: light must pass inside the nasal cavity, not over the nose** |
| 3 | s03 split | b2-1a → b2-1b → b3-1c | نّ → نْ سَاكِنٌ + نَ مُتَحَرِّكٌ; then مّ | one point splits in two, Y branch carries each to a stone |
| 4 | s04 hukm | b3-1a → b3-1b → b4-2b | غُنَّةٌ أَكْمَلَ مَا تَكُونُ · وَصْلًا وَوَقْفًا | point stretches into a full-width wave; flows on «وَصْلًا», stops and reflects on «وَوَقْفًا» |
| 5 | s05 + s06 listen | b5-1b → b6-2b → b4-2c | verse band at the bottom, نّ word in gold | mushaf opens and glows; ripples pulse with the recitation |
| 6 | s07 quiz | b5-1a → b2-2b → b7-2a | question top, options over three stones | stones rise; pause (app interaction); a trail lights the right stone |
| 7 | s08 + s09 listen | b1-1a → b5-1b → b6-2c | verse band, مّ word in gold | short profile, then as scene 5. **New frame needed: lips closed, light from the nose only** |
| 8 | s10 compare | b6-2a → b7-1a | نّ right stream, مّ left, حُكْمُهُمَا وَاحِدٌ | two streams from one sun merge on «حُكْمُهُمَا وَاحِدٌ» |
| 9 | s11 quiz | b5-1a → b7-2a | three words on three stones | as scene 6 |
| 10 | s12 levels | b4-1c → b5-2c | four level names by four waves | waves drawn longest → shortest; the longest turns gold |
| 11 | s13 tanbih | b4-1b | تَنْبِيهٌ; تَحْقِيقٌ · تَدْوِيرٌ · حَدْرٌ | waves shrink into three groups: size changes, proportions do not |
| 12 | s14 quiz | b5-1a → b7-2a | three options on stones | as scene 6 |
| 13 | s16 summary | b7-1a → b7-1c → hero | the four points, one per stream | four streams light one per point and merge; back to the opening valley |

## Missing
- Every used frame again at **16:9, 1920×1080**, alone (board panels are 577×425, not 16:9), with the hero as style reference.
- Profile for ghunna with the light inside the nasal cavity (scene 2); profile for mīm with closed lips (scene 7). Teacher check.
- If the light is animated in code (question 3): each background also **without** the stream / points / waves.
- Arabic letters always set in code with the font, never inside an image (b1-1b has a malformed letter).

## Questions (page, `answers/r1`; «consiglio» in bold)
1. Replaces the approved v4 «morph» for lesson videos? **yes, for all lessons** / v4 cards over the valley / try on 10.1 only.
2. Text on screen: **key word in gold + verse/quiz band at the bottom** / small glassy cards / none.
3. Light motion: **still ChatGPT backgrounds without light, stream/points/waves/stones animated in code** / GIF-clip per scene / mixed.
4. Profiles: **keep, regenerated correct, teacher check** / landscape only.
5. First lesson: **10.1** / another.

After the answers: ChatGPT prompts for the 16:9 frames (pasted in chat, one block each), then the engine change.
