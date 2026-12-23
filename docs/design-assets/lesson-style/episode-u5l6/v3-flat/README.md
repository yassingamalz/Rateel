# U5.L6 v3, video B: flat world with anime light

Same morph engine, narration, timing and story morphs as `../v3/` (video A, painted world); only the world and its elements change, so the owner can compare the two.

- `world.py`: parallax layers of simple silhouettes under one camera; `cel()` adds hard-edged shadow, light side and rim, because the owner wants the elements "flat, but not too flat, with a sense of anime".
- `lessonF.py`: lesson and scenes; `mF.py`: engine (from `m9.py`); `img.sh`: Codex prompts for the elements.
- Letters are always flat, never 3D.
- `draw.py`: sea, garden, lanterns, shell and boat, drawn as vectors in code because ChatGPT's image limit was reached (also draws the painted-look boat of video A). They can be replaced by ChatGPT images with `img.sh`: same file names and order.
- Nothing may pass over or near the letters: fish swim above and below them, and only low bushes cross the foreground while a word is changing.
