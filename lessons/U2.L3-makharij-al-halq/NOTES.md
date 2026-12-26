# U2.L3 «مَخَارِجُ الْحَلْقِ» (N. 11): story and mouth (approved 2026-12-26; whole video made the same day)
Source: the book, chapter 6 pp. 97-100 (the pages themselves were looked at, not only the transcription); chapter 7 pp. 131-132. Voice: `mkscript.py` -> `script.json`.

**In one sentence:** the throat is one well with three floors, and on every floor live two letters.
**As one physical action:** the bucket goes down to the bottom and comes up again, floor by floor; at the two upper floors two lamps: the lit one = the folds tremble (voice), the one that only breathes = breath. At the bottom NO lamps: there the folds themselves are seen (shut, apart, a little apart), so nobody thinks that ء is «voice».
**Picture to remember:** the well cut open, three floors, two letters on each, beside the head with three lights at the same heights.
**Place:** the same valley just after sunrise (U2.L2 ended under the stars). New: wooden frame with pulley, bucket, pomegranate tree, the inside of the well.

| Step | Heard | Seen |
|---|---|---|
| intro | which letter comes from the deepest place? | five doves drink at the rim, title |
| bir | three floors, down and then up | the camera goes down the well, floor after floor |
| hamza, ha | folds together · apart · a little apart | bottom of the well -> head with the folds from above |
| wasat | same place, why two letters? the folds tremble or not | bucket goes up; epiglottis lit; gold thread / pale thread |
| adna | the back of the tongue comes near, does not shut | bucket goes up; end of the soft palate lit |
| ikhtibar | how to find the place by yourself | hamza, then the letter, the light stops at its floor |
| q1 نَهْر | ه was four subjects before | |
| 87:5 | five of the six letters in three words: which is missing? | |
| 79:29 | the missing خ, and غ, both sakin after a hamza | |
| q2 أَهْل | new case | |
| anta | the viewer says ه ح خ and feels them rise | the bucket stops, time, then the voice |

## Reasons said
- ء cuts the sound because the two folds are together; ه lets the breath pass because they are a little apart: book p. 98.
- Same place, two letters (ع ح, غ خ): the folds tremble or not: book pp. 131-132. The names جهر، همس are not said (unit 3).
- The way to find the place: Ibn al-Jazari, شرح طيبة النشر p. 28 (Dar al-Kutub al-Ilmiyya, 1420): «واختبار مخرج الحرف بحقه هو أن يلفظ بهمزة الوصل ويأتي بالحرف بعدها ساكنا أو مشددا»; read at usul.ai/fr/t/sharh-tayyibat-nashr/22. «حيث تحس بالحرف» is our own simple wording (not «يقف الصوت»: in ه ح خ غ the sound goes on).
- NOT said: al-Khalil tasted the letters in the same way but found the ع the deepest: against the book, it would confuse.

## Movement test (`moto.py`), 2026-12-26
- New in `engine/organs.py`: `haa`, `ghayn`, `khaa`, `folds_at`. The first غ stood where the ق stands; the book (p. 100) draws its point at the END of the soft palate: moved back.
- On the painting: ع ح epiglottis to wall 1.4 mm (rest 3.3) · غ 3.1, خ 3.0 mm from the soft palate (ق 0.2: closed). In ء ه the tongue does not move. Nose never lit. Nothing passes through anything. Fastest 8.3 mm a frame.
- Finished file: 560 frames of 560, every sound within .01 s of its plan.
- To be seen by a teacher: `story/tavola-bocca.jpg`. The book draws ح and خ a little higher than ع and غ: ours are almost the same place, and the voice says only «ثم».
- In a real mouth the ع also narrows the larynx just over the folds (g): the side section cannot show it.

## Recitation, cases not explained yet (to tell the owner)
87:5: longer madd and tanwin before a hamza in «غُثَآءً أَحۡوَىٰ» (units 6 and 5: the name is not said). 79:29: heavy ط (unit 3).

## Difficult words explained by the voice
أَقْصَى · أَدْنَى · يَنْطَبِقُ · جُزْئِيًّا · الْحَنَكُ اللَّحْمِيُّ.

## What ChatGPT's reading changed (2026-12-26)
- 87:5 has THREE words, not four (checked on quran.com's text): our mistake, corrected.
- Moving ء: the folds first shut and then part (the book, p. 98, says only «بتباعدهما»); before, one could think that ء is made with open folds. The picture shows both moments.
- No lamps at the bottom; the folds stay seen at the bottom while the bucket goes up; the light marks the narrow place, the thread goes on through it.
- Last exercise: the viewer says أَهْ أَحْ أَخْ, not the names of the letters.
- The lowest floor stands just over the water: nothing is deeper than أقصى الحلق.
- Verse 87:5: each new letter lights once on a board, the خ stays dark.
- NOT taken: «أقصى اللسان» instead of «جَذْر اللسان»: the book (p. 100) writes جَذْر, with fatha.

Questions for the owner, round r1: https://claude.ai/artifact/LK3z5NXgjBPhpgvAQ79tqW (slug 9c62dc84-1d02-4ce8-a071-4b4fd7019be9, answers in `answers/r1`; source `questions/questions.json`).

## The whole video (2026-12-26), 6:14
- `lesson.py`; voice: `voce.py` puts the letters of the approved test in place of the short ones and gives time to travel and to try; `voce.json`, `align.json`.
- Passages: the folds in the arch of the well become the large folds beside the head (ء ه); the well itself becomes the small one beside the head (ع ح, غ خ). Lamps are seen only AFTER the reason was told, when one passes that floor again.
- For ء and ه the folds are drawn large (the test's size) in place of the small well: they are the subject there; on the other floors the small well comes back, with the folds seen at its bottom.
- 87:5 is heard twice: first with the six letters grey (time to look for the missing one), then every letter lights at its second; the خ stays grey and lights in the next sentence.
- al-Husary, seconds of the file (spectrogram): 87:5 ع 1.04, ه 1.68, غ 2.62, ء 4.66, ح 5.72; 79:29 غ .56-1.02, خ 4.36-4.64.
- Closing: the sunrise goes to one quiet green, or the dark round the words looks dirty on the pink sky.
- Middle band y 130-950 kept (tools/safe.py) by moving words, no scene made smaller.

Finished file: 9348 frames of 9348; the picture moves within 2 frames of every letter; no rustle; loudness -17.1 LUFS; the largest changes are the folds opening at ء and the tongue at غ خ (3-4 frames each), as in the test. Questions round r2 on the same page.

Whole video confirmed by the owner on 2026-12-26 («Confermato»; nothing was saved on the page in r2).

## Cover
Three scenes (`cover-src/`, `cover-scenes.py`): A well with a full bucket · B tower of three floors with the six letters (real font, deepest place at the bottom) · C the well from above with three ledges. Advised: A, the clearest at 246 px. Chosen by the owner: A («Vai con A», 2026-12-26). On YouTube, private: https://youtu.be/U93G3FaMvFU; the hour of release waits for the owner.
