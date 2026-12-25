# U1.L2 «أَعْضَاءُ النُّطْقِ» (N. 07): story and mouth (first proposal 2026-12-25, waits for the owner)
Source: the book, chapter 5 (`curriculum/sources/05*`), pp. 74-78, 86-91; letters used as examples pp. 94-101, 112, 118. Steps: `curriculum/content/U1.L2.json`. Text of the voice: `mkscript.py` → `script.json` (**draft, not recorded**).

**In one sentence:** the breath goes out without a sound; on its way every organ does something to it, and at the lips it is a letter.
**As one physical action:** one breath is followed from the bottom of the throat to the lips.
**Picture to remember:** the pale breath that becomes a golden trembling thread at the vocal folds.
**Object of the lesson:** a brass mirror (it stands on the small island of the entrance): breath fogs it, the fog clears, and it shows what a mirror never shows, the inside of the mouth. **Place:** the workshop of the calligrapher and its surroundings (unit 1), as in N. 06; new = the mirror and going into it. Entrance `style="map"`, constellation of ض.

| Step | Heard → seen |
|---|---|
| s01 | breath on the mirror, fog, no sound. Open question: how does it become a letter? |
| s02 | the whole way: throat, then mouth or nose; الجوف = the empty space of throat and mouth, الخيشوم = innermost part of the nose |
| s03 | أقصى الحلق (farthest from the mouth): folds seen from above, open = silent, close and trembling = voice |
| s04 | وسط الحلق: epiglottis, a lid when one swallows; أدنى الحلق at the root of the tongue |
| s05 | the fork: soft palate up = mouth (آ), down with closed lips = nose (أَمْ) |
| s06 | palate from front to back: gum, front, bone (does not move: the tongue leans on it), soft (moves), uvula |
| s07 | tongue, 5 parts; إي lifts the middle, أو lifts the back |
| s08 | its side, الحافة, seen from above |
| Q1 | new case, tried on oneself: nose pinched, which sound cannot be held? مْ |
| s09 | 32 teeth in groups, arch seen from below; أَثْ |
| s10 | lips: م shut, و rounded. «The breath has become a letter»: answer to s01 |
| s11 | al-Husary, al-Balad 90:8-9 |
| Q2, Q3 | where does breath become voice? · name of the lit part (اللهاة) |
| closing | four points |

Quizzes: Q1 after palate and tongue, because it needs the fork; Q2 and Q3 after the recitation, one on the whole way, one on looking.
Length: 1616 letters → voice about 257 s → **video about 5:49** (estimated from U1.L1; not measured). If it must be shorter: الحافة in one sentence, or the use of the teeth left out.

## What each organ is for, and without it
| Organ | Reason said | Source |
|---|---|---|
| Vocal folds | near each other they tremble: voice; apart: only breath | StatPearls NBK538307 |
| Epiglottis | bends over the airway in swallowing, food does not enter | StatPearls NBK538307 |
| Soft palate | closes or opens the way of the nose; if it cannot close, sound escapes from the nose | cincinnatichildrens.org (VPI), PMC11581906, PMC6802881 |
| Hard palate | bone, still: the tongue leans on it | general anatomy |
| Tongue | changes the shape of the mouth, so sounds differ | general phonetics; book pp. 87-91 for ا و ي |
| Teeth, lips | the tip of the tongue leans on the teeth (ث); lips shut (م) or round (و) | book pp. 94-118 |
Names of the throat, الخيشوم, اللهاة: also alukah.net/sharia/1002/48295. Fogged mirror as a test of air from the nose: asha.org (resonance disorders), PMC9442602.
Real films of the mouth, **only looked at**: phonetik.uni-muenchen.de/~hoole/kurse/movies, em.mpg.de `376_real_time.pdf`.

## Mouth (`engine/organs.py`, `moto.py`)
`moto.py tavola` = still sheet, `film` = movement test, `check` = numbers. Measured 2026-12-25: soft palate to back wall 0.0 mm in ا و ي; lips 0.0 mm apart in م; tip to gum 0.1 mm in ن; slice of the tongue 2645-2845 mm²; tongue inside the palate/tooth at most 3.3 mm² (contact at 8.2 s, not visible); vertebrae, bone of the palate, upper tooth still in all 275 frames (only the noise of the compression).
The first film sent had the sound 3 s early (put right the same day, `moto.py sync`). Owner on it: movement not good with the voice, style not liked, wants pictures by ChatGPT.
Touches on the sound: م at 5.76-5.79 s, ن at 8.13-8.16 s of `audio/prova.wav`.

