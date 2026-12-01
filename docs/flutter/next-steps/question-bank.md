# Next steps: question bank (waiting; the owner works on the screens first)

**State 2026-12-01:** 913 questions in the app (`assets/data/bank/`, singleChoice 649, trueFalse 229, multipleChoice 35),
shown only in review builds with «مسودة»; pre-check 803 clean, 21 high flags; approval page
https://claude.ai/artifact/YRv6PM5ir9raEKUYsp4dNV (0 verdicts), teacher page https://claude.ai/artifact/N5JotkxjYBXiVxqLLGofBA
(0 notes). About 470 more questions in `docs/content` use types the app cannot show yet (matching 88, audio 43, tap verse 23,
visual 22, text input 9): their screens are in `screens.md` C.

1. Approval by course in blocks (read 5 random clean questions, approve the clean ones; flagged ones one by one) — r9 Q7.
2. `verdicts` → `docs/content/approvals.json` → `build_bank.py --assets`; «da correggere» rewritten in their batch.
3. Store builds: show a course's bank test when it has ≥ 10 approved questions (index written by the converter).
4. Teacher's notes → fixes; weak «app policy» questions rewritten or dropped.
5. When `screens.md` C is built: convert the new types into the app's bank format.
