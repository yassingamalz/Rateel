# Channel and Shorts: study (started 2026-12-25)

Owner, 2026-12-25: start the Shorts now (they bring more than the lessons), close to the world of the lessons; think it
through with ChatGPT from what is already published, and customise the channel in the same direction. This is the
«channel stop» of `BACKLOG.md` on the branch `lessons`.

## Measured (YouTube Data API, 2026-12-25)
- Channel سراج الأحاديث: 3,290 subscribers, 136,224 views, 152 public videos.
- 139 vertical videos made about 134,600 views (99 %); 13 horizontal ones about 1,600.
- Vertical up to 60 s: median 483 views, best 7,010; best of all 7,509 (61 s). Nearly all are recitations of one aya.
- July-August 2024: 99 videos, about 127,600 views. Then the channel nearly stopped. 4 videos in September 2026: median 603.
- The Rateel lessons went public on 24-25 December: 4 views in all, too early to judge them.
- Watch time, retention and traffic sources are **not** readable: the key has no Analytics permission.
- Look: white picture with a black logo, aurora photo as banner, description about hadith. Nothing says tajwid or Rateel.

## What works elsewhere (API search, 5 queries, since June 2024, most viewed; not a full market study)
- How one word is pronounced, Quran Tajweed Academy: «أَعُوذُ» 11.5 M, «ٱلْحَمْدُ» 3.1 M, «ٱلضَّآلِّينَ» 760 k.
- One mistake in one letter: ض 3.8 M (10 s); ض / ظ 805 k (14 s).
- The mouth seen from inside, 5-11 s: 8.3 M, 1.7 M, 1.0 M.
- Mistakes in al-Fatiha: 959 k, 380 k, 276 k.

## Claude's proposal (🟡, nothing confirmed)
1. Main series: one word of al-Fatiha, with the moving painted head of U1.L2, 15-25 s.
2. Second series: two letters often mixed up (ض / ظ, س / ص, ح / ه).
3. Third series: an aya recited by al-Husary with its rule lit up: the bridge from today's audience to the lessons.
4. Each Short has the matching lesson as its related video (set by hand in Studio, to be checked).
5. Channel: Rateel green and gold, picture readable when small, tajwid and Qur'an in the description, course first.

Rules kept: no wrong recitation of the Qur'an, not even as an example; pronunciation content seen by a teacher.

## ChatGPT's criticism (2026-12-25, whole text: `docs/design-assets/channel-shorts/chatgpt-review.md`)
- The subscribers came to listen, not to learn: start from correct recitation with one thing to notice, not from anatomy.
- Al-Fatiha word by word runs ahead of the course; the search shows only winners; rights on al-Husary to be checked.
- Three series, one Short each per week for four weeks, then compare. Its thresholds are its own guesses.
- Name: رَتِّلْ | تعلّم التجويد. Old videos stay.

Claude accepts the order (🟡): 1 «Listen and notice», 2 «Before you read», 3 «How is it pronounced».

## Page for the owner
https://claude.ai/artifact/S7tPri1Hz9YQ3DpnNwe6c9, 12 questions, answers in db `answers/r1`. Samples (first frames, picture,
banner) in `docs/design-assets/channel-shorts/`, sources in `src/` (`comp.js` composes them, paths of the session).
Backgrounds painted by Codex. Handles without a channel on 2026-12-25: @rateel_tajweed, @rattil_tajweed, @siraajalquran.

## Owner's answers, round 1 (2026-12-25, db `answers/r1`)
- One sample for each series ✅; Orus asks, al-Husary recites ✅; picture A, the Rateel emblem ✅; new banner ✅; the sentence
  on the sadaqa jariya stays ✅; 3 Shorts a week ✅; old recitations stay and new ones may come now and then ✅.
- Look: «Il primo no» → sample 1 made again from zero (boat, basmala).
- Name: none chosen; «Si può fare come canale base e progetti?» → asked again: channel = house, رَتِّلْ = its first project.
- TikTok: «Abbiamo già tiktok» → which account, asked again.
- Teacher: «Tanto il Husary fa bene»: no teacher for the recitation; the drawing of the mouth is not covered by that.

## Samples
Three videos sent in chat on 2026-12-25; sources and how to make them again: `docs/design-assets/channel-shorts/video/README.md`.

## Next
- [x] ChatGPT's criticism, questions page, 3 sample Shorts.
- [ ] Round 2 on the same page (`answers/r2`): the three videos, name, TikTok, dates, upload and channel.
- [ ] After the yes: upload private and scheduled, related video by hand in Studio, description and banner; the picture by hand.
- [ ] Rights on the recordings of al-Husary: not checked, for the lessons too.
