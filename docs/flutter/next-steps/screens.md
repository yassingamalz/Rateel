# Next steps: the screens left «for the future» (active stream, owner 2026-12-01)

**Owner, 2026-12-01:** the screens that were postponed «to the future» are built now; work only on the technical / visual
side of the app (screens), the other streams wait (`README.md`). Workflow per screen: plan with the references and a
screenshot sheet → owner's «sì» → build (dark + light, RTL, landscape) → review page captures → critic only if the owner says
yes → APK.

## Owner, 2026-12-02: missing screens only; guided lesson to the far future
- **Approved screens are not compared with their references again** (owner: «abbiamo già confermato»). The comparison of
  2026-12-02 (pairs `cmp/*.jpg` on the page) stays only as a record; its small findings are in question 13 of the page.
- **15–21 guided lesson: far future** (owner): it is what the videos, reading, listening and test lessons already do.
- The stream is now **the screens that are missing in the app**. Screens page republished (doc **`answers/r2`**): one question per
  missing screen (fai adesso / più avanti / non serve), each with the app capture of where it would open (red box).

| Id | Missing screen | Where it opens today | Claude's pick |
|---|---|---|---|
| cert | **Certificates** (one per completed course, name from 30, date, score; save / share) | rail «الشهادات» → 14 coming soon | now |
| quran | **Quran reader** (surah list, tajweed colours, tap a word = rule, audio with the chosen reciter) | rail «القرآن» → 14 | later (14 stays) |
| offline | **No network / load error** states (shared: icon, line, «retry», «skip for now») | 07 «video not available» only | now |
| about | **About, sources and credits** page (book, reciters, AI notice, privacy, contact) | 23 «عن التطبيق» = small dialog | now |
| glossary | **Rules glossary** (all rules: colour, definition, example, audio) | 08 panel shows the lesson's rules only | later |
| mistakes | **Mistakes review** inside 31 (wrong answers of 10 / 22 come back) | — | later |
| placement | **Placement test** after 30 for «متوسط / متقدم» | 30 gives a suggested course only | later |
| rate | Rate-the-app popup | — | later |
| downloads | Downloads for offline use | — | later |
| search | Search of lessons and rules | — | no |
**Owner's answers (r2, 2026-12-02):** now = offline, certificates (template by ChatGPT), about, glossary, mistakes, placement,
rate; later = quran, downloads; no = search; fixes all done; 09 in PR #107. Prompts: `prompts/missing-screens/images.txt`.
Also on the page: 09 phone verdict (Q1), new question types in 10 (Q12), small fixes (Q13: 29 rank 15, 12 / rail icons, 12
recitation challenge → 09). Proposed order of the «now» items: 09 → offline → certificates → about → small fixes.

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

## State at the end of 2026-12-02
Built and approved from the app's pieces: offline 07, about (placeholders), rate popup, mistakes review (tests), certificates
(drawn in code, PDF), placement test (PR #107); rules glossary (PR of `flutter/glossary`). Left: owner's phone-check fixes,
new question types in 10 (bank first), listening mistakes, placeholders, small leftovers — see `NEXT-SESSION.md` and BACKLOG.


## Round 3 (2026-12-02, screens page doc `answers/r3`)
**Owner:** focus on the screens only; the **new question types of 10 moved to the bank stream** (`question-bank.md`); every
question for the owner goes on the stream page, never as a list in the chat. PR **#109** (stacked on #108 → #107): placement test
without right / wrong until the end, «+10» clear of the play button (22 / 31), light listening word coloured amber.
Page republished with mockups (images also in `screens-r3/`): **level-up celebration** (popup: 13 level medal with the new number,
gold rays, «مستوى جديد!», level name, points, «متابعة» + «عرض المستوى»; shown after the 24 end card), **streak flame** (chip
also in 22 / 31; the 10 banner covers the question text; the «+🔥🔥🔥» chip is dense), verdict on the three fixes, when the APK.
**Next:** read `answers/r3`, build what the owner approves, then listening (22) mistakes in the 31 review, then one APK.

## Round 4 (2026-12-02, `answers/r4`)
r3 applied: fixes approved; level-up via ChatGPT (P1–P2, `prompts/levelup-flame/`), after the end card; 10 streak flame in the
app's gold (P3–P4 optional); no APK until the owner asks. Waiting: owner's ChatGPT images, verdict on the gold flame.

## Round 5 (2026-12-02, `answers/r5`, no questions)
r4 applied: listening review approved; flame → ChatGPT (P3–P4); level-up only on the lessons page (06), never over a lesson; end
stars only after question lessons and practice. Waiting for the owner's ChatGPT images (attachments sent in the chat).

## 2026-12-02, owner's ChatGPT images
Level-up celebration and «نور الاستمرار» (lantern, star stages) built; 24 day-streak flame replaced; all images in the shared
library (`ASSETS.md`). Captures in `screens-r6/` (sent in the chat: the owner cannot download files from the page). Waiting for
the owner's verdict; APK only when asked.

## 2026-12-02, owner's notes on «نور الاستمرار» and the level-up
Lantern = days streak on 03 (built); answers streak = gold chain (built); level-up: tuned, waiting for the skyline strip (P5).
Captures `screens-r7/`.

## Round 10 (2026-12-02, `answers/r10`)
All of this stream's work up to r9 approved and merged (#107, #108, #109). The page now asks, with a capture each, which small
leftovers to do (selector colour, word-light switch, splash heartbeat, gift icon, 14 panel, rail SVG, placeholders): next session.

## Round 11 (2026-12-02, `answers/r11`)
r10 had no saved answers; owner «vai» → Claude's picks built: light selection rim in copper (27, certificates) and the splash heartbeat (two beats, 2 s). Others later (2 word light, 5 panel 14, 6 rail SVG, 7 placeholders); 4 gift already done. Captures `screens-r11/`; the page asks the verdict. APK only when asked.

## Round 12 (2026-12-02, `answers/r12`)
r11: splash ✅; selection «troppo forte» → thin lighter copper (A) in the app, B / C for comparison (`?selRim=`). Page asks A / B / C. Captures `screens-r12/`.
r12: owner picked **A** (already in the app). PR + merge into `master` at the owner's request; APK sent.
