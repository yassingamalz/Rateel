# Generating images with Codex CLI (standard from 2026-12-19)

From 2026-12-19 every image the project needs (lesson-video backgrounds and illustrations, app assets, store art)
is generated **by the Claude session itself** with OpenAI Codex CLI. Codex is logged in with the **owner's ChatGPT
account** (no API key), so usage counts against the owner's ChatGPT plan. The owner no longer has to paste prompts into
ChatGPT and send the images back; they confirm samples, then the session goes on.

## Every session: install and log in
The cloud container is ephemeral, so this is needed **at the start of each session** that generates images.

1. `npm i -g @openai/codex` (Node is preinstalled; tested with codex-cli 0.179.0).
2. `codex login status`. If it says «Not logged in», run in the background
   `codex login --device-auth > <scratchpad>/login.log 2>&1 &`, read the log and give the owner, in the chat,
   the link `https://auth.openai.com/codex/device` and the one-time code (valid 15 minutes; if it expires, kill the
   process and start it again for a new code). The owner signs in on their own device.
   Never ask for passwords or tokens in the chat.
3. Check with `codex login status` → «Logged in using ChatGPT».

## Generating an image
```
codex exec --skip-git-repo-check -s workspace-write \
  "Generate an image using your built-in image generation tool: <prompt> <STYLE>. Save the PNG in the current directory as <name>.png. Do not write code to draw it." \
  -i <reference1.jpg> <reference2.png> < /dev/null > <name>.log 2>&1
```
- Put the prompt **before** `-i`: `-i` takes several files and would swallow the prompt.
- `< /dev/null` stops Codex from waiting for stdin.
- Several generations can run in parallel (`&` + `wait`); one image takes about a minute and about 7k tokens.
- Raw outputs also land in `~/.codex/generated_images/<session>/`.
- The model reported by Codex is `gpt-6.3-astra`.
- **Always look at the result** (a contact sheet with ffmpeg `hstack`/`vstack` is cheaper than opening each image).
- **Samples first**: show the owner 2–3 images and wait for a yes before a batch.

## Style block for the lesson videos
Attach `lessons-video/engine/img/i03.jpg` (and an approved new image) as references and append:

```
Style: match the attached reference images exactly - flat vector-like digital illustration, deep night-green palette
(#0b2e22 to #1f5a3f), warm gold glow accents (#f3c25a), soft layered hills and clouds, tiny stars, calm and reverent mood,
gentle gradients, no harsh outlines. It is a video background: keep the central area calm, dark and uncluttered because
Arabic text cards will be placed over the center. Landscape 16:9, 1920x1080. ABSOLUTELY NO text, NO letters, NO Arabic or
Latin script, NO calligraphy, NO numbers, NO people, NO logos.
```

Rules:
- **No text in generated images, ever.** Arabic letters, tashkīl and Quran text are drawn by the engine with real fonts
  (Amiri Quran, Kufi); an image model gets Arabic wrong.
- **Composition (learned on U0.L4, 2026-12-19):** the engine's cards cover about 13–87 % of the width and 15–80 % of the
  height, and the caption bar sits at 88–97 % of the height. A subject placed at the bottom centre is hidden. Put the subject
  at the **left or right edge, mid height** (like `i11.jpg`), or make the image a pure mood background. Listen steps show the
  background much more (lighter shade): they suit a clear subject on one side.
- Convert to 1440×810 JPEG (`ffmpeg -i x.png -vf scale=1440:810 -q:v 3 x.jpg`) under
  `lessons-video/engine/img/lessons/<lessonId>/`.

## App assets
The app's generated assets are SVG from 2026-11-29 (`docs/flutter/LESSONS-LEARNED.md`). For those, ask Codex for an SVG
file (it is a coding agent too) or generate a raster reference and redraw it as SVG; keep `docs/flutter/DESIGN-SYSTEM.md`.
Raster assets (store art, illustrations) follow the same flow as the videos.

## Video
Lesson videos stay on the HTML «morph» engine (`lessons-video/engine`, branch `ccr-8113d18b-mk2r5u`): exact tashkīl,
Uthmani verses from quran.com, al-Ḥuṣarī recitation and word-by-word sync need exact control. Codex images are used as
per-step backgrounds through the optional step field `"bg": "lessons/<lessonId>/<name>"` (no extension). Steps without `bg`
keep the shared backgrounds `i03…i19`.

## Text inside the scene (owner, 2026-12-19)
The owner wants the lesson videos to be **illustrated videos**: words may appear, but in the app's style and **inside the
scene**, never pasted on top in boxes («sembra molto brutto»). Today's engine still shows glass cards; a prototype of the
integrated look (title written right-to-left in gold Kufi with light motes rising from the mushaf; each word lit above its
lantern on a beam of light) was made on 2026-12-19 and sent to the owner. Next: the owner's verdict, then the engine is
rebuilt step type by step type on that look, and each image is generated **with anchor points for its words** (lanterns,
path, mushaf, sky band) instead of an empty centre. Text stays live (fonts), never inside the generated image.
