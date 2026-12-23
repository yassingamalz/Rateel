# Episode U5.L6 «الإِقْلَابُ» (all morph, v1)

One uninterrupted take, about 3:38, 1920x1080 at 25 fps: nothing is cut, faded or replaced, every shape turns into the next one.
The rule is a change (nūn → mīm), so the form of the video says the same thing as the lesson. The mp4 is sent to the owner, never committed.

## Files
- `m7.py`: the engine, reusable for any lesson. `lesson.py`: this lesson (what turns into what, and on which spoken word).
- `U5.L6.json` script, `tts.py` narration (Gemini TTS, Orus), `align.py` → `align.json` word times, `text6.js` Arabic as transparent PNG, `img.sh` Codex images.
- `img/`: Codex images (JPG here; the engine reads PNG: convert back first).
- Not in git: font `txt/hafs.woff2` (KFGQPC Hafs), narration, recitation (Husary, everyayah 128 kbps), ambience.

## How the morph works
1. A state ("plate") is Arabic text, an illustration or a vector shape. It is sampled into 4,500 drops with their colours.
2. Near-optimal transport pairs the drops of two plates: recursive halving, then swaps that shorten the way (about 1 s per morph; the exact assignment took minutes).
3. Drops travel right to left with a small delay and with their neighbours, are drawn as a liquid (blur + threshold) with a soft sheen, and hand over to the crisp plate at both ends. Resting text is always the real font, never the liquid.
4. If two plates share most of their shape (نۡ → نۢ, عٞ → عُۢ) the letter stays still and only the mark changes.
5. Several tracks run together; a track can be born from another one or melt into it (`src` / `into`).
6. The landscape is six height curves that bend into the next landscape (mosque, hills, open book, waves, hall with arches, steps).

`python m7.py text`, `still <seconds…>`, `render <k> <n>` (n parts in parallel), `assemble <n>`.

## Chain
moon and star → ن → نۡ → الْقَلْبُ → الإِقْلَابُ → chrysalis → butterfly → نۡ beside ب → م → ب → one word / two words → نۡ → م joining ب → reciter and verses (27:8, 2:33, 22:61) → نۢ and عُۢ → quiz → lips → gap → four ghunna levels → reciter (5:38) → quiz → summary → ن → moon and star.

## Rules learned
- KFGQPC Hafs draws «؟» as an āyah marker: write it as `<q>؟</q>` (another font).
- Qur'an text is from quran.com (`text_qpc_hafs`), word times from its Husary segments; no whoosh and no ambience under the recitation.
- Keep long tails (م, ع) and captions apart: check the still at rest.
