# U5.L6 video B, version with new elements, selective focus and living shell (2026-12-23)

Owner's decisions:
- Colours of `v4-valley/b-new-colours` confirmed.
- Elements a little less abstract, not realistic: sheets redrawn by ChatGPT (Codex) with `el.sh` + `el.list`, same layout as the old sheets so the code keeps its indexes (`elements/`).
- The reciter really holds the Mushaf with both hands (`reciter2`), no stand.
- **The opening scene (moon) keeps its simple composition**: old plain buildings, bushes and cypresses, plus only the new palm and orange trees.
- **Focus is selective, never everything**: near leaves soft, subject and background sharp (as in the moon scene). While one object is the subject (the shell) only the farthest plane goes soft.
- **Movement must be felt**: near leaves are streaked along the camera movement (`smear`), petals, leaves, sparks and bubbles pass near the lens and leave a trail (`drift`).
- **Shell closing** (`hinge.py`): one object; opens a breath more, falls shut faster and faster, small bounce, light escapes from the slit, bubbles shoot out, fish dart away, soft thud; then it breathes light with the ghunna.

`elements/chatgpt-scene-*.jpg`: whole scenes painted by ChatGPT, for comparison.
Check a piece: `mF.py part <name> <t0> <t1>`. mp4, fonts and audio are not in git.

## Rule: movement tells the lesson (owner, 2026-12-23)
"Movements and elements that are born from one another must help to tell the lesson, not exist only because there is a movement", and the voice must match what happens. For every step write the pairs *word heard / thing seen* first, then animate. Checks:
1. Nothing appears from nowhere: it comes from what was there (or was already lying in the scene).
2. Each change starts on its word (from the word times in `align.json`).
3. The same idea always has the same sign (ghunna = threads of light towards the ba; light in the slit = hidden).

| Heard | Seen |
|---|---|
| النون الساكنة أو التنوين | the noon gives birth to the tanween beside it |
| عند الباء | the boat becomes the ba |
| ميمًا | noon and tanween go through the water surface and turn into one meem |
| مخفاة بغنة | threads of light from the meem to the ba; light inside the shell on the sea floor |
| وحرفه واحد، الباء | everything gathers in one ba |
| تأتي بعد النون الساكنة أو التنوين | the ba steps aside, the noon comes out of it, then the tanween |
| في كلمة أو كلمتين | the shell breathes out one bubble with one word; the bubble divides in two |
| فتتحول النون إلى ميم | each word gives back its own letter, the noon turns over into the meem |
| وتخفى هذه الميم | the meem becomes the pearl, the shell closes on it |
| بغنة | the sound comes out of the closed shell as threads of light towards the ba |
| قبل الباء | the shell opens, the pearl is again a meem, next to the ba |
| استمع إلى الشيخ | meem and ba become one light that enters the Mushaf; the verse comes out of it |
| نون ساكنة، بعدها باء | the noon, then the ba, light up in the verse |

## Second half: s06-s15 (2026-12-23), complete lesson 4:10
`part2.py` holds the second half for both videos (A and B). Order of the places = the way home: hall → sea → lake → garden → city, so the lesson closes on the moon it began with.

| Step | Heard | Seen |
|---|---|---|
| s06 same word (2:33) | نون ساكنة / باء / في الكلمة نفسها | noon, the ba born from it, both flow into one word, the word opens into its verse |
| s07 tanween (22:61) | تنوين / الباء / يقلب ميما | tanween and ba flow into the verse; the small meem lights up |
| s08 sign | ميم صغيرة بدل السكون / بدل الحركة الثانية | the sukoon becomes the small meem; the second damma becomes the small meem |
| s09 quiz | السؤال | the shell breathes out three bubbles; the wrong ones float away, the right one stays, holds the sign and divides in two |
| s10 lips | تنطبق الشفتان | the meem becomes two lips that close |
| s11 warning | ترك فرجة | the lips stay open a little, the sound leaks out as bubbles in coral light, then they close |
| s12 ghunna | كاملة، المرتبة الثانية | the thread of sound comes out of the lips: it is the second of four |
| s13 listening (5:38) | المائدة | the thread enters the Mushaf in the garden, the verse comes out |
| s14 quiz | في أي مثال إقلاب | three niches of light over the city |
| s15 closing | أحسنت / أولا ... رابعا / بارك الله فيك | four stars, one for each thing learned, that become again the moon of the beginning |

`quiz.json`: for each quiz `ask` / `resume` (seconds) and the places of the three answers (1920x1080), for the app. Thinking time in the video: 6 s (a thread of light that grows shorter).
Render: `mF.py rest i 32 1536` makes only the frames after the first half. Old narration files of ep7 still say «القلب»: use the ones made after the rename only.

Checks (2026-12-23), to run on every lesson before the owner sees it:
- `check_gaps.py k n [step]`: nothing touches the text. Every text standing still is measured against the other texts, frames, lines, bubbles, clouds, the reciter and the screen edge; anything nearer than 14 px is printed. The painted scenery (trees, domes) is not measured: look at the stills. Known and wanted: the wrong answers flying off the screen.
- `trans.py <start> <length>`: no flash at the start and the end of a camera move.
- Clouds give way to the words (`calm`); the line under the verse is placed from the lowest stroke drawn.
