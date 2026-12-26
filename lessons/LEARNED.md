# What we have learned (all the chats together)

One place for what the owner decided and what the sessions found out, whichever chat it was said in. **Read it before working on a lesson.**
Who keeps it: the coordinator, on the branch `lessons`, in the same commit as the work. Every lesson session writes its findings in its own `NOTES.md` and sends the
coordinator a message; what holds for more than one lesson comes here. Story rules: `STORY-RULES.md`. Signs: `SIGNS.md`. Decisions with date: `docs/flutter/DECISIONS.md`.

## 1. What the owner wants (said by the owner)
| Subject | Decision | From |
|---|---|---|
| Order | intro, then U0.L1, then the others as in the plan; what has been started is finished too | 23 Dec |
| The book | it is our strong point: every lesson is checked against its chapter (`curriculum/sources/`) | 23 Dec |
| What the owner receives | whole videos only, 25 frames a second, with all the sound; stills for the story before | 23 Dec |
| Lessons | never the same as each other: the same colours, signs, moon and shaykh, a different action, object and way | 22 Dec |
| Letters and writing | always flat, never 3D, in the colours of the place | 23 Dec |
| Faces, organs | must be right, not only pretty (the head of U5.L1 was drawn again) | 23 Dec |
| Map of islands | the units are islands; camera from above, about 60 degrees; at the start of **every** lesson the light arrives on the island of its unit, then its small islands, and one goes in: about 8 s, `engine/entry.py` (25 Dec; before: 3-4 s of map) | 23 and 25 Dec |
| Fish, clouds | in the view from above fish jump out of the water; the clouds of an island let go gently when it opens | 24 Dec, intro |
| Something alive | on every island a small movement, on the word that is said | 24 Dec, intro |
| Logo | the real one of the app (`app_flutter/assets/ui/splash/emblem.webp`) | 24 Dec, intro |
| Things that change | they really flow into the new thing (`U0.L0-intro/morph.py`); never vanish and come back | 24 Dec, intro |
| Voice | **Orus of `gemini-3.8-flash-tts`, the style in its own field, for the whole channel** (chosen by the owner among three samples; it takes the place of `gemini-2.5-pro-preview-tts` of 24 Dec); one timbre in a lesson; what is heard and what is shown go together | 25 Dec |
| **Recitation** | **only the words that are needed**, beginning at the very first letter of the first word shown, never inside a word; words that come before are not added only to reach the beginning of the aya (intro: only «وَرَتِّلِ ٱلۡقُرۡءَانَ تَرۡتِيلًا»); 1-2 s of quiet nature before it | 24 Dec, intro |
| Recitation, end | goes on to a real pause of the reciter; the words on screen do not change (exception decided for 18:2 in U5.L5) | 23 Dec |
| Sounds | few bells and soft; birds are heard; nature first; **the voice is never lost under them, and they change from place to place** (section 4) | 24 Dec, intro; 25 Dec |
| **Difficult words** | **every word that is a little hard is explained by the voice, in simple Arabic, right where it is first heard** («وَمُخَيَّرْ، أَيْ: لَكَ أَنْ تَقُولَهَا، وَلَكَ أَنْ تَتْرُكَهَا»); how: section 5b | 25 Dec, U0.L5 |
| Examples | one right after each rule, recited by al-Husary | 24 Dec, U5.L2 |
| Tanwin | always with its three signs | 24 Dec, U5.L2 |
| Ikhfa in the introduction of the rules | «باقي الحروف», not "fifteen letters" | 24 Dec, U5.L2 |
| Sign of the izhar | the two letters light up **and** each has its own short stroke, separate; no flames | 24 Dec, U5.L3 |
| History | concrete: who, where, when, on the real map (`U0.L1-al-quran/land.py`), with its source; what is disputed is not said | 24 Dec, U0.L1 |
| Moon reflected in the water, cut by the ripples | liked, stays in the intro | 24 Dec, intro |
| End of the intro | on «hayya nabda'» the traveller goes up the path, on «bismillah» the door opens and he goes in | 24 Dec, intro |
| Holy persons | nobody is drawn or stood for: light, empty roads, camels without rider | standing |
| Arabic | no «!»; Qur'an text only from quran.com; «الإِقْلَابُ», never «القلب» | standing |

## 2. Recitation: how to cut it
- Best: a short whole aya, or a phrase after a real pause of the reciter. If the phrase wanted is inside a breath, cut exactly at its first letter, read on the spectrogram (in the intro the و begins at 2.03 s, where the ه of «عليه» ends), fade in .04 s, and transcribe the cut alone. Do not add the words before it: the owner refused that (24 Dec, intro).
- Whisper alone is wrong by up to .8 s on recitation. Take the word limits from the energy of the sound (steps of .05 s), then **transcribe the cut alone**: in the intro the old cut gave «تل القرآن» instead of «ورتل القرآن», and nobody had checked.
- A doubled letter has a silence inside the word (the ت of «رَتِّلِ»: .35 s): that silence is not the limit of a word.
- An example in which he does not stop: look for another aya with the same words and a real pause (U5.L2: 5:43 in place of 2:27).
- Check the **end** too: it goes on until the sound is about 30 dB under its loudest; whisper closes the last word too early (U5.L7: .3 s of the final ta of 81:2 were missing).
- Choosing an example: look first for a **short aya** that holds the rule (it is recited and shown whole, and the rule of the beginning is kept by itself), and first of all in the book (U5.L3, U5.L7).
- The limits of a ghunna are read on the spectrogram: in the doubled noon and meem the harmonics stay straight and even and the band of the vowel goes out; whisper does not give them (U5.L1).
- To find an example: search the two words in the whole text of quran.com, keep the places with a pause sign or the end of the aya within a few words, then measure the pause on the file (1 minute; 19 places for «مِنۢ بَعۡدِ»). The pause sign is not enough: al-Husary does not always stop there; the energy decides (U5.L2).
- Whisper completes well-known ayat by heart: its text alone does not prove that the beginning is whole; there must also be **silence before the cut** (U5.L2).
- A recited word rises 12 px when it is lit: a verse near the top needs that margin (U5.L2).
- A short silence can be **inside** a word: in «بَأۡسٗا» hamza and sin are .37 s almost mute and look like a pause on the energy; the spectrogram shows the breath of the sin. Whisper may still write the whole word when its beginning is cut: energy, spectrogram and transcription together (U5.L5).
- The same at the **end**: .2-.35 s of silence can be the closing of a letter (ط ق ت ب), not a pause. Transcribe the cut alone and compare it with the words written on the screen (U5.L4: 68:1 stopped inside «يَسۡطُرُونَ»).
- Transcribe the cut as it will be heard, with its fade and a little silence before: a dry cut makes whisper add a letter («لأن»). It cannot write the meem of an iqlab («بُورِكَ» after «أَنۢ»): there the ear decides (U5.L2).

