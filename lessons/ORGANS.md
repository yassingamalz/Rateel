# The organs of speech: how they must look and move
Owner, 2026-12-25: the organs (الأعضاء) are animated **in a natural and fully correct way**, because the movement is the explanation. For U1.L2, U1.L3, units 2 to 7 and every lesson that shows a mouth. The movement table was written by Claude from the book (`curriculum/sources/05`, `06`, `07`, `12`) and from general phonetics: what is not in the book is marked (g) and is checked with a source before it is used; the source goes in the `NOTES.md` of the lesson.

## One head for the whole course
- One side section, always looking the same way as `engine/profile.py` (left), with the same colours for the same organ in every lesson. `profile.py` has only the closed mouth of the noon: start from its anatomy, compare it with the figures described in the book, then have the parts painted.
- Painted in **separate pieces, from one sheet with the same outline and scale**: head, upper jaw with teeth and hard palate, soft palate with uvula, tongue, lower jaw with teeth, two lips, epiglottis, back wall of the throat, vocal folds. Behind every piece that moves the picture is painted too, so that no hole opens.
- What the side section cannot show has its own view: **vocal folds from above**, **teeth from the front and the whole arch from below or above**, **edge of the tongue from above**. The eye is taken from one view to the other by a camera move or a light on the same organ, never by a cut without explanation.
- The section is an open drawing, not a person: no eyes, nothing that disgusts (no blood, no wet flesh).

## What moves, and what never moves
| Organ | Movement |
|---|---|
| Upper teeth, gum, hard palate, back of the head | **Never move** (g) |
| Lower jaw | Turns round its joint in front of the ear, it does not slide down like a drawer; lower teeth, lower lip and tongue go with it (g) |
| Tongue | One soft muscle that keeps its volume: when a part rises another goes down or forward. It bends, it is never stretched like rubber, never cut, never passes through teeth or palate; the root stays attached (g) |
| Lips | They close on each other (م), round and come forward (و), open (ا); corners and skin around follow (g) |
| Soft palate and uvula | **Up**, against the back wall, when the sound goes out of the mouth; **down** when it goes through the nose (م، ن، الغنة) and in quiet breathing through the nose (g) |
| Epiglottis | Follows the root of the tongue. It closes on the windpipe only in swallowing: never flapping while one speaks (g) |
| Vocal folds | Open like a V when one breathes; close together and **trembling** for the voice. Really over a hundred times a second: shown in slow motion, and the voice or a small word says so (g) |
| Air and voice | They start from below, pass the folds, go up the throat and leave by the mouth, by the nose, or both, according to the soft palate. Never through a closed place, never backwards |

Vowels and madd (book, ch. 05 p. 87-91): sakin = the two parts meet; with a vowel = they part. ا mouth open, tongue at rest · و lips round, back of the tongue up · ي lower jaw down a little, middle of the tongue up.

## Natural
- Nothing starts or stops at once; the parts do not move all together: the jaw starts, tongue and lips follow by a few frames, they settle softly. At rest there is a very slow breath, never a frozen picture and never a dance.
- **Movement and voice at the same instant**: the parts touch on the frame where the letter is heard (word times of the recorded voice). If a letter is only named, the mouth shows the letter, not its name.
- An organ moves only when it is explained or when the sound asks for it. While one is explained, the others are quieter, not gone.
- Real proportions: the tongue fills most of the closed mouth; the uvula hangs from the soft palate; the folds are at the height of the Adam's apple.

## Checks, before the owner sees anything
1. **Still sheet**: rest, breath, ا و ي, م, ن, each beside the text of the book: which parts touch, where the soft palate is, where the sound goes out.
2. **Movement test** of a few seconds, alone, before the whole video: rest → ا → م → ن → rest, looked at frame by frame (no hole, no part through another, no jump, the still parts still to the pixel).
3. Names on the right organ: every line ends **on** the organ, not near it.
4. Compare with real films of the mouth in motion (real-time MRI of speech, university sites): **only to look**, never copied into the repository or the video; write in `NOTES.md` which one.
5. Whatever is not sure is told to the owner, not decided alone. Best of all: a teacher of tajwid sees the still sheet.

## The head that moves: `engine/organs.py` (U1.L2, 2026-12-25; waits for the owner's yes)
- Drawn by code in **millimetres**, (0,0) = edge of the upper front teeth, looking left. `act(keys, t, voice, breath)` gives the pose at a time, `head` draws it, `spot(name, p)` gives the point where a name's line ends, `way(p)` says which ways are open, `stream` draws the air, `folds_top` the folds from above, `teeth` the arch.
- Still sheet, test and checks of a lesson: copy `U1.L2-ada-an-nutq/moto.py` (`tavola`, `film`, `check`).
- Signs: breath = pale thread; voice = golden trembling thread, born only at the folds; lit nose = the voice passes there.
- `organs.py` is the moving head; the older `profile.py` stays for the lessons that already use it.

