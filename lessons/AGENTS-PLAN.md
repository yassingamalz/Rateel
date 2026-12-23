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
Wave 1: **U5.L1, U5.L2, U5.L3, U5.L4, U5.L5, U5.L7** (city, garden, lake, sea and hall are already drawn). Wave 2: U5.L8-U5.L12 and U6.L1. Then unit by unit, in the order the owner prefers.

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

## Rules for everybody
- Workers do not edit `README.md`, `SIGNS.md`, `DECISIONS.md`, `BACKLOG.md` or the engine: they write proposals in their `NOTES.md`. Only the coordinator changes shared files and merges approved lessons into `lessons`.
- Push after every step: machines are deleted when idle.
- Never invented or changed Qur'an text; recitation from al-Husary (`https://everyayah.com/data/Husary_128kbps/<sura 3 digits><aya 3 digits>.mp3`).
- No critic without the owner's yes. No pull request. Talk to the owner in Italian.
- The next wave starts only after the owner has seen the videos of the one before.

## State
| Wave | Lessons | State |
|---|---|---|
| 1 | U5.L1 U5.L2 U5.L3 U5.L4 U5.L5 U5.L7 | not started |