## False meanings to avoid
Breath is not a letter · the epiglottis never closes while one speaks · folds are not strings that are plucked · the lit nose means sound passes there, not smell · the mirror is a window, not magic.

## Doubts, to be told to the owner and best seen by a teacher
1. أقصى / أدنى / منتهى الحافة: which end is which. The book only names them; the sources found are indirect.
2. In ن and م the lowered soft palate is from general phonetics, the book speaks only of ghunna from الخيشوم.
3. «أكثر الحروف من اللسان»: 18 counted on book pp. 101-118, not a sentence of the book.
4. النواجذ = the last molars, as in the book; the lexicons differ.
5. The still sheet has not been seen by a teacher of tajwid.

## Painted head (2026-12-25)
Style 2 chosen by the owner. Measured on the painting (`moto.py paint`): م lips pressed; ن tip to gum 0.1 mm; soft palate to wall 0.4 mm in ا و ي (its painted edge); way over the tongue at least 1.8 mm in ا و ي; still parts still. The painted jaw turns round a point 40 mm below the joint and 3.5 mm in front of it: in living people the centre of rotation for the full opening lies on average 32.4 ± 7.4 mm below the condyle and 0.2 mm behind it, because the condyle also glides forward (PMC12553608). Ours is within that range.

## The film (`lesson.py`, `scenes.py`), 2026-12-25
Order of the steps: … s10, **Q3**, s11, **Q2**, closing (Q3 was moved: the lit uvula is seen while we come out of the mirror).
| Place | What happens |
|---|---|
| room at night | the sky of the entrance stands in the round mirror; fog blooms at «تنفس»; the question is written in the fog |
| inside the mirror | one head, the camera follows the breath: folds, epiglottis (a bite of a date is swallowed), soft palate, roof, tongue |
| tongue from above, three small mirrors, two rows of teeth | we go INTO the tongue and into a tooth and come out of them |
| room at dawn, roof at dawn, town | out of the mirror; al-Husary; closing |
Words explained the first time: الخيشوم, الجوف, أقصى/أدنى الحلق, لسان المزمار, اللهاة. Named only, with «you will see its letters later»: أقصى/أدنى/منتهى الحافة (doubt 1: the picture does not say which end is which).
**Sounds:** the mouth moves on the recorded sound: آ 11.14 of s05, أَمْ 18.20 (lips closed 18.34), إي 15.34 and أو 18.57 of s07, أَثْ (vowel 26.63, hiss 26.82-27.35 of s09, `take2.py`, `put.py`: in the whole take the ث could not be heard). «أَمْ» after Q1 and «أُو» at the end of s10 are the same recordings heard again. Where no sound is heard no golden voice goes out of the mouth; only in s03 the folds tremble while they are told (slow motion).
**Swallowing:** soft palate up, lips shut, folds together, epiglottis bent back over the windpipe, the food goes behind it into the gullet (StatPearls NBK538307). The bend of the epiglottis is drawn by us from that description, not from a film.
**Lower row of teeth:** the upper row turned over, with the floor of the mouth and the tongue in place of the palate. Real lower front teeth are narrower than the upper ones: simplified.
Checks: `check.py` (jumps, tongue against palate and wall), `poses.py` (what touches in every position).

## Whole video, first version for the owner (2026-12-25)
341.8 s, 8545 frames, 48.4 MB (`../tools/mark.sh 10 297`). Checks on the finished file: `sync.py` (mouth and voice), `check.py`, `poses.py`, `check_gaps.py` every .5 s: 0; quizfit 0; camera moves: no jump; bursts 0; stops of the voice, both recitation cuts transcribed whole.
Sounds: every place its own (night, wind, water, night, wind, water, birds, wind, birds + water), about 30 dB under the voice, `E.DUCK = 4`; one half second at 299.5 is 18.6 dB under.
To hear: «فيخرج» at 97.9 s (before «من الخيشوم») is «فيهرج» for one of two models; the narrator's pitch rises from about 133 to 156 Hz between the first and the last third.

## Done (2026-12-25)
Approved by the owner («Fantastico. Approvato»). Cover A (mirror with the head), confirmed by the owner («Cover va bene»), B and C kept as alternatives (`cover-src/`, `cover-head.py`). Drive: https://drive.google.com/drive/folders/1IijWiPiOVFjB6HhlcFGPtFPvXLm8RY5Y (video 48443159 bytes, same as here). YouTube: https://youtu.be/bBF-wg-2SmY, private until 2026-12-28 16:00 UTC, position 8, order of the playlist read again. Still to do: first comment after that time.
