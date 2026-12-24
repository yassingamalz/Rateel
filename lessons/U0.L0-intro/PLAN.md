# U0.L0: the introduction of the course (map of islands; pictures wait for the owner's yes)
Asked by the owner on 2026-12-23: an introduction to the app and to the idea, in the style of the lessons (look B); the very first video. About 1:30. No quiz, no rule.
**Owner, 2026-12-23:** the thread of light comes out **like the map of a game: islands (or rocks) from one to the next, each a territory of tajweed**.
**Picture to remember:** the night sea with 13 islands, one for each unit; the light goes from stone to stone and wakes them one by one.
**Owner, 2026-12-24:** the camera looks from higher up (about 60 degrees was the hint; made at about 35, because the buildings are drawn from the front), the place must be alive, the texts better inside the place and **always flat, never 3D**. So: names stand on the water with a trembling reflection; trees, falls, lamps, boats, birds, fireflies and foam move; clouds lie on the islands still to come and open when the light arrives. `clip.sh` makes 12 seconds in movement with sound (about 1 s per frame on 4 cores).
`islands.py` = the map (`Map(E, T).draw(out, (x, y, zoom), t, p)`, p = how far the light has come, 0-12); `story.py` = the pictures in `story/`. The islands sit where the course goes: bottom right first, then as a snake to the mountain of memorising, top left.
Proposed to the owner, not decided: the same map for 3-4 seconds at the start of every lesson, on the island of its unit.

| Island | Unit | What stands on it |
|---|---|---|
| 0 | introductions | mosque |
| 1 | letters | pen, ink, wooden tablet (lawh), the letter dad |
| 2 | places of articulation | springs |
| 3 | qualities | garden |
| 4 | mistakes | bridge with a stone to mend |
| 5 | noon and meem | pool, the noon |
| 6 | madd | long dunes, the alif with its sign |
| 7 | vowels and two sukoons | three stones |
| 8 | various | village with lanterns |
| 9 | waqf and ibtida | gate |
| 10 | hamzas and alifs | minarets, the hamza |
| 11 | writing of the Mushaf | open Mushaf |
| 12 | memorising | mountain with its path |

| Picture | Voice |
|---|---|
| 1 | al-Husary, 73:4 وَرَتِّلِ ٱلۡقُرۡءَانَ تَرۡتِيلًا (quran.com) |
| 2 | أَهْلًا وَسَهْلًا بِكَ فِي «رَتِّلْ». هُنَا نَتَعَلَّمُ مَعًا كَيْفَ نَقْرَأُ الْقُرْآنَ قِرَاءَةً صَحِيحَةً. |
| 3 (islands 1-4) | نَبْدَأُ بِالْحَرْفِ: مِنْ أَيْنَ يَخْرُجُ، وَكَيْفَ نَنْطِقُهُ. |
| 4, 5 (islands 5-8) | ثُمَّ نَتَعَلَّمُ الأَحْكَامَ: مَتَى تَظْهَرُ النُّونُ، وَمَتَى تَخْتَفِي، وَمَتَى نَمُدُّ الصَّوْتَ. |
| 6 (islands 9-12) | وَبَعْدَهَا نَعْرِفُ أَيْنَ نَقِفُ، وَمِنْ أَيْنَ نَبْدَأُ، وَكَيْفَ كُتِبَ الْمُصْحَفُ، وَمَا يُعِينُنَا عَلَى الْحِفْظِ. |
| 7 | فِي كُلِّ دَرْسٍ: صُورَةٌ تُوَضِّحُ الْقَاعِدَةَ، وَآيَاتٌ بِصَوْتِ الشَّيْخِ الْحُصَرِيِّ، وَأَسْئِلَةٌ قَصِيرَةٌ. |
| 8 | نَقْرَأُ بِرِوَايَةِ حَفْصٍ عَنْ عَاصِمٍ. خُذْ وَقْتَكَ، وَأَعِدِ الدَّرْسَ مَتَى شِئْتَ. |
| 9 | هَيَّا نَبْدَأُ، بِسْمِ اللَّهِ. |

