# The shared engine of the lessons (look B)
Taken out of `U5.L6-al-iqlab/B-flat/` on 2026-12-23. **Only the coordinating session changes this folder**; a lesson that needs something else does it in its own `lesson.py` and proposes it in its `NOTES.md`.
Proof: `proof/` tells U5.L6 again with this engine; 32 frames over all its parts are the same as the original (`proof/compare.py`: mean difference about 2 of 255, which is the JPEG).

## Start a lesson
```
bash lessons/tools/setup.sh                                   # once per container
mkdir lessons/<code>-<slug> && cd lessons/<code>-<slug>
cp ../engine/example/lesson.py . ; cp ../curriculum/content/<code>.json script.json     # correct script.json here
P=~/lessons-venv/bin/python
$P ../engine/draft_align.py script.json       # estimated word times, enough for the stills (no voice needed)
$P ../engine/run.py text                      # draws the texts: first, and after every change of a text
$P ../engine/run.py times                     # when each step and each word falls
$P ../engine/run.py still 4 12.5 30           # stills/*.jpg, about 3 s each + 5 s to start; still2 = full size
bash ../tools/preview.sh $P                     # light silent copy of the whole lesson, out/preview.mp4: run it in the background
$P ../engine/run.py sheet 4                   # all of them in sheet.jpg
for k in 0 1 2 3; do $P ../engine/check_gaps.py $k 4 2 & done; wait       # nothing touches the text
```
Several `still` commands can run together (4 cores). `txt/`, `stills/`, `clips/`, `out/`, `cache/` are not in git: pictures for the owner go in `story/`.

## Files
| File | What |
|---|---|
| `kit.py` | `Stage`: clock, texts, tracks, verse, shaykh, quiz, signs, closing. **Read it: every method has one line of explanation** |
| `places.py` | city, garden, lake, sea, hall for any route; `DRESS` = what stands in each place; `HOURS` = night, deep, dusk, dawn |
| `core.py` | letters that become other letters (`Track`, `Morph`), `Tx`, `Im`, `Sh`, `Plate`, frame, sound |
| `world.py`, `focus.py` | layers, light, camera focus, trails | 
| `hinge.py` | the shell, object of U5.L6: only to recall that lesson, closed, in the distance |
| `img/`, `audio/` | shared sheets and sounds; a file of the same name in the lesson's folder wins |
| `example/`, `proof/` | the smallest lesson; a complete one |

## How a lesson is written (`example/lesson.py` shows each piece)
1. **Clock**: `L.nar(step, lead, tail)`, `L.recite(step, "SSSAAA", from, to)`, `L.quiz(step)`, `L.wait(s)`, in order. Then `L.at("s02", "مِيمًا")` = the second when that word is heard (vowels do not matter, `nth=2` for the second time, `"x"` for the explanation of a quiz). Use words, not numbers: the numbers change with the real voice.
2. **Route**: `L.route(("city", 0, {...}), ("hall", t), ("garden", t), ...)`. A name seen before = going back there. `garden2` = another garden (`kind` is found from the name), with its own `dress=dict(near=[...])`. **The lake is the last land place** (its water goes on to the right) and **the sea is under the lake**. The hall can be reached from anywhere. `hour=` changes the light.
3. **Letters**: `L.M` (main), `L.B`, `L.C`, `L.X`: lists of `(second, how long, Plate or None[, other track])`. With the other track (`L.MM`, `L.BB`, `L.CC`, `L.XX`) the letter is born from it, or with `None` flows into it. The first of `M` is at second 0 (the moon). Two changes of the same track need at least 0.7 s between them.
4. **Things that are not letters**: functions `behind(out, fg, t)` (behind the letters) and `over(fg, t)` (above) in `L.behind`, `L.over`. Flat shapes with `cv2.fillPoly` through `L.poly`, `L.frame`, `L.paint`; light with `L.glow`. `L.spot(place, x, y)` gives a point that stays fixed in a place while the camera moves.
5. **Signs** already there: `L.ghunna(out, t, from, to, ...)`, `L.level(i)`, `L.lips(gap)`, `L.verse(...)`, `L.think(...)`, `L.closing(...)`, `L.spin` (only for noon that becomes meem). Do not draw another version of them.

## Good to know
- **Qur'an words for the pictures: `python3 lessons/curriculum/tools/quran.py screen <sura:aya>`**, never `words` nor the examples in `curriculum/content` (found by the U5.L4 session, checked 2026-12-23). Both are the text of quran.com, but `words` has another encoding: our font draws its following tanween with a small meem, **the sign of the iqlab**, and its sukoon as a small circle. With `screen`: tanween before a throat letter = stacked, before idgham / ikhfa = following, before ba = one vowel and the small meem, sukoon = head of a kha. The engine stops at a wrong tanween; the sukoon is for your eyes: in every Qur'an word and wherever the *sign* is taught it must be «ۡ» (U+06E1).
- No «،» in the texts on screen: the font draws an ornament.
- The font has no «ں»; an isolated «ي» comes out without dots: write «يـ».
- Texts of Tx are measured at rest; `L.say` labels are for lines that uncover from right to left. Clouds avoid Tx texts by themselves; for labels add `L.boxes.append((t0, t1, x0, y0, x1, y1))`.
- `L.answers(step, [(x, y, rx, ry)...])` writes `quiz.json`; answers in the order a, b, c from right to left.
- Going back with `off=`: everything placed in that place moves by `off * .85`.
- Letters behind the shaykh: he is drawn under the letters, so leave him his side (text on 0-1150 if he sits on the right, 770-1920 on the left with `flip=True`).
- The phone is small: letters 400 and more, words 200 and more, a line of a verse 130 and more, labels 74 and more.
- Quiet middle: nothing bright behind the words; `L.quiet(...)` where a verse needs it.
