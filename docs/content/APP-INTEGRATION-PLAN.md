# Content bank → app tests: plan v1 (2026-11-30, Claude; waiting for the owner's yes)

Priority 5 of the decision page (round 2; round 1 answer «sì, prepara il piano»). Questions C1–C5 for the owner are on the
decision page (round 3, db `plan/r3`); the «suggestion» of each is written here. No code before the owner's yes.

## What exists (counted 2026-11-30)
- `docs/content/`: 13 editorial units (U0–U12) / 95 topics (66 of scheme A + supplements `X-*`), batches 01–99.
- About 1000–1380 question entries (a first count of the files finds 985 with an answer key: singleChoice 903, multipleChoice 45,
  audioSingleChoice 24, visualRecognition 10; the hand-offs also list trueFalse, matching, tap-verse items in other shapes).
- **None approved.** Statuses: editorial_draft, draft_pending_book_check, blocked_until_example_review / source_review /
  audio_text_and_question_review / asset_review; ~400 entries carry no status or topicId field (they inherit them from their file).
- The app: 12 courses (أساسيات التجويد, النون والميم المشددتان, مخارج الحروف, النون الساكنة والتنوين, الميم الساكنة, المد الطبيعي,
  المد الفرعي, مد البدل, المد العارض للسكون, المد اللازم, القلقلة, تجويد متقدم); tests read `assets/data/test/*.json`
  (singleChoice / multipleChoice / trueFalse / textInput, `passingScore` 70) with a few demo questions.

## Proposal
1. **Converter** `tools/content/build_bank.py` (no hand edits): reads every batch, normalises to one schema (id, topicId,
   objective, difficulty, type, text, options with stable ids, correct ids, explanation, verse ref, status, variantFamily),
   reports duplicates, missing topicIds, broken refs, counts per topic / type / status; writes `assets/data/bank/<course>.json`.
2. **Crosswalk** `docs/content/crosswalk.json`, topic → app course / unit. **C1** (suggestion): keep the 12 app courses and map the
   topics onto them; topics with no course (e.g. صفات الحروف, الوقف والابتداء, رسم المصحف) wait for new courses decided later.
3. **Test selection** in the test lesson (10): N questions per attempt from the unit's bank, stratified by objective / type /
   difficulty, no two of one variantFamily, options shuffled with stable ids, frozen per attempt; unseen first, then least recently
   seen (history in `ProgressStore`); the demo questions stay as a fallback when a unit has no bank. **C4** (suggestion): 10 per test,
   passing 70 %.
4. **What is shown**. **C2** (suggestion): only approved questions in the store build; review builds (`RATEEL_REVIEW`) also show
   drafts, with a small «مسودة» mark, so the owner can try them on the phone.
5. **Approval**. **C3** (suggestion): a review artifact page (like the screen review page) listing each question with its topic,
   source and answer, buttons approve / fix + note; Claude reads the verdicts back and sets the status in the bank. A qualified
   tajweed reviewer approves, not Claude.
6. **Question types**. **C5** (suggestion): v1 only singleChoice / multipleChoice / trueFalse (≈ 95 % of the bank); audio, visual,
   matching, tap-verse later as their own question screens (audio needs the verified clips).
7. Order: converter + report → crosswalk (owner checks) → selection in 10 with drafts in review builds → approval page.
