# The three sample Shorts (2026-12-25)
1080x1920, 30 fps, 15-18 s. Needs a checkout of the branch `lessons` (engine, emblem, fonts, verses) and `lessons/tools/setup.sh`.
```
LES=<checkout>/lessons SRC=$PWD/img; export LES SRC; mkdir -p txt; node text.js $LES txt
~/lessons-venv/bin/python shorts.py still 2 0 14.8     # single frames, out/
~/lessons-venv/bin/python shorts.py film 1             # out/short-1.mp4, about a minute; then check.py 1 2 3
```
| | Idea | Recitation | Leads to |
|---|---|---|---|
| 1 | Do you begin every sura with the basmala? Yes, except at-Tawba (rule from U0.L5). Made new: the owner refused the first frame with the closed mushaf | al-Husary 1:1, each word lit as heard | lesson 5 |
| 2 | Where is the madd? First listen, then the small alif and the ya are lit | al-Husary 1:3, twice; madd at 1.10-1.45 and 2.26-2.75 s of the file (spectrogram) | lesson 2 |
| 3 | How breath becomes a letter: folds, then lips, then م; painted head of U1.L2 | none | lesson 7 |

Voice: Orus, `lessons/tools/tts.py`, `script.json`. Checked: bed 27 dB under the voice, about -15 LUFS, no frozen frames, transcribed by Gemini.
Words stay above y 1700 and off the right edge, where YouTube puts its buttons. No teacher has seen them.
