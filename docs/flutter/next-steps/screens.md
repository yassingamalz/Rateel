# Next steps: the screens left «for the future» (active stream, owner 2026-12-01)

**Owner, 2026-12-01:** the screens that were postponed «to the future» are built now; work only on the technical / visual
side of the app (screens), the other streams wait (`README.md`). Workflow per screen: plan with the references and a
screenshot sheet → owner's «sì» → build (dark + light, RTL, landscape) → review page captures → critic only if the owner says
yes → APK.

## Comparison of the whole app with every reference (2026-12-02)
Web review build of `master` (4de3bed) captured at the owner's phone size (884×411, DPR 2.625) with
`tools/flutter-review/capture-review.js`; 09 from its v2 compare on `flutter/09-on-102`. Pairs (reference | app) are on the
screens page (files `cmp/*.jpg`). Result:
- **Match the reference** (owner-approved deviations not counted): 03, 04, 05, 06, 07 (not available), 08 dark/light, 10, 10b,
  25 pass/fail, 11, 13, 13 level page, 14, 22, 24 dark/light, 27, 28, 29 layout, 30 a/b/c, 31, 31 reminder; 23 has no reference.
- **Small gaps found:** 29 shows «الترتيب 15» for a new learner with 0 points (rank from the mock leaderboard); 12 listening
  challenge uses the mic icon (reference: headphones), same for the rail item «التدريب» (31 reference: headphones); 07 lesson 1
  plays a YouTube episode about «الإقلاب» (data, lesson-videos stream).
- **Missing:** 15–21 guided lesson; **two rail items still open 14 «coming soon»: «القرآن» (Quran reader) and «الشهادات»
  (certificates)**, proposed as new screens; 09 not yet in `master`.
- **Second reference set for the guided lesson:** `lesson-production:docs/design/glassy-gamified/chatgpt-lesson-10-1/`
  (15 screens made by ChatGPT from the app screenshots: large type, segmented bar, narrator line with «متابعة»). It covers
  the step types 15–21 lack (levels, letters, transform, warning, repeat with the mic); the 66 scripts use 11 step types
  (listen 168, quiz 141, definition 137, compare 103, summary 66, intro 66, levels 61, points 55, letters 52, transform 51,
  split 17). Proposed: plan the guided player on the 10.1 set, 15–21 only where it lacks a step.
- Owner's answers on the page (`answers/r1`) were empty on 2026-12-02; page republished with the comparison and 8 questions.

## Screens still missing or postponed (from `SCREENS.md`, `BACKLOG.md`)
| # | Screen | Today | References | Size |
|---|---|---|---|---|
| A | **15–21 guided lesson** (start, concept, definition, quiz, comparison, verse listening, summary) | postponed 2026-11-27; owner's preview on `flutter/15-21-guided-lesson` (APK 1.0.445, old `master`, outside the process) | `lesson-production:docs/design/glassy-gamified/screens/15…21-lezione-guidata-*.webp` (+ `flat/` variants), Angular `guided-lesson` | large: 7 screens, one player |
| B | **09 recitation** | built, on `flutter/09-on-102` (09 + #102), phone verdict pending | `09-lezione-pratica-recitazione-*.webp` | small: PR + E5 (12 → 09) + M09 |
| C | **New question types inside 10** (the bank holds them, the app skips them): matching (88), audio single choice (24) and audio comparison (19), tap the verse span (23), visual recognition (22), text input (9) | not built; ≈ 470 bank questions excluded | to design (ChatGPT references from the 10 screenshots) | medium: one widget per type |
| D | **11 leaderboard / 27 badges redesign** | owner: «not now» (r3–r8) | `screens/13-achievements/redesign-2026-11-28-*` | medium |
| E | **States not drawn yet**: offline / no network (07 video, 22 audio), download error, empty course | partly (07 «video not available») | to design | small |
| F | **Small leftovers**: 22 «word light» switch in 23, splash heartbeat (01), 13 gift icon, 14 brown panel in light | backlog | existing | small |

**Note on A:** the guided lesson's step kinds (intro, concept / definition, quiz, comparison, verse listening, summary) are the
same as the step types of the 66 lesson scripts (`ccr-8113d18b-mk2r5u:lessons-video/content/*.json`: intro, definition, points,
compare, listen, quiz, summary). The guided lesson can be **an interactive player of those same JSON files** (the learner
answers the quiz instead of watching it), so every lesson gets both a video and a guided version from one source.

## Proposed order (owner to confirm)
1. **B 09** (almost done; unblocks the 12 challenge and M09).
2. **A 15–21 guided lesson**, as a player of the lesson JSON: plan with the 7 references + the JSON step types; one branch
   `flutter/15-21-guided-lesson-v2` from `master`.
3. **C question types** (matching and tap-the-verse first: most questions, no audio needed).
4. **E states**, **F leftovers**. 5. **D** only when the owner says.

## Before building (rules)
- Plan file per screen in `docs/flutter/screens/<nn>-<slug>.md`, shown to the owner with screenshots; no visual work before «sì».
- References are visual only (`LESSONS-LEARNED.md`); one style (`DESIGN-SYSTEM.md`); conflicts → `STYLE-CONFLICTS.md`.
- New assets: ChatGPT prompts pasted in the chat, the owner generates them.
- Performance rules for new screens (`PERFORMANCE.md`): images decoded at display size, no animated blur.
