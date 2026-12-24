# Making all the lessons with several agents

65 lessons are left (U5.L6 is done). One **coordinating session** and **6 worker sessions at a time**.

## Why 6 and not 10
- A lesson costs about the same with 6 or 10 workers, but 10 use up the plan's limits faster, and if they all stop halfway nothing is finished.
- A mistake in the method is repeated by every worker: with 6 there is less to do again.
- The voice service has a daily limit, and the owner has to look at every lesson: 6 at a time can really be reviewed.
- After a wave that went well, the owner may raise the number.

## Each worker needs its own machine
Rendering 4 minutes takes about 40 minutes with all 4 cores. So workers are **separate cloud sessions** (tool `create_session`: this repository,
`source_revision` = `lessons`, same environment, so that `GEMINI_API_KEY` is there), **not** helpers inside one machine. If `create_session` is not available, say so to the owner and stop:
do not run 6 renders on one machine.

## Phase 0: the coordinator alone
1. Read `README.md`, `STORY-RULES.md`, `SIGNS.md`, this file, `U5.L6-al-iqlab/B-flat/NOTES.md`; watch stills of U5.L6.
2. Make the shared engine: take out of `U5.L6-al-iqlab/B-flat/` what is not of that lesson (letters that change, places, focus, verse with its line, quizzes, summary, closing, checks) into `lessons/engine/`, with a short guide and a small example lesson. Leave the U5.L6 folder untouched. Proof: the engine gives the same pictures as U5.L6 on some frames of each part.
3. Check that voice, `align.py` (downloads its model the first time) and recitation download work.
4. Push to `lessons`. Only then start the workers.

## Phase 1: a wave of 6, up to the pictures
Wave 1: **U5.L1, U5.L2, U5.L3, U5.L4, U5.L5, U5.L7** (city, garden, lake, sea and hall are already drawn). **From 2026-12-23 the order is the order of the course** (owner: start from the first lesson, to upload in order): introduction (`U0.L0-intro/PLAN.md`), U0.L1-U0.L5, then unit 5 (owner, 2026-12-24: the short path of the app needs it), then U1 and so on. Wave 1 (U5) is finished first, as it is already started.

Each worker, on its branch `lesson/<code>-<slug>` made from `lessons`, only inside `lessons/<code>-<slug>/`:
1. Check the script against the book (`curriculum/sources/`) and quran.com. Correct slips of writing; a doubt about a rule goes to the owner, never decided alone. No «!».
2. Write in `NOTES.md` what `STORY-RULES.md` asks for, and why this lesson does not look like its neighbours.
3. Stills of the whole story (8-12), with the real texts. Push, then report to the coordinator. **No voice for the whole lesson and no video yet.**

The coordinator compares the 6 stories (are two too similar? are the signs the same?), then shows them to the owner on **one page**, one section for each lesson: rule, action, picture to remember, stills, doubts. The owner says yes or what to change, lesson by lesson.

New images: only the coordinator makes them, with Codex (one login of the owner for all), 2-3 samples first, then the owner's yes; it puts them in `lessons/engine/img/` and the workers take them from there.

## Phase 2: the videos of the approved lessons
Voice, word times, animation, checks (`README.md`), video sent **as a file** by the worker to the owner; the coordinator gives the owner the list with links to the sessions.
**mp4 of new lessons are not put in git**: 65 videos would be about 3 GB in a public repository that is already 2.3 GB. The place to keep them is still to be decided with the owner.
If the voice service says the daily limit is reached: stop, write where you are, go on the next day.

Open questions of all the lessons, one page for the owner: claude.ai artifact SoWhWf4R6CHqNA6N5xn57h, answers in its db `choices/all` (`<lesson>-<n>`: index of the option, 0 = advised), made with `tools/choices-page/`. Workers send their questions to the coordinator, who puts them there; they do not ask the owner in their own chat.

