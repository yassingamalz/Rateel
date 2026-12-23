# Episode U6.L1 «الْمَدُّ الطَّبِيعِيُّ» (anime v1)

18 shots, about 3:57, 1920x1080 at 25 fps. The mp4 is sent to the owner as a file, never committed.

## Pipeline
1. `gen.sh <id>`: key frame with Codex from `shots.tsv` + `STYLE.txt`. `pose.sh <id>`: the next drawing of the same shot from `poses.tsv` (2-3 per action).
2. `depth.py` (Depth Anything v2 small, ONNX): depth map for the light parallax.
3. `align.py` (faster-whisper): start time of every narrated word → `align.json`. Text appears and fills with gold on these times.
4. `r6.py text`: Arabic as transparent PNG @2x (Playwright, KFGQPC Hafs embedded as data URL). `r6.py sounds`: wind, water, bead click, chime (synthetic, no music; none under the recitation).
5. `r6.py anim`: each drawing is aligned to the key frame and pasted only where it differs, then `rife.py` (RIFE 4.9, ONNX) makes 5 in-betweens between two drawings.
6. `r6.py still <shot> <seconds>` to check, `r6.py render`, `r6.py assemble`.

Fonts, ONNX models and audio are not in git (font: KFGQPC Hafs `txt/hafs.woff2`; recitation: Husary, everyayah 128 kbps; narration: Gemini TTS Orus). The scripts read PNG: convert the JPGs of `kf/`, `pose/`, `sprites/` back first (`sprites/hand.jpg` → `w/hand/hand.png`, `walk.jpg` → `w/walk/walk.png`).

## Rules learned
- Ask Codex for **small** steps between drawings: RIFE ghosts on big jumps and on thin hanging things. The rosary is therefore moved by the engine as a pendulum (`sway`), its drawings are not used.
- Limit a drawing to the region that must move (`LIMIT`), so surfaces that carry text never shift.
- Hands that write and walking characters are sprites on magenta; a sprite's arm must be long enough to leave the frame.
- Text is measured against moving props (string, moon, rope) at several times, not only at the first frame.
- `kf/m08.jpg` is a second version with five frontal risers, so the five measures can be written large on them.
