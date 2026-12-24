# Command for a new coordinator session (updated 2026-12-24)
Open a new cloud session on this repository, branch `lessons`, and paste:

```
Sei la sessione che coordina le lezioni video di Rateel. Lavora sul branch lessons e parlami in italiano.
Leggi lessons/START.md, lessons/LEARNED.md, lessons/README.md e lessons/STATUS.md, poi riparti dal primo punto aperto.
Ti autorizzo a fare push sul branch lessons e sui branch lesson/<codice>-<slug>.
Testo coranico solo da quran.com. Niente critic e niente pull request senza il mio ok.
```

**One lesson in its own chat: `LESSON-PROMPT.md`** (only the number changes).

## Where we are
- **Order (owner, 2026-12-24): U0.L1 to U0.L5, then unit 5 (N. 26 to 37), then U1 and the rest.** YouTube channel: سراج الأحاديث, @siraajalahadith (`LEARNED.md`, last sections).
- Look B (flat) with **painted objects** (Codex, `docs/CODEX.md`: a new container needs the owner's ChatGPT login). In the order of the course the owner confirms the objects of a lesson, then its video is made. The owner gets whole videos only. Confirmed video: on Drive (method in `LEARNED.md`), link in `STATUS.md`, with cover and texts for YouTube.
- **U0.L0** done: video, cover (the standard for all), texts on Drive.
- **U0.L1** done (2026-12-24, confirmed by the owner): video 5:57, cover, texts on Drive. Its rules for every lesson are the last sections of `LEARNED.md` and section 4.
- **U0.L2** done (2026-12-24, confirmed by the owner): video 4:39, cover, texts on Drive. First lesson with painted places and one camera without cuts: start from its `lesson.py` (class `Way`) and `scenes.py`; what was learned is in the last sections of `LEARNED.md`.
- **U0.L2**: story and objects ready (`U0.L2-ma-huwa-at-tajwid/NOTES.md`, `story/all.jpg`, `engine/img/l2_all.jpg`); the owner has to confirm. Its session is not open yet: ask first (it would be the eighth). Not on the old branch `lesson/U0.L2-ma-huwa-at-tajwid`: another name.
- **U5.L1 to U5.L5, U5.L7** paused (sessions in `AGENTS-PLAN.md`): they use objects drawn by code; list in the `NOTES.md` of each.

## To do before the next video is rendered
1. Engine: the paths on the islands as one continuous way, with the check of the joints (`LEARNED.md`, `docs/flutter/BACKLOG.md`).
2. Entrance of unit 0 with the painted objects (`engine/img/u0fort.png`, `u0door.png`, `engine/unit.py`); its voice text (`U0.L0-intro/unit/U0.md`) is still to be confirmed.
3. Engine: take from `U0.L1-al-quran/` what now holds for every lesson: `recap.py` (closing with objects and emblem), `mark.sh` (small emblem), `_quieter` (end of `lesson.py`), `stops.py` (voice at the stops). Until then every lesson copies them.
