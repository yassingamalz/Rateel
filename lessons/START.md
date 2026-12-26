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
- **CHANNEL STOP (owner, 2026-12-25): say it at the start of the next session, even if the owner asks for a video.** The channel is to be customised, and at the latest after lesson N. 10 the videos stop for it and for the Shorts; then Instagram / TikTok. List in `docs/flutter/BACKLOG.md`, «Channel stop».
- Look B (flat) with **painted objects** (Codex, `docs/CODEX.md`: a new container needs the owner's ChatGPT login). In the order of the course the owner confirms the objects of a lesson, then its video is made. The owner gets whole videos only. Confirmed video: on Drive (method in `LEARNED.md`), link in `STATUS.md`, with cover and texts for YouTube.
- **U0.L0** done (new voice 2026-12-25, public: https://youtu.be/7ppYjIcO1HI): video, cover (the standard for all), texts on Drive.
- **U0.L1** done (2026-12-24, confirmed by the owner): video 6:12 (new voice 2026-12-25, public: https://youtu.be/xiuM0MPxu5g), cover, texts on Drive. Its rules for every lesson are the last sections of `LEARNED.md` and section 4.
- **U0.L2** done (2026-12-24, confirmed by the owner): video 4:32 (new voice 2026-12-25, public: https://youtu.be/cM8k_A0juBA), cover, texts on Drive. First lesson with painted places and one camera without cuts: start from its `lesson.py` (class `Way`) and `scenes.py`; what was learned is in the last sections of `LEARNED.md`.
- **U0.L3** done (2026-12-24, video confirmed by the owner; new voice 2026-12-25): video 5:15, cover, texts on Drive; on YouTube, public since 2026-12-25. Technical model: `lesson.py`, `scenes.py` (balance, dial, letters that flow into another, doors and windows to go through). Next: U0.L4.
- **U0.L4** done (2026-12-25, video confirmed by the owner): 4:47, first lesson with the new voice; cover B and texts on Drive; on YouTube, public since 2026-12-25. Newest technical model: `lesson.py`, `scenes.py`, a different background for every place (`bed`, `L.PLACES`), checks `under.py`, `burst.py`, `quizfit.py`.
- **U0.L5** done (2026-12-25): 5:40, the basmala is a boat; first lesson with the difficult words explained; cover and texts on Drive; on YouTube, public since 2026-12-25 (owner's yes). Open: the 12 meanings to be seen by a teacher; the first comment to be pinned by the owner. Next: unit 5, recorded again.
- **U1.L1** (N. 06): 5:30, with what the abjad is and who the peoples are (owner), sentences, entrance (all the islands, then the small ones, `entry.py` `style="map"`), sign of the unit (constellation ض) and cover G1 confirmed on 2026-12-25; film approved by the owner the same day (**model for the next lessons**); on Drive, public on YouTube the same day (https://youtu.be/uzBqdXebl_o), first comment written. The names go in a video of their own, later (`U0.N-asma-wa-amakin/`, `BACKLOG.md`).
- **U1.L2** (N. 07) done (2026-12-25, approved by the owner; **second model of unit 1**): 5:42, first lesson with the moving painted head (`engine/organs.py`, `headpaint.py`, rules in `ORGANS.md`); entrance that goes on from the small islands already done (`entry.py`); on Drive; on YouTube private and **scheduled** for 2026-12-28 16:00 UTC (https://youtu.be/bBF-wg-2SmY); after that write its first comment.
- **U1.L3** (N. 08) done (2026-12-25, approved by the owner, «mi piace un sacco anche la chiusura»; **third model, and the model for the end of a unit**: `engine/unitend.py`): 5:35; cover B; on Drive; on YouTube private and **scheduled** for 2026-12-31 16:00 UTC (https://youtu.be/FCGZ_EKQ8aA); after that write its first comment. Unit 1 is finished.
- **U2.L1** (N. 09) done: video 5:39 confirmed by the owner on 2026-12-25, corrected and confirmed again on 2026-12-26 (**model of unit 2**); cover A (without the name of the unit); on Drive; on YouTube private and **scheduled** for 2027-01-04 16:00 UTC (https://youtu.be/F873JKeeMzQ); after that write its first comment.
- **U2.L2** (N. 10): done: video 5:56 approved by the owner on 2026-12-26 (**newest model of unit 2**); on Drive; on YouTube private and **scheduled** for 2027-01-07 16:00 UTC (https://youtu.be/14lvqjs-tvc); after that write its first comment.
- **U2.L3** (N. 11) done: video 6:14 and cover A approved by the owner on 2026-12-26 (**newest model of unit 2**); on Drive; on YouTube private, **scheduled** for 2027-01-11 16:00 UTC (https://youtu.be/U93G3FaMvFU); after that write its first comment.
- **U2.L4 part 1** (N. 12) done: video 6:52 and cover A approved by the owner on 2026-12-26 (**newest model of unit 2**); on Drive; on YouTube private, **scheduled** for 2027-01-14 16:00 UTC (https://youtu.be/_W-Z1d6LAZc); after that write its first comment.
- **Next: U2.L4 part 2**, prompt in `U2.L4b-makharij-al-lisan-2/PROMPT.md`. The CHANNEL STOP (`CHANNEL-STOP-PROMPT.md`) is still to be done: remind the owner at the start.
- **U5.L1 to U5.L5, U5.L7** paused (sessions in `AGENTS-PLAN.md`): they use objects drawn by code; list in the `NOTES.md` of each.

## To do before the next video is rendered
1. Engine: the paths on the islands are one continuous way (done with U0.L2); still to do: the check of the joints in `places.py` (`docs/flutter/BACKLOG.md`).
2. Entrance of unit 0 with the painted objects (`engine/img/u0fort.png`, `u0door.png`, `engine/unit.py`); its voice text (`U0.L0-intro/unit/U0.md`) is still to be confirmed.
3. (done with U0.L2, but for `_quieter`: copy it from the end of `U0.L2-ma-huwa-at-tajwid/lesson.py`) Shared now: `engine/recap.py` (closing), `tools/mark.sh` (small emblem, file under 50 MB), `tools/stops.py` (voice at the stops).
