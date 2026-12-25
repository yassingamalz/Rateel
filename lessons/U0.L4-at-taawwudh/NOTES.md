# U0.L4 «التَّعَوُّذُ»: story (first proposal 2026-12-24, waits for the owner)
Source: the book, chapter 3, pp. 54, 57-58, 62 (`curriculum/sources/03-al-taawwudh-wal-basmala.md`); steps: `curriculum/content/U0.L4.json`; words of the voice: `mkscript.py`.

**In one sentence:** before any reading one takes refuge in Allah; then isti'adha, basmala and reading may be stopped or joined in four ways.
**As one physical action:** one goes in through the gate; then a light goes over three towers: bridge up = it stops there and a new one begins, bridge down = the same light goes on.
**Picture to remember:** three towers in the water with two drawbridges. Two bridges, each up or down = exactly four ways.
**Object of the lesson:** the drawbridge. **Place:** the fortress (as the small island of this lesson on the map).

| Step | Book | Heard → seen |
|---|---|---|
| s01 | | outside the fortress, wind; the flame of the lamp trembles; the gate is OPEN, the Mushaf is seen through it |
| s02 | p. 54 | لا بد: al-Husary says the isti'adha, its words light up one by one; on «بالله» the flame stands still, while the wind still blows outside; then the camera goes in |
| s03 | p. 54 | inside: no wind, the flame stands still; pavilion, al-Husary, 16:98 whole |
| s04 | p. 54 | a row of lamps = the ayat of a surah, from the right. من بداية: the light comes in by the first gate and goes on from the first lamp; من وسطها: by the second gate, from the middle. The two gates are the same |
| s05 | | quiz: three stone lintels |
| s06 | p. 57 | the three towers rise one after the other: isti'adha, basmala, beginning of the reading; a bridge goes up and down |
| w0-w4 | pp. 57-58 | the four ways one by one; w1 is heard from al-Husary, who stops after each. The small sign of each way stays |
| s10 | | quiz |
| s11 | p. 62 | near the bridge: bridge up = الرجيمْ, bridge down = the light passes and leaves the kasra under the meem; then the meem of الرحيمِ and the alif of ٱقۡرَأۡ: it stays written, the light goes from the meem to the qaf |
| s12 | | quiz |
| s13 | | gate, two gates, three towers, meem → sentences; the emblem; dawn |

False meanings to avoid: nothing stands for the shaytan (only wind outside); the wall does not protect by itself: the flame grows still at «بالله», before one goes in; the isti'adha is not an aya: no aya sign, another colour of the line; a raised bridge is not a mistake: never coral, all four ways end with the same light; the alif is not cancelled, it is only not said.
New signs proposed: bridge up / down = stop / join (qat', wasl); light that goes out softly and a new one born = a new breath.
Recitation: everyayah.com, Husary 128 kbps (`audhubillah`, 1:1, 1:2, 16:98); each file holds one whole sentence with silence round it: nothing is cut inside a word. The isti'adha joined with the basmala is not in these files, so ways 2-4 are only shown.
The book says «لا بد»: the lesson keeps its word (question on the page).
Painted: `tools/u0l4bg.list`, `tools/u0l4.list`.

## Asked to ChatGPT (2026-12-24), taken into the story
- Gate always open: a shut one would say that a reading without isti'adha is not valid; the book does not say it (`l4door` is not needed). The flame grows still at «بالله», in the wind: the refuge is Allah, not the wall.
- Lamps of s04 with ayah numbers or «أول / وسط السورة»; «قطع / وصل» written at each bridge; the four ways seen together at the end.
- Voice: except al-Tawba (book p. 55), each meem depends on its own joint, the second point of the summary is a whole sentence.
- Not taken: the wind inside too.

## State
- **2026-12-25:** story confirmed by the owner (round `story`, every advised answer). ChatGPT works again: 6 places and 4 objects painted at the first try, in `engine/img/l4*`; parts and places in `scenes.py`; `story/` = real frames. `l4door` not made.
- **2026-12-25, voice:** first whole lesson of the channel with Orus on `gemini-3.8-flash-tts` (1 request, 176 s). 18 pieces cut right, 89-100% the same as the text; the ones under 95% heard again alone: right. `voicecheck.py`: level -19 to -21 dB, brightness and speed steady; pitch about 160 Hz, the summary (31 s) lower, 129 Hz, and slower. `stops.py`: no LOOK.
- **2026-12-25, video:** the owner said yes to the voice and to go on. `voice.py` (word starts, breath in the closing), `cuts.py` (al-Husary), `lesson.py`: 4:47, one way without cuts. Render `../tools/render.sh ~/lessons-venv/bin/python ../engine/run.py`, then `../tools/mark.sh 4.2 276.9`. Checks: `tr.py <i> <n>` (camera moves: no jump), `check_gaps.py`, `../tools/under.py` (never under 20 dB, middle 28-39), `qc.py` (7177 frames, peak -2 dBFS, no silence, a frame per second looked at), `../tools/stops.py <i> <n>` (one LOOK, «فِيكْ», the last word: the owner listens).
- A verse line in the water is born from five sparks (`SPARK`): coming from the title it flew over the middle tower.
- **2026-12-25, video confirmed by the owner in chat** («tutto a posto»), but for a sound «like a television switched off» at the end of the voice: a burst of noise .15 s after the last word, already in Google's file. Taken out by `voice.py` (same length: pictures and `align.json` unchanged), video assembled again, `burst.py` on the final file: 0.
- Quizzes: words on the border of their plates (`quizfit.py`: 9 LOOK). The owner leaves this lesson as it is; rules for the next ones in `LEARNED.md`, «Quizzes inside the video».
- Drive «Rateel 04 - At-Taawwudh»: video (48,555,195 bytes, same as here), cover and texts.
- **Finished 2026-12-25.** Round `cover`: cover B (`cover.jpg`; A and C in `story/`), YouTube private https://youtu.be/Y3ofxomPsKg, in the playlist. To make it public, only when the owner asks: `youtube.py publish`, then `comment`; pinning is by hand.
- (history) 2026-12-24: the images were not made: ChatGPT's usage limit was reached, open again on 2026-12-26 23:23 UTC. `story/` holds SKETCHES made by `story.py` with pieces painted for other lessons. After the limit: `tools/bg.sh` and `tools/el.sh` with the two lists, `tools/key.py`, real frames, then the owner sees them before the video.
- Questions page: `questions/questions.json`, round `story`, https://claude.ai/artifact/3wQApDf6fP3opjFoaot5aq (slug 17cab82c-b525-4639-a39a-1bab8cd13f32).
