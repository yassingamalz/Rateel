# Rateel lesson scripts for the "morph" videos: authoring spec

One JSON file per lesson in `lessons-video/content/<topicId>.json` (e.g. `U5.L3.json`).
Lessons = the 66 topics of `sources/curriculum-draft.json`. Content comes **only** from the book
transcription in `sources/NN-*.md` («التجويد المصور», Ayman Suwayd). Never invent rulings, numbers,
examples or classifications that are not in the book. If the book gives an example verse, prefer it.
Reference lesson already approved in content: `sources/reference-lesson-10-1.json` (= U5.L1). Copy its
tone, rhythm and step mix.

## Hard rules (owner's rulebook)
1. **Full tashkīl** on every Arabic string that is shown or spoken (titles, labels, sentences, options,
   narration). The free TTS voice mispronounces unvocalised text.
2. **Quran verses are never in the narration.** The narration introduces a verse ("اِسْتَمِعْ إِلَى الشَّيْخِ
   الْحُصَرِيِّ مِنْ سُورَةِ ...") and the reciter (al-Ḥuṣarī Muʿallim) recites it. Verse text is fetched by
   the tools from quran.com (Uthmani): you only give the verse key and word positions.
   Short Quranic words may appear on screen as examples (`examples`, quiz options with `"quran": true`), copied
   exactly from `tools/quran.py words <key>` output.
3. One idea per step. The visual always matches the words. Each step's narration: 1–3 sentences
   (about 8–30 words). A lesson: 8–16 steps, about 2–4 minutes.
4. Address a male learner (أنتَ). Avoid disputed fiqh. Say «الشَّيْخِ الْحُصَرِيِّ», not the full name.
5. Every lesson opens with an `intro` step and ends with a `summary` step: praise «مَا شَاءَ اللَّهُ، أَحْسَنْتَ!»,
   recap «أَوَّلًا، … ثَانِيًا، …» (2–4 points, identical to `points`), blessing «بَارَكَ اللَّهُ فِيكَ، وَنَلْتَقِي فِي
   الدَّرْسِ الْقَادِمِ بِإِذْنِ اللَّهِ.» (last lesson of the course: «… وَنَلْتَقِي عَلَى خَيْرٍ بِإِذْنِ اللَّهِ.»).
6. Include 1–3 `quiz` steps per lesson (passive in the video: question → pause → answer + explanation).
7. Include 1–3 `listen` steps whenever the topic is about pronunciation of Quran text (rules, makharij, sifat,
   madd, waqf…). Pick verses that really show the rule (book examples first). Theory-only topics (history of
   the mushaf, memorisation tools) may have none.
8. No music, no jokes, calm respectful tone.

## Reveal words
`reveal` maps an element key to a **token of the narration exactly as written** (split on spaces, including
its punctuation, e.g. `"صِفَةٌ،"`). The element appears when the voice says that word. Keys per type below.

## File format
```json
{
  "lessonId": "U5.L3",
  "title": "الإِظْهَارُ الْحَلْقِيُّ",
  "badge": "أَحْكَامُ النُّونِ السَّاكِنَةِ وَالتَّنْوِينِ",   // unit / course name, vocalised
  "source": "ch10 pp. 275-279",                      // book pages used
  "motif": ["نْ", "ـًـ"],                             // 1-3 glyphs that are the thread of the lesson (morph hero)
  "steps": [ ... ]
}
```

### Step types (the renderer supports exactly these)
Common fields: `id` (`s01-intro`, `s02-...`), `type`, `label` (short vocalised chip, optional for intro),
`narration`, `reveal` (optional).

| type | fields | reveal keys |
|---|---|---|
| `intro` | `title`, `subtitle` | `title` |
| `definition` | `term` (big word), `sentence`, `note` (optional) | `term`, `sentence`, `note` |
| `points` | `items`: 2–5 short vocalised strings | `item0`…`item4` |
| `letters` | `letters`: 1–15 glyphs (vocalised if needed, e.g. `"أ"`, `"هـ"`), `caption` (optional) | `letters` (all), `caption` |
| `split` | `whole` (e.g. `"نَّ"`), `parts` (2 glyphs), `partLabels` (2 strings) | `parts`, `label0`, `label1` |
| `transform` | `from`, `to` (glyph or short word that morphs into another, e.g. nūn sākina → mīm for iqlāb), `caption` | `to`, `caption` |
| `compare` | `link` (sentence between), `cards`: 2–3 × {`glyph`, `title`, `verdict`, `examples`(Quran words, optional)} | `card0`…`card2`, `link` |
| `levels` | `sentence`, `levels`: 2–5 × {`title`, `text`(optional)}, `highlight` (index, optional) | `level0`…`level4`, `highlight` |
| `listen` | `verse`: {`key`: "114:6", `from`: 1, `to`: 3, `focus`: [2,3], `marks`: {"2": "نَّ"}} | — |
| `quiz` | `question`, `options`: 3 × {`id`,`text`}, `correctId`, `explanation`, `quran` (true if options are Quran words) | — |
| `summary` | `title` («أَحْسَنْتَ! أَتْمَمْتَ الدَّرْسَ»), `points` (2–4) | `point0`…`point3` (the ordinal tokens «أَوَّلًا،» …) |

`listen.verse`: `from`/`to` are 1-based word positions in the ayah (quran.com numbering; omit both for the whole
ayah). Use a fragment for long verses (only the words that carry the rule, ideally 2–6 words). `focus` = word
positions that carry the rule (inside from..to). `marks` = position → the exact letters (with their marks) to
colour inside that word, copied from the Uthmani word. Get positions and exact words with:

```
python3 lessons-video/tools/quran.py words 2:2        # prints "pos<TAB>word" for the ayah (Uthmani)
```

## Checking
`python3 lessons-video/tools/validate.py lessons-video/content/U5.L3.json` must print OK (structure, reveal
words, tashkīl ratio, verse keys/positions/marks). Fix every error it reports.