## 3. Voice (Google)
- **Rule of the owner, 2026-12-25, for the whole channel:** Orus, `gemini-3.8-flash-tts`, called at `v1beta/interactions` with the style in `annotations` (`speech_metadata`): «calm, warm teacher of the Quran; clear, reverent, medium-slow pace», word for word the same in every lesson. In `text` only the words to say, `<long pause>` alone on a line between the pieces. All of it is in `tools/tts_whole.py` (the default) and `tts.py`.
- `tools/tts_whole.py script.json`: the whole lesson in 1 request (U0.L4: 18 pieces, 176 s, 27 seconds of waiting; every piece cut right, the pauses are 0.8-1.2 s). Cleaning of the whole take before the cut: `afftdn=nr=8:nf=-45`, then `loudnorm=I=-17:TP=-1.5`.
- The old note "3.8 reads the instruction aloud" came from the style written inside the text: never put it there.
- Its daily limit is not known: at an error 429 stop and tell the owner which limit the message names. (2.5 pro had 50 requests a day for the whole key, open again at 08:00 UTC.)
- **A recording can end with a burst of noise, like a television switched off** (heard by the owner at the end of U0.L4: .15 s after the last word, already in the file from Google). `tts_whole.py` now takes it away by itself; `tools/burst.py` looks for it in every piece: run it on every voice, and on the last seconds of the finished video.
  **RULE (owner, 2026-12-25: «per regola generale… un controllo alla fine del video, sembra una cosa che fa Gemini»):** it came again in U0.L5, whose voice was recorded before the tool existed; whisper, `stops.py` and the level did not show it. `mark.sh` now runs the check on `out/full.mp4` and makes no final file if it finds one. Without a new render: `burst.py fix audio/<last piece>.wav` (same length), `run.py assemble`, `mark.sh`.
- The three public videos (U0.L0, U0.L1, U0.L2) keep their voice. Lessons recorded but not published are recorded again **after the owner's yes to the first whole lesson** (U0.L4; **yes given on 2026-12-25**: «la voce mi piace un sacco»): new voice = new times, so `align.json`, the movements tied to the words and all the checks again.
- `voicecheck.py` of U0.L4: pitch, level, brightness and speed of every piece, to see that the voice stays the same; `voicecheck.py hear s05` hears one piece alone (whisper on the whole take skipped «سؤال» and «وهي», which are there).
- There is also a monthly cap on the money, which only the owner can raise. The message 429 says which of the two it is.
- 3.1 flash: sometimes refuses an ordinary lesson (SAFETY), and its د is heard as ض. Not used.
- **A finished lesson with a new voice (U0.L0-L3, 2026-12-25):** `tts_whole.py` → every piece heard ALONE (whisper on the whole take skips first words such as «سؤال» or «وما», so their times are missing) → `tools/voice_finish.py heard.json <closing step>` (words of the script at the seconds heard, breath in the closing; DOUBT = listen or score) → doubtful pieces said again two or three times, the best one kept → `stops.py`, `burst.py`, `voicecheck.py` of U0.L4 → `run.py text`, stills of every step, render. The movements follow the words by themselves.
- After every voice: each piece transcribed alone and compared with the text; light cleaning, the same for all (see above).
- Whisper writes sometimes «ض» in «إدغام» also with the pro voice, and changes its answer with the length of the audio: a weak sign, not enough to refuse a voice; the ear of the owner decides (U5.L5).
- `faster_whisper` wants the sound as an array (decoded with ffmpeg), not the path of the file.
- `align.py` can skip words that are repeated: compare the number of words with the text; transcribing that piece alone finds them (U5.L1).

## 4. Sounds
- `engine/audio/birds.wav` (45 s, loops) and `bird.wav`: National Park Service, Yellowstone sound library, public domain ("credit the National Park Service where appropriate"), cleaned.
- **The surroundings stay well under the voice** (owner, 2026-12-24, after U0.L1; for every lesson): the narrator was hard to hear at times. Measured there: water, night, birds and wind about 16 dB under the voice, too near. Now **about 22 dB under, never less than 20**: everything that is not voice at half (-6 dB); kept, not removed. The bell of the right answer, which rings when nobody speaks, stays as it was. Until `kit.finish` does it for all, a lesson ends its `setup` with `return _quieter(L)` (copy it from the end of `U0.L1-al-quran/lesson.py`). Only the sound is made again (`assemble`), never the pictures.
- **RULE of the owner, 2026-12-25: the narrator is never lost under the background** («la voce narrativa non viene persa con il sottofondo, occhio su quello»). Measured in every lesson before the video is sent: `tools/under.py` from the lesson's folder; the background stays at least 20 dB under the voice wherever somebody speaks, about 28 is good; under al-Husary almost silence.
- **RULE of the owner, 2026-12-25: the backgrounds change a little from place to place** («non sempre con la stessa cosa, visto che abbiamo ambienti diversi»). Every place has the sounds that belong to it (outside: wind and dry grass; court: crickets; pavilion: almost only air; garden: far birds; sea: water; dawn: water and birds), two neighbouring places never the same ones, and a lesson does not copy the beds of the one before. They cross for about half a second. Sample: `bed(...)` and `L.PLACES` in `U0.L4-at-taawwudh/lesson.py` (`Way.stops = []` switches off the common beds of the engine); `under.py` lists the beds of each place and says when two are the same.
- **How the rule is kept without killing the nature sounds (2026-12-25):** `E.DUCK = 6. .. 12.` (dB) in the lesson: `core.assemble` lowers everything that is not voice, softly, while somebody speaks or recites, and gives it back in the pauses. `tools/under.py` measures it as in the video. U0.L0-L3: middle 28-32 dB under the voice, never less than 20 (before: the intro 10, the others 23 with points at 13).
- `kit.finish` puts night, birds and water, and thins the bells. Changing sounds does **not** need the pictures again: only `assemble`.
- Beds that follow each other must overlap by about .1 s, or a hole is heard.
- `silencedetect` wants `d=0.5`: with `.5` it stops with an error that, if the output is filtered, looks like "no silence". The same for `afade=d=`.
- **Sounds of things** (owner, 24 Dec, intro): what happens is also heard, softly, under the voice: steps on the stones, clouds that go, pen, door, water, wind. Ready in `engine/audio/sfx/` (list in its README): `L.AU.append((t, "audio/sfx/quill.wav", "0.45", None))`. On the very moment of the movement; no bells.

- **An object that matters is painted, not drawn with shapes by code** (owner, 24 Dec: "sembrano troppo banali"): Codex with a frame of the film as reference, one object for each picture, on magenta; what must move is asked in separate parts (stand, beam, pan); then `tools/key.py`. Code draws sea, stones, light, texts and every movement.

