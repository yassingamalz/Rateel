# Prototype: U0.L4 scene «four ways» (s07)

Animated proof of the lesson-video morph idea (2026-12-20). One Codex illustration (`source-full-river.jpg`,
the valley with the full river of light) is the only artwork. The code decides, frame by frame, where the river
has water:

- `geom.py` extracts the river from the illustration (gold hue mask), skeletonises it and builds the centre line
  from the source (mihrab arch, s = 0) to the mosque (s = 1); the bridge (basmala) is at s ≈ 0.25–0.43.
- `render.py` builds a «dry» plate (dark riverbed, glow removed), then for every frame shows the original water only
  where the river is visible. Gaps open from their centre (the water recedes into pools, qaṭʿ) and close by flowing
  downstream (waṣl). Pool ends are rounded with the local river width. A slow shimmer runs downstream, four stones
  on the near bank light up one per way, the camera pushes in slowly.
- `events.json`: timings taken from the free-voice word boundaries (`tts.py`, edge-tts ar-SA-HamedNeural), with a
  1 s pause added before each «ثُمَّ».

Timeline: full river → «قَطْعُ الْجَمِيعِ» two gaps open (three pools) → «وَوَصْلُ الْبَسْمَلَةِ بِالتِّلَاوَةِ» gap 2 fills →
«وَصْلُ التَّعَوُّذِ بِالْبَسْمَلَةِ» gap 1 fills, «وَقَطْعُهَا» gap 2 opens → «وَصْلُ الْجَمِيعِ» gap 2 fills.

Rebuild: `pip install numpy scipy scikit-image opencv-python-headless networkx edge-tts`, put `s06.png` (full-size
source) next to the scripts, run `python3 geom.py`, `python3 tts.py`, pad the audio as described, `python3 render.py`.
The mp4 is not committed (videos stay out of git).
