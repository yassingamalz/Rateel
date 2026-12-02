# Next steps: lesson videos (ACTIVE stream from 2026-12-02, owner: «il prossimo filone sono i video delle lezioni»)

**State 2026-12-01:** style 10.1 v4 «morph» approved (r7); voice **Orus**, sometimes Algenib (r8). Branch
`ccr-8113d18b-mk2r5u` (another session): `lessons-video/` with the spec, the engine, **66 lesson scripts (JSON, from the book)
and 66 draft videos** (free voice Hamed, 2–4 min, chapter files in YouTube format), **1.1 GB of mp4 committed**. Markdown drafts
10.2–10.4 on `lesson/10-2-meem-sakina`. Nobody has reviewed the 66 yet. Questions are on the decision page round 9.

1. Owner watches a sample (5–6), notes for the engine; then a video review page for the owner and the teacher.
2. One script source: the 66 JSON (port the extra parts of the Markdown drafts: muṣḥaf marks, mistakes cards).
3. mp4 out of git (keep scripts, engine, chapters; videos are rebuilt); PR of the branch without the mp4.
4. Voice Orus only on approved scripts (Gemini key as an environment secret, daily quota).
5. Hosting: unlisted YouTube proposed; chapters = the 07 sections (`sections: [{start, end}]` in the lesson data).
6. Wire into the app: needs the **single curriculum map** (app courses / units ↔ curriculum U0–U12, 66 topics).
7. Higgsfield only for stories and a few organic lesson shots, when its kit is green.

## 2026-12-02: direction from the ChatGPT illustrations
- Owner sent 22 ChatGPT illustrations (emerald + gold, golden light = sound, faceless head cutaways for the nasal
  passage, landscape metaphors: river, ripples, domes, twin paths). «Forse è lo stile o la direction che mi piace di più»;
  no text in them: the engine overlays the Arabic. Prompts still to be made systematic.
- ChatGPT's own idea is on branch `design/lesson-motion-nun-meem` (owner's account, 2026-11-30): **only a README**; its
  archive (21 illustrations, 2 storyboard boards, 7 GIFs, `manifest.json`) was never pushed. Ask the owner for it.
- Generation: **zero cost** (owner): Google Flow + a Chrome batch extension (ZAPI FLOW). Gemini API key (env
  `plainsight`) works for Nano Banana but is paid (no free tier for image models). Automation later: Flow → motion
  (Veo) or Higgsfield once the stills exist.
- Colours: lessons need not use the app palette (owner); proposal: one palette per unit, fixed grammar. Test in
  `lessons-video/prompts/palette-test/`.
- **Letters must appear (owner, 2026-12-02)**: not plain written text but letters «morphed», in the style of the
  scene. Plan: the engine draws them (Amiri Quran outlines, as in 10.1 v4), as golden light with the same glow as the
  AI gold, and morphs them from / into the scene's gold element (dome → nūn, river curve → nūn bowl, ripples → shadda).
  AI images stay letter-free; prompts must leave the spot where the letter appears. Quick mockups shown in chat
  (letter over domes, river, head cutaway).
- **First Gemini/Flow run of the U5.L1 prompts (owner, 24 samples, 1376×768)**: letters mostly right (نّ مّ with shadda,
  نْ with sukūn vs نَ with fatḥa on the domes), one river-drawn nūn malformed, letter reflections in the water garbled.
  Weak points: pastel daytime sky lowers the gold glow; heads differ in every image (one with a real face and hair:
  breaks the no-face rule); mosque, hills and sun change between shots (no continuity for morphs). Proposal: one approved
  master background, then Nano Banana *edits* of that plate for each shot; one fixed head design; no letter reflections;
  deeper sky; upscale to 1920×1080.
- **Code-only flat 2D video (owner, 2026-12-02: «generate the first lesson with Claude, flat 2D»)**: new template
  `lessons-video/engine/flat.html` (`render.py <id> --template flat` → `videos/<id>-flat.mp4`). The whole world is SVG
  drawn in code: dawn sky → sunset in the summary, sun, clouds, three hill layers, mosque, lake with shimmer, palm fronds,
  grass; gold light = sound (river, domes, waves, ripples synced to the recitation, terraces for the ghunna levels);
  faceless head cutaway with the airflow through the nose; the lesson letters grow out of the river's light (flubber
  circle → Amiri Quran outline) and split into نْ + نَ over a still and a vibrating dome. Optional `scene` per step in the
  lesson JSON (`head`, `river`, `domes`, `wave`, `ripples`, `calm`, `twin`, `terraces`). Prototype: U5.L1, free voice Hamed.
