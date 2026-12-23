# U5.L6 «الإِقْلَابُ» v2: a journey through one world

Owner's notes on v1 (2026-12-23): keep the morph, it is «fantastica»; richer backgrounds made with ChatGPT; the morph looked 3D while the rest was flat, so make the 3D belong to the animation; name the rule «الإِقْلَاب» (like «الإِخْفَاء»), never «الْقَلْب»; more images like the butterfly; morph while passing under/over from one screen to another; better highlighting of what is being read. To be done gradually: the first sample is steps s01-s05 (62 s).

- **World** (`img/A..E`, Codex): each screen is painted as the continuation of the previous one (city sky → garden below → lake to the right → under the water → mosque hall). `depth.py` gives a depth map; near planes move faster. The camera path is `CAM` in `lesson8.py`; leaves or bubbles pass near the lens at each move.
- **One material** (`solid` in `m8.py`): letters at rest and drops in flight have the same soft relief and thickness, so nothing changes style when it morphs. The cloud of drops turns in space like a ribbon; the foreground turns slightly in perspective. Butterfly wings beat in perspective.
- **Images of change**: chrysalis → butterfly = the word's meaning; pearl closing in its shell = the mīm hidden with ghunna; one bubble = one word, a bubble that divides = two words.
- **Reading highlight** (`Verse`): waiting words quiet; the word being read rises, fills with gold right to left, has light behind and a bead running under it; the نۢ and its ب turn mint and an arc joins them during the ghunna.
- `img/*.jpg` must be converted back to PNG for the engine. Font, audio and depth maps are not in git. `m8.py` also reads `../ep7/img/plants.png` (= `../img/plants.jpg`).