Answers of the owner (2026-12-23, all 17): the advised ones, except: **U5.L4** keeps 68:1 with al-Husary and says that he stops there; U5.L4 is **not** shortened; **U5.L5** 18:2 fades out right after «لَّدُنۡهُ» (exception to the rule of the end of the phrase, for this verse only); the difference between the two voice models is heard: **every lesson uses one voice model only (pro)**.
Pieces to make with pro: L3 6, L5 9, L7 10, L4 10 (new sentence of step 13 approved by the owner 2026-12-23), L1 11, L2 16 (50 a day for the whole key).

### Phase 2, step by step (wave 1)
**The owner only gets whole videos, 25 frames a second, with all the sound** (voice, al-Husary, place and animation sounds). The light silent preview (10 frames a second) looks jerky and is for the workers and the coordinator only (owner, 2026-12-23).
**The voice does not hold up the work** (owner, 2026-12-23): steps 2-4 are done first on estimated times (real ones where the voice is there), with a silent preview in place of the final render. The voice comes later, in the turns given by the coordinator (50 requests a day for the whole key); then real times, a check of what moved, the final render. All moments must hang on words (`at(step, word)`), never on fixed seconds, so that the lesson follows the voice by itself.
1. Apply the owner's answers to script and lesson; voice; `align.py`; recitation; real word times in place of the estimates.
2. Look at the **movement**: strips of frames (8 a second) of every change of the letter, every route of the camera, every verse; `check_gaps.py` on the whole lesson at .5 s.
3. Render in the background, assemble, then the checks of `README.md`.
4. Push code, `audio/`, `align.json`, `quiz.json`, `NOTES.md` and `review/` (contact sheets, one frame a second, JPEG, under 3 MB in all). Never the mp4. Tell the coordinator.
   With them the YouTube cover and texts (`cover.jpg`, `youtube.md`; `LEARNED.md`, last section).
5. The coordinator looks at `review/`; after its yes the worker sends the mp4 as a file in its own session.

## Rules for everybody
- Workers do not edit `README.md`, `SIGNS.md`, `DECISIONS.md`, `BACKLOG.md` or the engine: they write proposals in their `NOTES.md`. Only the coordinator changes shared files and merges approved lessons into `lessons`.
- Push after every step: machines are deleted when idle.
- Never invented or changed Qur'an text; recitation from al-Husary (`https://everyayah.com/data/Husary_128kbps/<sura 3 digits><aya 3 digits>.mp3`).
- No critic without the owner's yes. No pull request. Talk to the owner in Italian.
- The next wave starts only after the owner has seen the videos of the one before.

## Wave 1: starting ideas, so that the six do not look alike (coordinator, 2026-12-23)
A starting point, not an order: a worker may find something better **inside its own field**, never take the object, the action or the answers of another. The reason goes in `NOTES.md`.

| Lesson | The rule as an action | Object (only here) | Main place, way | First ten seconds | Answers |
|---|---|---|---|---|---|
| U5.L1 doubled noon and meem | two equal letters, one still and one moving, fall together and become one; its sound rises and stays the longest | the **fountain**: two drops, one jet that does not fall | garden (main), hall, city | the moon parts in two and comes together again | drops of water |
| U5.L2 the four rules | the noon walks, meets a letter, and **that letter** decides which of four ways it takes; the tanween is a noon that is heard, not written | the **crossroads with four paths of light**; a noon seen only in the reflection of the water | city, lake (reflection), garden with the crossroads | the moon and its reflection: above no noon, below there is one | lanterns on posts along the paths |
| U5.L3 izhar | the noon comes out clear and whole, and the letter after it stays apart; little ghunna | **six lamps on three depths of arches** = the throat (deep, middle, near; two letters each) | hall (main), city | the moon comes out from behind the clouds | lamps |
| U5.L4 idgham with ghunna | the body of the noon enters the next letter and becomes one with it; its gold stays on the water | the **stream that flows into the lake**: two waters, one, with the golden threads still on it | garden, lake (main) | a drop of moon falls into the stream | lily leaves |
| U5.L5 idgham without ghunna | the noon goes in entirely, the door closes, no light comes out; the letter takes the shadda | the **gate of the old city** (one for the lam, one for the ra), dark after closing | city by night (main), hall | the moon becomes the light in a gateway | doors |
| U5.L7 ikhfa | the noon goes behind a screen: its body is not seen, its light comes through, and already has the shape of the next letter; wide light = heavy, thin light = light | the **mashrabiya** with fifteen openings | city, a house close up (main), garden | the moon seen through a carved window | small carved windows |

