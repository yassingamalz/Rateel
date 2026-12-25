# U0.L5 «الْبَسْمَلَةُ وَأَحْكَامُهَا بَيْنَ السُّورَتَيْنِ»: story (confirmed by the owner 2026-12-25)
Source: the book, chapter 3, pp. 55-56, 59-61 (`curriculum/sources/03-al-taawwudh-wal-basmala.md`); steps: `curriculum/content/U0.L5.json`; words of the voice: `mkscript.py`.

**In one sentence:** the basmala belongs to the surah that comes: it opens every surah but at-Tawba, and between two surahs it must never seem to be the end of the one before.
**As one physical action:** a boat with a lantern brings the reader to the landing of each surah; between two surahs a plank down = the voice goes on, up = it stops.
**Picture to remember:** the boat between two quays: tied only to the quay of the surah that is over, it looks as if it were part of it.
**Object of the lesson:** the boat with the lantern and the plain sail (the small green boat of the intro comes back, now with a task). **Place:** the lagoon of the garden islands.

| Step | Book | Heard → seen |
|---|---|---|
| s01 | | the shore at night; the boat comes from the right with its lantern lit; the title |
| s02 | p. 55 | ابتداء أي سورة: the boat goes from island to island and each lights up at its landing; إلا سورة التوبة: this island is reached on foot by its stone causeway, as bright as the others |
| s03 | p. 55 | along the causeway into the pavilion; al-Husary, 9:1 whole |
| s04 | | quiz: three sails |
| s05 | p. 55 | one long island = one surah. From its beginning (right end): the boat. From its middle: two ways equally lit, boat or footbridge. التعوذ in both |
| s06 | p. 56 | middle of a surah, «ٱلشَّيۡطَٰنُ يَعِدُكُمُ ٱلۡفَقۡرَ» (2:268): the boat stays away, one goes in by the footbridge |
| s07 | p. 56 | «إِلَيۡهِ يُرَدُّ عِلۡمُ ٱلسَّاعَةِ» (41:47): the boat comes; al-Husary |
| s08 | | quiz |
| b0 | p. 59 | two quays (right: the surah that is over, left: the one that comes), the boat between, a plank at each side: up / down = four ways |
| b1 | p. 60 | both planks up: al-Husary 112:4, basmala, 113:1, a new light each time |
| b2 | p. 60 | plank up at the right, down at the left: the light of the boat goes on to the coming surah |
| b3 | p. 60 | both down: one light from quay to quay |
| b4 | p. 61 | down at the right, up at the left: the boat is drawn to the finished quay, its light falls on the wrong sign, coral; then it is put right |
| s12 | | quiz |
| s13 | | boat, two ways, two quays, plank → sentences; emblem; dawn |

False meanings to avoid: the basmala is not only a means; at-Tawba lacks nothing (same light, no broken landing); the boat's staying away in s06 is «الأولى», not forbidden: no coral; coral only in b4.
Signs: plank up / down = stop / join, a new light = a new breath: the bridge of U0.L4, brought back smaller, with the light that goes on. The planks say only stop / join, never to whom the basmala belongs; **new sign proposed** for b4 alone: a coral bracket that puts basmala and finished surah together = the false impression.
Not in the book's chapter: WHY a pronoun wants the basmala (after the isti'adha it could be taken to go back to the shaytan). Asked to the owner before it is said (`mkscript.py`, `WITH_REASON`).
Recitation: al-Husary Muallim (everyayah.com), files whole, silence round each: 9:1 (1.20-16.75), 41:47 words 1-4 (.30-3.45, then 3.6 s of silence: a true pause), 112:4 (.10-5.00), 1:1 (.05-4.25), 113:1 (.15-4.45); word times from quran.com (recitation 12), each heard alone by whisper: right (`cuts.py`). He is recorded with pauses only: b2 and b3 are shown, not recited.
Painted: `tools/u0l5bg.list`, `tools/u0l5.list`. Voice: the rule of 2026-12-25 (`tools/tts_whole.py`), after the owner's yes to the story.

## Asked to ChatGPT (2026-12-25), taken into the story
- Being tied is not belonging in general: with both planks up the basmala would belong to nobody, with both down to two surahs. The false impression is shown only in b4 (bracket).
- Every island equally bright, at-Tawba too; «إِلَّا التَّوْبَةَ» also beside the beginning in s05; in s06 the boat stays in sight and «الأَوْلَى» is written (not forbidden); in s07 «قَدْ تَتَعَيَّنُ» is written; «قطع / وصل» at each joint.
- Voice: the categories of p. 56 in the book's own words; the question of s08 is «ما الذي قد يتعيّن», not «ما المختار».
- To do in the video: a sign for the isti'adha before both ways of s05.

