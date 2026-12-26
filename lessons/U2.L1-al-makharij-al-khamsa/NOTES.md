# U2.L1 «الْمَخَارِجُ الْعَامَّةُ الْخَمْسَةُ» (N. 09): story and mouth (first proposal 2026-12-25, waits for the owner)
Source: the book, chapter 6 (`curriculum/sources/06*`), pp. 93-123. Text of the voice: `mkscript.py` -> `script.json`.

**In one sentence:** every letter comes out of one of five places, and the five places can be pointed at on the head.
**As one physical action:** five springs of one valley light up one by one; the five lights have the same positions as the five places of the head (the head looks left, and so does the valley).
**Picture to remember:** the valley with five lights, and the head with the same five lights.
**Object:** the five springs. **Place:** the valley with its springs, before dawn; day comes while one learns.

| Place | Spring | Letter shown | What is seen |
|---|---|---|---|
| الجوف | long open channel, water that nothing stops | آ | the voice runs, nothing narrows |
| الحلق | deep well | عَ | the root of the tongue and the epiglottis go back, a narrow way, then it opens |
| اللسان | long rock with many rivulets | قَ | back of the tongue on the soft palate, then it leaves it |
| الشفتان | two stones, a gate | بَ | the lips shut, then they part |
| الخيشوم | cave with three wisps of steam (sign of the ghunna) | إِنّْ | tip on the gum, soft palate down, the nose lights |

## Reasons said
- Madd letters given to the whole الجوف: the sound is least compressed (book p. 96). و and ي in two places: without madd it is more compressed (p. 96, 103-105, 120).
- Ghunna always with ن and م: half of the letter is the tongue or the lips, half the nose (pp. 112, 122, 123).
- «أَمْسِكْ أَنْفَكَ»: not in the book. Sibawayh, al-Kitab 4/434, as quoted in the notes of shamela.ws/book/38740/232 (holding the nose spoils ن and م); also a university lesson on tajwid (cbes.tu.edu.iq). Exact wording of Sibawayh not seen by us: not quoted in the lesson.
- «ثمانية عشر حرفًا» from the tongue: counted by Claude on pp. 101-118 (ق ك ج ش ي ض ل ن ر ط د ت ص س ز ظ ذ ث); the book gives no number.
- «17 مخرجًا» is not said: the book does not number them.

## Movement test (`moto.py`), 2026-12-25
New positions in `engine/organs.py`: `ayn`, `qaf`, `ba`, `wawl` (و without madd: same as `waw`, lips narrower, 2.1 mm in place of 3.8).
Measured on the finished file: قَ sound and movement both begin at 6.04-6.08; بَ at 8.08; the tip of the ن meets at 10.24; عَ narrow 1.4 mm (epiglottis to wall), opens from 4.04. Nose lit only for the ن. Tongue never inside palate or wall (0.7 mm at the gum = contact).
(g) = general phonetics, not in the book: tongue root drawn back for ع (Esling 1996, JIPA: the tongue goes back into the pharynx, the folds above the larynx close towards the epiglottis; the side section can only show the first part); soft palate raised for ق and ب.
To be seen by a teacher: ع and ق on the still sheet `story/tavola-bocca.jpg`.

## First STOP (2026-12-25): what was shown to the owner
- **Sign**: the ع made of stars was refused («non mi piace molto»; then: it need not be stars, anything that suits the place). Three others in `story/segno-*.jpg` (`segni.py`): the light falls into the well and wakes the five springs (advised), a golden fountain with five jets, five white doves. **The owner chose the five white doves (2026-12-25)**: the light opens over the valley, they come out of it and rise (`scenes.doves`, five painted positions = one beat of the wings), then fly away to the left when the lesson begins. Shown moving in `out/ingresso.mp4` (13.6 s; `ingresso.py`).
- **Six small islands**: `story/0-isolette.jpg`, `0-oggetti.jpg`. Frames of the places, the recitation and the quiz: `art.py` -> `story/1..8`.
- **Voice changed after ChatGPT read the story**: madd و explained as the silent one after a damma, before the quiz on يَوْم; «يَنْقَطِعُ الصَّوْت» became «تَنْقَطِعُ الْغُنَّة»; «half and half» (book p. 122) became «work together», because half can sound like one after the other. Estimate now 5:26.
- **Engine**: the passage from the sea to the place showed the stretched border of the map (streaks, half a boat): `engine/entry.py` now fades it into plain sea. The published films are not touched.
- قَ: fastest movement measured again after the slowdown: 8.2 mm a frame (was 9.4).
- Questions: `questions/questions.json`, round `r1`.

## The owner's yes (2026-12-25)
«Procedi» in the chat; nothing was saved on the page, so every advised answer holds: six islands, valley, letters آ عَ قَ بَ نّ, movement test, «eighteen letters», the held nose, recitation, two quizzes, final exercise, whole video. Sign: five doves.

## The whole video (2026-12-25), 5:37
- **Order**: valley, five lights and their names -> the five lights leave the valley and stand on the head -> spring to spring, each into its place (الجوف، الحلق، اللسان، الشفتان) -> و and ي twice: channel when madd, gate or rock when not -> quiz (ح) -> cave and nose, the held nose -> tree, al-Husary -> quiz (يَوْم) -> «point before it lights»: five questions, about 2.3 s each -> valley by day, five springs become the five sentences.
- **Voice**: `voce.py` puts the five letters of the approved test in place of the shorter ones of this recording, and the pauses to look and to point. Heard again piece by piece: every word is there.
- **Recitation 114:1** heard twice: first alone, then with the head in a round window. Letters read on the spectrum (seconds of the file): ق .43, ل .64, ء 1.02, ع 1.38, و 1.55, ذ 1.90, ب 2.48-2.55, ر 2.74, بّ 3.21-3.72, نّ 4.00-4.94, ا 4.94-6.58, س 6.58.
- **New positions** (`engine/organs.py`): `lam`, `ra`, `thal`, `seen`, `fa`, `yal` (ي without madd), `fathas` (the vowel of the heavy ر). Book pp. 96, 103, 109, 113-114, 117-119. Not shown: ل goes out at the sides of the tongue, the side section cannot show it.
- **ثلاثة مخارج of the throat**: three lights at the vocal folds, the epiglottis, the root of the tongue with the soft palate (book pp. 98-100).
- **Held nose**: the second «إِنّْ» of the voice is short; the light does not reach the nose and the thread stops at the fingers.
- Measures (`check.py`): contacts on the frame of the letter; tongue inside the palate 0.7 mm at most (contact); the voice passes in the nose only during إِنّْ (twice) and the نّ of the verse.
- Every place its own surroundings, 29-34 dB under the voice (`tools/under.py`).
- **For a teacher**: ع, ق and the quick letters of the recitation.

## Corrections, 2026-12-26 (owner), before its release of 4 January
Paths between the small islands seen; little clouds hide the islands and open one after the other (rule for the first lesson of a unit); camera between the springs 3.6 s in place of 2.9, with 0.7 s more before the voice (s04, s05, s06, s08): the film is 5:39. Everything else as approved on 2026-12-25.
The owner's yes to the corrected film: 2026-12-26. Uploaded again (F873JKeeMzQ), same day and hour; the old one (xgOt3RjwW1k) is private without an hour.
