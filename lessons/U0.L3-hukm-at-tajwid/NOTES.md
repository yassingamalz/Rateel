# U0.L3 «حُكْمُ التَّجْوِيدِ»: story (confirmed by the owner 2026-12-24)
Source: the book, chapter 2, pp. 40-50 (`curriculum/sources/02-ilm-al-tajwid.md`); steps and words: `curriculum/content/U0.L3.json`. The storyboard of 2026-12-21 (branch `lesson/U0.L3-hukm-at-tajwid`) is in the older style and is not used.

**In one sentence:** lahn is leaning away from what is right: a big lean changes the letter or the meaning, a small one only takes away from its perfection; how serious the small one is depends on who reads and where.
**As one physical action:** a balance. The true letter is in one pan, the letter as it is read in the other: right = level; clear mistake (jali) = the beam falls; hidden mistake (khafi) = a lean so small that only the needle shows it.
**Picture to remember:** the beam almost level and the needle a little out of its mark.
**Object of the lesson:** the balance (`engine/img/u0scale.png`, painted, already the object of this lesson on the island of unit 0). «الميل» (p. 40) and «الموازين» (p. 49) are the book's own words.

| Place | Steps | Heard → seen |
|---|---|---|
| map of the islands | opening | |
| quay at night, door of the house of weights | s01 | the title; the camera goes in through the door |
| house of weights | s02 | الميل: the empty beam leans, then comes back level |
| | s03 | jali: ث becomes س, «فكثّركم» becomes «فكسّركم»: the beam falls, coral |
| | s04-s06 | khafi: the beam seems level; the camera goes near and the needle is a little out; al-Husary, 2:49 and 2:54, and the needle stands on its mark |
| | s07 | quiz |
| | s08-s09 | the makhraj and the sifat that change the letter: ح/خ, س/ص, ط/ت: each time the beam falls |
| three arches | s10-s12 | the SAME needle, out by the same angle, in all three, all visible together; first talaqqi / ordinary recitation, then the second divides into skilled reader / ordinary reader; only the written ruling differs |
| stairway to the sea wall | s13-s14 | from letter to letter one may go up or down a step; inside one letter the light stays level; if it goes up and down inside, the letter breaks into pieces; the length is weighed by the measures of the imams |
| sea wall at dawn, open country, birds | s15-s16 | لحون العرب: the voice by nature, easy; closing, emblem |

False meanings to avoid: the balance weighs the LETTER, never the reader or his deeds (no two pans of good and evil, no fire); the ordinary reader gets no coral; the Qur'an is never on the pan as a thing to be judged; changing height between letters is allowed, so no coral there; no musical instrument is drawn; the wrong word is always marked as wrong and is put right at once, never recited.
New signs proposed: level beam = the letter is right; beam that falls = jali; needle out of its mark = khafi; step = height of the voice.
To correct in the script before the voice: every «!»; sukun at the stops; the wrong words («فكسّركم») are not Qur'an and are not shown in its lettering colour.

**From ChatGPT (2026-12-24), taken:** s02 the beam is put right by a deliberate act (an odd weight is taken off), it does not cure itself; jali = the letter changes identity, khafi = the letter stays whole (not only big and small lean); the needle is centred before al-Husary begins and never moves; both words of s09 are valid Qur'an: only ط and ت are compared, neither word is "wrong"; the needle is amber for khafi everywhere, the ruling is a caption; on the stairs the light goes up, down and level, all equally good; the sound breaks, never the written letter; the error of i'rab is named too.
**Done:** painted places (`tools/u0l3bg.list`), objects (`tools/u0l3.list`), `scenes.py`, `story.py` (frames), `sheet.py` (`story/tutto.jpg`). Questions page: https://claude.ai/artifact/QBAimeFRTSmEWKF5uR3bJ9 (slug bbad9dfd-40b6-4924-8923-522d53ece8fa, round `story`). Confirmed by the owner, every advised answer.

**Voice (2026-12-24):** Orus, whole takes; `voice.py` cleans all pieces the same way, takes s04, s14, s16 from second takes and puts the breath in the closing. `doubts.py` scores doubtful words, `../tools/stops.py` the stops. **Recitation:** al-Husary (Muallim), `verse.json`: 2:49 «سُوٓءَ ٱلۡعَذَابِ», 2:54 «أَنفُسَكُمۡ» (the second one, before his pause); checked with `cutcheck.py`.
**Video:** `lesson.py`, 5:14, one way without cuts. Render: `../tools/render.sh ~/lessons-venv/bin/python ../engine/run.py`, then `../tools/mark.sh`.

**Sent to the owner 2026-12-24** (5:14, 48 MB, 7843 frames, no jump, no silence, peak -2.3 dB). Page: round `video` first. **STOP: waits for the ok**, then covers and `youtube.md`.

**Confirmed by the owner 2026-12-24.** Drive «Rateel 03 - Hukm at-Tajwid» (video 48,451,718 bytes, cover, texts); YouTube private, https://youtu.be/bAHujsZN0Us. Cover A chosen by the owner (A, B, C in `story/cover-*.jpg`, page round `cover`). To change the cover on YouTube: new `cover.jpg`, set `cover` to false in `lessons/youtube.json`, `youtube.py upload` again (it does not upload the video twice); change it on Drive too.

**New voice 2026-12-25** (owner's request): whole take with `gemini-3.8-flash-tts`, five pieces said again (s10, s11, s12x, s14, s15), sounds under the voice (`E.DUCK`), words of the quizzes off their plates. 5:15, 7886 frames, 48,503,946 bytes; no silence, no burst, peak -1.9 dB, surroundings at least 20.8 dB under. YouTube private https://youtu.be/7ECdAH3BjUI; Drive: new video and texts, the old ones renamed «voce vecchia». Public since 2026-12-25 (owner's yes), the old video deleted.
