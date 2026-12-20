# Lesson opening by GPT-6.3-Astra (Codex CLI), 2026-12-20

The owner asked for a more creative opening than the grid animatic and for no ffmpeg `xfade` dissolves. The opening
was written by `gpt-6.3-astra` through Codex CLI (`codex exec -m gpt-6.3-astra -s workspace-write`) from `BRIEF.md`,
then corrected twice from frames rendered by this session (`FEEDBACK1.md`, `FEEDBACK2.md`): Astra cannot launch
Chromium inside the Codex sandbox, so the session renders and reviews the frames.

Result (`opening.html`, assets embedded, deterministic `draw(t)`, 20.2 s): mosque at night with parallax and motes →
push-in to the book on the rehal → match cut on the bright pages (0.28 s) → over-the-shoulder view → the isti'ādha
is written by light on the right page and read word by word → push-in to the page: «أَعُوذُ» morphs into «فَٱسْتَعِذْ»
and the other words settle into 16:98 → the other verses write in, 16:98 on the optical centre, read word by word.
Record with `node rec.js full 0 out.mp4` (server on port 8768 in this folder). Video not committed.
Known limit: the push-in into the book magnifies a low-resolution source (soft pixels around 4–4.5 s); a larger
generated book image would fix it.

## v4 (owner feedback 2026-12-20)
The push-in went into the book seen from the front and came out behind the reader's shoulder (the camera jumped to
the other side). Beat 1 now uses `mosque-behind.png` (Codex outpaint of the over-the-shoulder view: the same mosque
with the reader seen from behind) with one continuous push-in over his right shoulder and the match cut on the pages.
