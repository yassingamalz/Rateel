# U1.L3 «كَيْفِيَّةُ حُدُوثِ الصَّوْتِ وَالْحَرْفِ» (N. 08): story and mouth (approved by the owner 2026-12-25)
Source: the book, chapter 5 (`curriculum/sources/05*`), pp. 80-91; also ch. 6 p. 96, 116; ch. 7 pp. 185-187; ch. 12 pp. 378-382. Text of the voice: `mkscript.py` -> `script.json` (approved).

**In one sentence:** the ways a sound is born in the coppersmith's workshop are found again in the mouth.
**As one physical action:** two things meet (مْ), part (مَ), or one trembles (ا و ي).
**Picture to remember:** on one side the mallet on the copper, on the other the two lips that meet.
**Object:** mallet and copper bowl (already on the third small island of the entrance). **Places:** the coppersmith's court beside the calligrapher's workshop (unit 1). New: another hour (dusk, then night), another craft. No mirror: the head stands in a large arched niche of the wall, the tool in a smaller one beside it.

| Step | Heard -> seen |
|---|---|
| s01 | the mallet strikes the bowl, once. Open question: what has reached your ear? |
| s02 | dust in the lamplight: one layer pushes the next, as far as the ear. Every grain goes and comes back, it does not travel |
| s03 | the taut cord: there and back = one ذبذبة; ٢٠ ... ٢٠٠٠٠ |
| s04 | along the bench: mallet and bowl; a sheet torn; the cord; the file. Then: where are these tools in your mouth? |
| s05 | niche with the head: د, the tip stands on its place, a light there; ا, the voice passes and touches nothing |
| Q1 | new case: clapping. Between it and the four ways stands the definition of the letter |
| s06, s07 | mallet beside lips: أَمْ. al-Husary 1:2 |
| s08, s09 | torn sheet beside lips: مَ مُ مِ. al-Husary 1:3 |
| s10 | the cord becomes the vocal folds: آ أُو إِي |
| Q2 | by looking only: the silent mouth says مُ. After the madd, not after s08 |
| s11 | al-Husary 18:96 up to his pause: the first word has ا و ي, and the aya speaks of iron |
| Q3 | new case: the waw of madd. Far from s05 |
| closing | four objects; end of the unit |

Length: about 5:40 (estimated as U1.L1).

## Reasons said
A letter with a vowel opens the mouth because the vowel is a short letter of madd (book p. 88, p. 382). The folds' trembling: book p. 89.

## False meanings to avoid
- The air does not travel from the bowl to the ear: only the trembling does.
- **The sakin د is not used as the example of the collision, and «أَدْ» is not said**: with qalqala it comes out by separation (book pp. 185-187). In s05 د only shows its place, silent.
- The book does not say which letters answer to rubbing (احتكاك): the lesson does not either.
- The cord stands for the trembling, it is not how the folds are made.
- Trembling of cord and folds is shown in slow motion.

## Doubts for the owner / a teacher
1. In م the soft palate is down (general phonetics; the book speaks only of the ghunna).
2. «مقدّر» explained as «نقدّره تقديرًا، ليس له موضع معيّن»: our words, the book gives only the example of the alif.
3. The waw of madd as «مقدّر»: from book p. 95-96 (it belongs to الجوف), not said there with this word.

## Movement test (`moto.py`), 2026-12-25
أَمْ مَ آ أُو إِي, Orus, `prova_voce.py` take 2. `organs.act` takes a fourth item in a key (own times of the parts for that movement): in مَ the soft palate closes the nose only when the lips have parted, so the voice always has a way out.
Measured on the finished file (`moto.py sync`), frames of .04 s: مْ sound over 550 Hz falls between 1.92 and 2.00, lips closed at 2.00; مَ sound rises at 4.44, lips part at 4.44. Tongue never inside palate or wall. Lips at most 6.6 mm a frame.

## Recitation (everyayah.com, Husary_128kbps)
1:2 .65-5.7 · 1:3 0-3.8 · 18:96 .30-4.30, then he is silent until 5.8 (energy; heard alone: «آتوني زبر الحديد»).

## Painted (2026-12-25, `tools/u1l3bg.list`, `u1l3.list`; one try each), approved
Places l8b_court, l8b_dusk, l8b_bench, l8b_niche, l8b_riwaq; pieces l8bowl, l8cord, l8file, l8paper, l8tray: sizes in `scenes.py`. `art.py text` makes the real frames of `story/`. Head in the large niche: tooth at 1128, 440, size 5.0. Lamp of the bench at x 1705-1865 down to y 465: words end before x 1660.
Questions for the owner: `questions/questions.json`, page «Lezione 8: le tue scelte» (artifact 1b6f80a4-2760-42d8-a5bd-e8a781ce421a, answers in `answers/storia`).
**Owner, 2026-12-25: yes to all 12 questions (always the advised answer).** Movement test approved; story, dust, niches, recitations, three questions; د silent; the file only as a way of nature; «مقدّر» as written; end of the unit = A (after the blessing the camera rises on the three lit small islands and the light goes on towards the next unit); length about 5:40.

## Whole video (2026-12-25), approved by the owner the same day («mi piace un sacco anche la chiusura»)
335.05 s, 8376 frames, `../tools/mark.sh 10 284`. New: `engine/unitend.py` (end of a unit), `l8ear` (stone ear: where the trembling arrives), `l8b_niche1` (the wall with only the large niche, for Q2), sounds made by `suoni.py` (copper, tear, cord, rasp), `pausa.py` (1.5 s of silence put in s01 so that the mallet is heard alone; once, after voice_finish).
Corrected on the way: in the dust the gold marked the empty zones, now it marks the crowded ones; while «باهتزازهما تخرج حروف المد» is said the nose was lit: now the soft palate shuts it and the voice goes to the mouth.
Checks: `check.py` (tongue never inside palate or wall), `poses.py`, `sync.py` on the finished file (10 sounds), check_gaps every second 0, quizfit 9/9, under.py about 30 dB and never nearer than 20, bursts 0, no jump in 13 camera moves, one frame a second looked at.
To hear by a person: «تَفْتَرِقُ» (s08): the automatic transcription writes «تفتريق».
