# U1.L1 «الْحُرُوفُ الْعَرَبِيَّةُ»: story (first proposal 2026-12-25, waits for the owner)
Source: the book, chapter 4, pp. 63-68 (`curriculum/sources/04-al-huruf-al-arabiyya.md`); steps: `curriculum/content/U1.L1.json`.

**In one sentence:** the spoken letters are 29, the hamza first and the madd alif («لا») before the last; every letter but the alif is still or moves, the alif is always still after a fatha; a doubled letter is two.
**As one physical action:** a drop of golden ink falls from the reed pen: where it falls, letters that look the same become different (ٮ ٮ ٮ → ب ت ث).
**Picture to remember:** the case of 29 tablets: أ at the beginning, لا before the last.
**Object of the lesson:** the reed pen and its golden drop. **Place:** the workshop of the calligrapher (unit 1 in `PLACES.md`).
**Way:** reeds on the river → workshop with the case → green sheet on the desk → court with the basin → porch of al-Husary → road that divides → the river at dawn.

| Step | Book | Heard → seen |
|---|---|---|
| s01 | | night, reeds in the wind; one reed becomes the pen; title in golden ink. Open question, no answer yet: how many are the letters? |
| s02 | p. 64 | spoken 29, written 28: the two numbers |
| s03-s04 | p. 65 | bare shapes that are alike stand side by side; the drop falls, dots, each becomes itself; the 29 tablets go to their shelves (7 + 8 + 7 + 7), families never divided |
| s05 | p. 66 | the first tablet and the last but one come out of the case onto the sheet: hamza, madd alif |
| s06 | p. 66 | the pen writes لَ, shown again on another letter: بَ, then بَا, only the alif in gold |
| s08 | p. 67 | basin: meem on the water. Still = still water; fatha, damma, kasra too: the water moves, the letters stay equal and still in their place |
| s09 | p. 67 | two ba on the water, the first still, the second moving; they become one, the splash leaves the crown of the shadda (sign of U5.L1) |
| s10 | | al-Husary, 114:1 whole: قُ damma, لۡ still, أَ hamza, بِ kasra, بِّ and نّ doubled, ا madd alif: the whole lesson in one aya |
| Q1 | | rule: how many are the spoken letters? |
| s12-s13 | p. 68 | road: four lamps in common (أبجد هوز حطي كلمن), then it divides: East, West; both with the same light; the names of al-Shatibi and Ibn al-Jazari on the western one |
| Q2 | | new case, to look at: in which word is the madd alif? أَحَدٌ / قَالَ / يَلِدۡ |
| Q3 | | new case, to listen to: al-Husary, 112:1: which doubled letter did you hear? ق / ل / د |
| s15 | | drop, first and last-but-one tablet, meem on the water, crown → sentences; emblem; dawn |

Where the questions stand: Q1 after hamza, states, shadda and the recitation; Q2 and Q3 after the whole part of the road, each on words never seen in the lesson.

False meanings to avoid: 28 is not "a letter is missing": the book gives the two numbers without a reason, so no reason is said; the alif never takes a vowel and never moves; East and West are two orders, neither is wrong (no coral); the kasra is not "sinking" as a fault; nobody is drawn for Nasr ibn Asim: only the pen.

## Asked to ChatGPT (2026-12-25), taken into the story
- Two separate counts, not «the number was completed» after the dots (it would say that a dot makes a letter); one, two, three dots.
- «لا» is only the name of the madd alif: the alif is shown again on ب, and never coloured inside «لا».
- Vowels are not kinds of movement: no letter sinks or jumps, the water alone moves. The doubled noon of ٱلنَّاسِ is named too.
- Both roads lit alike. The right answers stand in different places (third, second, first). End on بَا.
- Not taken: the ear with 29 pulses (long, and a sound without a letter).

## State
- **2026-12-25:** 8 places and 4 sheets of objects painted at the first try (`tools/u1l1bg.list`, `tools/u1l1.list`, `engine/img/l6*`); parts and places in `scenes.py`; `story.py` = real frames, `sheet.py` = `story/tutto.jpg`. Voice text in `mkscript.py`, not recorded. Recitation downloaded (114:1, 112:1), not checked yet.
- **2026-12-25, story confirmed by the owner** on the page (https://claude.ai/artifact/XoC9kxiSg9hAroVUCPjTnc, slug f9653ec9-d0cf-4e46-9329-da1a94c8328d, round `story`): every advised answer, and one of their own: **yes, one short sentence on why 28 and 29**. It is now in s02 (hamza and alif: two letters when spoken, one when written) and drawn under the two numbers (أ ا / ا).
- **Voice**: one request, `tools/tts_whole.py`. In the abjad piece the voice said «صعفص» for «سعفص», which is the very difference between East and West: `doubts.py` (which spelling is more likely) and `vowel.py` (second formant after the hiss: 1600 Hz after seen, 1100 after sad) showed it. `take2.py` = three new takes of that piece, all right; `put.py` puts take 3 in its place. Order: `mkscript.py`, `tts_whole.py`, `voice.py`, `take2.py 1..3`, `put.py`.
- **Recitation** (spectrogram, `cuts.py`): 114:1 from .39 to 7.30, 112:1 from .74 to 5.30; both whole.
- **Video**: `lesson.py` (one way, no cut). Commands: `../tools/render.sh ~/lessons-venv/bin/python ../engine/run.py 40`, then `../tools/mark.sh`. Checks: `tr.py`, `strip.py` (frames side by side), `check_gaps.py`, `quizfit.py`, `under.py`, `burst.py`, `stops.py`, `voicecheck.py`, `qc.py`.
- **2026-12-25, video made** (4:59, 7464 frames): all checks clean; it waits for the owner: page, round `video`. After the ok: three covers, `youtube.md`, Drive, YouTube private.
