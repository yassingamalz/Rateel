# U2.L4 «مَخَارِجُ اللِّسَانِ» (N. 12): notes
State (2026-12-26): **PART 1 done**: whole video confirmed by the owner, cover A, Drive, YouTube private (https://youtu.be/_W-Z1d6LAZc). Story, places and movement test of BOTH parts accepted by the owner. Part 2: `../U2.L4b-makharij-al-lisan-2/PROMPT.md`.

## How long
U2.L3: six letters in 110 s (18 s each), the rest 264 s. Eighteen letters at that pace: about 10 minutes; in 7-8 minutes about 11 s each.
Advised: two parts under the same number 12 (part 1: أقصى، وسط، حافة = 5 places, 7 letters; part 2: طرف = 5 places, 11 letters), so no lesson is renumbered. In the YouTube playlist everything after it moves down by one («position» = N. + 2 from lesson 13 on).

## The eighteen positions (draft, `tavola.py`)
- The drawings of the book were looked at, pp. 101-118 (PDF 06, page n = book page 92 + n; Drive id in `curriculum/sources/06-makharij-al-huruf.md`).
- New in `engine/organs.py`: `jim`, `shin`, `dad`, `lami`, `tah`, `zah`, `daal`, `taa`, `zay`. No teacher has seen them yet.
- Not visible from the side: the edge of the tongue (ض ل) and the gap of the ر (p. 114, drawn from the front). To be painted: tongue from above, arch of the upper teeth (p. 108, p. 110).
- p. 107-108, ض: pressure on both edges along the molars, contact WITHOUT pressure at the front.
- p. 112: the ن is a little below the place of the ل.

Questions page: https://claude.ai/artifact/2mkLqXzf4o4iXC8ScGSai8 (slug 0e589333-8763-4b46-9951-9a1ce16aba6d; answers in `answers/r1`).

## New painted views (2026-12-26, `viste.sh`, ChatGPT) -> `engine/img/head/lingua.png`, `palato.png`, `bocca.png`
Tongue from above, roof of the mouth with the 16 upper teeth from below, open mouth from the front with the small gap of the ر. First try good; teeth counted: 8 a side (3 front, 5 back). Shown to the owner, no yes yet.
Round r1: the owner wrote «Fatto» on 2026-12-26 but nothing was saved on the page; asked again.

## Story of both parts (2026-12-26, round r2; read by ChatGPT for false meanings)
**The rule in one sentence**: every letter of the tongue = which PART of the tongue + WHAT it touches or comes near to. **One action**: say a hamza, then the letter with sukun, and feel where the tongue stops. **Picture to remember**: one rock, ten springs; seen from above the rock has the shape of the tongue, its tip at the left like the head.
The water is the SOUND (breath too), never «the voice»: some letters are only breath. The light walks on the rock to explore it; the tongue does NOT walk through ten places to say a letter (say it once). Ten springs, eighteen letters: say it.
| Part 1 | on the screen | heard |
|---|---|---|
| entry | sea, the fourth small island, down to the rock after the rain, the five doves | «we said: see you at the rock» |
| rock from above | the camera goes up; the outline becomes the tongue; its four names أقصى، وسط، حافة، طرف | ten springs, eighteen letters; today five springs, seven letters |
| ق | back of the tongue + soft palate (الحنك اللحمي, shown the first time) | أَقْ |
| ك | a little in front, soft and hard palate together | أَكْ |
| ج ش ي | one spring, three windows: shut / narrow, the breath spreads up to the teeth / the voice runs | why three letters from one place |
| recitation 84:1 | the shaykh under the olive tree | the viewer looks for ش and ق |
| ض | from above: edge of the tongue on the upper molars (الأضراس), light touch in front without pressure | right, left or both |
| ل | nearer part of the edge up to the end of the tip, on the gum (اللثة); the sound passes at the two sides | |
| quiz 1 | شَجَرَة: which two letters from one place? (ش ج) | asked after ض and ل, not after the explanation |
| recitation 93:7 | وَجَدَكَ ضَآلّٗا: ج ك ض ل light up in their springs | |
| quiz 2 | which word begins at the back and ends at the edge? قُلْ · جَبَلٌ · شَكٌّ (قُلْ) | |
| the viewer alone | the RECIPE is given (part + what it touches), he says the letter in 3 s, then the spring fills with light | the contrary of lesson 10 |
| end | the light stops before the tip: water falls there | «the tip has eleven letters» |

| Part 2 | on the screen | heard |
|---|---|---|
| entry | the light is already on the rock's island, late afternoon | |
| four steps | the water falls from the tip of the rock: gum, roots, edges of the upper ثنايا, behind the lower ones. A memory aid: the tip goes down AND forward | the ثنايا are shown |
| ن then ر | nose lit only for ن; ر from the front with its small gap (p. 114: without it the place would shut and the ر would repeat) | |
| ط د ت | roots | |
| ظ ذ ث | edges | |
| ص س ز | tip behind the lower ones, the sound passes between upper and lower: that is why it whistles | |
| the key | table 3 x 3: only breath ت ث س · the folds tremble د ذ ز · the back of the tongue rises too ط ظ ص. Never say that the three columns exclude each other: ص has only breath AND a raised back | |
| recitations | 1:6 (seven of these letters: د ن ص ر ط س ت), 99:1 (ز ل ذ ر ت) | |
| quizzes | زَيْتُون: which letter behind the lower teeth? (ز) · سَلَام، ظِلّ، طِين: in which word does the tip meet the edges of the upper ones? (ظِلّ) | |
| the viewer alone | a MIRROR: أَثْ the tip is seen, أَسْ it is not («look for it», not a test that decides) | |

Sources: التجويد المصور pp. 101-118; why ج stops p. 135, ش spreads p. 201, ل at the two sides p. 141 and 195, gap of the ر p. 114 and 142, ض no burst p. 219. The names of the صفات are never said.
Left out: the saying of Ibn al-Jazari on the ض (النشر): only second-hand pages found, not the book itself.
84:1 has a ن hidden before ش: never point at that ن.

## The eighteen sounds (`prova_voce.py`, `ascolta.py`)
Saved in git: `audio/prova-2.clean.wav`, `audio/prova-4.clean.wav` (cuts: `C` in `moto.py`; `voce.py` reads them from `whole/`). Take 2, with ض and ظ of take 4: in take 2 the ض ended with a burst (the mistake of p. 219). Gemini listened blind to every piece: 18 of 18 right. For the film: ask the ض twice and look at the end of its spectrogram.

## Movement test (`moto.py`)
Sound within .07 s of the plan; the nose lights only with ن (0.000 elsewhere); contacts as in the table; tongue at most 1.2 mm into the palate (hidden by the front layer). Beside the book (`tavola.py <pages>` -> `out/tavola-insegnante.jpg`, not in git: it holds drawings of the book): ض middle lowered, ج ش contact brought forward. **Known differences**: for ل ن ر the book draws the middle of the tongue lower than ours. No teacher has seen the table yet; the owner will show it.

## Part 1, the whole video (2026-12-26), 6:52
- `mkscript.py` -> `script.json`; `voce.py` puts the letters of the approved test in the voice and gives time to travel; `voce.json` carries every second of the original pieces to the new ones; `lesson.py` uses `c("s03")(x)` = second x of the original piece.
- Read by ChatGPT: «وماذا يقابله» instead of «وبماذا يلتقي», «الياء غير المدية», «الحنك اللحمي وحده» taken; «one or both edges» for the ض not taken (it is not in the text of our book).
- The sentence with the two questions in s14 is the one of s02 (the voice said «أيَّ» in s14).
- Beside the head: the letter (above), the same place from above (middle), the name of the part (below).
- Difficult words, explained and shown the first time: الحنك (roof of the mouth), اللحمي / العظمي (soft / hard), الأضراس (we grind food with them), اللثة. The ثنايا come in part 2.
- al-Husary, seconds of the file: 84:1 ش 5.61, ق 6.10 (opens 6.62); 93:7 ج .80, ك 1.52, ض 1.95, ل 5.05.
- The isolated ي: the Qur'an font draws it without dots; tag `<y>ى</y>` of `tools/text6.js` adds them.