- Positions added in U2.L2 (2026-12-26, no teacher has seen them yet): `yaa`, `waa` (madd: way open), `yal`, `wawl` for ي و that are not madd (way narrow), `kaf` (back of the tongue a little in front of ق), `sad` (as س, with the back raised). In a quick word a short َ is `fathas`.

## The painted head: `engine/headpaint.py` (style 2, chosen by the owner on 2026-12-25)
- Use this one in the lessons: `P.head`, `P.way`, `P.at` (where a name's line ends), `P.folds_top`; poses and timing stay in `organs.py`. Pictures: `engine/img/head/` (`head.png` the painting, `vuota.png` the same without the moving parts, `folds.png` the folds from above).
- The model in millimetres is carried onto the painting by landmarks (teeth, palate, wall, jaw, soft palate): a contact in the model is a contact in the painting. `moto.py paint` measures it.
- The painted jaw turns round a point lower than the joint, because in a real mouth the condyle also glides forward while it opens (g): with the joint itself the lower teeth would end in front of the upper ones.
- Not painted yet: arch of the teeth, side edge of the tongue from above, swallowing.
- Positions added in U1.L2: `tha` (tip under the edges of the upper front teeth, breath without voice), `jeem` (middle on the hard palate), `hold` and `swallow` (soft palate up, folds together, epiglottis bent: `cover`), `both`, `nas` (mouth open, soft palate down). `P.head(..., under=f)` draws food behind the tongue. Measures: `U1.L2-ada-an-nutq/poses.py`, `check.py`.
- `jeem` was made to show the tongue leaning on the bone; for the lesson of the letter ج it must be checked again with the book.
- Added in U1.L3: pose `dal` (tip at the root of the upper front teeth, soft palate shut); a key of `act` may have a fourth item with the times of single parts. For م with a vowel (`QUICK`): the soft palate shuts the nose only when the lips have parted.
- **While the letters of madd are spoken of, never the rest position with voice**: at rest the soft palate is down, the voice goes into the nose and the nose lights up. Use `fatha` or the letter itself.
- Added in U2.L1: `ayn`, `qaf`, `ba`, `wawl` and `yal` (و ي without madd, narrower), `lam`, `ra`, `thal`, `seen`, `fa`, `fathas` (vowel of a heavy letter). Sources: book ch. 6, pp. 96-120. The side section shows ل and ر only as tip on the gum. For lessons 10-14, where each letter has its exact point, look at every one of them again with the book.
- Added in U2.L2: `yaa`, `waa` (ي و of madd with the way clearly open, 3.8 mm and lips 6.7 mm on the painting) to stand beside `yal`, `wawl` (1.6 and 2.1 mm). Use these where madd and not madd are compared; when two positions must look different, measure the difference on the painting first.
- From one letter of madd to the next the mouth goes straight, about 1.5 s, never through rest (`SLOW` in `U2.L2-makhraj-al-jawf/moto.py`).
- Added in U2.L3 (book pp. 98-100, the drawings themselves looked at): `ghayn`, `khaa` (back of the tongue near the END of the soft palate, about 3 mm open; ق is farther forward and shut), `haa` (tongue of `ayn`, no voice), and `folds_at(p, t, [(from, to, how closed, voice)])` for ء (1 = shut) and ه (.62). The first غ stood where the ق stands: compare neighbours on the painting. Book writes «جَذْر اللسان» (fatha). Not yet seen by a teacher.
- **Added in U2.L4** (book pp. 101-118, the drawings themselves beside ours: `U2.L4-makharij-al-lisan/tavola.py <pages>`): `jim shin dad lami tah zah daal taa zay`; for the letters of the tongue use these with `qaf kaf yal noon ra sad seen thal tha`. Shown to a teacher: not yet. For ل ن ر the book draws the middle of the tongue lower.
- What the side view cannot show is in `U2.L4/scenes.py`: `top_view` (tongue from above, a zone lit; or inside the arch of the upper teeth for ض ل ن ط د ت) and `face` (mouth from the front: gap of the ر, tip seen for ظ ذ ث, not seen for ص س ز). `touch` = the light on the head where the parts meet.
- A closed letter (ق ك ج ط د ت): the thread of sound comes as far as the contact and waits, then the place opens a little (30% of the way to the vowel, only the tongue) while the jaw stays still. ل ض ر: the thread is paler where it passes at the sides or through the gap.
- `act`: the ن after a vowel must not carry its own `vel` times (error).
- The synthetic voice may end the ض with a burst (a mistake the book names, p. 219). `ascolta.py` draws the spectrogram of every sound and lets Gemini guess it blind.
- **Added in U2.L4 part 2**: the gap of the ر is opened by code (`ra_gap` in `U2.L4b.../lesson.py`), because in the painting it is only a dot; it shuts to show the mistake. The four ثنايا are lit on the mouth `asal` (`teeth`). Rows ط د ت, ظ ذ ث, ص س ز measured with `check.py`: contact 0.0-0.2 mm for ط د ت, upper teeth 2.1-2.3 mm for ظ ذ ث, lower teeth 1.8-2.1 mm for ص س ز.