## 5. Text on screen
- Font `hafs.woff2` wants the spelling of `quran.py screen`; other spellings draw a small meem or a rosette. It has no Arabic comma and no plain digits: `<q>،</q>`, `<q>٣</q>`.
- A sentence is drawn whole, on one baseline, and its words are lit one by one. To know which ink belongs to which word: draw every word in a colour of its own (`U0.L0-intro/film.py`, `WS`).
- Nothing near a word may look like a sign: stars, petals, white lights are kept away. Rings of water too.
- A white figure on a bright light is lost: make the light amber.
- A letter that passes behind a thing slides whole and the thing is drawn again over it; a morph would say that it became another letter (U5.L7).
- An arc between two joined letters goes from edge to edge, not from centre to centre: it would be a V (U5.L7).
- A sign goes out when the voice says «إلا» (the exception), or it stays lit on the wrong letter (U5.L7).
- `Track` with a source track: if the source is changing at that second the old text flashes back; an empty source stops the program, and inside a `Pool` it hangs without an error: check all the keys at the start (U5.L7).
- A sign under the letters should not be an object (flames, drops): the owner finds them not suited (U5.L3).
- What enters from outside must really start outside the screen: the Mushaf came up from a point already visible and jumped (U5.L3).
- Letters that join: first bring one onto the other, then change them; changed from far away they stretch and cross (U5.L1).
- Texts and drawings that do not belong to the place leave **before** the camera moves, or the trees pass in front of them; `check_gaps` does not see it (U5.L1).
- `L.quiet` at .4-.5 is seen as a dark box: .2-.32 and wider (U5.L1).
- If the words on screen change, `run.py text` again before stills and `check_gaps` (U5.L5).
- Tanwin with three signs also in the staggered form of idgham and ikhfa «ـٗ ـٖ ـٞ»; the kasra goes under the line: leave room for the writing below (U5.L5).
- `Track`: a text that gives its place to one born from another track must first go out (key `None`), or it vanishes in one frame; `check_gaps` does not see it, comparing each frame with the one before does (U5.L4).
- The reciter of a hall with a fixed position appears together with the one of the place before: use `L.spot("hall", ...)`; clouds pass behind pictures because `calm()` knows only texts; roads on a map stop outside the towns, or they cross the names (U0.L1).

## 5b. Difficult words (rule of the owner, 2026-12-25, for the whole channel)
«Quando si utilizza una parola difficile un po' da capire, si deve spiegare anche il significato di quella parola […] a voce magari».
- Before the voice is recorded, read the text as a child or a beginner would and list the hard words: terms of the tajwid (قطع، وصل، وجه), words of the book (مخيّر، تتعيّن، يوهم، المنقضية), grammar (ضمير).
- The voice says the meaning in few simple words **right after the sentence** where the word is first heard: «وَ…، أَيْ: …». Not a list at the beginning. One meaning for each word, once in the lesson; a word already explained in an earlier lesson is recalled in two or three words.
- While it is said, the word and its meaning are also written together, small («مُخَيَّرٌ» in gold, the meaning in cream): who watches without sound understands too.
- The meaning is the one the word has **there**; it adds no rule that is not in the book. A meaning of a word of the Qur'an is tafsir: only from a named source, and the owner is asked.
- The list of the words explained stays in the lesson's `NOTES.md`.

## 6. Checks before the owner sees a video
Number of frames; no jump between two frames (compare each with the one before: things that appear in one frame are flashes); no silence; peak under -1.5 dB; one frame a second looked at; `check_gaps.py` every .5 s; every camera move in strips.

## 7. Limits of the engine still open
In `docs/flutter/BACKLOG.md`. New places drawn by the lessons and worth taking into the engine: threads along any line (U5.L4 `threads`, U5.L1 `fountain.threads`), a letter that is carried (U5.L1 `Mov`), an item fixed to a place (U5.L5 `On`), ink that flows (`morph.py`), the real map (`land.py`), scenery behind the shaykh (every lesson wraps `world.background`).

## 8. Working with several sessions
- One lesson, one session, one branch `lesson/<code>-<slug>`, one folder; only the coordinator touches the common folders. Because of that all branches merge without conflicts: **the coordinator merges them into `lessons` often**, not only at the end.
- The owner talks in any of the chats: corrections given there reach the coordinator by message and are written here.
- Videos are never in git; `lessons/U5.L6-al-iqlab/video/` is the only exception.
- `python -m py_compile lesson.py` before any parallel job: with a syntax error the `Pool` starts again without end (U5.L2).
- ffmpeg in scripts always with `-nostdin -y`, or it stops waiting for an answer (U5.L4).
- Long commands: in the background, in parts, never a waiting loop that looks for its own name. Push after every step: the machine is temporary.

## The painted map (2026-12-24)
- `engine/painted.py` (`Painted`, same use as `islands.Map`): every object of the thirteen islands is painted (Codex, `tools/intro.list`, `intro2.list`), the code only moves and lights them. The owner: "molto più buoni rispetto a quelli vecchi".
- **Places are checked, not guessed:** `tools/places.py` reads the feet of every thing on every island and lists what stands on the path, out of the lawn, or on another thing. Run it after every change, then look at each island alone (`art.py 100 .. 112`). It found 32 wrong places on the first storyboard. The few lines left are meant: the path ends at the door of the mosque and of the town, goes through the gate of the garden, the kiosk is on top of the mountain.
- The path runs near the front edge: the things have the room behind it. A path always ends at a door, a gate or the edge where the stones begin.
- A painted cloud has a flat bottom: its last third fades out, else a hard line shows while it opens.
- A picture with two or three things is cut by their real boxes (`cv2.connectedComponents`), never by eye: a wrong box gives a black rectangle.
- From the lessons: a word flagged by whisper is heard again with a second model before new voice is made (U5.L7); the starts in `align.json` after a pause can be early, up to 0.66 s: compare with the energy (U5.L3); something drawn with `world.front` covers the opening map: switch it on from D - .6 (U5.L7); a letter born from a track still changing shows the old figure for a moment: compare near frames (U5.L1).
- Before the elements, the story: ask ChatGPT (Codex, text only, `exec -s read-only`) for ideas with the lesson's text and a frame of the look, and above all for what could give a **false meaning**; the coordinator chooses. Then the sheets, then three or four real scenes put together with them (`U0.L2.../story.py`): the owner judges scenes better than loose pieces.
- States of one thing (rough, cloudy, clear) are asked on one sheet with "exactly the same outline, size and position": they came out identical to the pixel, so one can wipe into the other. A window whose opening is asked magenta becomes a real hole: sky, city and moon stay in code.

## Movement (from U0.L1, 2026-12-24)
- Place pictures at fractions of a pixel: whole pixels tremble in slow moves. cv2 smooths line edges only on 8-bit images, and a whole-number line width jumps during a zoom.
- Walking: the step is tied to the road made, the foot stays planted, hip and knee are worked out from it. A road that turns back makes the animal turn round: keep it going one way. Caravans leave one after the other, each arrives when its town is named.
- The nib is computed by the same function that draws the line, and is lifted between the lines.
- `L.at` ignores the vowels: a word that comes twice in a step needs `nth=`.
- `render.sh`: a failed part stops it before the assembling: look for Traceback in the log.
- The picture changes more on every second frame because of the grain (12 a second): blur before measuring jumps.
- Under 50 MB: two passes at 975k from `out/full.mp4`.

