# Lesson style (lesson videos and lesson illustrations)

Decided with the owner on 2026-12-19 → 2026-12-21 (session branch `claude/bold-cray-gs0qng`, published on branch
`lesson-style`). Reference lesson: **U0.L4 التعوذ** (script `lessons-video/content/U0.L4.json` on `ccr-8113d18b-mk2r5u`).
Everything referenced here lives in `docs/design-assets/lesson-style/`.

**Reference video:** the full U0.L4 prototype (1 min 30, approved «ci sta»). It is not committed (no mp4 in git): rebuild
it with the steps in "Producing a lesson" below, or ask the owner for the file.

> **Update 2026-12-21 (owner): anime direction.** The lessons are now a **real animated anime**, not illustrated stills with
> camera moves: the look of `direction-anime/sample-anime.jpg` (cel shading, painted light, dynamic framing, faceless
> characters) replaces the flat look of §2 and §7; characters move (Codex key frames animated into clips by a video
> generator, tool to be decided); **recurring characters** (student with his lawḥ, teacher, father, classmates) give the
> episodes a continuous story. Still valid: §3 grid, §4 highlighting, §6 content rules, no text in generated images, Arabic
> drawn by the engine inside the scene, no cross-dissolves. Storyboards: `storyboard-anime/`.

> **Update 2026-12-23 (owner): look B confirmed for all lessons.** The current rules are in `lessons/README.md` (branch `lessons`); they win over this file wherever the two differ.

## 1. The idea in one paragraph