Voice: 7 pieces.

## Making it (2026-12-23, late)
`bash film.sh` makes the whole video (74 s of film, `film.py`: clock, camera, light, sounds), `out/final.mp4`. `film.py still 12 30` = single frames, `film.py times`.
Voice: `gemini-3.1-flash-tts-preview`, Orus, all the text in ONE request (`script.json`, then `../tools/tts_whole.py`); the owner has not judged it yet. Recitation: `audio/husary-073004.mp3` from 2.0 to 7.3 s.

## Version 2 (owner's words on version 1, 2026-12-24)
The owner asked: the logo that is born must be **the logo of the app**; the first part did not convince; the voice must go with what is seen; **a small thing happens on every island**.
- **Opening:** the moon in the living water, a drop of light falls, the words of 73:4 rise and turn gold when al-Husary says them; the others go away, رَتِّلِ becomes the word of the app's emblem (`emblem.webp` = `app_flutter/assets/ui/splash/emblem.webp`, made larger, same two colours), the light draws the open book and the dome; whole when the voice says «رتل». It comes down on the first island and becomes the mosque. At the end the mosque becomes the logo again.
- **Voice = picture:** each island has its own sentence (`k01`-`k12` in `script.json`); arrival, name and event hang on the word (`KEY`, `ARR`, `ACT` in `film.py`, from the real times in `align.json`). The table of voices above is the one of version 1.
- **What happens:** 0 doves; 1 the pen writes ض; 2 ع and ق come out of the springs; 3 butterflies; 4 the missing piece of the bridge falls into place on «نصلحها»; 5 the noon fades on «تختفي»; 6 the alif grows on «نطيل»; 7 the three stones jump; 8 the lanterns light one by one; 9 a traveller stops on «نقف» and goes on at «نبدأ»; 10 the hamza jumps; 11 the lines write themselves; 12 the light climbs to the top.
`sheet.py [columns]` = one page of the stills. Length 97 s, about 35 min of work on 4 cores.

**2026-12-24:** version 2 rendered whole (103.2 s, 25 fps, voice A) and sent to the owner; waiting for the owner's judgement. Checked: no jump, no silence, peak -2 dB, one frame per second seen. `film.py assemble` writes only `out/full.mp4`; `out/final.mp4` comes from the last line of `film.sh`.

**2026-12-24, version 3 (sent to the owner):** the verse on one baseline, still for a second after the recitation, then it flows into the logo (`morph.py`); two soft bells instead of 23, real birds (National Park Service, public domain); on «hayya nabda'» the traveller walks up the path, on «bismillah» the door of the mosque opens and he goes in. The moon reflected in the water stays (owner likes it). Only some parts again: `part.sh 0 1 2`.

**2026-12-24, version 4 (sent to the owner):** the aya 73:4 is recited and written whole from «أَوْ زِدْ»; the film starts `OFF` = 2.8 s before second 0 of the clock, so the parts after the opening did not change. 106 s, no jump, no silence, peak -2 dB.

**2026-12-24, version 5 (sent to the owner):** the owner refused the whole aya: only «وَرَتِّلِ ٱلۡقُرۡءَانَ تَرۡتِيلًا», cut at the first letter (2.03 s of the recording), after 3.8 s of quiet nature (1.6 s more than before, asked by the owner). `OFF` = 2.4; 105.6 s; no jump, no silence, peak -1.9 dB.

**2026-12-24, version 6 (sent to the owner):** steps on the stones, air and leaves when an island opens, clouds that let go one after the other (`M.open`), fish in the view from above (`M.leaps`, clock of the map = t + 3), the soft sound of what happens on every island (`fx`, `engine/audio/sfx/`). 105.6 s, no jump, no silence, peak -1.8 dB.

**Rebuild from a clean clone (tried 24 Dec):** `python story.py text`, then `bash film.sh`. All the sources are in git; the video itself goes to Google Drive.