Neighbours must also *differ in meaning*: clear (U5.L3) = whole and apart; merged with ghunna (U5.L4) = one, gold remains; merged without (U5.L5) = one, no gold; turned (U5.L6) = another letter; hidden (U5.L7) = not seen, still shines.
**Names**: the rule is called «الإِقْلَابُ» in every lesson (owner), also where a draft says «الْقَلْبُ».

**Owner, again on 2026-12-23, while the wave was starting: the lessons must not be identical to each other; they are a continuation through colours and signs.** So `engine/proof/` and `engine/example/` are tests of the tool, never a story, a route or a composition to copy: a still that could belong to U5.L6 or to a neighbour (except moon, shaykh with verse, summary) is made again.

### What each worker hands over in phase 1, in `lessons/<code>-<slug>/`
- `script.json` (corrected), `lesson.py`, `align.json` (draft), `NOTES.md`: rule in one sentence, action, picture to remember, table heard / seen for every step, the four tests of `STORY-RULES.md` answered, why it does not look like its neighbours, corrections made to the script with the page of the book, doubts for the owner, proposed signs, images wished for.
- `story/01.jpg` ... (8-12 stills, 1280x720, quality 85, in the order of the lesson, texts still and complete, not in the middle of a change unless the change is the lesson) and `story/story.json`:
  `{"code", "title", "rule", "action", "object", "picture": "05.jpg", "stills": [{"file", "heard", "seen"}], "doubts": [...], "corrections": [...], "images": [...]}` with rule, action, seen, doubts in **Italian**, heard in Arabic.
- `check_gaps.py` run on the whole lesson, step 2 seconds or less: result in `NOTES.md`.

## State
| Wave | Lessons | State |
|---|---|---|
| 0 | shared engine `engine/` | done 2026-12-23: same pictures as U5.L6 on 32 frames; voice, word times, al-Husary and quran.com tried and working |
| 1 | U5.L1 U5.L2 U5.L3 U5.L4 U5.L5 U5.L7 | phase 1 done 2026-12-23: six stories reviewed by the coordinator and shown on one page (claude.ai artifact 75VHy7vqcjtvVDMDXHwpHz, answers in its db `answers/L1`…`L7`, made with `tools/story-page/`). **All six approved by the owner 2026-12-23**; questions left open = the advised answer (`tools/story-page/questions.py`). Phase 2 (videos) started the same evening |

Sessions of wave 1 (branch = `lesson/` + folder name):
| Lesson | Folder | Session |
|---|---|---|
| U5.L1 | `U5.L1-al-mushaddadatan` | `session_017kS8iUZPB2ETbpzYnQyBck` |
| U5.L2 | `U5.L2-ahkam-an-nun-as-sakina` | `session_017kS8iWugNaVDiZmwZ48RCG` |
| U5.L3 | `U5.L3-al-izhar` | `session_017kS8iXxbm9YwU4uXUF9ibq` |
| U5.L4 | `U5.L4-al-idgham-bi-ghunna` | `session_017kS8iXdDwUvRPRCbK99M6g` |
| U5.L5 | `U5.L5-al-idgham-bila-ghunna` | `session_017kS8iVjGmi3vSu3rwcuo7R` |
| U5.L7 | `U5.L7-al-ikhfa` | `session_017kS8iVGKndBQyxrCBhiB4y` |