Lessons are **illustrated and continuous**: one camera, from the first scene to the last, every change of scene is a
**morph or a camera move** (never a dissolve or a cut to a new card). Explanations are **spoken**, never written on
screen. The only text on screen is the **Arabic being taught** (Quran / isti'ādha / letters), and it is part of the
scene: on the book page, on the mushaf page, coming out of the reciter's mouth as a ribbon of voice. Tajweed marks move
**where the rule happens** (e.g. the sukūn of «الرَّجِيمْ» dissolves and the kasra arrives when it is joined to «بِسْمِ»).
Metaphors that do not teach are out (the "four rivers" version was rejected: «non c'entra nulla con le lezioni»):
show the real thing (reciter, breath, voice, real words, real mushaf page).

## 2. Look

- **World:** flat 2D illustration with soft grain; deep night greens in layers (valley / mosque interior / mushaf
  ornament), blurred foreground plants for depth, subtle geometric star pattern, warm lantern light.
- **People:** stylised, **faceless**: smooth profile contour, **no eye, no eyebrow, no mouth** details (approved
  `samples/persona-approved-faceless.jpg`). Reciter: young bearded man, white kufi, light-green robe. Same person in every
  scene (always pass an approved image as reference to Codex).
- **Gold:** medium intensity. Gold is light (lanterns, highlights, the word being read), never large flat surfaces.
  Too much gold made the scene heavy (10.1 v4); too little (`samples/water-continuous-low-gold.jpg`) was "too low".
- **Palette:** green `#043226` / `#02271E`, gold `#ffd77a` (glow `rgb(240,196,90)`), cream `#F6EBCB`, ink on paper `#2c2418`,
  read-on-paper brown-gold `#6b5320`.
- **Fonts:** Amiri Quran (`amiri-quran-arabic.woff2`) for Uthmani Quran text, Amiri for the isti'ādha and letter close-ups.
  Text is drawn by the engine with real fonts, never baked into generated images and never with a black stroke.

## 3. Composition grid (1280×720; scale proportionally) — `layout-grid/`

| Rule | Value |
|---|---|
| Safe margin | 5 % (x ≥ 64, y ≥ 36) |
| App player band | bottom 12 % (y > 634): no text, no focal point |
| Reading axis | RTL text flush right on the 2/3 line (x = 853) |
| Gutter text ↔ face | ≈ 6 % of the width |
| Optical centre | 46 % of the height (y ≈ 331) |
| Reciter | mouth at 38 % height = first text line; nose at ≈ 73 % width |
| Focal points | one at a time |
| Mushaf page | the camera centres the active line on the optical centre; other verses dim to ≈ 32 % |
| Close-up of words | phrase centred, the junction on the vertical centre |
| Counters (e.g. "4 ways") | on the reading axis, under the text block |

Annotated sheet: `layout-grid/tavola-griglia.jpg`.

## 4. Text highlighting (three levels)

| State | On dark | On paper |
|---|---|---|
| Not yet read | cream at 42 % | ink `#2c2418` |
| Being read (≈ 0.55 s) | gold `#ffd77a` + soft glow | `#a8781a` + soft glow |
| Already read | flat gold at 80 %, no glow | brown-gold `#6b5320` |

The key word of a scene may hold the "being read" state longer (e.g. «فَٱسْتَعِذْ» in 16:98).
Marks: a mark that changes (sukūn → kasra) dissolves **in place**; the new mark drops in slightly from above its place.
A browser cannot style a single combining mark: render the word with and without the mark and use the pixel difference.

## 5. Motion and transitions

- Calm, eased motion; slow parallax pans/push-ins (owner's reference: a slow lateral pan with parallax layers).
- **No cross-dissolves between scenes (no ffmpeg `xfade`).** Scenes are joined by **bridges**: a short clip that starts on
  the exact last frame of one scene and ends on the exact first frame of the next, with a morph in between (words flying
  to their new place, a page melting into the background, a match cut on a shape). Clips are then joined with hard cuts
  (ffmpeg concat). See `bridges-astra/`.
- The camera never jumps to the other side of the scene (a push into the book from the front that came out behind the
  shoulder was rejected): match cuts keep the same side and orientation.
- Very short bright moments (≤ 0.3 s) are allowed only to hide a match cut, with texture still visible.
- Avoid magnifying a generated image more than ≈ 2.2× (soft pixels): generate a larger/closer image instead.

## 6. Content rules (non-negotiable)

- **Never fabricate or alter Quran text.** Take it from quran.com (`/api/v4/verses/by_key/{key}?fields=text_uthmani,page_number`,
  use curl or a User-Agent) and keep it in a JSON file next to the scene (`layout-grid/verses.json`).
- Quran recitation is a **real reciter** (al-Ḥuṣarī or the teacher), never a synthetic voice. Synthetic voice (edge-tts
  `ar-SA-HamedNeural`) is only for prototypes of the explanation.
- No text inside generated images; book pages are blank cream paper.

## 7. Codex prompt style block (images)

Generate with Codex CLI (`docs/CODEX.md`), passing approved images as references (`-i`), e.g.
`samples/persona-approved-faceless.jpg`, `opening-astra/mosque-behind.png`, `layout-grid/b.jpg`:

```
Style: exactly the same stylized flat 2D illustration as the attached references (same reciter: young bearded man,
white kufi cap, light-green robe, face as a smooth profile contour with NO eye, NO eyebrow, NO mouth details), soft grain
texture, rich deep night greens, warm gold used only for lamps and small accents with a gentle glow, calm and reverent,
clean shapes, not realistic. Landscape 16:9. ABSOLUTELY NO text, NO letters, NO Arabic or Latin script, NO calligraphy,
NO numbers, NO logos; all book pages are BLANK cream paper.
```

Put the scene first ("Scene: …", where the empty space for text must be: left of the reciter's mouth for the reading
axis, centred for close-ups), then the style block, then "Save the PNG in the current directory as X.png. Do not write code
to draw it." For a camera move that must land on an existing image, ask for a **zoom-out (outpaint)** of that image
(`opening-astra/mosque-behind.png` was made from `layout-grid/b.jpg`).

## 8. Producing a lesson (workflow that worked)

1. Storyboard the lesson from its script: one concrete scene per teaching step, and the morph that links it to the next
   (`storyboard-u0l4/index.html`). Show it to the owner first.
2. Backgrounds with Codex (2–3 samples first, owner's yes, then the batch).
3. Scenes as HTML pages with a deterministic `draw(t)` (canvas or DOM), recorded frame by frame with Playwright → ffmpeg
   25 fps (`prototype-four-ways-v3/`, `layout-grid/film.html`).
4. Creative openings and bridges can be delegated to **GPT-6.3-Astra** through Codex
   (`codex exec -m gpt-6.3-astra -s workspace-write "Read BRIEF.md …" -i frames…`): write a brief with these rules, give
   it the boundary frames as PNGs and the source pages. Astra cannot open a browser in its sandbox: **the session renders
   the frames, reviews them and sends written feedback** (2–3 rounds were needed: `opening-astra/FEEDBACK*.md`).
5. Assemble with ffmpeg concat (hard cuts on matching frames); lay the narration with `adelay`.
6. Show the owner, then propose the critic (ask before launching it).

U0.L4 assembly: opening 20.2 s | b1 4.0 | Fātiḥa 10 | b2 4.0 | four-ways (trimmed 3.8–42.96 s) 39.16 | b3 3.8 | close-up 9 = 90.2 s.

## 9. Approved material

| What | Where |
|---|---|
| Faceless reciter | `samples/persona-approved-faceless.jpg`, `prototype-four-ways-v3/bg2.jpg` |
| Water / valley world (style direction) | `samples/water-confluence.jpg` |
| Storyboard U0.L4 (ideas, approved «ottimi») | `storyboard-u0l4/` |
| Four ways scene (approved v2, grid v3) | `prototype-four-ways-v2/`, `prototype-four-ways-v3/` |
| Layout grid, stills, scene animatic | `layout-grid/` |
| Opening (mosque → shoulder → isti'ādha → 16:98) | `opening-astra/` |
| Bridges between scenes | `bridges-astra/` |

## 10. Discarded, and why

| Discarded | Why |
|---|---|
| Very minimal directions | "troppo minimalista" |
| Text cards / written explanations | explanations are spoken; text only as part of the scene |
| Text with black stroke pasted on top | looks out of the scene |
| Heavy gold (10.1 v4) / low gold | heavy / "troppo basso": medium gold |
| Realistic face (`samples/persona-realistic-rejected.jpg`) | must be illustrative |
| Closed-eye profile (`samples/persona-closed-eye-rejected.jpg`) | the version with no eye details was chosen |
| Moonlight accent (`samples/accent-moonlight-rejected.jpg`) | gold stays the accent |
| River / channels metaphor for the four ways (`prototype-four-ways/`) | moves well but does not teach the lesson |
| Cross-dissolves between scenes | owner: no `xfade`; morph bridges instead |
| Push-in from the front, exit behind the shoulder | camera changes side, disorienting |

## 11. Open questions for the owner

- Who records the recited parts of the four ways: al-Ḥuṣarī or the teacher?
- Is the waqf sukūn on «ٱلرَّحِيمْ» acceptable in the four ways scene?
- Passive quizzes inside the video: confirmed?
