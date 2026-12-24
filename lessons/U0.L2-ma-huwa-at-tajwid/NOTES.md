# U0.L2 «مَا هُوَ عِلْمُ التَّجْوِيدِ؟»: story (second proposal 2026-12-24, waits for the owner: `story/tutto.jpg`)
Source: the book, chapter 2, pp. 36-39 and 52 (`curriculum/sources/02-ilm-al-tajwid.md`); steps and words: `curriculum/content/U0.L2.json`. Ideas asked to ChatGPT (the stone already holds the perfect letter; the model first, then the learner; the risks), the string of beads and the case are ours.

**In one sentence:** tajweed means making better: giving every letter its right sound, easily and without strain, at any speed.
**As one physical action:** a stone is polished: the letter jeem is perfect inside from the beginning, the hand takes away only what covered it.
**Picture to remember:** the clear emerald with the golden jeem on the bench, under the moon.
**Place:** a jeweller's workshop in the city at night (U0 = the city). **Object of the lesson:** the stone. It is the same bench as the small island of this lesson.

| Step | Book | Heard → seen |
|---|---|---|
| s01 | | from the moon in the window to the rough stone on the bench |
| s02 | p. 36 | جوّد: the cloth passes; حسّن: behind it the stone is clear, the jeem is seen |
| s03 | p. 36 | مخارجها: one point of gold lights up inside the stone; صفاتها: its facets light up; وما ينشأ عنها: a second stone comes near, a new light is born between the two |
| s04 | p. 39 | the point / the facets that stay when it is alone / the light that is there only with a neighbour |
| s05 | p. 39 | five pairs: two twins become one light (idgham); lam with sun and with moon; the drop (meem); noon with changing neighbours; the bar, long and short light (madd, qasr) |
| s06 | | quiz: three plaques; the right one: cloudy → clear |
| s07 | pp. 37-38 | المتلقى من فم المحسن: the model stone on its stand gives a pulse of light, the learner's stone answers, first uneven, then with every repetition nearer, at last the same |
| s08 | pp. 37-38 | four wrong ways, coral, each put right at once: cloth squeezed (chewing), cloth hollowed, light that trembles, rings that never end (buzzing) |
| s09 | pp. 37-38 | one easy stroke, one soft light |
| s10 | | al-Husary, al-Fatiha 2; the hall |
| s11 | p. 52 | the same string of beads three times: the light goes slowly, in the middle, fast; every bead always lights up by itself: slow is not stretched, fast merges nothing |
| s12 | p. 52 | الترتيل: the three strings lie in one case; at the star (the stop) the light rests on all three |
| s13, s14 | | quiz: plaques with the strings |
| s15 | | four stars, the moon in the clear stone |

False meanings to avoid: the Qur'an is not made better, only our reading: the letter never changes; no glitter or ornament added; the facets stay, the light between two stones comes and goes; the ghunna is not wrong, only its excess; fast is not careless; the model always comes first. Nobody is drawn: Ibn al-Jazari is only named; no hands.
New signs proposed: clear stone = letter well said; string of beads = the letters of a reading, star = the stop.
Painted objects: `engine/img/l2_*.png` (`tools/u0l2.list`).

## Second proposal: a journey through painted places (2026-12-24, waits for the owner)
ChatGPT was asked again: the weak point was one bench for the whole lesson. The stone now travels; the steps of the table above keep their action.
| Place (painted, `tools/u0l2bg.list`) | Steps |
|---|---|
| map of the islands | opening |
| jewellers' street: the camera goes through the arch into the shop | s01 |
| workshop | s02, s06, s07, s08, s09 |
| inside the emerald | s03, s04, s05 |
| hall of recitation | s10 |
| roof terrace at dawn, the case | s11 to s15 |
- Inside the stone: the makhraj is one fixed point; the facets are always there; a noon with sukun comes near the jeem and the three threads of the ghunna are born, it goes away and they go out. The point and the facets never change. (A true rule: noon before jeem = ikhfa with ghunna. The point is a sign, not the anatomical place.)
- From ChatGPT, to keep: the reciter anonymous; dawn, not a new speed, for the tartil: one case round the three strings; same beads in the three strings; the ghunna is put back to its measure, never to silence.
- `scenes.py` = places and objects for any camera; `story.py` = the stills. Objects of the first round are toned down there (`matte`) to match the places.
- By code: words, moon, stars that twinkle, light, threads, water of the map.
- To correct in the script before the voice: the «!» of s15; sukun at the stops.

## The video (2026-12-24; the owner said yes to story, painted places and voice on the questions page)
- Code: `lesson.py` (class `Way` stands in place of `places.Places`; camera moves inside `scene()`), `scenes.py`, voice `voice.py` (once, from the whole takes), verse `verse.json` (seconds read on the spectrogram).
- One way, no cut: street → arch → workshop → through the flat face of the emerald (the inside is seen through `scenes.table`) → back → out of the window, the city → in through the arch of the hall → the camera rises, the roof comes down from above while the night becomes dawn.
- Taught by pictures alone: rough stone and cloth (the letter in it never changes); point, facets, neighbour with three threads; five small acts for the five subjects; model wave first, learner's answer nearer each time; four errors in coral, each put right by the model; the same string with a light slow, middle, fast; at the star all three rest.
- Voice said again: s12 (the text had been changed by the voice), s06 question, s13 answer.
- Checks (2026-12-24): 6973 frames, no jump, no text nearer than 14 px, no silence, peak -2.2 dB, 48.5 MB (`../tools/mark.sh 4 268`). To hear by the owner: «تمطيط» 2:53, «الحدر» 2:57. Questions: round `video` of the page (`questions/questions.json`).
- To make it again: `voice.py` is not needed (final voice in `audio/`); `../tools/render.sh`, then `../tools/mark.sh 4 268`.
- 2026-12-24: the owner says the video is fine, with one fault: a silence inside «التحسين» in the closing. Corrected (`voice.py`, `pauses`); parts 27-31 made again. Three covers and `youtube.md` ready, round `cover` of the questions page.
- 2026-12-24: cover A chosen; video, cover and texts on Drive («Rateel 02 - Ilm at-Tajwid»). The other two covers are not kept in git.
