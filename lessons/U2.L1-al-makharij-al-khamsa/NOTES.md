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
