# Episode U0.L2 «ما هو علم التجويد؟», anime v1 (2026-12-21)

First episode in the anime direction (owner 2026-12-21, «procedi fai il video»; no paid video generator: «non ho chiave
per altri modelli video a pagamento»). 4:37, 1280×720, 25 fps. The mp4 is not in git (sent to the owner); rebuild it:

1. Key frames: Codex (`codex exec … -i ref/anime.jpg ref/sheet-student.png ref/sheet-teacher.png`), one per row of `shots.tsv`
   with the style block `STYLE.txt`; character sheets `kf/sheet-*.jpg`. Saved here as JPEG (`kf/`); the renderer reads PNG
   1664×936 from `kf/*.png` (convert back with ffmpeg).
2. Depth: `python depth.py <depth-anything-v2-small.onnx>` (onnx-community/depth-anything-v2-small) → `depth/`.
3. Narration: `GEMINI_API_KEY=… python tts.py U0.L2.json` (voice **Orus**, gemini-2.5-pro-preview-tts) → `audio/orus-*.wav`.
   Recitations from everyayah.com: `Husary_Muallim_128kbps/001002.mp3` (teacher, taḥqīq), `Husary_128kbps/001002.mp3`
   (listen, tadwīr), `Abdurrahmaan_As-Sudais_192kbps/001002.mp3` (**ḥadr placeholder**), `Husary_128kbps/073004.mp3`.
4. Text: `python ep.py jobs && node text.js txt/jobs.json txt` (Amiri Quran / Amiri from `app_flutter/assets/fonts`,
   Uthmani text from quran.com in `verses.json`).
5. Render: `python ep.py render` (needs numpy + opencv), `python ep.py assemble` → `out/U0.L2-anime-v1.mp4`.

How it moves (code animation, no video model): 2.5D camera on the depth map (parallax), breathing / robe and grass wind /
water ripples as displacement fields, lantern flicker, light sweep, dust motes, stars; Arabic composited on the surfaces
(tablet, mushaf pages, sky, water) before the camera so it moves with the scene; word-by-word highlight on the recitation
(timings split evenly over the detected speech, by letter count). Cuts between shots (anime grammar), no cross-dissolves.
