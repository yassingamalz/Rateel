# Next steps: the screens left «for the future» (active stream, owner 2026-12-01)

**Owner, 2026-12-01:** the screens that were postponed «to the future» are built now; work only on the technical / visual
side of the app (screens), the other streams wait (`README.md`). Workflow per screen: plan with the references and a
screenshot sheet → owner's «sì» → build (dark + light, RTL, landscape) → review page captures → critic only if the owner says
yes → APK.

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
