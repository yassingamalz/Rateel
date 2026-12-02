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

## No quizzes in the video (owner, 2026-12-02)
«During the animated lessons in the video there are no quizzes. A section of the video plays, then a quiz in the app's own
style, then the video continues. The video is produced, not the quizzes.» So the video holds only the animated explanation,
cut into **sections**; at each section end the player stops (07: «أعد» / «تابع») and the **app shows the quiz step with its
own components**; the quiz steps stay in the lesson JSON as app data, the video renderer skips them.

## Visual language (same meaning in every lesson)
| Element | Means | Frame |
|---|---|---|
| Flowing gold stream | the sound / the ghunna | hero |
| Light point | one letter (نّ, مّ) | b2-1a |
| Point splitting / Y branch to two stones | a shadda letter = two letters | b2-1b, b3-1c |
| Stones | the separated parts (سَاكِنٌ / مُتَحَرِّكٌ) | b3-1c |
| One long wave + shorter waves | ghunna length (أَكْمَلُ = the longest) | b4-1c |
| Ripples on water | listening: they pulse with the reciter | b6-2b |
| Mushaf under an arch | «listen to Shaykh al-Ḥuṣarī» | b5-1b |
| Faceless profile | where the sound comes out (nose, lips) | b6-1b |
| Sun and mosque | opening and closing | hero, b7-1c |

## Scenes (10 scenes in 4 sections; quizzes are app steps between sections)
| # | Section | Step(s) | Frames | On screen | Motion |
|---|---|---|---|---|---|
| 1 | 1 | s01 intro | hero → b2-1b | title in gold in the sky | push into the valley, stream lights up to the sun, mosque windows light; stream narrows into one line |
| 2 | 1 | s02 ghunna | b6-1b → b1-2b | الْغُنَّةُ · صَوْتٌ يَخْرُجُ مِنَ الْخَيْشُومِ | hill line morphs into a profile; light at the nose, then flowing through it. **New frame needed: light inside the nasal cavity, not over the nose** |
| 3 | 1 | s03 split | b2-1a → b2-1b → b3-1c | نّ → نْ سَاكِنٌ + نَ مُتَحَرِّكٌ; then مّ | one point splits in two, Y branch carries each to a stone |
| 4 | 1 | s04 hukm | b3-1a → b3-1b → b4-2b | غُنَّةٌ أَكْمَلَ مَا تَكُونُ · وَصْلًا وَوَقْفًا | point stretches into a full-width wave; flows on «وَصْلًا», stops and reflects on «وَوَقْفًا» |
| 5 | 1 | s05 + s06 listen | b5-1b → b6-2b → b4-2c | verse band at the bottom, نّ word in gold | mushaf opens and glows; ripples pulse with the recitation |
| — | end 1 | **app quiz s07** | — | app component | video stops |
| 6 | 2 | s08 + s09 listen | b1-1a → b5-1b → b6-2c | verse band, مّ word in gold | short profile, then as scene 5. **New frame needed: lips closed, light from the nose only** |
| 7 | 2 | s10 compare | b6-2a → b7-1a | نّ right stream, مّ left, حُكْمُهُمَا وَاحِدٌ | two streams from one sun merge on «حُكْمُهُمَا وَاحِدٌ» |
| — | end 2 | **app quiz s11** | — | app component | video stops |
| 8 | 3 | s12 levels | b4-1c → b5-2c | four level names by four waves | waves drawn longest → shortest; the longest turns gold |
| 9 | 3 | s13 tanbih | b4-1b | تَنْبِيهٌ; تَحْقِيقٌ · تَدْوِيرٌ · حَدْرٌ | waves shrink into three groups: size changes, proportions do not |
| — | end 3 | **app quiz s14** | — | app component | video stops |
| 10 | 4 | s16 summary | b7-1a → b7-1c → hero | the four points, one per stream | four streams light one per point and merge; back to the opening valley; end of the video completes the lesson |

## Missing
- Every used frame again at **16:9, 1920×1080**, alone (board panels are 577×425, not 16:9), with the hero as style reference.
- Profile for ghunna with the light inside the nasal cavity (scene 2); profile for mīm with closed lips (scene 7). Teacher check.
- If the light is animated in code (question 3): each background also **without** the stream / points / waves.
- Arabic letters always set in code with the font, never inside an image (b1-1b has a malformed letter).

## Questions (page, `answers/r1`; «consiglio» in bold)
1. Replaces the approved v4 «morph» for lesson videos? **yes, for all lessons** / v4 cards over the valley / try on 10.1 only.
2. Text on screen: **key word in gold + verse band at the bottom** / small glassy cards / none.
3. Light motion: **still ChatGPT backgrounds without light, stream/points/waves/stones animated in code** / GIF-clip per scene / mixed.
4. Profiles: **keep, regenerated correct, teacher check** / landscape only.
5. First lesson: **10.1** / another.

After the answers: ChatGPT prompts for the 16:9 frames (pasted in chat, one block each), then the engine change (video
renderer skips `quiz` steps and writes `sections: [{start, end, quizAfter}]`; `SPEC.md` rule 6 «quiz passive in the video» is
replaced by «quiz = app step between sections»).
