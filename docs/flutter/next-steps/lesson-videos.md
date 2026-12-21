# Next steps: lesson videos (RESUMED 2026-12-21: style decided, the team prepares lessons)

**2026-12-21:** the lesson style is decided: read `docs/design/LESSON-STYLE.md` (branch `lesson-style`) before any lesson
work. The U0.L4 prototype (1:30) is the reference; its sources are in `docs/design-assets/lesson-style/`.
**2026-12-21 (later):** owner chose a real animated **anime** (see the note at the top of LESSON-STYLE). Storyboards v2 (anime episodes) at `storyboard-anime/`. Earlier: storyboards of **U0.L2 and U0.L3** ready, waiting for the owner's yes: page
https://claude.ai/artifact/7Xh4SB99SBHQbVQXNY2ivb, files `storyboard-u0l2/` / `storyboard-u0l3/` on branches `lesson/U0.L2-ma-huwa-at-tajwid`
and `lesson/U0.L3-hukm-at-tajwid`.
Next:
1. Pick the next lesson with the owner; storyboard it (one concrete scene per teaching step + the morph to the next),
   owner's yes before production.
2. Backgrounds with Codex (samples first), scenes as deterministic HTML pages, bridges, assembly (LESSON-STYLE §8).
3. Real recitation (al-Ḥuṣarī or the teacher) for Quran text; the explanation voice is still open.
4. Open questions in LESSON-STYLE §11.

**Older notes below are from before the style decision** (the 10.1 v4 morph style and the 66 draft videos are superseded
by LESSON-STYLE where they conflict).

**2026-12-19:** U0.L4 rendered with Codex backgrounds (engine field `bg`) and a prototype of text inside the scene: the
owner was not convinced. Do not resume this stream unless the owner asks. Images: `docs/CODEX.md`.


**State 2026-12-01:** style 10.1 v4 «morph» approved (r7); voice **Orus**, sometimes Algenib (r8). Branch
`ccr-8113d18b-mk2r5u` (another session): `lessons-video/` with the spec, the engine, **66 lesson scripts (JSON, from the book)
and 66 draft videos** (free voice Hamed, 2–4 min, chapter files in YouTube format), **1.1 GB of mp4 committed**. Markdown drafts
10.2–10.4 on `lesson/10-2-meem-sakina`. Nobody has reviewed the 66 yet. Questions are on the decision page round 9.

1. Owner watches a sample (5–6), notes for the engine; then a video review page for the owner and the teacher.
2. One script source: the 66 JSON (port the extra parts of the Markdown drafts: muṣḥaf marks, mistakes cards).
3. mp4 out of git (keep scripts, engine, chapters; videos are rebuilt); PR of the branch without the mp4.
4. Voice Orus only on approved scripts (Gemini key as an environment secret, daily quota).
5. Hosting: unlisted YouTube proposed; chapters = the 07 sections (`sections: [{start, end}]` in the lesson data).
6. Wire into the app: needs the **single curriculum map** (app courses / units ↔ curriculum U0–U12, 66 topics).
7. Higgsfield only for stories and a few organic lesson shots, when its kit is green.
