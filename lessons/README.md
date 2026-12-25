# Rateel lessons: start here

This branch (`lessons`) holds everything needed to go on with **all the lesson videos**: the engine, the sources of the first
complete lesson in two looks, its final videos, the scripts of the 66 lessons and the rules agreed with the owner.
Talk to the owner in **Italian**; write docs in English. Read this file, then `STORY-RULES.md` (continuity, change, animation that teaches), `SIGNS.md`, `U5.L6-al-iqlab/B-flat/NOTES.md`. Several agents together: `AGENTS-PLAN.md`; the command that starts them: `START.md`.

## Where we are (2026-12-23)
- **U5.L6 «الإِقْلَابُ» is complete, 4:10, in two looks** with the same story, voice and times:
  **B flat** ("è fantastica", with the owner's corrections of 2026-12-23) and **A painted** (as delivered, without those corrections).
- **B is the confirmed sample for every lesson** (owner, 2026-12-23: "Confermo la b"). New lessons are made in look B. Each lesson still goes to the owner: stills first, then the video.
- **Shared engine** ready in `engine/` (2026-12-23). First wave of 6 lessons started, up to the stills: `AGENTS-PLAN.md`.
- Not built yet: the stop for the quiz inside the app (see "Quizzes").

**`STATUS.md` = the table of all the videos for the owner (state, link on Drive): update it in the same commit as the work.**

## Folders (2026-12-24)
**One folder for each lesson, and common folders.** Before any work read `LEARNED.md`: everything decided or found out in all the chats.
| Lesson | State |
|---|---|
| `U0.L0-intro/` | introduction, version 6 **confirmed by the owner on 24 Dec** |
| `U0.L1-al-quran/` | stills approved, own session; voice from 24 Dec 08:00 UTC |
| `U5.L1` to `U5.L5`, `U5.L7` | whole videos seen or being made; final voice from 24 Dec 08:00 UTC |
| `U5.L6-al-iqlab/` | complete, the sample |

Common: `engine/` (motor, pictures, sounds; `entry.py` = the entrance that opens every new lesson, `opening.py` = the older map, used by the lessons already made, `islands.py` = the map), `tools/` (voice, checks), `fonts/`, `curriculum/` (scripts of the 66 lessons, the book, the Qur'an text); the rules are the `.md` files here.

## What is where
| Path | What |
|---|---|
| `U5.L6-al-iqlab/video/` | the two final videos |
| `U5.L6-al-iqlab/B-flat/` | video B. Engine: `mF.py` (letters that become other letters, render), `world.py` (places in layers), `focus.py` (focus, trails), `hinge.py` (shell). Lesson: `lessonF.py` (first half), `part2.py` (examples, quizzes, closing), `quiz.json` (times and answer areas for the app) |
| `U5.L6-al-iqlab/A-painted/` | video A. Engine `mA.py`; `lessonA.py` is built by `make.py` from B. **Running `make.py` brings B's later corrections into A** (tried on two stills only) |
| `U5.L6-al-iqlab/audio/`, `align.json`, `U5.L6.json` | voice (Orus), recitation (al-Ḥuṣarī), sounds; the time of every word; the script |
| `curriculum/content/` | scripts of the 66 lessons (from the book); `sources/` the book's chapters; `quran/cache.json` verses from quran.com |
| **`engine/`** | **the shared engine for every new lesson** (guide: `engine/README.md`); `U5.L6-al-iqlab/` stays as it was, as the reference |
| `tools/` | `setup.sh`, `render.sh`, `tts.py` (voice), `align.py` (word times), `text6.js` (Arabic text), `el.sh` + `*.list` (images with Codex), `check_gaps.py`, `trans.py`, `contact_sheet.py` |
| `docs/design/LESSON-STYLE.md`, `docs/CODEX.md` | older style notes (this file wins where they differ), images with Codex |
| `docs/design-assets/lesson-style/` | earlier versions and samples, with the reasons |

## Rebuild a video
```
bash lessons/tools/setup.sh                      # once per container
cd lessons/U5.L6-al-iqlab/B-flat
P=~/lessons-venv/bin/python
$P mF.py text                                    # draws the texts (always first, and after every change of a text)
mkdir -p stills cache clips out
$P mF.py still 98 202                            # single frames
$P mF.py part test 18 22                         # a piece, clips/test.mp4
bash ../../tools/render.sh $P mF.py              # everything, about 40 minutes on 4 cores, out/final.mp4
```
`span <clip> <first frame> <last frame>` makes again only one clip; then `assemble <number of clips>`.

## Make a new lesson
1. Branch from this one, `lesson/<code>-<slug>`; new folder `lessons/<code>-<slug>/`, starting from `engine/` (`engine/README.md`), not from a copy of `B-flat`. When approved, it goes back into `lessons`.
2. Take the script from `curriculum/content/<code>.json`. **These scripts are drafts nobody has reviewed**: check rules and verses, remove every «!».
3. Voice, best way since 2026-12-23: `tts_whole.py <script>` = the whole lesson in **one request** (Google counts requests, not length), cut and aligned by itself. **Voice of the whole channel: Orus on `gemini-3.8-flash-tts`, the style in its own field** (owner, 2026-12-25; it is the default of the tool, in place of 2.5 pro; `LEARNED.md` 3). Piece by piece: `tts.py <script>` (needs `GEMINI_API_KEY` in the environment, never in the chat or in git), then `align.py` for the word times and, once, `align_fix.py` (moves the words that come after a pause to where the sound really begins). Recitation: a real reciter's file, never synthetic.
4. Write the table **word heard / thing seen** for the whole lesson (example in `B-flat/NOTES.md`). Only then animate.
5. New images: 2–3 samples with Codex, wait for the owner's yes, then the rest.
6. Stills of the whole story to the owner before the video.
7. Checks below, then the video as a file in the chat.

## Rules agreed with the owner
**Look**
- Flat, "ma non troppo, per dare un senso di anime". Letters are **always flat, never 3D**, in the colours of the place: dark greens, gold, cream.
- Elements recognisable, not abstract, not realistic. People are faceless; the reciter really holds the Mushaf.
- Depth comes from focus on one thing at a time and from trails in fast movements, never from a blur over everything.

**Movement**
- One continuous story: no cuts, no dissolves. Everything is born from what was there before.
- Movement must **tell the lesson**, on the word that is heard. The same idea always has the same sign (threads of light = ghunna).

**Text**
- **Nothing touches the text**: frames, lines, bubbles, clouds, screen edge. The line under a verse is just under the lowest stroke: close, never touching.
- Qur'an text only from quran.com, never invented or changed. No «!» in Arabic. No text inside generated images.
- The name of the rule is «الإِقْلَابُ», never «الْقَلْب».

**Recitation**
- The voice goes on to the end of the phrase; **the words on screen do not change**.

**Content of a complete lesson**: title, meaning, letters, rule, one example **for each type**, the sign in the Mushaf, how the mouth does it, the mistake to avoid, two quizzes, summary, closing.

**Quizzes**
- One single video on YouTube. At the quiz the app stops it and lets the learner choose on the same picture; it **goes on whether or not they answer**, never blocking.
- The video itself leaves 6 seconds. `quiz.json`: `ask`, `resume`, and the area of each answer.
- Proposal, not confirmed: at `ask` the app shows its own still of the same frame in place of the player (YouTube does not allow anything over its player), at `resume` the player comes back.

**Work**
- Every decision in `docs/flutter/DECISIONS.md`, what is left in `docs/flutter/BACKLOG.md`, in the same commit.
- Ask before launching the critic. No pull request unless asked.
- The two final videos of U5.L6 are in git at the owner's wish (2026-12-23). Videos of new lessons are sent as files, not put in git (65 of them would be about 3 GB). The repository is **public**: no keys, no personal data.

## Notes for lessons in look B (flat)
The owner asked to keep these for when the lessons are made (2026-12-23). **B was then confirmed the same day.**
They are the session's advice, kept at the owner's wish; the owner can still change them.
- **Why B:** the calm background sends the eye to the letter and to the small signs, also on a phone; places are made of separate pieces that can be moved and used again, so 66 lessons keep one look; flat letters are of the same matter as the world, so the changes seem born from the scene.
- **Keep it so:** nothing in the background may compete with the text. Quiet, dark ground behind the words; bright gold for the thing being taught.
- **Reuse** the elements already drawn (`B-flat/img/`) before asking for new ones; new ones in the same line and colours.
- **Against repetition: each unit has its own main place**, always with the same colours and the same line (examples: the sea for the rules of the noon, the desert or the mountain for the mudud). Draft list: `lessons/PLACES.md`, waiting for the owner.
- **Where the painted look A is still useful:** YouTube covers, the trailer, perhaps the opening of each unit: strong at first sight, little to read.

**Cover and texts for YouTube go with every video** (owner, 2026-12-24): `cover.jpg` + `youtube.md`, see the last section of `LEARNED.md`, sample `U0.L0-intro/`.

## Checks before the owner sees a video
Run from the folder of the video:
- `$P ../../tools/check_gaps.py k n [step]`: distances between texts and everything else (run k = 0..n-1 in parallel). It does not measure the scenery (trees, domes): look at the stills. Wrong answers leaving the screen are wanted.
- `$P ../../tools/trans.py <start> <length>` on each camera move: no flashes. The moves are in `CAM` in the lesson.
- One frame per second of the whole video, viewed; number of frames; loudest point below −1 dB.
- `$P ../tools/under.py`: the voice is never lost under the background, and neighbouring places have different sounds (owner, 2026-12-25; `LEARNED.md` 4).
- `$P ../tools/burst.py`: no burst of noise in the voice **nor at the end of the finished video** (owner: heard in U0.L4 and again in U0.L5; always checked, `mark.sh` stops if it finds one). `$P ../tools/quizfit.py`: no word of an answer on the border of its container (owner, U0.L4).
- Listening (pronunciation, pauses) is for the owner: say so.

## Lessons
| Code | Title | Video |
|---|---|---|
| U0.L1 | الْقُرْآنُ الْكَرِيمُ |  |
| U0.L2 | مَا هُوَ عِلْمُ التَّجْوِيدِ؟ | early tests in an older style (see `docs/design-assets/lesson-style/`) |
| U0.L3 | حُكْمُ التَّجْوِيدِ |  |
| U0.L4 | التَّعَوُّذُ | early tests in an older style (see `docs/design-assets/lesson-style/`) |
| U0.L5 | الْبَسْمَلَةُ وَأَحْكَامُهَا بَيْنَ السُّورَتَيْنِ |  |
| U1.L1 | الْحُرُوفُ الْعَرَبِيَّةُ |  |
| U1.L2 | أَعْضَاءُ النُّطْقِ |  |
| U1.L3 | كَيْفِيَّةُ حُدُوثِ الصَّوْتِ وَالْحَرْفِ |  |
| U2.L1 | الْمَخَارِجُ الْعَامَّةُ الْخَمْسَةُ |  |
| U2.L2 | مَخْرَجُ الْجَوْفِ |  |
| U2.L3 | مَخَارِجُ الْحَلْقِ |  |
| U2.L4 | مَخَارِجُ اللِّسَانِ |  |
| U2.L5 | مَخْرَجُ الشَّفَتَيْنِ |  |
| U2.L6 | مَخْرَجُ الْخَيْشُومِ |  |
| U3.L1 | الصِّفَاتُ ذَاتُ الضِّدِّ |  |
| U3.L2 | الْهَمْسُ وَالْجَهْرُ |  |
| U3.L3 | الشِّدَّةُ وَالْبَيْنِيَّةُ وَالرَّخَاوَةُ |  |
| U3.L4 | الِاسْتِعْلَاءُ وَالِاسْتِفَالُ |  |
| U3.L5 | الإِطْبَاقُ وَالِانْفِتَاحُ |  |
| U3.L6 | الإِذْلَاقُ وَالإِصْمَاتُ |  |
| U3.L7 | الصِّفَاتُ الَّتِي لَا ضِدَّ لَهَا |  |
| U3.L8 | الصَّفِيرُ وَالْقَلْقَلَةُ وَاللِّينُ |  |
| U3.L9 | الِانْحِرَافُ وَالتَّكْرِيرُ وَالتَّفَشِّي وَالِاسْتِطَالَةُ |  |
| U3.L10 | الْغُنَّةُ |  |
| U4.L1 | أَخْطَاءُ نُطْقِ الْحُرُوفِ |  |
| U5.L1 | النُّونُ وَالْمِيمُ الْمُشَدَّدَتَانِ |  |
| U5.L2 | أَحْكَامُ النُّونِ السَّاكِنَةِ وَالتَّنْوِينِ |  |
| U5.L3 | الإِظْهَارُ الْحَلْقِيُّ |  |
| U5.L4 | الإِدْغَامُ بِغُنَّةٍ |  |
| U5.L5 | الإِدْغَامُ بِغَيْرِ غُنَّةٍ |  |
| U5.L6 | الإِقْلَابُ | **complete** |
| U5.L7 | الإِخْفَاءُ الْحَقِيقِيُّ |  |
| U5.L8 | أَحْكَامُ الْمِيمِ السَّاكِنَةِ |  |
| U5.L9 | الإِخْفَاءُ الشَّفَوِيُّ |  |
| U5.L10 | الإِدْغَامُ الشَّفَوِيُّ |  |
| U5.L11 | الإِظْهَارُ الشَّفَوِيُّ |  |
| U5.L12 | الْحَرْفَانِ الْمُلْتَقِيَانِ |  |
| U6.L1 | الْمَدُّ الطَّبِيعِيُّ | early tests in an older style (see `docs/design-assets/lesson-style/`) |
| U6.L2 | الْمَدُّ الْمُتَّصِلُ |  |
| U6.L3 | الْمَدُّ الْمُنْفَصِلُ |  |
| U6.L4 | الْمَدُّ الْعَارِضُ لِلسُّكُونِ |  |
| U6.L5 | الْمَدُّ اللَّازِمُ |  |
| U6.L6 | مَدُّ الْبَدَلِ |  |
| U6.L7 | مَدُّ اللِّينِ |  |
| U6.L8 | مَدُّ الصِّلَةِ |  |
| U6.L9 | مَدُّ الْعِوَضِ |  |
| U7.L1 | إِتْمَامُ الْحَرَكَاتِ |  |
| U7.L2 | السَّاكِنَانِ الْمُلْتَقِيَانِ فِي كَلِمَةٍ |  |
| U7.L3 | السَّاكِنَانِ الْمُلْتَقِيَانِ فِي كَلِمَتَيْنِ |  |
| U8.L1 | تَسْهِيلُ الْهَمْزَةِ |  |
| U8.L2 | الإِمَالَةُ |  |
| U8.L3 | النَّبْرُ فِي تِلَاوَةِ الْقُرْآنِ |  |
| U8.L4 | كَلِمَاتٌ لَهَا وَضْعٌ خَاصٌّ فِي رِوَايَةِ حَفْصٍ |  |
| U9.L1 | الْوَقْفُ: تَعْرِيفُهُ وَأَنْوَاعُهُ |  |
| U9.L2 | عَلَامَاتُ الْوَقْفِ فِي الْمُصْحَفِ |  |
| U9.L3 | الِابْتِدَاءُ |  |
| U9.L4 | الرَّوْمُ وَالإِشْمَامُ |  |
| U10.L1 | الأَلِفَاتُ السَّبْعَةُ |  |
| U10.L2 | هَمْزَةُ الْوَصْلِ |  |
| U10.L3 | هَمْزَةُ الْقَطْعِ |  |
| U11.L1 | مَرَاحِلُ تَطَوُّرِ كِتَابَةِ الْمُصْحَفِ وَضَبْطِهِ |  |
| U11.L2 | الْفَرْقُ بَيْنَ الرَّسْمِ الْعُثْمَانِيِّ وَالإِمْلَائِيِّ |  |
| U12.L1 | تَعْرِيفُ حِفْظِ الْقُرْآنِ الْكَرِيمِ |  |
| U12.L2 | أَدَوَاتُ حِفْظِ الْقُرْآنِ الْكَرِيمِ |  |
| U12.L3 | أَرْكَانُ حِفْظِ الْقُرْآنِ الْكَرِيمِ |  |
| U12.L4 | الأُمُورُ الْمُعِينَةُ عَلَى الْحِفْظِ |  |