## Paths on the islands: joined like a real road (owner, 2026-12-24, after the intro v7; for every later video)
- One continuous way: last stone on the sea → landing on the shore → path → door, gate or next shore. The first and last point of each piece are the same point as the neighbour's, with the same direction and nearly the same width. No loose end on the lawn, no path that stops before a door, a side path starts from the main one with a real fork.
- The path is painted once on the ground of the island, never drawn again at each frame; only the light runs on it, as a smooth mask along its length. Nothing on it may flicker or tremble when the camera moves (place at fractions of a pixel).
- Measured, not judged by eye: distance between the joints under 3 px, change of direction under 15 degrees; then a strip of neighbouring frames while the camera moves.
- Google Drive: the connector uploads only up to about 7 MB. A whole video goes in two steps (owner, 2026-12-24): (1) in a clone of the owner's `plainsight` repository, `python -I tools/drive.py --channel plainsight put FILE "Rateel/<nn> - <name>" --name "Rateel <nn> - <name>.mp4"` (a Python with `requests`; its address and secret are variables of the cloud environment, never printed or written here); (2) the connector's `copy_file` copies it into the owner's folder «Rateel <nn> - …». Compare the size in bytes. That script can write only under «Plainsight Network», so a second copy stays there.

## YouTube: every video has its cover and its texts (owner, 2026-12-24)
The owner uploads the videos to YouTube. **With every video, the intro included, the session that makes it also makes `cover.jpg` and `youtube.md`** in the lesson's folder; sample: `U0.L0-intro/`. Without them a lesson is not finished.
- **Channel (owner, 2026-12-24): سراج الأحاديث, https://www.youtube.com/@siraajalahadith.** Channel and app keep their names: the channel publishes, «رَتِّلْ» is its tajweed course, with its own playlist and covers. Upload (owner's request, 2026-12-24): `tools/youtube.py` (`check`, `plan`, `upload` as private with cover and playlist, `publish`), only after the owner's yes. The first comment can be written with the same key (`youtube.py comment`, after `publish`); only pinning is by hand. It needs the variable `YOUTUBE_REFRESH_TOKEN_SIRAAJ` in the environment "plainsight" (there since 2026-12-24, used for the intro): the other two YouTube keys there open only the Plainsight channels. How the owner makes the key: `docs/SETUP-YOUTUBE-UPLOAD.md` of the `plainsight` repository, point 5, choosing سراج الأحاديث.
- **Every description says that the course is «برواية حفص عن عاصم»** (owner, 2026-12-24), the playlist's too; `youtube.py` refuses a sheet without it.
- **Order:** the playlist «رَتِّلْ» follows the order of the book, whatever the day of the upload (a lesson made earlier is put in its place). Suggested: a second playlist with the short path of the app.
- **Cover: THE STANDARD, chosen by the owner on 2026-12-24 («fantastica… mettere come uno standard, non dimenticarlo»): `U0.L0-intro/cover.jpg`.** **Since 2026-12-25 the model is `U1.L1-al-huruf-al-arabiyya/cover.jpg`** (owner): same style, but larger words and emblem (`cover.py scene out l1 l2 .80 big`; the island starts after x 1240 of 1920). Every cover follows it; only the scene and the words change.
  1. `tools/cover.sh scene.png "scene in English"`: ChatGPT (Codex) paints the scene, with the fixed prompt `tools/cover-prompt.txt` and two frames of the film as model; three ideas in parallel, the owner chooses. One large object of that lesson, at the right; never the same picture twice.
  2. `tools/cover.py scene.png cover.jpg "first line" "second line"`: puts the emblem and the words: first line ivory and smaller, second line gold and larger with the 1-3 most important words, round letters (`fonts/cover.woff2`), soft warm light.
  - The scene looks like another frame of the film: matte, flat, the same teal sea. Refused by the owner: shiny pictures, rays, almost black backgrounds («troppo luminosi, devono matchare l'ambiente») and any dark outline or shadow round the words.
  - An inviting sentence, not a dry title, when the lesson allows it (intro: «أَبْحِرْ مَعَنَا إِلَى جُزُرِ التَّجْوِيدِ»); correct Arabic with all its signs; ask ChatGPT for ideas too.
  - **The object on the island is large, light (cream) and understood at once** (owner, 2026-12-25, on U1.L1: «le asset più chiare sull'isoletta»): one island at the right with a big cream thing on it, not a dark or a lone object. Letters on it: painted empty, then written with the real font (`U1.L1.../cover-letters.py`).
  - Look: marks from near (none may touch another or a dot), words not over the island, everything at 246 px wide, no letters or signs copied badly from the model.
- **`youtube.md`**, ready to copy, in Arabic: title (**starts with the number of the lesson**, column N. of `STATUS.md`: «الدرس 3: … | رَتِّلْ», owner, 2026-12-25; then the words people search; under 100 letters, few vowel signs), description (first two lines say what one learns; then chapters, next lesson, credits), tags (under 500 letters), first comment to pin (a question on the lesson), settings.
- **Chapters**: first 0:00, at least three, each at least 10 s (YouTube Help); times taken from the final video, one frame looked at for each.
- Say truly what is what: the recitation is a recording of al-Husary, the explaining voice is made by AI. Verses copied from quran.com.
- On Drive, in the lesson's folder: video, cover, texts.

## Voice at the stops, and the closing (owner, 2026-12-24, after the first whole U0.L1; for every lesson)
- **The voice stops on the letter.** The owner heard «fatiru»: the script had «فَاطِرٍ،». Whoever speaks stops there, so in `script.json` the last word before a comma, a full stop or the end takes a **sukun** when its vowel could be read («سُورَةِ فَاطِرْ،»); on the screen the full form stays. Check before the render, for every lesson: `U0.L1-al-quran/stops.py <i> <n>` from the folder of the lesson (LOOK with a positive number = the vowel is heard). A word that whisper writes differently («فاطرة») is a doubt about the voice: never only put right in `align.json`.
- **The closing: every thing learned is an object that becomes its sentence.** After «أَحْسَنْتَ» the voice tells the points one by one; the painted object of each comes to the middle and moves while it is told, then its lines (ink, gold, flames) rise as light and become its written sentence, from the right, while the object fades **whole** (never broken into pieces: a Mushaf would look torn); then the next object. At the end a moment to read them all, and the moon. Made by `U0.L1-al-quran/recap.py` (`closing(...)` in place of `L.closing`; the lesson gives one drawing function for each point). It needs breath in the voice: .5 s before the first point, .9 s between the points, 3 s after the last (silence of the same recording, `align.json` moved with it).

## The emblem in every video (owner, 2026-12-24, confirmed with U0.L1; for every lesson)
Asked by the owner against copies («piuttosto di avere la luna alla fine, avere il logo»).
- **The lesson ends with the emblem of Rateel, not with the moon**: the stars of the things learned become the emblem, above «بَارَكَ اللَّهُ فِيكَ». Made by `emblem(...)` in `U0.L1-al-quran/recap.py` (`closing` uses it by itself). Its ball must not come near the signs of the words under it.
- **A small emblem at half strength at the top left** (84 px, from the end of the opening to the closing), burned in when the final file is made: `U0.L1-al-quran/mark.sh <from s> <to s>`, after `assemble`. No word and no object may stand in that corner (x < 140, y < 130): check a frame every 2 s.
- A copy cannot be prevented, only made of little use: publish first, keep the sources; YouTube finds copies by itself after the first removal request that it accepts.
- **`youtube.py upload` counts only the lessons in `youtube.json`**: two lessons made in two sessions end in the wrong order in the playlist (U0.L5 went before U0.L4). Before the upload take `youtube.json` from `lessons`; after it look at the order.
- **A small fault in a finished video** does not need a whole render: find the clips with `E.cuts(32)`, `run.py render <i> 32` for those only, `assemble`, `mark.sh`; then compare the old and the new file, 5 frames a second (U0.L5: 10 clips of 32). YouTube cannot change the file of a video: take the lesson out of `youtube.json`, upload, then delete the old one, only with the owner's yes, and its empty place in the playlist.
- **`quizfit.py` belongs to the stills, before the first render** (U0.L5 found it after the upload).
- Last steps of a lesson: `assemble` → `mark.sh` → checks → the owner confirms → Drive (video, cover, texts; same size in bytes) → `STATUS.md`, `START.md` → merge into `lessons`.

## Backgrounds: painted, from lesson 2 on (owner's remark 2026-12-24; way of doing it proposed by Claude, to confirm on the lesson 2 sheet)
The owner saw that the backgrounds of U0.L1 were not made with ChatGPT. Checked: buildings, trees, reciter and objects are painted pictures; **sky, clouds, hills, ground, the walls of the hall and the map are drawn by code** (`engine/world.py`, `engine/places.py`, `land.py`), and so look flatter than the objects on them. U0.L1 is confirmed and stays as it is.
- Every place of a new lesson has a painted background: a room = one wide picture with the window as a hole (as `engine/img/l2_room.png`); outdoors = separate layers (sky, far hills, near ground), wider than the frame, so that the camera can still move with depth.
- By code only: words, light, threads, stars that twinkle, moving water. Same dark matte teal as the intro, with a calm area where the words go; no text in the pictures.
- Before the video: one real frame per place next to a frame of the intro, shown to the owner. Painted layers that turn out well go into the engine for the next lessons; the lesson still changes place, hour and dress.

- **How it was done in lesson 2** (`tools/bg.sh <list>`, list `tools/u0l2bg.list`): two frames of the intro attached as style, "matte, not glossy, no rays"; sky full frame, every other layer on magenta, `tools/key.py` to 1920 px. All in parallel, about 1-2 minutes. The colour matched the intro at the first try.
- **Ask for the empty wall**: a window or arches in the middle stand behind the words. Say in the prompt which part is "one large plain calm wall (words will stand there)" and put windows and columns at the side, with percentages.
- Older bright objects are toned down in code (less colour, darker, slightly warm); a cream object keeps its colour, or it turns grey.
- **Paths of the islands** are one line now (`engine/painted.py`, `_land`, `_full`): door, lawn, slope to the shore, first stone on the water. The light runs on all of it.

## Quizzes inside the video (owner, 2026-12-25, after U0.L4; from the next lesson on)
- **RULE: the words of an answer never touch or cover their container** («le scelte non devono essere mai sovrapposti con i loro contenitori»): letters and vowel signs stay inside the free panel, with room on every side. Check before the render: `tools/quizfit.py` (give `L.QUIZ_IN`, how much of the painted container is border). U0.L4 stays as it is by the owner's word; U0.L3 has the same fault: put right when it is recorded again.
- **RULE: a question never comes directly after the explanation of the same thing** («sembra troppo banale»). **No fixed place: in every lesson the place of each question is thought out and chosen in the video** (owner, 2026-12-25: «deve essere ben pensato e selezionato nel video»). So the story shown at the first STOP says, for each question, where it stands and why there (what has come between it and its explanation), and the owner sees it before the voice is recorded. Ideas to choose from: an open question at the start that the lesson answers; a question after the next subject; «now you» before the summary.
- A question can be moved in a finished lesson without a new voice (U0.L5): its two pieces are cut by id; change the order of the steps and of `L.nar` / `L.quiz`, and every movement that was tied to the start of the old question. Two questions one after the other before the summary are fine: each stands between the other and its explanation. Run `under.py` first: it finds a move that starts while al-Husary still recites.
- **Which questions: both kinds** (owner: «tutti e due»): some on the rule, some on a new case (listen or look, and recognise the rule).

## Questions for the owner: always on a page, never in the chat (owner, 2026-12-24, for every lesson)
«Le domande devono essermi in un artefatto… saranno delle selezioni con consigli.» At every STOP (story, video, cover) the session makes or updates **one page for the lesson**: pictures, «Cosa succede», «Perché conta», answers to tap with the advised one marked, a note, final ok; it saves by itself.
- `tools/questions-page/build.py` from the lesson's folder, with `questions/questions.json` (sample: `U0.L2-ma-huwa-at-tajwid/`). A new round goes first in the same page; old rounds stay closed below, their ids never change.
- Publish `out/questions` with `publish_files`, then `declare_capabilities` `{"db": {...}}` (once); read with `db_get answers/<round>`: the number is the answer's index, `note_<question>` the note. The chat only gives the link; the owner writes «fatto».
- Pages: U0.L2 https://claude.ai/artifact/Rh8Lrv62KLf6Hq5xLt5KZZ (slug c7f59a83-8765-4598-9867-3feb066e5758).

## A lesson as one journey through painted places (U0.L2, 2026-12-24)
- **Painted backgrounds for every lesson from now on** (owner's yes, 2026-12-24): each place = a few painted layers (far, middle, near) moved by one camera; by code only words, light, moving lines, moon and stars.
- **Own places instead of `places.Places`:** give the stage `L.world = Way(E, L)` before `opening` (`U0.L2-ma-huwa-at-tajwid/lesson.py`): only `cam.at`, `visible`, `moves`, `stops`, `first`, `background(t)`, `front` are needed. All the camera moves are in one function `scene(out, t)`: no cut in the whole video.
- **Passing through an opening:** paint the room once on black and once on white (`clear`): the difference is its hole. Enlarge it exponentially towards the opening (`plain`); the next room is the same move backwards. Aim at an empty part of the opening: a person near it becomes a giant face. While flying, the far layer must cover the whole screen (`far(fly=)`), otherwise its cut edge is seen.
- **Entering an object:** the inside is shown through a mask of its flat face, and both have the same thing in the same place at the same size (`into`).
- **The top left corner** (x < 140, y < 130) is for the small emblem: look at every painted place there; a lantern was moved by code (`scenes._hall`).
- **A thing to be read stays free:** with three rows, only the row being spoken shows its explanation; the names stay.
- Shared now: `engine/recap.py` (closing with the lines that become from the things), `tools/mark.sh <from> <to>` (emblem, file under 50 MB named after the folder), `tools/stops.py <i> <n>` (did the voice stop on the letter).
- The voice of Gemini can change a sentence without a warning: compare every piece with its text by score, not only by ear (`doubts.py`), then say again only those pieces in one request.
- **Breath put into the closing goes in the middle of a real silence, measured in the wave** (`voice.py`, `pauses`), never at a time taken from `align.json`: in U0.L2 it opened a hole of a second and more inside «التحسين» and the owner heard it. After inserting, list the silences of the piece again and check that each stands between two words; the check of whisper alone does not see it.

**From U0.L3 (2026-12-24):**
- Ask ChatGPT for the FALSE meanings a picture could give, before painting: it found that the beam must be put right by a deliberate act, that both words of ط/ت are valid Qur'an, that the needle must stand still before the shaykh begins.
- When a word is needed alone from a recitation, look for the occurrence before a pause (2:54: the second «أنفسكم», not the first), read the limits on the spectrogram, then transcribe the cut alone.
- A rare word may be said right and heard wrong («الغنن» / «الغنى»): if two takes stay doubtful, use the word of the same meaning that the voice says clearly.
- **Going through a door or a window:** the layer behind (sea, sky) grows together with the opening, so its edge is never seen; the opening must be enlarged until no pixel of the frame is left (measure the alpha), otherwise the last frame jumps. An object that appears «when the camera stops» needs its fade to start after the stop.
- During a camera move the title changes shape (one long morph) instead of standing still over walls that pass under it.
- A quiz inside a painted place: choose the camera so that a plain piece of wall is free for the signs, and hide the objects that would stand behind them; the line of the time goes under the question.
- Two letters inside tablets: `scenes.glyph` / `letter(to=, u=)` mixes the distances from the edge, so a letter flows into another at any size.
- Look at one frame per second of the FINISHED video, not only at chosen stills: it showed a beam falling with two equal letters (two times too close to each other) and two moons in one sky. Only the parts that change are rendered again (`run.py render <i> 32`, then `assemble 32`).

## ChatGPT's limit, and real recordings of the isti'adha (U0.L4, 2026-12-24)
- The owner's ChatGPT account has a usage limit: on 2026-12-24 every image of U0.L4 was refused («try again at Dec 26th, 11:23 PM» UTC); an hour later it answered again. Try **one** image before a whole batch, and leave some use for the covers.
- While waiting, the story can already be judged: sketches made with pieces painted for other lessons (`U0.L4-at-taawwudh/story.py`), clearly called sketches on the page. The real frames are still shown before the video.
- al-Husary saying «أعوذ بالله من الشيطان الرجيم»: everyayah.com, `Husary_128kbps/audhubillah.mp3`.

## Words that only one letter separates, titles and camera moves (U1.L1, 2026-12-25)
- When one letter IS the lesson (سعفص East / صعفض West), a voice that matches the text at 84% is not enough: the first take said «صعفص». Check such words apart: `doubts.py` asks two recognisers which spelling is more likely, `vowel.py` measures the vowel after the hiss (second formant about 1600 Hz after seen, 1100 after sad). Then only that piece is asked again (`take2.py`, `put.py`): same voice, same cleaning, level and pitch within the spread of the others.
- The recogniser writes numbers as digits and gives wrong seconds near them: for those words read the pauses of the sound.
- A title must not form while the camera still moves: lamps and boards pass under it. In `lesson.py`: `GO` (it leaves with the place) and `BORN` (it is born from three sparks once the camera has arrived).
- Everything drawn with the scene (glows, answers) must be gone a moment BEFORE the move begins, because the moving view does not draw it: `tr.py` shows it as a jump at the first frame.
- `recap.closing` uses the label keys `p0`..`p3` and `bk`: a lesson that uses the same key draws the closing's sentence in the middle of the film. `check_gaps.py` found it.
- A thread along a painted road: measure the middle of the road on the picture (`mid()`), never by eye.

## Entrance of a lesson and names (owner, 2026-12-25, on U1.L1; rules in `STORY-RULES.md` 4)
- `engine/entry.py` takes the place of `opening.py` in all the new lessons (**confirmed by the owner on 2026-12-25**, about 8 s): sea, island, its small islands, down to the water, into the first place. The lesson gives `arrive(o, t, u)` (its first place, the near things a little closer when u < 1) and `near(o, t, v)` (plants, arches, that pass at the sides).
- `style=` stones, moon, clouds, boat: one for each unit (owner, 2026-12-25). The length changes a little: choose it before the render, everything after it moves.
- From the view from above to the horizon: what is under us goes out below faster than the new place comes from above, and the soft edge between them closes to nothing at the end; a soft edge that stays 330 px wide until the last frame makes the water change tone in one frame. The island must be out of the frame before the head rises, else its edge is stretched.
- A painted plant that is cut at the edge of its sheet keeps that edge outside the screen all the time.
- Words on a map: never over coasts and rivers; the map goes into a calm dark part where the words stand (`calm` in `U1.L1.../story2.py`), town names on the side of plain land.
- What is said about the whole Qur'an text can be counted on the text of quran.com (one request, 6236 ayat) before it is said.
- A short sample of one movement, with its sound: `run.py part <name> <from> <to>`, then `tools/clip.py` (it also lists the jumps).
- **YouTube sheet, «position» = N. + 1**, because the intro is the first of the playlist (lesson 6 → `position 7`). With the bare number the video went before the lesson before it (U1.L1, put right on 2026-12-25). After an upload read the playlist again.
- Google Drive connector: for `cover.jpg` pass `disableConversionToGoogleType: true`, otherwise the picture becomes a Google document.

## A mouth that moves (U1.L2, 2026-12-25)
- Work in millimetres and measure: contacts (lips, tip on gum, soft palate on wall), overlaps, area of the tongue, fastest point. The eye alone missed a soft palate that did not reach the wall.
- The soft palate comes down LATE before a م or ن, otherwise the vowel before goes out of the nose; the breath waits under closed folds until the voice begins.
- The air follows the open ways computed from the pose, never a line drawn by hand: it went through the tongue.
- The moment of contact is read on the wave of the recorded sound, not from the text.
- Checking that still parts are still: choose the boxes on a full-size frame; boxes taken from a reduced strip fell on the tongue and gave a false alarm.
- `ffmpeg -shortest` cuts the film at the sound: pad the sound first. `import cProfile` before `engine/` is on the path (`profile.py` has the same name as a module of Python).
- Drawing only inside the box of each part: from 9 s to about 1 s a frame.
- **Measure the finished FILE, not the plan** (U1.L2, 2026-12-25): the first test was sent with the sound 3 s before the mouth (the empty start was lost when the sound was padded) and the owner heard it at once; the checks had only compared the movement with the times on paper. `moto.py film` now reads the sound again from the mp4 (`sync`) and stops if it is not together.
- The owner does not like the flat mouth drawn only by code: materials and places are painted by ChatGPT before the next look.
- An image model given a crude diagram «to keep exactly» returns the crude diagram with nicer colours. Give it as a **guide only** (which organs, where, what touches) and ask for the natural anatomy anew (`U1.L2.../stili.sh`); the moving shapes are then fitted to the painted ones, not the other way round.
- **One painting is enough for a head that moves** (U1.L2): ChatGPT paints it once, then paints it again «without tongue, soft palate, epiglottis»: the two match to a pixel, the second is what stands behind. Pieces cut along traced outlines, bent with a thin-plate map (`engine/headpaint.py`, about 0.3 s a frame).
- ChatGPT's image tool refused the folds closed; not insisted: they are the open ones moved by code.
- A measure that does not change after a change to the drawing is a wrong measure: the outline of the soft palate was closed the wrong way round.
- **Before writing a new file in `engine/`, look whether the name exists** (U1.L2): the painted head was saved as `painted.py`, over the map of islands of all the lessons, and pushed; older lessons could not be drawn any more until it was restored (the head is `headpaint.py`). After a change in `engine/`, load the `scenes.py` of an older lesson.
- Hard limits in a rule («if nearer than 14») make a moving part jump when it crosses them: let the weight go to zero little by little. «Is it inside?» is asked to the outline, not to «is it higher than the nearest point».
- A short sound at the end of a long take can be lost (the ث of «أَثْ»): look at the spectrum of every example letter, and record its sentence alone if it is weak.
- A small sound demonstrated on the mouth can be heard again later from the same recording (`AU` with a cut): then mouth and voice are together also where the narrator only explains.
- Two different pictures of the same thing (tongue from the side, from above) join if one goes INTO the red of the first and out of the red of the second.
- A text that is born from another title (`L.MM`) breaks the render if that title has already gone: «empty plate». Let it be born from its own stars (`SEED`). `render.sh` ends with success even when parts have failed: look that `out/full.mp4` is new. Never repeat a check that broke with fewer moments: find why it broke.
- A bed at the volumes of another lesson can be far too low (45 dB under the voice): the thinking time becomes silence. Aim at about 30 dB with `under.py`, and look for holes in the pauses.
- **Entrance, second lesson of a unit** (owner, 2026-12-25): the light entered the small island and went back to the road, because between two roads it was drawn at its goal. A light that travels is one path with one parameter; follow its position frame by frame, not only in stills. What has been learned stays lit; one starts from there.

## Scheduling and the last steps (U1.L2, 2026-12-25)
- From lesson 7 on every video is scheduled (owner): `youtube.py upload`, then `youtube.py schedule <lesson> <UTC time>`. The video stays private and YouTube makes it public by itself; the same command moves the date. Italian time = UTC + 1 in winter, + 2 in summer.
- The first comment can be written only when the video is public: the next session does it (`comment`). After `schedule` read back `publishAt` and the order of the playlist.
- The cover, the texts and the video all go to Drive with `drive.py put`, then `copy_file` into the owner's folder: nothing passes through the chat.
- Cover with a painted organ: the scene is painted with an EMPTY cream glass, and the head of the film is put into it by code (`U1.L2-ada-an-nutq/cover-head.py`): so the anatomy is the checked one, not one invented by the picture generator. Whole head, from nose to throat: too near, it is not understood.

## Ways of a sound, end of a unit (U1.L3, 2026-12-25)
- **A wave in dust**: grains move by A sin(k(D - front)); they are crowded where the cosine is -1, not +1. Colour the crowded zones: then one sees layers that travel, while every grain only goes and comes back.
- What travels must arrive somewhere that is seen: a stone ear at the end of the bench says it without words.
- **End of a unit**: `engine/unitend.py`, `leave(L, E, island, OBJECTS, t0, over=words)`: from the place up to the map, the small islands lit, the light goes on and wakes the island of the next unit. Its sentence is its own last step, after the blessing.
- A sound of the story that must be heard alone needs a real pause: put it into the recording with the room's own silence (`pausa.py`) and move the word times.
- Look at the whole film once only for the MEANING of what is lit: the check scripts were all green while the nose glowed during the letters of madd.
- The font of the Quran draws a final ي without dots: a letter shown alone to a beginner goes in `<q>ي</q>`.
- The questions page kept Arabic phrases with «:» in the wrong order: `tools/questions-page/tpl.html` now holds «:» and «.» inside the Arabic run.
- Cover of a video already uploaded: put the new `cover.jpg`, set `"cover": false` for the lesson in `youtube.json`, run `youtube.py upload` again: only the cover is sent. Of three covers the owner chose the object of the lesson in action (mallet striking the bowl), not the stone ear that was advised.

## A map lesson (U2.L1, 2026-12-25)
- Two maps with the same positions (valley and head): the lights **fly** from one to the other; then each place is found again from its spring. The camera goes back to the map between one place and the next, so it never becomes a list.
- A light on the painted head needs a gold halo **and** a cream heart (`scenes.lamp`): gold alone disappears on red and orange tissue.
- A hand that comes from outside must reach the border of the picture: a cut sleeve in the middle of the scene looks wrong.
- «Point before it lights»: silence of 2-3 s in the recording, a thread that grows shorter, then the light. The old name goes out before the new one comes.
- Letters recorded in the approved test can be put into the lesson's recording (`voce.py`): then the approved movement keeps its times.
- Objects of the closing over a painted place: a soft dark patch behind them, or the same objects of the place are seen twice.
- Times of a recitation: draw the spectrum; the double ب and نّ, and the س at the stop, are seen at once.
- While a render runs, never edit `lesson.py` or the engine: every piece loads them again when it starts.
- **Flashes**: `U2.L1-al-makharij-al-khamsa/salti.py` compares every frame of the finished film with the one before. One frame a second does not show a flash of two frames (here 41.08-41.16 s: two layers changed over at different times); real openings of the mouth are peaks up to about 4 times their neighbours, a flash was 14.
- A written letter that takes its vowel begins to change about 0.4 s before the sound; if it starts with the sound it is seen late.
- While the voice only explains an exercise, one short line of text keeps the picture from being empty.
- **Passage between two places: slower** (owner, 2026-12-25, on U2.L1, for the next videos): the travel of the camera from spring to spring was a little too fast. Give it clearly more time than in U2.L1 (`travel`, `hop` in its `lesson.py`) and leave the room for it in the pauses of the voice.
- **Cover with the name of the unit** (owner's idea, 2026-12-25): `tools/cover.py scene out "l1" "l2" .80 big "name of the unit"` puts a small ivory line under the title. Ask the painter for a group that «fills 85% of the height»: with a wide low object the island comes out small.
- **The place must already be there before the entrance ends** (U2.L2, 2026-12-25): `entry` hands over in the last half second, so `scene()` may return nothing only before `D - .7`. With `D` the film went black for half a second. `salti.py` finds it.
- **A film draws slowly when a picture is drawn over the whole frame every time**: keep still backgrounds (`kept` in U2.L2 `scenes.py`) and work only on the rows that move: 2.4 s a frame became .25 s.
- **After a new label, `run.py text` before any still**: the files are numbered, and an old numbering shows another word («ما هذا» in the place of «دورك», U2.L2).
- **A camera that dives into plain water or grass shows an empty screen for a second**: aim at something that is there (leaves on the water, flowers in the grass) (U2.L2).
- **Short vowels in a recitation**: between two consonants the mouth opens only a little (`fathas`), and every movement needs at least .15 s, or the tongue jumps (U2.L2).
- **The stones between the small islands must be seen** (owner, 2026-12-26, on U2.L2: «si sente la voce che c'è una stradina… ma non lo vedo»). With six islands in a row they touched each other and hid the stones, while the steps were heard: nobody had decided it, no check saw it. `entry(..., spaced=True)`: islands at .40 in place of .50 and farther apart. For every next lesson of a unit with more than three lessons. General rule: **a sound of a thing is heard only when the thing is seen.**
- **What worked in U2.L2, to use again**: the same shape shown twice, in the picture (stone in the channel) and in the mouth, moving together; one idea for the whole lesson (one way, three shapes); the exercise without voice at the end; camera 3.4 s.
- **Look at the meaning, not only at the numbers**: all the checks passed, and still a light went to the back of the tongue while the old letter was written, a label stayed one second only, a falling sign touched a name. Sheets of 2-5 frames a second on the delicate moments show it.
- Change of one detail in a finished film: only the clips that hold it (`run.py render <i> 32`), 4 together, then `assemble`: 3 minutes in place of 25.
- Cover: a letter ي written with the Hafs font alone has no dots: write it with `<q>`. A cross-section is not understood on a cover (it looked like an aquarium); a round opening with the stone in it is seen as a mouth.
- **RULE (owner, 2026-12-26): only in the FIRST lesson of a unit the small islands are hidden by little clouds** that go apart and show them for the first time, one after the other, once the camera has arrived. From the second lesson on there are no clouds on them: they are already known. In `entry(..., spaced=True)`, by itself for lesson 0. The old clouds were two, small, and opened while the camera was still moving: nobody noticed them.
- **Camera from one place to the next, U2.L1**: 2.9 s was too fast; 3.6 s, with the pause of the voice longer by the same (0.7 s). A new lesson starts from 3.4-3.6 s.
- **The direction of what flows is measured, not believed**: in U2.L2 the water ran to the right, against the voice, though the comment in the code said the opposite. The owner saw it as «the water comes from the void». Follow the lines over five frames (shift in pixels). A flow never fades into nothing: it goes on to the edge of the picture, or into something.
- **A stone on a cover** is grey, with facets and cracks: rose and smooth is not read as a stone.
- `youtube.py renew` takes the hour of release off the old video (otherwise both come out); then `schedule` the new one.
- **After every `render` count the frames** (`ffprobe … nb_frames` against `E.cuts(32)`): a clip stopped by a time limit is still a good file, only shorter, and `assemble` does not say it: 24 frames were missing in U2.L2 and the picture would have run one second before the voice. Seen only from the length of the finished file.
- Drive connector: an image needs `disableConversionToGoogleType` too, or it becomes an empty Google document.

## U2.L3, first stop (2026-12-26)
- **Look at the drawings of the book, not only at our transcription**: the place of غ was seen only there.
- **Ask ChatGPT to read the finished script too**, with the painted frames, after the story: it found a wrong number of words in an ayah (three, not four). Every remark is checked against the book before it is taken: one was refused.
- **A place taller than the screen** (`bg.sh`, kind `tall`) comes out only about 890 px wide: good as a model, too coarse for near views. Then paint one floor in landscape with the tall one attached as the look, and stack it (`shaft()` in `U2.L3.../scenes.py`): the camera goes down at full sharpness.
- **A sample for the voice**: some takes end with a burst of noise; a last word («نَعَمْ») after the letters keeps it away from them, and is cut off.
- `run.py text` goes AFTER `art.py text`: both write the same file of sizes (KeyError 'j0').
- A title under a floor must fade when the camera leaves, or the bucket passes over it.

## U2.L3, whole video (2026-12-26)
- A tool that loads the lesson and then opens a `Pool` can stay locked for ever (fork after OpenCV has worked): use `get_context("spawn")`. Sign: the load of the machine is 0.
- Two pictures of the same thing at two sizes make the best passage: give `dive` the same object at the same size on both sides (zoom A / zoom B = size B / size A).
- `folds_top` cannot be drawn wholly outside the picture: skip it.
- `inkoff` gives the FULL height and width of the ink in pixels of the film, not half.
- A pink or bright sky under the dark of the closing turns brown: bring the place to one colour first (`land` in U2.L3).
- **Cover of U2.L3**: at the first try the painter makes the object thin and tall under a high frame. Say how much of the island it fills («its wall as wide as 80% of the island», «low frame») and that a path stops outside the rim.

## U2.L4 part 1, whole video (2026-12-26)
- Before a dive the words of the place must fade in the first second, or they stay large over the next place.
- Part of a word in another colour (`<i>` transparent letters): centre it with the whole word (`ink(..., like=...)`), or it moves away from it.
- A label on a lit part of a picture is not read: draw all labels after all lights, with a thin dark shade.
- A check that loads the lesson must load it once for each worker, not once for each frame (170 s and more -> 50 s).
- **The end leads to the next lesson** (owner's rule, 2026-12-26, `STORY-RULES.md` section 3). Check before sending: is the last sentence about the lesson that comes next in `STATUS.md`, does the picture point to the same place, does the opening of this lesson pick up what the one before promised?
- **Cover**: the springs were painted empty and the letters written by code, small enough (48 px, height x .85) not to touch the rim. A letter over a painted hole must be looked at at full size.
- The approved sounds of a movement test go into git (`audio/prova-2.clean.wav`, `prova-4.clean.wav`): `whole/` is ignored and is lost with the container.

## U2.L4 part 2, whole video (2026-12-26)
- `tts_whole.py`: a pause used for the end of one piece is never used again for the next (a one-word piece came out empty).
- A function taken from the lesson before may hold the name of ITS last step (`s14`): read what you import.
- **A mark in the colour of the thing under it is not seen** (coral ring on a red tongue). Look at the detail large, not only at the sheet.
- **A line that joins two far things looks like a cable** and crosses words. Better: a small copy of the sign goes to stand beside the letter.
- A sign that points to the next lesson comes out only at the end: seen from the beginning it is a thing nobody explains.
- `dive`: the point of the zoom must be at least 960/zoom from the edge of the picture, or the edge is smeared.
- `gaps.py` of this folder measures all words against each other in one minute (spawn, one load for each worker). The engine's `check_gaps.py` also sees the words of the closing one over the other: it reads the drawings prepared in advance, on the screen they are not there.
