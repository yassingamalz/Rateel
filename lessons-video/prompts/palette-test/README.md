# Palette test for the lesson-video illustrations (2026-12-02)

**Why.** The owner likes the ChatGPT illustrations (22 PNG, emerald + gold, «golden light = sound», faceless head
cutaways and landscape metaphors) better than the 66 draft videos, and asked whether lessons may use other colours than
the app («non è detto che devono avere il colore dell'applicazione»). Claude's view: yes, change the palette (per unit),
keep the grammar fixed: same drawing style, gold glowing light always = sound, upper third empty for the engine's
Arabic text, no text / faces in the image. This test shows the same two scenes in four lights.

**Route (owner, 2026-12-02): zero cost.** Generation runs on Google Flow (Nano Banana is free there) with a Chrome
batch extension (ZAPI FLOW: one prompt per line, images downloaded one by one). The Gemini API key of the `plainsight`
environment works for Nano Banana too, but image models have **no free tier** on the API (two test images were made:
`ref3-palette-dawn.jpg` is the first one, text only).

## Files
- `flow-prompts.txt`: 8 prompts, one per line: river × (emerald dusk, blue dawn, night, desert), then domes × the same four.
- `references/ref1-style-river.jpg`: ChatGPT «Golden River Through Emerald Hills» (style reference).
- `references/ref2-style-domes.jpg`: ChatGPT «Still and Moving Domes at Dawn» (style reference).
- `references/ref3-palette-dawn.jpg`: Gemini API test (blue-dawn palette the owner liked).

## How to run (owner)
1. New Flow project, image model Nano Banana, 16:9.
2. Add `ref1-style-river.jpg` and `ref2-style-domes.jpg` as reference images (ingredients); `ref3` only if the dawn
   prompts drift back to green.
3. Paste `flow-prompts.txt` in the extension, start, send the 8 images back (zip) to the session.

Result goes to the lesson-videos page with the owner's pick of palettes.