## State
- **2026-12-25:** 6 places and 5 sheets painted at the first try (`engine/img/l5*`); `scenes.py`, `story.py` (real frames), `sheet.py` (`story/tutto.jpg`). Questions page, round `story`: https://claude.ai/artifact/GKjRXps3C6MbRETgWuheye (slug 7c169ca1-423a-4f6e-8698-93e0f5e89d69). **Confirmed the same day**, every advised answer (pronoun: only what the book says).
- **2026-12-25, voice:** Orus, `gemini-3.8-flash-tts`, 1 request, 228 s, 18 pieces cut right, 91-100% the same as the text; those under 95% heard again alone: right (whisper writes «المقضية» for «المنقضية» and does not write «سؤال», «أما» on the whole take). `voicecheck.py`: level -19 to -23 dB, pitch 116-163 Hz (s06 to b0 lower, the summary higher). `stops.py`: one LOOK, «خَطَأً», said as in waqf («khata'aa»): right.
- **2026-12-25, video:** `lesson.py`, 5:39. One way without cuts: shore, islands, at-Tawba on foot, through its door into the pavilion, open sea, the long island (seen far away, it comes near), open sea, dawn with the quays, the boat goes towards the light. `tr.py`: no jump in the 8 camera moves. `under.py`: ok, worst 20.5 dB. `check_gaps.py`: only titles 10-12 px from its margin of 16 px and the box of the quay that also holds the cypress.

- **Checks on the finished file:** 8479 frames at 25 fps, 339.2 s; -17.4 LUFS, peak -1.8 dBFS, no hole in the sound; `hear.py` (the six recitations cut out of the video): every word right, silence before and after; one frame a second looked at. `out/U0.L5-al-basmala.mp4` with the emblem, 48.5 MB. Questions page, round `video`. Seen by the owner the same day, one fault: a rustle at 5:34.9, right after the last word (burst of the tts, .15 s).
- **2026-12-25, finished:** rustle taken out (only 334.77-334.97 s of the sound changed, pictures the same), `burst.py` clean on the final file. Three covers in `covers/`, C used («مَتَى تَقُولُ الْبَسْمَلَةَ؟», the boat goes to the island of a surah; chosen by Claude, the owner can change it). YouTube, private: https://youtu.be/ELstSqLvV7w. Drive: «Rateel 05 - Al-Basmala».
- **2026-12-25, quizzes put right (owner's yes):** larger cloths (`ry` 88 / 76) and smaller words (`FIT`), `L.QUIZ_IN` measured on the painted cloth; `quizfit.py`: 0 to look at. Only clips 5-7, 14-17, 25-27 of 32 rendered again; old and new file compared: only the three quizzes differ. New video on YouTube (private) and Drive, the old private one deleted. 
- **2026-12-25, questions moved (owner's answer on the page, round `finale`; cover C confirmed):** at-Tawba after the middle of the surah (75 s and three subjects after its explanation), the pronoun after the four ways (at the quays), the forbidden way after the question on the pronoun, before the summary. No new voice: every piece is recorded by its id, only the order in `mkscript.py` / `lesson.py` changed (`QZ` = end of the four ways). New length 5:40. Finished file: 8497 frames, -17.4 LUFS, `burst.py` and `quizfit.py` clean, the six recitations right, one frame a second looked at; the private video on YouTube and the file on Drive replaced.

## Difficult words explained (rule of the owner, 2026-12-25, first lesson with it)
Heard right after the sentence, and written small (word in gold, meaning in cream). The meanings are plain language, not from the chapter: **to be seen by a teacher.**
| Word | Meaning said | Step |
|---|---|---|
| البسملة | its words, recited by al-Husary | s01 |
| مخيّر | لك أن تقولها، ولك أن تتركها | s05 |
| التعوّذ | طلب الحماية من الله | s05 |
| الأَولى | الأفضل | s06 |
| المنافق | من يظهر الإيمان ويخفي الكفر | s06 |
| تتعيّن | تصير لازمة | s07 |
| الضمير | ما ينوب عن الاسم، كالهاء في «إليه» | s07 |
| الأوجه | الطرق | b0 |
| القطع | أن تقف بعد كل واحدة | b1 |
| المنقضية | التي انتهت | b2 |
| الوصل | أن تتابع القراءة بلا وقف | b2 |
| يوهم | يجعل السامع يظن ذلك خطأ | b4 |
- **2026-12-25: confirmed by the owner and public on YouTube** (https://youtu.be/ELstSqLvV7w), first comment written.
